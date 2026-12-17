#!/usr/bin/env python3
"""Compare pinned historical Vim ABAP rules with Ace; no upstream code execution."""
import argparse
import base64
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "hass_configurator"
LOCK = ROOT / "docs/ace-builds-1.45.2-lock.json"
MAX_SOURCE = 128 * 1024
MAX_ARCHIVE = 64 * 1024 * 1024
PINS = {
    "vim": ("vim/vim", "7c5f1204101683f90214582f71e8c7ce54000487", "runtime/syntax/abap.vim", "fd4b48003455ac7454c29b3040a04bb8ebd81d83"),
    "vim_license": ("vim/vim", "7c5f1204101683f90214582f71e8c7ce54000487", "runtime/doc/uganda.txt", "82481dc27bb8b9ba5f8390fd2b931133efc8abdd"),
    "vim_readme": ("vim/vim", "7c5f1204101683f90214582f71e8c7ce54000487", "README.txt", "cf462db1ca5fe123eadb51b8a2b55ba29843c267"),
    "vim_clarification": ("vim/vim", "69c3493adc4db162447893ca5b7f224f9432a19a", "runtime/doc/uganda.txt", "7f7a6660dab1ac2b9ea4a64e87243d72e8c5085c"),
    "first": ("ajaxorg/ace", "4a095c2b7e449cbda6375c7532ef92b901c2b5db", "lib/ace/mode/abap_highlight_rules.js", "a74d5541dac961147fcb848822a3b45cef75130a"),
    "current": ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/mode/abap_highlight_rules.js", "26a40aa72abdaaebae2f158dab0549604cf9352c"),
    "plain": ("ajaxorg/ace-builds", "c9ea63c0a0a436fbb477c918d6736644f77cab9f", "src-noconflict/mode-abap.js", "3318daf3bb48b9bda3449397ae79fdff15ca7019"),
    "mini": ("ajaxorg/ace-builds", "c9ea63c0a0a436fbb477c918d6736644f77cab9f", "src-min-noconflict/mode-abap.js", "8dcd2c2a57d0b6137c9e145b9727bade6f85d6cf"),
    "old_script": ("vim-scripts/abap.vim--Piedallu-van-Wyk", "8d921f03df56997fa56c3fff278cbd05ee7e085b", "syntax/abap.vim", "80b8f245096a6ad19abd13015fc04e42f583df01"),
}
NOTICE = PACKAGE / "third_party/licenses/embedded/vim-abap-2012-license-reference.txt"
GROUPS = ("keyword", "constant.language", "support.type", "keyword.operator")
LITERAL = r'"(?:[^"\\]|\\.)*"'
EXPR = LITERAL + r'(?:\s*\+\s*' + LITERAL + r')*'
VIM_GROUPS = ("abapStatement", "abapSpecial", "abapTypes", "abapOperator")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def pinned(label, fetch=None):
    repo, rev, path, expected = PINS[label]
    url = f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"
    if fetch is None:
        with urlopen(url, timeout=25) as response:
            raw = response.read(MAX_SOURCE + 1)
    else:
        raw = fetch(url)
    if not 0 < len(raw) <= MAX_SOURCE or blob(raw) != expected:
        raise ValueError("Historical source pin mismatch: " + label)
    return raw


def decode_expr(expr):
    if not re.fullmatch(EXPR, expr):
        raise ValueError("Non-literal JS expression")
    return "".join(json.loads(m.group()) for m in re.finditer(LITERAL, expr))


def ace_rules(raw):
    text = raw.decode("utf-8")
    # Restrict to the known static keyword mapper; reject missing/duplicate keys.
    maps = list(re.finditer(r'createKeywordMapper\(\{(.*?)\},\s*"text"', text, re.S))
    if len(maps) != 1:
        raise ValueError("Unexpected ABAP mapper")
    body = maps[0][1]
    result = {}
    for key in GROUPS:
        keypat = re.escape(key)
        matches = list(re.finditer(r'(?:^|,)\s*(?:"' + keypat + r'"|' + keypat
                                   + r')\s*:\s*(' + EXPR + r')(?=\s*(?:,|$))', body))
        if len(matches) != 1:
            raise ValueError("Unexpected ABAP mapper key: " + key)
        result[key] = decode_expr(matches[0][1]).split()
    tail = text[maps[0].end():]
    # No evaluation: locate the unique literal concatenation by its known prefix.
    prefix = json.dumps(r"WITH\W+")[:-1]
    compound = [decode_expr(m.group()) for m in re.finditer(
        r"(?=" + re.escape(prefix) + ")" + EXPR, tail)]
    if len(compound) != 1:
        raise ValueError("Unexpected ABAP compound regex")
    return result, compound[0]


