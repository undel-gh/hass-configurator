#!/usr/bin/env python3
"""Inspect immutable historical bundle trees; no checkout or grammar execution."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

try:
    from .research_imported_grammars import ROOT, REGISTER, MAX_SOURCE, PIN, plist_patterns
    from .audit_supply_chain import git_blob_sha1, read_file
except ImportError:
    from research_imported_grammars import ROOT, REGISTER, MAX_SOURCE, PIN, plist_patterns
    from audit_supply_chain import git_blob_sha1, read_file

BUNDLES = {"actionscript", "erlang", "haskell", "ini", "io"}
IDS = BUNDLES | {"soy_template"}
NOTICE = "third_party/licenses/embedded/textmate-io-bundle-license.txt"
INLINE = re.compile(r"copyright|licen[cs]e|permission is hereby|all rights reserved|"
                    r"\b(?:based on|derived from|ported from|adapted from|copied from)\b", re.I)
RIGHTS_NAME = re.compile(r"^(?:licen[cs]e|copying|copyright|notice|legal|authors)(?:[._-].*)?$", re.I)


def git(directory, *args, timeout=60):
    return subprocess.check_output(
        ["git", "-c", "protocol.file.allow=never", "-c", "protocol.ext.allow=never",
         "-c", "core.hooksPath=/dev/null", "-C", str(directory), *args],
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, timeout=timeout)


def parse_tree(raw):
    """Paths/objects from ls-tree, without extracting files to disk."""
    result = {}
    if not raw or len(raw) > 4 * 1024 * 1024:
        raise ValueError("Empty or oversized historical tree")
    for item in raw.split(b"\0"):
        if not item:
            continue
        meta, name = item.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        path = name.decode("utf-8")
        if path in result or not PIN.fullmatch(oid) or any(
                p in {"", ".", ".."} for p in path.split("/")):
            raise ValueError("Malformed historical tree")
        result[path] = {"mode": mode, "kind": kind, "git_blob": oid}
    return result


def exception_candidates(paths, grammar):
    """Report root rights files and adjacent per-grammar/other rights sidecars."""
    target = PurePosixPath(grammar)
    base = target.stem.casefold()
    result = []
    for path in paths:
        p = PurePosixPath(path)
        if p.parent == PurePosixPath(".") and RIGHTS_NAME.fullmatch(p.name):
            result.append(path)
        elif p.parent == target.parent and (
                p.name.casefold().startswith(base + "-license")
                or p.name.casefold().startswith(target.name.casefold() + "-license")
                or RIGHTS_NAME.fullmatch(p.name)):
            result.append(path)
    return sorted(set(result))


def inspect_grammar(raw):
    plist_patterns(raw)  # validates encoding, dictionary structure and rejects internal DTD/entities
    root = ET.fromstring(raw.decode("utf-8-sig"))
    includes = set()
    uuid = []
    for node in root.iter("dict"):
        fields = list(node)
        for key, value in zip(fields[::2], fields[1::2]):
            if value.tag != "string":
                continue
            if key.text == "include":
                includes.add(value.text or "")
            if node is root[0] and key.text == "uuid":
                uuid.append(value.text or "")
    text = raw.decode("utf-8-sig")
    inline = [{"line": i, "marker": m.group()} for i, line in enumerate(text.splitlines(), 1)
              if (m := INLINE.search(line))]
    return {"grammar_uuid": uuid, "inline_rights_candidates": inline,
            "external_includes": sorted(x for x in includes
                                        if not x.startswith("#") and x not in {"$self", "$base"})}


def verify_tree_blob(directory, tree, pin):
    path = pin["path"]
    entry = tree.get(path)
    if entry != {"mode": "100644", "kind": "blob", "git_blob": pin["git_blob"]}:
        raise ValueError("Historical tree/blob mismatch: " + path)
    size = int(git(directory, "cat-file", "-s", pin["git_blob"]).strip())
    if not 0 < size <= MAX_SOURCE:
        raise ValueError("Historical blob exceeds bound: " + path)
    raw = git(directory, "cat-file", "blob", pin["git_blob"])
    if len(raw) != size or git_blob_sha1(raw) != pin["git_blob"]:
        raise ValueError("Historical blob bytes mismatch: " + path)
    return raw


def inspect_row(row, work, notice):
    pin = row["grammar"]
    name, repository, revision = row["id"], pin["repository"], pin["revision"]
    expected = "textmate/" + name + ".tmbundle" if name in BUNDLES else "anvie/SoyTemplate"
    if name not in IDS or repository != expected or not PIN.fullmatch(revision):
        raise ValueError("Unexpected historical bundle target")
    work.mkdir()
    git(work, "init", "--bare", "--quiet")
    git(work, "fetch", "--no-tags", "--depth=1", "--no-recurse-submodules",
        "https://github.com/" + repository + ".git", revision)
    if git(work, "rev-parse", "FETCH_HEAD").decode().strip() != revision:
        raise ValueError("Historical fetched revision differs")
    tree_oid = git(work, "rev-parse", revision + "^{tree}").decode().strip()
    if row.get("bundle", {}).get("git_tree", tree_oid) != tree_oid:
        raise ValueError("Historical bundle tree identity drift")
    tree = parse_tree(git(work, "ls-tree", "-r", "-z", revision))
    grammar = verify_tree_blob(work, tree, pin)
    findings = inspect_grammar(grammar)
    sidecars = exception_candidates(tree, pin["path"])
    readme = next(x for x in row["other"] if x["repository"] == repository
                  and x["revision"] == revision and x["path"].startswith("README"))
    readme_raw = verify_tree_blob(work, tree, readme)
    matches = notice in readme_raw
    result = {"id": name, "repository": repository, "revision": revision,
              "git_tree": tree_oid, "tracked_entries": len(tree),
              "root_files": sorted(p for p in tree if "/" not in p),
              "syntax_entries": {p: v for p, v in sorted(tree.items())
                                 if PurePosixPath(p).parent == PurePosixPath(pin["path"]).parent},
              "rights_filename_candidates": sidecars,
              "grammar_blob": pin["git_blob"], "readme_blob": readme["git_blob"],
              "existing_full_bundle_notice_is_literal_excerpt": matches,
              **findings}
    if name in BUNDLES:
        info = next(x for x in row["other"] if x["path"] == "info.plist")
        info_raw = verify_tree_blob(work, tree, info)
        if row["bundle"]["contact"].encode() not in info_raw:
            raise ValueError("Historical bundle contact drift")
        if (findings["grammar_uuid"] != [row["bundle"]["uuid"]]
                or sidecars or findings["inline_rights_candidates"]
                or findings["external_includes"] or not matches):
            result["disposition"] = "bundle-exception-review-required"
        else:
            result["disposition"] = "repository-grant-and-checked-grammar-scope-supported"
    else:
        result["disposition"] = "external-bundle-rights-review-open"
    return result


def run(output):
    rows = {r["id"]: r for r in json.loads(REGISTER.read_text("utf-8"))["rows"]
            if r["id"] in IDS}
    if set(rows) != IDS:
        raise ValueError("Historical bundle tranche drift")
    notice = read_file(ROOT / "hass_configurator", NOTICE)
    head = git(ROOT, "rev-parse", "HEAD").decode().strip()
    result = {"schema": 1, "source_checkout": head, "status": "incomplete", "rows": []}
    try:
        with tempfile.TemporaryDirectory(prefix="hc-tm-tree-") as work:
            for name in sorted(rows):
                result["rows"].append(inspect_row(rows[name], Path(work) / name, notice))
        result["status"] = "historical-tree-and-file-exceptions-inspected-review-open"
        if any(r["id"] in BUNDLES and r["disposition"] !=
               "repository-grant-and-checked-grammar-scope-supported" for r in result["rows"]):
            raise ValueError("Historical grammar exceptions require manual disposition")
    except Exception as exc:
        result["error"] = {"type": type(exc).__name__, "message": str(exc)}
        result["status"] = "incomplete-or-exception-review-required"
        raise
    finally:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    run(parser.parse_args().output)
