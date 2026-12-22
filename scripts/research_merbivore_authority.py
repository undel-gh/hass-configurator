#!/usr/bin/env python3
"""Replay original Swasey commit objects, source bodies and linked Chaos scope.

Research only: never executes historic source or grants rights.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import plistlib
import subprocess

try:
    from . import research_chaos_authority as chaos
    from .research_textmate_svn_authority import verify_tree, fetch_body
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import (
        compare_ordered_theme_scope_rows, historic_header, input_rights_indicators, split_css_source)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (
        compare_ordered_theme_scope_rows, historic_header, input_rights_indicators, split_css_source)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-merbivore-authority.json"
MIRROR = "bryanjswift/tmthemes"
SECOND = "geoffgarside/TextMate-Themes"
ACE = "ajaxorg/ace"
BATES = "ryanb/textmate-themes"
COLLECTION = "filmgirl/TextMate-Themes"
ORIGINALS = (
    "aec38164c82c212010591255c594de3e8c0ed9fe",
    "b24ee1e4579ff7a53578e8306dfb355b61f8fc15",
    "0fb7c92743cde2ec87770a99df6e250dc4db426f",
    "476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e",
    "71325dcb6b10985734963ae5becaab208f52ca6c",
    "9a0aa6afe16768309602ba2ba64f288f8f4963c3",
    "58612be7178e320d80651e922e999e91a3d458cb",
    "39f414c1dc347e1bce8de48fecd52c5b6d58999a",
    "06e5c470f497c0e3b6d4f8fcb3cd4cb4404dbaf0",
    "7da5486e2ae230b86702b71098d8aa6d314e8f4f",
    "a8f8ecf1bcf73bba35d5b1f26018648282783020",
    "00b2131cbedd0ea24bb79d36ca6a6be8091925f0",
)
NAMES = ("Merbivore.tmTheme", "Merbivore Soft.tmTheme", "Railscasts.tmTheme")
PORT = chaos.ORIGINAL_PORT
IMPORT = "2eea795ed9d70a8126c6527621b00040d32d32f4"
UPDATE = "9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea"
PRE_HEADER = "1178b03f37bced5243f6dc984acfd885b6b320dc"
HEADER = "a0038069b89d5a9775355d94eb8055f208788d16"
PRE_SPLIT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
SPLIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
PRE_BSD = "c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2"
BSD = "8b971619b73f23df37c8ef915bd76d656b711943"
BATES_REF = "d0bf68845043230e2e3623fd397b6393822ad03a"
COLLECTION_REF = "5f55dce00d448310305538795424ad352258ef47"
THEMES = ("merbivore", "merbivore_soft")
JS = tuple(f"lib/ace/theme/{name}.js" for name in THEMES)
CSS = tuple(f"lib/ace/theme/{name}.css" for name in THEMES)
CURRENT = chaos.CURRENT
MID = (chaos.AUGUST, "e5aa00fec93bc3099c953ed816ff6b8a1f792cbc",
       "314f756bfb029bc202e80ff56e440076badad254", "390f5417698ce7fd69278d6ac6a3b1150312698f",
       "44db746f35a87db56095b2aeb25555978bea758e")
EXPECTED = [
    *((MIRROR, ref, {3: NAMES[2:], 4: (NAMES[0], NAMES[2]), 5: NAMES}.get(i, ()))
      for i, ref in enumerate(ORIGINALS)),
    (SECOND, ORIGINALS[4], NAMES[:1]), (SECOND, ORIGINALS[5], NAMES),
    (BATES, BATES_REF, ("LICENSE", "railscasts.tmTheme", "README")),
    (COLLECTION, COLLECTION_REF, NAMES),
    (ACE, PORT, ("LICENSE",) + JS),
    (ACE, IMPORT, tuple("lib/ace/theme/textmate/" + n for n in NAMES[:2])),
    *((ACE, ref, JS) for ref in MID),
    (ACE, UPDATE, JS + tuple("tool/tmthemes/" + n for n in NAMES[:2])),
    (ACE, PRE_HEADER, JS), (ACE, HEADER, JS), (ACE, PRE_SPLIT, JS),
    (ACE, SPLIT, CSS + JS), (ACE, PRE_BSD, ("LICENSE",) + CSS + JS),
    (ACE, BSD, ("LICENSE",) + CSS + JS),
    (ACE, CURRENT, tuple(f"src/theme/{name}-css.js" for name in THEMES + ("chaos",))),
]


def graph(proof):
    expected_commits = {ref: MIRROR if repo == SECOND else repo for repo, ref, _ in EXPECTED}
    if (proof["schema"] != 1 or set(proof["commits"]) != set(expected_commits)
            or len(proof["trees"]) != 76):
        raise ValueError("Unexpected Merbivore proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for ref, repo in expected_commits.items():
        c = proof["commits"][ref]
        verify_commit(c)
        if c["sha"] != ref or c["repo"] != repo:
            raise ValueError("Unexpected source commit")
        roots[ref] = trees[c["tree"]]
        visited.add(c["tree"])
    expected = {(repo, ref, path) for repo, ref, paths in EXPECTED for path in paths}
    files = proof["files"]
    if len(files) != len(expected) or {(f["repo"], f["ref"], f["path"]) for f in files} != expected:
        raise ValueError("Incomplete file witness scope")
    for f in files:
        listing = roots[f["ref"]]
        parts = f["path"].split("/")
        for name in parts[:-1]:
            entry = listing[name]
            if entry["type"] != "tree":
                raise ValueError("Unexpected directory type")
            listing = trees[entry["sha"]]
            visited.add(entry["sha"])
        entry = listing[parts[-1]]
        if entry["type"] != "blob" or entry["mode"] != "100644" or entry["sha"] != f["sha"]:
            raise ValueError("File witness tree mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for i, ref in enumerate(ORIGINALS):
        c = proof["commits"][ref]
        root = roots[ref]
        if c["author"]["name"] != "Matt Swasey" or c["parents"] != ([ORIGINALS[i-1]] if i else []):
            raise ValueError("Original author history mismatch")
        if any(not name.endswith(".tmTheme") or e["type"] != "blob" for name, e in root.items()):
            raise ValueError("Unexpected author root non-theme/rights file")
        for j, name in enumerate(NAMES):
            introduced = (4, 5, 3)[j]
            if (name in root) != (i >= introduced):
                raise ValueError("Original addition point mismatch")
            if i >= introduced and root[name] != roots[ORIGINALS[introduced]][name]:
                raise ValueError("Original theme entry changed")
    for i, name in ((4, NAMES[0]), (5, NAMES[1])):
        root = roots[ORIGINALS[i]]
        if {k: v for k, v in root.items() if k != name} != roots[ORIGINALS[i-1]]:
            raise ValueError("Original addition is not sole tree delta")
    for before, after in ((PORT, IMPORT), (PRE_HEADER, HEADER), (PRE_SPLIT, SPLIT), (PRE_BSD, BSD)):
        if proof["commits"][after]["parents"] != [before]:
            raise ValueError("Direct parent mismatch")
    return roots


def inline_css(raw):
    return split_css_source(raw.replace(b'var cssText = "', b'exports.cssText = "'))


def analyze(proof, fetch, vendor, chaos_report, checkout):
    roots = graph(proof)
    data, witnesses = {}, []
    for f in proof["files"]:
        key = f["repo"], f["ref"], f["path"]
        body = fetch(*key)
        if not 0 < len(body) <= 2 * 1024 * 1024 or git_blob_sha1(body) != f["sha"]:
            raise ValueError("Witness body mismatch: " + f["path"])
        data[key] = body
        witnesses.append(dict(f, sha256=hashlib.sha256(body).hexdigest(), bytes=len(body)))

    def source(repo, ref, path):
        return data[repo, ref, path]

    def ace(ref, path):
        return source(ACE, ref, path)

    original = {name: source(MIRROR, ORIGINALS[5], name) for name in NAMES}
    for name in NAMES:
        if original[name] != source(SECOND, ORIGINALS[5], name) or original[name] != source(COLLECTION, COLLECTION_REF, name):
            raise ValueError("Original mirror/collection bytes changed")
    if (original[NAMES[0]] != source(MIRROR, ORIGINALS[4], NAMES[0])
            or original[NAMES[0]] != source(SECOND, ORIGINALS[4], NAMES[0])
            or original[NAMES[2]] != source(MIRROR, ORIGINALS[3], NAMES[2])
            or original[NAMES[2]] != source(MIRROR, ORIGINALS[4], NAMES[2])):
        raise ValueError("Original addition or antecedent bytes changed")
    indicators = {}
    for name in NAMES[:2]:
        if original[name] != ace(IMPORT, "lib/ace/theme/textmate/" + name):
            raise ValueError("Original Ace input bytes changed")
        indic = input_rights_indicators(original[name], name, roots[ORIGINALS[5]])
        if (set(plistlib.loads(original[name])) != {"name", "settings", "uuid"}
                or indic["rights_marker_hits"] or indic["companion_candidates"]):
            raise ValueError("Unexpected original rights indicator")
        indicators[name] = indic
    if hashlib.sha256(source(BATES, BATES_REF, "LICENSE")).hexdigest() != (
            "88ace283fc2c29172e5d2b49b35a91e2194588cb0a0f7a6c985a9640896004bc"):
        raise ValueError("Bates scoped MIT witness drift")
    comparisons = {}
    for i, name in enumerate(NAMES[:2]):
        for key, rail in (("bates", source(BATES, BATES_REF, "railscasts.tmTheme")),
                          ("swasey_sibling", original[NAMES[2]])):
            comp = compare_ordered_theme_scope_rows(rail, original[name])
            if (len(comp["common_rows"]), len(comp["equal_names"]), len(comp["equal_settings"]),
                    comp["common_order_equal"]) != (20, 20, 5 if i == 0 else 0, True):
                raise ValueError("Railscasts original scope comparison drift")
            comparisons[name + ":" + key] = comp
    if not ace(PORT, "LICENSE").startswith(b"Licensed under the tri-license MPL/LGPL/GPL."):
        raise ValueError("Original Ace license context drift")
    if ace(PRE_BSD, "LICENSE") != ace(BSD, "LICENSE") or not ace(BSD, "LICENSE").startswith(b"Copyright (c) 2010, Ajax.org B.V."):
        raise ValueError("BSD root license context drift")
    css, transition = {}, {}
    for i, theme in enumerate(THEMES):
        path = JS[i]
        for ref in (PORT,) + MID + (UPDATE, PRE_HEADER):
            header, _ = historic_header(ace(ref, path), chaos.OLD)
            if b"Michael Schwartz" not in header:
                raise ValueError("Historical port attribution drift")
        before, _ = historic_header(ace(PRE_HEADER, path), chaos.OLD)
        after, _ = historic_header(ace(HEADER, path), chaos.OLD)
        if before.replace(b"Michael Schwartz <mr.pants AT gmail DOT com>",
                          b"Fabian Jakobs <fabian AT ajax DOT org>") != after:
            raise ValueError("Contributor replacement drift")
        old, new = chaos.rows(inline_css(ace(PRE_HEADER, path))), chaos.rows(inline_css(ace(HEADER, path)))
        storage = b"color:#FC6F09" if i == 0 else b"color:#FC803A"
        if old - new or new - old != Counter({(b".ace-theme .ace-storage", storage): 1}):
            raise ValueError("Header-change commit CSS delta drift")
        if inline_css(ace(PRE_SPLIT, path)) != ace(SPLIT, CSS[i]):
            raise ValueError("CSS split changed")
        if (historic_header(ace(PRE_BSD, path), chaos.OLD)[1] != historic_header(ace(BSD, path), chaos.BSD)[1]
                or ace(PRE_BSD, CSS[i]) != ace(BSD, CSS[i])):
            raise ValueError("BSD header change altered source body/CSS")
        updated = compare_ordered_theme_scope_rows(original[NAMES[i]], ace(UPDATE, "tool/tmthemes/" + NAMES[i]))
        if (len(updated["common_rows"]), len(updated["equal_settings"]), updated["later_rows"]) != (
                23, 21 if i == 0 else 22, 24 if i == 0 else 26):
            raise ValueError("Original input update drift")
        transition[theme] = {"header_delta_only_contributor_replacement": True, "added_css_row": storage.decode(),
                             "before_rows": sum(old.values()), "after_rows": sum(new.values()),
                             "split_exact": True, "bsd_header_body_and_css_equal": True,
                             "input_update": updated}
    for theme in THEMES + ("chaos",):
        css[theme] = chaos.current_literal(ace(CURRENT, f"src/theme/{theme}-css.js"))
        if css[theme] != chaos.delivered_literal(vendor(f"theme-{theme}.js"), theme):
            raise ValueError("Delivered source identity mismatch: " + theme)
    # B6 report is generated by the preceding full source replay in the same CI job.
    if (chaos_report["source_checkout"] != checkout or len(chaos_report["stable_inherited"]) != 13
            or chaos_report["current_css_sha256"] != {
                name: hashlib.sha256(css[name]).hexdigest() for name in ("chaos", "merbivore")}):
        raise ValueError("Unexpected B6 replay report/source checkout")
    inherited = Counter({(r["selector"].encode(), r["declarations"].encode()): r["occurrences"]
                         for r in chaos_report["stable_inherited"]})
    if (sum(inherited.values()) != 13 or inherited - chaos.rows(css["chaos"])
            or inherited - chaos.rows(inline_css(ace(chaos.AUGUST, JS[0])))):
        raise ValueError("Invalid inherited row relation")
    roles = chaos.input_roles(original[NAMES[0]], inherited)
    if roles != chaos_report["original_input_role_values"]:
        raise ValueError("Original Swasey input roles differ from B6")
    # Check specific retained Railscasts relation; duplicate escape rules remain distinct.
    rows = {name: chaos.rows(body) for name, body in css.items()}
    invalid = (b".ace-theme .ace-invalid", b"color:#FFFFFF;background-color:#990000")
    escape = (b".ace-theme .ace-constant.ace-character.ace-escape", b"color:#519F50")
    if ([rows[n][invalid] for n in ("merbivore", "merbivore_soft", "chaos")] != [1, 0, 1]
            or inherited[invalid] != 1 or [rows[n][escape] for n in THEMES + ("chaos",)] != [1, 0, 0]):
        raise ValueError("Retained Railscasts-matching roles drift")
    return {"status": "bounded-authority-evidence-not-release-clearance",
            "source_checkout": checkout, "commits_verified": len(proof["commits"]),
            "trees_verified": len(proof["trees"]), "files": witnesses, "author_commits": len(ORIGINALS),
            "original_rights_indicators": indicators, "original_ace_input_exact": True,
            "railscasts_comparisons": comparisons, "ace_transitions": transition,
            "original_input_role_values_in_chaos": roles,
            "rails_matching_invalid": ["merbivore", "chaos"], "rails_matching_escape": ["merbivore"],
            "limitations": ["Git author and original bytes do not establish rightsholder title or license.",
                            "Same-tree Railscasts antecedent does not prove exact edit sequence or upstream rights.",
                            "Historical Ace wrapper changes do not prove contributor consent.",
                            "Original wiki source and individual downstream authority remain unresolved."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chaos-report", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda name: (ROOT / "hass_configurator/vendor/ace" / name).read_bytes(),
                     json.loads(args.chaos_report.read_text("utf-8")), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