def vim_rules(raw):
    text = raw.decode("utf-8")
    vocab = defaultdict(list)
    for m in re.finditer(r"^syn keyword\s+(\w+)\s+([^\r\n]+)$", text, re.M):
        vocab[m[1]].extend(m[2].split())
    patterns = re.findall(r'^syn match\s+abapComplexStatement\s+"([^"]+)"', text, re.M)
    if not all(vocab[k] for k in VIM_GROUPS) or not patterns:
        raise ValueError("Incomplete Vim syntax witness")
    return vocab, patterns


def normalize_vim(pattern):
    """Only explicit boundary/group/alternation/quantifier spelling changes."""
    if not pattern.startswith(r"\<") or not pattern.endswith(r"\>"):
        raise ValueError("Unexpected Vim word boundary")
    text = pattern[2:-2]
    for old, new in ((r"\(", "(?:"), (r"\)", ")"), (r"\|", "|"),
                     (r"\+", "+"), (r"\?", "?")):
        text = text.replace(old, new)
    return text


def alternatives(pattern):
    """Split only unescaped top-level alternations, respecting groups/classes."""
    depth = 0
    in_class = escaped = False
    start = 0
    out = []
    for i, char in enumerate(pattern):
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
            continue
        if char == "[" and not in_class:
            in_class = True
        elif char == "]" and in_class:
            in_class = False
        elif not in_class:
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
                if depth < 0:
                    raise ValueError("Unbalanced compound expression")
            elif char == "|" and depth == 0:
                out.append(pattern[start:i])
                start = i + 1
    if escaped or in_class or depth:
        raise ValueError("Unbalanced compound expression")
    out.append(pattern[start:])
    if not all(out):
        raise ValueError("Empty compound alternative")
    return out


def lcs(left, right):
    """Longest common ordered token subsequence, not a copyright measure."""
    if len(left) > 1024 or len(right) > 1024:
        raise ValueError("Token comparison bound exceeded")
    row = [0] * (len(right) + 1)
    for token in left:
        previous = 0
        for j, candidate in enumerate(right, 1):
            old = row[j]
            row[j] = previous + 1 if token == candidate else max(row[j], row[j-1])
            previous = old
    return row[-1]


def license_excerpt(raw):
    start, end = b"=== begin of license ===\n", b"\n=== end of license ==="
    if raw.count(start) != 1 or raw.count(end) != 1:
        raise ValueError("Unexpected historical license framing")
    return raw.split(start, 1)[1].split(end, 1)[0].lstrip(b"\n") + b"\n"


def archive_payloads(path, lock):
    if not 0 < path.stat().st_size <= MAX_ARCHIVE:
        raise ValueError("Unexpected Ace archive size")
    raw = path.read_bytes()
    sri = "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode("ascii")
    if sha(raw) != lock["sha256"] or sri != lock["npm_integrity"]:
        raise ValueError("Ace archive pin mismatch")
    wanted = {"plain": "package/src-noconflict/mode-abap.js",
              "mini": "package/src-min-noconflict/mode-abap.js",
              "snippet": "package/src-min-noconflict/snippets/abap.js"}
    out = {}
    with tarfile.open(path, "r:gz") as archive:
        for label, name in wanted.items():
            matches = [m for m in archive.getmembers() if m.name == name]
            if len(matches) != 1 or not matches[0].isfile() or not 0 < matches[0].size <= MAX_SOURCE:
                raise ValueError("Unsafe ABAP archive member: " + name)
            with archive.extractfile(matches[0]) as stream:
                out[label] = stream.read()
            if len(out[label]) != matches[0].size:
                raise ValueError("Truncated ABAP archive member: " + name)
    return out


