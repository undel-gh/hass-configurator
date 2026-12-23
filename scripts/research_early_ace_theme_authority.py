#!/usr/bin/env python3
"""Verify selected early Ace theme source and license-transition witnesses.

Bounded historical and delivered-source evidence only; never executes old JS.
"""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess

try:
    from .research_textmate_svn_authority import git_oid, verify_tree, fetch_body, RIGHTS_FILE
    from .audit_external_themes import historic_header, split_css_source, standard_css_blocks
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    from research_textmate_svn_authority import git_oid, verify_tree, fetch_body, RIGHTS_FILE
    from audit_external_themes import historic_header, split_css_source, standard_css_blocks
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-early-theme-authority.json"
REPO = "ajaxorg/ace"
THEMES = {"textmate": "tm", "eclipse": "eclipse"}
OLD = b"Version: MPL 1.1/GPL 2.0/LGPL 2.1"
BSD = b"Distributed under the BSD license:"
EXPECTED = {
    'before_bsd_headers': ('c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2', ('LICENSE', 'lib/ace/theme/eclipse.css', 'lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.css', 'lib/ace/theme/textmate.js')),
    'before_bsd_root': ('760f19dfc944516da78a02b32b4745b8e8db70e2', ('LICENSE', 'lib/ace/theme/eclipse.css', 'lib/ace/theme/textmate.css')),
    'before_eclipse': ('3ef74385a7cd360a0b4929efbe37ba64eae0c902', ('css/editor.css', 'css/tm.css')),
    'before_external': ('21a739a961212c1e233dfdc3a07f1e233491733a', ('editor.html',)),
    'before_inline': ('32b674ce7ff28277788be129d40f4219b14168e4', ('lib/ace/theme/eclipse.css', 'lib/ace/theme/tm.css')),
    'before_lgpl': ('b3f5211851332fee2c8b26df5c8805961ae20f0a', ('css/eclipse.css', 'css/tm.css')),
    'before_split': ('0e6bf2bd822015eeaa26d9133c2de199c59fbfdf', ('lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.js')),
    'before_tm': ('7869795a1d814cc1ec6ff2cc7679a98116c1f98f', ('css/editor.css',)),
    'bsd_headers': ('8b971619b73f23df37c8ef915bd76d656b711943', ('LICENSE', 'lib/ace/theme/eclipse.css', 'lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.css', 'lib/ace/theme/textmate.js')),
    'bsd_root': ('40aeec694afb076eb0929eadb57b7e4020158bf0', ('LICENSE', 'lib/ace/theme/eclipse.css', 'lib/ace/theme/textmate.css')),
    'corrected_headers': ('764452278351179b8c6c36666eb59814b72c9786', ('LICENSE', 'lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.js')),
    'current': ('68d7fd1c0f5ac50cdb610bf06b86074eab3be652', ('LICENSE', 'src/theme/eclipse-css.js', 'src/theme/eclipse.js', 'src/theme/textmate-css.js', 'src/theme/textmate.js')),
    'external': ('d1ba11811db1b91f187320724a3fe93dfd47e169', ('editor.css',)),
    'first_eclipse': ('fe837c321a2c1fba90ca62cc77386ed6cd7532c5', ('css/eclipse.css', 'css/tm.css')),
    'first_tm': ('a9e2986121b827784ac398a1f3219b174556ce2a', ('css/editor.css', 'css/tm.css')),
    'initial': ('7e462ec372892733c3220df734c4d0a3acb34a49', ('editor.html',)),
    'inline': ('db7575829c87ccfa7407b2162220cd3d7d580d53', ('lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.js')),
    'lgpl': ('6f8f346e408d0f9afb879e085452cc11d49ba314', ('LICENSE', 'css/eclipse.css', 'css/tm.css')),
    'split': ('8a3e7b0f00e7cf7e0f10e693f0502a3da6920576', ('lib/ace/theme/eclipse.css', 'lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.css', 'lib/ace/theme/textmate.js')),
    'tri_headers': ('bb6854aeeb62efd0a5bf084175c170b100bcaa3c', ('LICENSE', 'lib/ace/theme/eclipse.css', 'lib/ace/theme/eclipse.js', 'lib/ace/theme/textmate.js', 'lib/ace/theme/tm.css')),
}


