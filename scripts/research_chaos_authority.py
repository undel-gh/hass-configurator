#!/usr/bin/env python3
"""Replay Chaos's pre-publication backups, Merbivore source, and later contributions.

No old JS is executed; only immutable source files and bounded CSS relations.
Public discussion/identity observations are separately documented, not
cryptographic grants or material fetched by this replay.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import plistlib
import re
import subprocess

try:
    from .research_textmate_svn_authority import verify_tree, fetch_body, RIGHTS_FILE
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import (
        historic_header, split_css_source, standard_css_blocks, compare_standard_theme_css)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    from research_textmate_svn_authority import verify_tree, fetch_body, RIGHTS_FILE
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (
        historic_header, split_css_source, standard_css_blocks, compare_standard_theme_css)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-chaos-authority.json"
SPACE = "chaoscollective/Space_Editor"
ACE = "ajaxorg/ace"
COLLECTION = "filmgirl/TextMate-Themes"
INITIAL = "a3bfaa44505faf41c6f3f5f450138cb6be0035ac"
ACTIVE = "public/js/theme-chaos.js"
BACKUPS = tuple("public/js/theme-chaos (" + stamp + ").js" for stamp in (
    "10:4:11 8:53 PM", "10:8:11 11:35 AM", "10:8:11 4:18 PM", "11:12:11 12:05 PM"))
BUNDLED = (
    "clouds", "clouds_midnight", "cobalt", "crimson_editor", "dawn", "eclipse", "idle_fingers",
    "kr_theme", "merbivore", "merbivore_soft", "mono_industrial", "monokai", "pastel_on_dark",
    "solarized_dark", "solarized_light", "textmate", "tomorrow", "tomorrow_night",
    "tomorrow_night_blue", "tomorrow_night_bright", "tomorrow_night_eighties", "twilight", "vibrant_ink")
ORIGINAL_PORT = "1c6de6babe4b8e031feab04dbda818384b978d3d"
AUGUST = "a99dbc54bb763d159f4ded475688df1647dd7ddf"
ACTIVE_CHAIN = (
    INITIAL, "f5323dc67a68bc6f0e0edde87fd9b10b37cf18f5", "45dc19c03363f812d0df37f576f0db192cc1d100",
    "d0fa8ecf19cb2b2446cc9b18818459722ac7b722", "6178b182a1b9548b9bc42b44edf345bf00cb88d9",
    "c7a9a38cbac8cb7bc0bde19e78e7c78b78273b5f")
PARENTS = (
    "416484fc02a63387b0399fb63328de98d196d0a9", "cdaf1b83aca24b802743c2f046cc1ccaff0b99a4",
    "0dccb0a2cbf1169f85b1abad8064ea497be9c973", ACTIVE_CHAIN[3])
FIRST_ACE = "ba4c463ba9f7190c53d7455cead138a4ddea6bff"
FIRST_MERGE = "de81444deb671efdae264014fa3fec54f1374c98"
KUMPF_BASE = "f118db456059688b6ad6459b0282fc5609e97fee"
KUMPF_HEAD = "3d2e291c0c225c071635cee10ba0ec0f0859ce53"
KUMPF_MERGE = "5f71ad1ecb69bdc9780a4466be2dbeefd46ed8e3"
CURRENT = "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"
MERB_JS = "lib/ace/theme/merbivore.js"
CHAOS_CSS = "lib/ace/theme/chaos.css"
OLD = b"Version: MPL 1.1/GPL 2.0/LGPL 2.1"
BSD = b"Distributed under the BSD license:"
EXPECTED = {
    '0dccb0a2cbf1169f85b1abad8064ea497be9c973': (SPACE, ('public/js/theme-chaos.js',)),
    '1c6de6babe4b8e031feab04dbda818384b978d3d': (ACE, ('lib/ace/theme/merbivore.js',)),
    '2eea795ed9d70a8126c6527621b00040d32d32f4': (ACE, ('lib/ace/theme/textmate/Merbivore.tmTheme',)),
    '314f756bfb029bc202e80ff56e440076badad254': (ACE, ('lib/ace/theme/merbivore.js',)),
    '390f5417698ce7fd69278d6ac6a3b1150312698f': (ACE, ('lib/ace/theme/merbivore.js',)),
    '3b7871ce0e0e74e6fa9d2a2629148eac553d94a4': (ACE, ('lib/ace/theme/merbivore.js',)),
    '3d2e291c0c225c071635cee10ba0ec0f0859ce53': (ACE, ('LICENSE', 'lib/ace/theme/chaos.css')),
    '416484fc02a63387b0399fb63328de98d196d0a9': (SPACE, ('public/js/theme-chaos.js',)),
    '44db746f35a87db56095b2aeb25555978bea758e': (ACE, ('lib/ace/theme/merbivore.js',)),
    '45dc19c03363f812d0df37f576f0db192cc1d100': (SPACE, ('public/js/theme-chaos.js',)),
    '5f55dce00d448310305538795424ad352258ef47': (COLLECTION, ('Merbivore.tmTheme',)),
    '5f71ad1ecb69bdc9780a4466be2dbeefd46ed8e3': (ACE, ('lib/ace/theme/chaos.css',)),
    '6178b182a1b9548b9bc42b44edf345bf00cb88d9': (SPACE, ('public/js/theme-chaos.js',)),
    '68d7fd1c0f5ac50cdb610bf06b86074eab3be652': (ACE, ('LICENSE', 'src/theme/chaos-css.js', 'src/theme/merbivore-css.js')),
    '9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea': (ACE, ('lib/ace/theme/merbivore.js',)),
    'a3bfaa44505faf41c6f3f5f450138cb6be0035ac': (SPACE, tuple("public/js/ace/theme-" + n + ".js" for n in BUNDLED) + BACKUPS + (ACTIVE, "package.json")),
    'a99dbc54bb763d159f4ded475688df1647dd7ddf': (ACE, ('lib/ace/theme/merbivore.js',)),
    'ba4c463ba9f7190c53d7455cead138a4ddea6bff': (ACE, ('LICENSE', 'lib/ace/theme/chaos.css', 'lib/ace/theme/chaos.js')),
    'bca423f82609e8eca40ab57a69dfec0cd398d5ac': (ACE, ('lib/ace/theme/merbivore.js',)),
    'c7a9a38cbac8cb7bc0bde19e78e7c78b78273b5f': (SPACE, ('README.md', 'notes.txt', 'package.json', 'public/js/theme-chaos.js')),
    'cdaf1b83aca24b802743c2f046cc1ccaff0b99a4': (SPACE, ('public/js/theme-chaos.js',)),
    'd0fa8ecf19cb2b2446cc9b18818459722ac7b722': (SPACE, ('public/js/theme-chaos.js',)),
    'de81444deb671efdae264014fa3fec54f1374c98': (ACE, ('lib/ace/theme/chaos.css',)),
    'e5aa00fec93bc3099c953ed816ff6b8a1f792cbc': (ACE, ('lib/ace/theme/merbivore.js',)),
    'f118db456059688b6ad6459b0282fc5609e97fee': (ACE, ('lib/ace/theme/chaos.css',)),
    'f5323dc67a68bc6f0e0edde87fd9b10b37cf18f5': (SPACE, ('public/js/theme-chaos.js',)),
}


def graph(proof):
    if (proof["schema"] != 1 or set(proof["commits"]) != set(EXPECTED)
            or len(proof["trees"]) != 83):
        raise ValueError("Unexpected Chaos proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for ref, (repo, _) in EXPECTED.items():
        c = proof["commits"][ref]
        verify_commit(c)
        if c["sha"] != ref or c["repo"] != repo:
            raise ValueError("Unexpected source commit")
        roots[ref] = trees[c["tree"]]
        visited.add(c["tree"])
        if repo == SPACE and any(RIGHTS_FILE.fullmatch(n) for n in roots[ref]):
            raise ValueError("Unexpected Space root rights-file candidate")
    expected = {(repo, ref, path) for ref, (repo, paths) in EXPECTED.items() for path in paths}
    files = proof["files"]
    if len(files) != len(expected) or {(f["repo"], f["ref"], f["path"]) for f in files} != expected:
        raise ValueError("Incomplete file witness scope")
    for f in files:
        listing = roots[f["ref"]]
        parts = f["path"].split("/")
        for name in parts[:-1]:
            tree = listing[name]
            if tree["type"] != "tree":
                raise ValueError("Unexpected directory type")
            listing = trees[tree["sha"]]
            visited.add(tree["sha"])
        entry = listing[parts[-1]]
        if entry["type"] != "blob" or entry["mode"] not in ("100644", "100755") or entry["sha"] != f["sha"]:
            raise ValueError("File witness tree mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    if proof["commits"][INITIAL]["parents"]:
        raise ValueError("Space initial commit is not a root")
    public = trees[roots[INITIAL]["public"]["sha"]]
    js = trees[public["js"]["sha"]]
    ace = trees[js["ace"]["sha"]]
    if (sorted(n for n in js if n.startswith("theme-chaos")) != sorted(
            [Path(n).name for n in BACKUPS + (ACTIVE,)])
            or sorted(n for n in ace if n.startswith("theme-") and n.endswith(".js"))
            != sorted("theme-" + n + ".js" for n in BUNDLED)):
        raise ValueError("Initial complete backup/bundled theme roster drift")
    if any(RIGHTS_FILE.fullmatch(n) for listing in (public, js) for n in listing):
        raise ValueError("Unexpected initial adjacent rights-file candidate")
    for old, new in zip(PARENTS, ACTIVE_CHAIN[1:5]):
        if proof["commits"][new]["parents"] != [old]:
            raise ValueError("Space change-point parent mismatch")
    if (proof["commits"][KUMPF_HEAD]["parents"] != [KUMPF_BASE]
            or KUMPF_HEAD not in proof["commits"][KUMPF_MERGE]["parents"]):
        raise ValueError("Kumpf contribution graph mismatch")
    return roots


def legacy_literals(raw, count=1, allow_tab=False):
    """Bounded literal extraction of both historical formats, never JS eval."""
    matches = re.findall(rb'(?:b\.cssText=|var d=a\("pilot/dom"\),e=)("(?:\\.|[^"\\])*")', raw)
    if len(matches) != count:
        raise ValueError("Unexpected legacy literal census")
    result = []
    for literal in matches:
        escapes = set(re.findall(rb"\\.", literal))
        if escapes - ({b"\\t"} if allow_tab else set()):
            raise ValueError("Unexpected legacy literal escape")
        result.append(json.loads(literal).encode("utf-8"))
    return result


def current_literal(raw):
    prefix = b"module.exports = `"
    if not raw.startswith(prefix) or not raw.endswith(b"`;\n"):
        raise ValueError("Current CSS literal framing mismatch")
    body = raw[len(prefix):-3]
    if b"`" in body or b"\\" in body or b"${" in body:
        raise ValueError("Unexpected current CSS template expression")
    return body


def delivered_literal(raw, theme):
    pattern = (rb'define\("ace/theme/' + theme.encode()
               + rb'-css",[^\n]*?n\.exports=("(?:\\.|[^"\\])*")')
    matches = re.findall(pattern, raw)
    if len(matches) != 1:
        raise ValueError("Unexpected delivered CSS literal")
    escapes = set(re.findall(rb"\\(?:u[0-9a-fA-F]{4}|.)", matches[0]))
    allowed = {b"\\n", b"\\u2023", b"\\u25be", b"\\u25b4"} if theme == "chaos" else {b"\\n"}
    if escapes - allowed:
        raise ValueError("Unexpected delivered CSS escape")
    return json.loads(matches[0]).encode("utf-8")


def rows(css):
    return Counter(standard_css_blocks(css))


def row_report(counter):
    return [{"selector": k.decode(), "declarations": v.decode(), "occurrences": n}
            for (k, v), n in sorted(counter.items())]


def exact_template_change(merb, backup):
    # Raw CSS equality after prefix rename and one exact gutter substitution.
    old = b".ace-chaos .ace_gutter {  width: 50px;  background: #e8e8e8;  color: #333;  overflow : hidden;}"
    new = b".ace-chaos .ace_gutter {  width: 50px;  background: #141414;  color: #595959;  overflow : hidden; border-right: 1px solid #282828;}"
    renamed = merb.replace(b".ace-merbivore", b".ace-chaos")
    if renamed.count(old) != 1 or renamed.replace(old, new, 1) != backup:
        raise ValueError("Earliest backup is not exact renamed Merbivore plus gutter delta")


def input_roles(plist, inherited):
    entries = plistlib.loads(plist)["settings"]
    scopes = {entry.get("scope", ""): entry["settings"] for entry in entries}
    if len(scopes) != len(entries):
        raise ValueError("Repeated input scope")
    mappings = (
        (".ace-cursor", "", "caret", "#FFFFFF", "border-left:2px solid #FFFFFF"),
        (".ace-cursor.ace-overwrite", "", "caret", "#FFFFFF", "border-bottom:1px solid #FFFFFF"),
        (".ace-invisible", "", "invisibles", "#404040", "color:#404040"),
        (".ace-constant", "constant", "foreground", "#1EDAFB", "color:#1EDAFB"),
        (".ace-constant.ace-language", "constant.language", "foreground", "#FDC251", "color:#FDC251"),
        (".ace-constant.ace-library", "support.constant", "foreground", "#8DFF0A", "color:#8DFF0A"),
        (".ace-constant.ace-numeric", "constant.numeric", "foreground", "#58C554", "color:#58C554"),
        (".ace-invalid", "invalid", "foreground", "#FFFFFF", "color:#FFFFFF"),
        (".ace-invalid", "invalid", "background", "#990000", "background-color:#990000"),
        (".ace-entity.ace-other.ace-attribute-name", "entity.other.attribute-name", "foreground",
         "#FFFF89", "color:#FFFF89"),
    )
    observations = []
    for selector, scope, field, value, declaration in mappings:
        sel = (".ace-theme " + selector).encode()
        matches = [(k, v) for k, v in inherited if k == sel and declaration.encode() in v.split(b";")]
        if len(matches) != 1 or scopes[scope][field] != value:
            raise ValueError("Merbivore input role correspondence changed")
        observations.append({"selector": selector, "input_scope": scope, "input_field": field,
                             "value": value, "declaration": declaration})
    return observations


def analyze(proof, fetch, vendor):
    graph(proof)
    data, witnesses = {}, []
    for f in proof["files"]:
        key = f["repo"], f["ref"], f["path"]
        body = fetch(*key)
        if not 0 < len(body) <= 2 * 1024 * 1024 or git_blob_sha1(body) != f["sha"]:
            raise ValueError("Witness body mismatch: " + f["path"])
        data[f["ref"], f["path"]] = body
        witnesses.append(dict(f, sha256=hashlib.sha256(body).hexdigest(), bytes=len(body)))
    def get(ref, path):
        return data[ref, path]
    for ref in (INITIAL, ACTIVE_CHAIN[-1]):
        package = json.loads(get(ref, "package.json"))
        if "license" in package or "licenses" in package:
            raise ValueError("Unexpected Space package license declaration")
    readme = get(ACTIVE_CHAIN[-1], "README.md")
    if (b"open source" not in readme or b"fork Space" not in readme
            or re.search(rb"copyright|licen[cs]e|spdx", readme + get(ACTIVE_CHAIN[-1], "notes.txt"), re.I)):
        raise ValueError("Unexpected Space README/notes rights marker")
    bundled = {n: legacy_literals(get(INITIAL, "public/js/ace/theme-" + n + ".js"),
                                 allow_tab=n == "eclipse")[0] for n in BUNDLED}
    backups = [legacy_literals(get(INITIAL, path), count=2 if i == 2 else 1)
               for i, path in enumerate(BACKUPS)]
    if not (backups[1][0] == backups[2][0] and backups[2][1].startswith(b".ace-chaos-tiny ")):
        raise ValueError("Normal/tiny backup relation changed")
    merb = bundled["merbivore"]
    exact_template_change(merb, backups[0][0])
    rankings = {n: compare_standard_theme_css(b, backups[0][0]) for n, b in bundled.items()}
    if (rankings["merbivore"]["equal_blocks"] != 48 or rankings["merbivore"]["common_rows"] != 49
            or max(v["equal_blocks"] for n, v in rankings.items() if n != "merbivore") != 34):
        raise ValueError("Unexpected same-tree template comparison")
    historical_merb = {}
    for ref, (_, paths) in EXPECTED.items():
        if MERB_JS in paths:
            raw = get(ref, MERB_JS)
            historic_header(raw, OLD)
            css = split_css_source(raw.replace(b'var cssText = "', b'exports.cssText = "'))
            historical_merb[ref] = css
    exact_dates = {
        AUGUST, "e5aa00fec93bc3099c953ed816ff6b8a1f792cbc", "314f756bfb029bc202e80ff56e440076badad254",
        "390f5417698ce7fd69278d6ac6a3b1150312698f", "44db746f35a87db56095b2aeb25555978bea758e"}
    if {ref for ref, css in historical_merb.items() if css.replace(b"\n", b"") == merb} != exact_dates:
        raise ValueError("Exact historical Ace Merbivore source witness drift")
    for ref in (ORIGINAL_PORT, AUGUST):
        if b"Michael Schwartz" not in historic_header(get(ref, MERB_JS), OLD)[0]:
            raise ValueError("Historical port attribution changed")
    active = [legacy_literals(get(ref, ACTIVE))[0] for ref in ACTIVE_CHAIN]
    if active[-1] != active[-2]:
        raise ValueError("Final Space CSS changed")
    for old, css in zip(PARENTS, active[:4]):
        if legacy_literals(get(old, ACTIVE))[0] != css:
            raise ValueError("Immediate parent CSS differs from prior change point")
    first = get(FIRST_ACE, CHAOS_CSS)
    if first != get(FIRST_MERGE, CHAOS_CSS):
        raise ValueError("Initial Ace merge differs from source CSS")
    kum_base, kum_head = get(KUMPF_BASE, CHAOS_CSS), get(KUMPF_HEAD, CHAOS_CSS)
    if kum_head != get(KUMPF_MERGE, CHAOS_CSS):
        raise ValueError("Kumpf merge differs from contributed CSS")
    header, _ = historic_header(get(FIRST_ACE, "lib/ace/theme/chaos.js"), BSD)
    if b"Irakli Gozalishvili" not in header or b"distribute, sublicense" not in header:
        raise ValueError("Historical wrapper attribution/text changed")
    if not get(CURRENT, "LICENSE").startswith(b"Copyright (c) 2010, Ajax.org B.V.") or not (
            get(FIRST_ACE, "LICENSE") == get(KUMPF_HEAD, "LICENSE") == get(CURRENT, "LICENSE")):
        raise ValueError("BSD root license context changed")
    current = {}
    for name in ("chaos", "merbivore"):
        source = current_literal(get(CURRENT, f"src/theme/{name}-css.js"))
        if source != delivered_literal(vendor(f"theme-{name}.js"), name):
            raise ValueError("Delivered source identity mismatch: " + name)
        current[name] = source
    target = rows(current["chaos"])
    inherited = rows(merb) & target
    for css in [b[0] for b in backups] + active + [first]:
        inherited &= rows(css)
    if sum(inherited.values()) != 13 or any(not v for _, v in inherited):
        raise ValueError("Stable retained inherited row census changed")
    original = inherited & rows(historical_merb[ORIGINAL_PORT])
    now_merb = inherited & rows(current["merbivore"])
    if (sum(original.values()), sum(now_merb.values())) != (11, 7):
        raise ValueError("Inherited original/current Merbivore relation changed")
    pre_ace = rows(active[-1]) & target
    if sum(pre_ace.values()) != 25 or inherited - pre_ace:
        raise ValueError("Space retained row census changed")
    imported = get("2eea795ed9d70a8126c6527621b00040d32d32f4", "lib/ace/theme/textmate/Merbivore.tmTheme")
    if imported != get("5f55dce00d448310305538795424ad352258ef47", "Merbivore.tmTheme"):
        raise ValueError("Historical Merbivore input identity changed")
    roles = input_roles(imported, inherited)
    additions = [(rows(new) - rows(old)) & target for old, new in zip(active, active[1:])]
    if [sum(v.values()) for v in additions] != [1, 0, 2, 0, 0]:
        raise ValueError("Active change-point retained additions drift")
    kum_add = rows(kum_head) - rows(kum_base)
    if rows(kum_base) - rows(kum_head) or (sum(kum_add.values()), sum((kum_add & target).values())) != (3, 2):
        raise ValueError("Kumpf retained contribution drift")
    return {
        "status": "bounded-authority-evidence-not-release-clearance",
        "commits_verified": len(EXPECTED), "trees_verified": len(proof["trees"]),
        "files": witnesses, "same_tree_template_comparisons": rankings,
        "exact_merbivore_source_commits": sorted(exact_dates), "exact_backup_gutter_only": True,
        "backup_literals": [{"path": p, "normal_rows": sum(rows(b[0]).values()),
                             "tiny_rows": sum(rows(b[1]).values()) if len(b) == 2 else None,
                             "normal_vs_retained": compare_standard_theme_css(b[0], current["chaos"])}
                            for p, b in zip(BACKUPS, backups)],
        "stable_inherited": row_report(inherited),
        "also_original_ace_merbivore": row_report(original),
        "also_current_merbivore": row_report(now_merb),
        "space_retained_not_exact_inherited": row_report(pre_ace - inherited),
        "original_input_role_values": roles,
        "active_change_point_retained_additions": [row_report(x) for x in additions],
        "kumpf_added": row_report(kum_add), "kumpf_added_retained": row_report(kum_add & target),
        "current_css_sha256": {name: hashlib.sha256(css).hexdigest() for name, css in current.items()},
        "limitations": [
            "Backup filename dates are labels, not independently verified creation times.",
            "Exact source-text and normalized multiset relations do not decide protectability or title.",
            "Public issue and contributor-account observations are reported separately; no blanket downstream grant.",
        ],
        "source_checkout": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    }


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