def run(archive, output):
    report = {"schema": 1, "status": "incomplete",
              "source_checkout": subprocess.check_output(
                  ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()}
    try:
        sources = {key: pinned(key) for key in PINS}
        report["sources"] = {key: {"repo": PINS[key][0], "revision": PINS[key][1],
                                   "path": PINS[key][2], "git_blob": blob(raw),
                                   "sha256": sha(raw), "size": len(raw)}
                             for key, raw in sources.items()}
        for name in ("vim", "first", "current", "plain"):
            if b"2012 Oct 23" not in sources[name] or b"Marius Piedallu van Wyk" not in sources[name]:
                raise ValueError("ABAP historical attribution missing: " + name)
        if license_excerpt(sources["vim_license"]) != NOTICE.read_bytes():
            raise ValueError("Historical Vim license reference mismatch")
        lock = json.loads(LOCK.read_text("utf-8"))
        manifest = json.loads((PACKAGE / "vendor/manifest.json").read_text("utf-8"))
        members = archive_payloads(archive, lock)
        for label in ("plain", "mini"):
            if members[label] != sources[label]:
                raise ValueError("Ace build Git/npm mismatch: " + label)
        for label, name in (("mini", "mode-abap.js"), ("snippet", "snippets/abap.js")):
            delivered = (PACKAGE / "vendor/ace" / name).read_bytes()
            if (delivered != members[label] or sha(delivered) != lock["files_sha256"][name]
                    or sha(delivered) != manifest["resources"]["vendor/ace/" + name]):
                raise ValueError("ABAP delivery mismatch: " + name)
        if b"ace.define(" in members["snippet"] or b"snippetText" in members["snippet"]:
            raise ValueError("ABAP snippet no longer empty wrapper")
        first, current, plain, mini = (ace_rules(sources[k]) for k in ("first", "current", "plain", "mini"))
        if current != plain or current != mini or first[1] != current[1]:
            raise ValueError("ABAP retained payload comparison drift")
        vocab, patterns = vim_rules(sources["vim"])
        vocabulary = set(word for key in VIM_GROUPS for word in vocab[key])
        normalized = [normalize_vim(p) for p in patterns]
        ace_patterns = alternatives(current[1])
        counts = {key: {"initial_positions": len(first[0][key]),
                        "current_positions": len(current[0][key]),
                        "matching_vim_positions": sum(word in vocabulary for word in current[0][key]),
                        "unmatched_positions": [word for word in current[0][key] if word not in vocabulary],
                        "lcs_with_vim_statements": lcs(current[0][key], vocab["abapStatement"])}
                  for key in GROUPS}
        exact = [i + 1 for i, pattern in enumerate(ace_patterns) if pattern in normalized]
        report.update({"keyword_groups": counts, "vim_complex_patterns": len(patterns),
                       "ace_top_level_alternatives": len(ace_patterns),
                       "normalized_exact_positions": exact,
                       "normalized_unmatched_positions": [i + 1 for i in range(len(ace_patterns)) if i + 1 not in exact],
                       "compound_unchanged_since_import": True,
                       "source_plain_mini_rules_equal": True,
                       "snippet_empty_wrapper": True,
                       "delivered_sha256": {k: sha(members[k]) for k in ("mini", "snippet")},
                       "license_reference_sha256": sha(NOTICE.read_bytes()),
                       "limitations": [
                           "Vim 7.3.720 is contemporaneous, not proof of the unique original download.",
                           "Token membership and limited regex spelling normalization are not copyright measures or semantic equivalence.",
                           "No independent permission, license election, complete derivative-license compliance or release clearance.",
                           "No Vim editor, standalone package, or version identity asserted for the delivered Ace mode."
                       ]})
        report["status"] = "retained-expression-established-review-open"
    except Exception as exc:
        report["error"] = {"type": type(exc).__name__, "message": str(exc)}
        raise
    finally:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ace", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    run(args.ace, args.output)