def verify_commit(c):
    # Two inspected unsigned commit messages have no terminal LF.
    if c["trailing_lf"] not in (0, 1):
        raise ValueError("Unexpected commit framing")
    def actor(which):
        a = c[which]
        offset = c[which + "_offset"]
        if not re.fullmatch(r"[+-][0-9]{4}", offset) or any(
                ch in a["name"] + a["email"] for ch in "\n\r\0<>"):
            raise ValueError("Invalid commit actor")
        epoch = int(datetime.fromisoformat(a["date"].replace("Z", "+00:00")).timestamp())
        return f"{which} {a['name']} <{a['email']}> {epoch} {offset}"
    raw = ("\n".join(["tree " + c["tree"]] + ["parent " + p for p in c["parents"]]
                     + [actor("author"), actor("committer")]) + "\n\n"
           + c["message"] + "\n" * c["trailing_lf"]).encode()
    if git_oid("commit", raw) != c["sha"]:
        raise ValueError("Commit object digest mismatch")


def graph(proof):
    if (proof["schema"] != 1 or proof["repository"] != REPO
            or set(proof["commits"]) != set(EXPECTED) or len(proof["trees"]) != 50):
        raise ValueError("Unexpected Ace proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots = {}
    visited = set()
    for label, (oid, _) in EXPECTED.items():
        c = proof["commits"][label]
        verify_commit(c)
        if c["sha"] != oid:
            raise ValueError("Unexpected history commit")
        roots[label] = trees[c["tree"]]
        visited.add(c["tree"])
    expected = {(label, path) for label, (_, paths) in EXPECTED.items() for path in paths}
    files = proof["files"]
    if len(files) != len(expected) or {(f["label"], f["path"]) for f in files} != expected:
        raise ValueError("Incomplete file witness scope")
    for f in files:
        listing = roots[f["label"]]
        parts = f["path"].split("/")
        for name in parts[:-1]:
            tree = listing[name]
            if tree["type"] != "tree":
                raise ValueError("Unexpected directory type")
            visited.add(tree["sha"])
            listing = trees[tree["sha"]]
        entry = listing[parts[-1]]
        if entry["type"] != "blob" or entry["mode"] != "100644" or entry["sha"] != f["sha"]:
            raise ValueError("File witness tree mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for old, new in (("before_external", "external"), ("before_tm", "first_tm"),
                     ("before_eclipse", "first_eclipse"), ("before_lgpl", "lgpl"),
                     ("before_inline", "inline"), ("before_split", "split"),
                     ("before_bsd_root", "bsd_root"), ("before_bsd_headers", "bsd_headers")):
        if proof["commits"][new]["parents"] != [EXPECTED[old][0]]:
            raise ValueError("Direct parent mismatch")
    for label, name in (("before_tm", "tm.css"), ("before_eclipse", "eclipse.css")):
        if name in trees[roots[label]["css"]["sha"]]:
            raise ValueError("Unexpected antecedent theme-named CSS")
    if "editor.css" in roots["before_external"]:
        raise ValueError("Unexpected antecedent standalone editor CSS")
    if proof["commits"]["initial"]["parents"]:
        raise ValueError("Initial commit is not a root")
    for label in ("initial", "before_external", "external", "before_tm", "first_tm",
                  "before_eclipse", "first_eclipse", "before_lgpl"):
        if any(RIGHTS_FILE.fullmatch(n) for n in roots[label]):
            raise ValueError("Unexpected early root rights-file candidate")
    if ({k: v for k, v in roots["bsd_root"].items() if k != "LICENSE"}
            != {k: v for k, v in roots["before_bsd_root"].items() if k != "LICENSE"}):
        raise ValueError("BSD root LICENSE was not sole root-tree delta")
    return roots


def historical_rows(raw):
    # Only for the inspected pre-prefix editor CSS and first standalone sheets.
    # Preserve occurrences and declaration order; do not treat rbg as rgb.
    return Counter(standard_css_blocks(re.sub(rb"\.ace_([\w-]+)", rb".\1", raw)))


def comparison(left, right):
    a, b = historical_rows(left), historical_rows(right)
    sa, sb = Counter(), Counter()
    for (selector, _), n in a.items():
        sa[selector] += n
    for (selector, _), n in b.items():
        sb[selector] += n
    return {"left_rows": sum(a.values()), "right_rows": sum(b.values()),
            "common_selector_occurrences": sum((sa & sb).values()),
            "equal_blocks": sum((a & b).values())}


def inline_source(raw):
    if raw.count(b'var cssText = "') != 1:
        raise ValueError("Unexpected inline CSS assignment")
    return split_css_source(raw.replace(b'var cssText = "', b'exports.cssText = "'))


def delivered_css(carrier, name):
    marker = (rb'define\("ace/theme/' + name.encode() +
              rb'-css",[^\n]*?n\.exports=\x27((?:\\.|[^\x27\\])*)\x27')
    matches = re.findall(marker, carrier)
    if len(matches) != 1 or set(re.findall(rb"\\.", matches[0])) != {b"\\n"}:
        raise ValueError("Unexpected delivered CSS literal")
    return matches[0].replace(b"\\n", b"\n")


def role_value(raw, selector, prop):
    # Specific selector/property only. No semantic comparison of the cascade.
    values = []
    for sel, body in standard_css_blocks(raw):
        if sel == selector:
            match = re.findall(rb"(?:^|;)" + prop + rb":([^;]+)", body)
            values.extend(match)
    if len(values) != 1:
        raise ValueError("Missing or repeated role property: " + repr(selector))
    return values[0].decode("ascii")


def analyze(proof, fetch, vendor):
    graph(proof)
    data = {}
    observations = []
    for f in proof["files"]:
        label, path, oid = f["label"], f["path"], f["sha"]
        body = fetch(REPO, EXPECTED[label][0], path)
        if not 0 < len(body) <= 2 * 1024 * 1024 or git_blob_sha1(body) != oid:
            raise ValueError("Witness body mismatch: " + path)
        data[label, path] = body
        observations.append(dict(f, sha256=hashlib.sha256(body).hexdigest(), bytes=len(body)))
    def get(label, path):
        return data[label, path]
    for label in ("initial", "before_external"):
        if b'<meta name="author" content="Fabian Jakobs">' not in get(label, "editor.html"):
            raise ValueError("Initial prototype author metadata mismatch")
    if b"GNU LESSER GENERAL PUBLIC LICENSE" not in get("lgpl", "LICENSE") or b"Version 3, 29 June 2007" not in get("lgpl", "LICENSE"):
        raise ValueError("Earliest root license mismatch")
    if not get("corrected_headers", "LICENSE").startswith(b"Licensed under the tri-license MPL/LGPL/GPL."):
        raise ValueError("Historical root tri-license mismatch")
    if get("tri_headers", "LICENSE") != get("lgpl", "LICENSE"):
        raise ValueError("November root/individual header chronology mismatch")
    if not get("bsd_root", "LICENSE").startswith(b"Copyright (c) 2010, Ajax.org B.V.") or get("bsd_root", "LICENSE") != get("current", "LICENSE"):
        raise ValueError("BSD root identity mismatch")
    style = re.findall(rb"<style[^>]*>(.*?)</style>", get("before_external", "editor.html"), re.S)
    if len(style) != 1:
        raise ValueError("Unexpected prototype inline stylesheet")
    comparisons = {
        "html_to_editor": comparison(style[0], get("external", "editor.css")),
        "editor_to_tm": comparison(get("before_tm", "css/editor.css"), get("first_tm", "css/tm.css")),
        "tm_parent_to_eclipse": comparison(get("before_eclipse", "css/tm.css"), get("first_eclipse", "css/eclipse.css")),
    }
    for label, path in (("external", "editor.css"), ("before_tm", "css/editor.css"),
                        ("first_tm", "css/tm.css"), ("first_eclipse", "css/eclipse.css")):
        if re.search(rb"copyright|licen[cs]e|spdx-license", get(label, path), re.I):
            raise ValueError("Unexpected early CSS rights marker")
    transitions, roles = {}, {}
    for name, oldname in THEMES.items():
        js = f"lib/ace/theme/{name}.js"
        old_css = f"lib/ace/theme/{oldname}.css"
        css = f"lib/ace/theme/{name}.css"
        if get("before_lgpl", f"css/{oldname}.css") != get("lgpl", f"css/{oldname}.css"):
            raise ValueError("LGPL publication theme changed")
        header, body = historic_header(get("tri_headers", js), OLD)
        corr, _ = historic_header(get("corrected_headers", js), OLD)
        if (b"Ajax.org Services B.V." not in header or b"Fabian Jakobs" not in header
                or b"Ajax.org B.V." not in corr or b"Fabian Jakobs" not in corr
                or b"text!ace/theme/" + oldname.encode() + b".css" not in body):
            raise ValueError("Historical initial developer or external CSS link mismatch")
        if historic_header(get("inline", js), OLD)[0] != corr:
            raise ValueError("Inline CSS did not inherit corrected tri-license header")
        inline = inline_source(get("inline", js))
        earlier = get("before_inline", old_css)
        comp = comparison(earlier, inline)
        if name == "textmate" and ([s.rstrip() for s in earlier.splitlines()] !=
                                   [s.rstrip() for s in inline.splitlines()]):
            raise ValueError("TextMate inline transfer is not whitespace-only")
        if split_css_source(get("before_split", js)) != get("split", css):
            raise ValueError("CSS split is not exact")
        if not (get("before_bsd_root", css) == get("bsd_root", css)
                == get("before_bsd_headers", css) == get("bsd_headers", css)):
            raise ValueError("CSS changed during BSD transition")
        if historic_header(get("before_bsd_headers", js), OLD)[1] != historic_header(get("bsd_headers", js), BSD)[1]:
            raise ValueError("BSD wrapper body changed")
        current = get("current", f"src/theme/{name}-css.js")
        if not current.startswith(b"module.exports = `") or not current.endswith(b"`;\n"):
            raise ValueError("Current CSS literal framing mismatch")
        carrier = "ace.js" if name == "textmate" else "theme-eclipse.js"
        carrier_bytes = vendor(carrier)
        if delivered_css(carrier_bytes, name) != current[len(b"module.exports = `"):-3]:
            raise ValueError("Delivered CSS differs from pinned current source")
        transitions[name] = {"inline": comp, "split_exact": True, "bsd_css_exact": True,
                             "bsd_wrapper_body_exact": True, "delivered_css_exact": True,
                             "carrier": carrier, "carrier_sha256": hashlib.sha256(carrier_bytes).hexdigest()}
        roles[name] = []
        first = get("first_tm" if name == "textmate" else "first_eclipse", f"css/{oldname}.css")
        for a, b, prop in [
            (b".line .keyword", b".ace-theme .ace-keyword", b"color"),
            (b".line .string", b".ace-theme .ace-string", b"color"),
            (b".line .comment", b".ace-theme .ace-comment", b"color"),
            (b".line .doc-comment", b".ace-theme .ace-comment.ace-doc", b"color"),
            (b".line .doc-comment-tag", b".ace-theme .ace-comment.ace-doc.ace-tag", b"color"),
            (b".line .xml_pe", b".ace-theme .ace-xml-pe", b"color"),
            (b".marker-layer .selection", b".ace-theme .ace-marker-layer .ace-selection", b"background"),
        ]:
            left, right = role_value(first, a, prop), role_value(current, b, prop)
            roles[name].append({"early_selector": a.decode(), "current_selector": b.decode(),
                                "property": prop.decode(), "early": left, "current": right,
                                "equal": left == right})
    return {"status": "bounded-authority-evidence-not-release-clearance",
            "commits_verified": len(EXPECTED), "trees_verified": len(proof["trees"]),
            "files": observations, "comparisons": comparisons, "transitions": transitions,
            "roles": roles,
            "limitations": [
                "Selected immutable commits, not complete contributor or external-source history.",
                "Root-file absence and later public grants do not prove every original right or individual consent.",
                "Flat CSS comparisons and named properties do not establish legal protectability or visual equivalence.",
            ],
            "source_checkout": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    proof = json.loads(REGISTER.read_text("utf-8"))
    report = analyze(proof, fetch_body, lambda name: (ROOT / "hass_configurator/vendor/ace" / name).read_bytes())
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
