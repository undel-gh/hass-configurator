#!/usr/bin/env python3
"""Replay bounded iPlastic original authority, not whole-theme clearance."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import plistlib
import re
import subprocess

try:
    from .research_textmate_svn_authority import verify_tree, fetch_body
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import (compare_standard_theme_css, standard_css_blocks,
        input_rights_indicators, iplastic_catalog_relation)
    from .audit_supply_chain import git_blob_sha1
    from .ace_asset_overlay import transform_iplastic, strip_iplastic_png
except ImportError:
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (compare_standard_theme_css, standard_css_blocks,
        input_rights_indicators, iplastic_catalog_relation)
    from audit_supply_chain import git_blob_sha1
    from ace_asset_overlay import transform_iplastic, strip_iplastic_png

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-iplastic-authority.json"

# Explicit independent path scope. No witness is accepted solely on register authority.
EXPECTED = (
    ("lilyball/textmate-bundles", "79edb760637a514b191d21a295a577ae2d06570f", (), ("Settings/Simple Theme.tmScopeSettings", "LICENSE",)),
    ("lilyball/textmate-bundles", "79096837f8dbae0ae4862c0e74f385ca1c3a7716", ("Settings/Simple Theme.tmScopeSettings",), ("LICENSE",)),
    ("lilyball/textmate-bundles", "a4db53e38aa0d172b521d4d364aa34847d0ca076", ("Settings/Simple Theme.tmScopeSettings",), ("Settings/iPlastic colors.tmScopeSettings", "LICENSE",)),
    ("lilyball/textmate-bundles", "f3f35ff90c70f60eb9c90973cf8f5b69db01c87c", ("Settings/iPlastic colors.tmScopeSettings",), ("Settings/Simple Theme.tmScopeSettings", "LICENSE",)),
    ("lilyball/textmate-bundles", "9e83339f76d0a9522b15c25abfca33eef6a6d5a4", ("Settings/iPlastic colors.tmScopeSettings",), ("LICENSE",)),
    ("lilyball/textmate-bundles", "24f9916c478ba2534032005c91e662130908d2f6", ("Settings/iPlastic colors.tmScopeSettings", "LICENSE",), ()),
    ("lilyball/textmate-bundles", "23ed8f672893bc466c8b55800794338a814e1c8f", ("Settings/iPlastic colors.tmScopeSettings", "LICENSE",), ("Themes/iPlastic.plist",)),
    ("lilyball/textmate-bundles", "22d77eaf89b35a61f3e48e8c65ea816fcaf57e12", ("Settings/iPlastic colors.tmScopeSettings", "Themes/iPlastic.plist", "LICENSE",), ()),
    ("textmate/themes.tmbundle", "54c6aca1206e6b02a07d3259eabc683b0fafe33e", ("Themes/iPlastic.plist",), ()),
    ("lilyball/textmate-bundles", "16c08470b3eca756806669a5c0990e8af1fdee22", ("Themes/iPlastic.plist", "LICENSE",), ()),
    ("lilyball/textmate-bundles", "5e904a75138e865ccbe234d397cf1918d8f717b6", ("Themes/iPlastic.plist", "LICENSE",), ()),
    ("lilyball/textmate-bundles", "f9f07314dedcceb1edcc2cc1a14ef832124adbe5", ("Themes/iPlastic.plist", "LICENSE",), ()),
    ("textmate/themes.tmbundle", "5967f6e29c1b3620c07986559dd5c3f3ea495fc8", ("Themes/iPlastic.plist",), ()),
    ("lilyball/textmate-bundles", "0b2f9375de042f829b96a568b316badadff825db", ("Themes/iPlastic.tmTheme", "LICENSE",), ("Themes/iPlastic.plist",)),
    ("lilyball/textmate-bundles", "2d50fd07b0d9db37cb1af01629f82f5fb2504653", ("Themes/iPlastic.tmTheme", "LICENSE",), ()),
    ("textmate/themes.tmbundle", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b", ("Themes/iPlastic.tmTheme",), ()),
    ("textmate/themes.tmbundle", "58f102e87b6a2c8eafaea5f19af82fe8e120115f", ("Themes/iPlastic.tmTheme", "README.mdown",), ()),
    ("textmate/themes.tmbundle", "98aec6a46f1ac637ee786c650f16b8314caadec7", ("Themes/iPlastic.tmTheme", "README.mdown",), ()),
    ("ajaxorg/ace", "6b2e5da48282f17f33b14b318c0527a251153437", (), ("tool/tmthemes/iPlastic.tmTheme", "tool/tmthemes/LICENSE",)),
    ("ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67", ("tool/tmthemes/iPlastic.tmTheme", "tool/tmthemes/LICENSE",), ()),
    ("Colorsublime/Colorsublime-Themes", "6ac26583750503cbce352a37f55aa1d21591b334", ("LICENSE",), ("themes/iPlastic.tmTheme",)),
    ("Colorsublime/Colorsublime-Themes", "98d89d261d0b5971091a9f2fcd2ebf7e439762b1", ("themes/iPlastic.tmTheme", "LICENSE", "README.md",), ()),
    ("Colorsublime/Colorsublime-Themes", "3ed0053d4760da52f37ce9e1146b6949cfd98809", ("themes/iPlastic.tmTheme", "LICENSE", "README.md", "themes.json",), ()),
    ("Colorsublime/Colorsublime-Themes", "c825bedc7d07bd3b3ed1de9f35faa836ceb023af", ("themes/iPlastic.tmTheme", "LICENSE",), ()),
    ("Colorsublime/Colorsublime-Themes", "35bb2455a2167d5c55afdd537caf71f39ae15723", ("themes/iPlastic.tmTheme", "LICENSE",), ()),
    ("SublimeText/LegacyColorSchemes", "83b477b3f21f2e4b151c33174adfacd94ad37f7e", ("iPlastic.tmTheme", "readme.md",), ("LICENSE",)),
    ("SublimeText/LegacyColorSchemes", "49e791bf9a76d32b8c354d6c2a7a57ea99faffb2", ("iPlastic.tmTheme", "readme.md",), ()),
    ("ajaxorg/ace", "a2e05ac438e9021d0858f3dffb51fbc2b719d812", ("tool/tmthemes/iPlastic.tmTheme", "tool/tmthemes/LICENSE", "LICENSE", "CONTRIBUTING.md", "lib/ace/css/editor.css", "lib/ace/theme/monokai.css",), ("lib/ace/theme/iplastic.css", "lib/ace/theme/iplastic.js", "lib/ace/theme/sublime.css", "lib/ace/theme/sublime.js",)),
    ("ajaxorg/ace", "22f802a9ffe3acd91ffde1d235576c4de77134f8", ("tool/tmthemes/iPlastic.tmTheme", "lib/ace/theme/sublime.css", "lib/ace/theme/sublime.js", "LICENSE", "CONTRIBUTING.md",), ("lib/ace/theme/iplastic.css", "lib/ace/theme/iplastic.js",)),
    ("ajaxorg/ace", "c458f96d3a8fbf71770b3ef94d9ae53120dd94da", ("lib/ace/theme/sublime.css", "lib/ace/theme/sublime.js",), ("lib/ace/theme/iplastic.css", "lib/ace/theme/iplastic.js",)),
    ("ajaxorg/ace", "fb5f272f815d4ea44eb0e1279cf858137624f37a", ("tool/tmthemes/iPlastic.tmTheme", "lib/ace/theme/iplastic.css", "lib/ace/theme/iplastic.js", "LICENSE", "CONTRIBUTING.md",), ("lib/ace/theme/sublime.css", "lib/ace/theme/sublime.js",)),
    ("ajaxorg/ace", "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612", ("src/theme/iplastic.css.js",), ()),
    ("ajaxorg/ace", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a", ("src/theme/iplastic.css.js",), ()),
    ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", ("src/theme/iplastic-css.js", "tool/tmthemes/iPlastic.tmTheme", "tool/tmthemes/LICENSE", "src/theme/iplastic.js",), ("src/theme/iplastic.css.js",)),
    ("ajaxorg/ace-builds", "c9ea63c0a0a436fbb477c918d6736644f77cab9f", ("src-min-noconflict/theme-iplastic.js",), ()),
)


TRANSITIONS = (
    ('79edb760637a514b191d21a295a577ae2d06570f', '79096837f8dbae0ae4862c0e74f385ca1c3a7716'),
    ('a4db53e38aa0d172b521d4d364aa34847d0ca076', 'f3f35ff90c70f60eb9c90973cf8f5b69db01c87c'),
    ('9e83339f76d0a9522b15c25abfca33eef6a6d5a4', '24f9916c478ba2534032005c91e662130908d2f6'),
    ('23ed8f672893bc466c8b55800794338a814e1c8f', '22d77eaf89b35a61f3e48e8c65ea816fcaf57e12'),
    ('5e904a75138e865ccbe234d397cf1918d8f717b6', 'f9f07314dedcceb1edcc2cc1a14ef832124adbe5'),
    ('58f102e87b6a2c8eafaea5f19af82fe8e120115f', '98aec6a46f1ac637ee786c650f16b8314caadec7'),
    ('6b2e5da48282f17f33b14b318c0527a251153437', 'cba64d86be96864665b26e109603f021e1141e67'),
    ('6ac26583750503cbce352a37f55aa1d21591b334', '98d89d261d0b5971091a9f2fcd2ebf7e439762b1'),
    ('c825bedc7d07bd3b3ed1de9f35faa836ceb023af', '35bb2455a2167d5c55afdd537caf71f39ae15723'),
    ('a2e05ac438e9021d0858f3dffb51fbc2b719d812', '22f802a9ffe3acd91ffde1d235576c4de77134f8'),
    ('22f802a9ffe3acd91ffde1d235576c4de77134f8', 'c458f96d3a8fbf71770b3ef94d9ae53120dd94da'),
    ('c458f96d3a8fbf71770b3ef94d9ae53120dd94da', 'fb5f272f815d4ea44eb0e1279cf858137624f37a'),
    ('17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612', 'f1f6517a30d6819d1c8ca045744cdeb2925ccf0a'),
)

def graph(proof):
    expected = {r: repo for repo, r, _, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 80:
        raise ValueError("Unexpected iPlastic proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for r, repo in expected.items():
        c = proof["commits"][r]
        verify_commit(c)
        if c["sha"] != r or c["repo"] != repo:
            raise ValueError("Unexpected source commit")
        roots[r] = trees[c["tree"]]
        visited.add(c["tree"])

    def entry(ref, path):
        listing = roots[ref]
        parts = path.split("/")
        for name in parts[:-1]:
            e = listing.get(name)
            if e is None:
                return None
            if e["type"] != "tree":
                raise ValueError("Unexpected directory type")
            listing = trees[e["sha"]]
            visited.add(e["sha"])
        return listing.get(parts[-1])

    for key, index in (("files", 2), ("absences", 3)):
        scope = {(row[0], row[1], p) for row in EXPECTED for p in row[index]}
        witnesses = proof[key]
        if len(witnesses) != len(scope) or {(f["repo"], f["ref"], f["path"]) for f in witnesses} != scope:
            raise ValueError("Incomplete witness scope: " + key)
        for f in witnesses:
            e = entry(f["ref"], f["path"])
            if key == "files":
                executable = (
                    f["repo"] == "Colorsublime/Colorsublime-Themes"
                    and (f["path"] == "themes/iPlastic.tmTheme"
                         or f["ref"].startswith(("3ed0053d", "c825bedc", "35bb2455")))
                )
                mode = "100755" if executable else "100644"
                if e is None or (e["type"], e["mode"], e["sha"]) != ("blob", mode, f["sha"]):
                    raise ValueError("File witness tree mismatch")
            elif e is not None:
                raise ValueError("Historical absence mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for old, new in TRANSITIONS:
        if proof["commits"][new]["parents"] != [old]:
            raise ValueError("Transition parent drift")
    return roots


def analyze(proof, fetch, vendor, core, checkout):
    roots = graph(proof)
    data, witnesses, bodies = {}, [], {}
    for f in proof["files"]:
        key = f["ref"], f["path"]
        if f["sha"] not in bodies:
            bodies[f["sha"]] = fetch(f["repo"], *key)
        body = bodies[f["sha"]]
        if not 0 < len(body) <= 2 * 1024 * 1024 or git_blob_sha1(body) != f["sha"]:
            raise ValueError("Witness body mismatch: " + f["path"])
        data[key] = body
        witnesses.append(dict(f, sha256=hashlib.sha256(body).hexdigest(), bytes=len(body)))

    def get(ref, path):
        return data[ref, path]

    # Fixed prefix lookup is unique in the independently verified scope.
    def ref(prefix):
        matches = [r for r in roots if r.startswith(prefix)]
        if len(matches) != 1:
            raise ValueError("Ambiguous historical revision")
        return matches[0]

    def read(prefix, path):
        return get(ref(prefix), path)

    setting = "Settings/iPlastic colors.tmScopeSettings"
    simple = "Settings/Simple Theme.tmScopeSettings"
    plist = "Themes/iPlastic.plist"
    tm = "Themes/iPlastic.tmTheme"
    input_path = "tool/tmthemes/iPlastic.tmTheme"
    catalog = "themes/iPlastic.tmTheme"
    uuid = "4FCFA210-B247-11D9-9D00-000D93347A42"
    original = read("79096837", simple)
    pre, post = read("9e83339f", setting), read("24f9916c", setting)
    first, september, canonical = (read("22d77eaf", plist), read("f9f07314", plist),
                                   read("2d50fd07", tm))
    if (read("a4db53e3", simple) != read("f3f35ff9", setting)
            or pre != post or post != read("23ed8f67", setting)
            or first != post or first != read("22d77eaf", setting)
            or september != read("0b2f9375", tm)):
        raise ValueError("Historical rename/copy identity drift")
    variants = [original, pre, first, read("16c08470", plist), read("5e904a75", plist),
                september, canonical, read("58f102e8", tm), read("98aec6a4", tm)]
    if [len(plistlib.loads(x)["settings"]) for x in variants] != [14, 19, 19, 22, 22, 23, 23, 23, 23]:
        raise ValueError("Historical settings census drift")
    if any(plistlib.loads(x)["uuid"] != uuid for x in variants):
        raise ValueError("Historical identity drift")
    # Independent official subtree matches original SVN tree and date at three revisions.
    svn_pairs = (("22d77eaf", "54c6aca1"), ("f9f07314", "5967f6e2"), ("2d50fd07", "c2fcd871"))
    for left, right in svn_pairs:
        l, r = ref(left), ref(right)
        if (roots[l]["Themes"]["sha"] != roots[r]["Themes"]["sha"]
                or proof["commits"][l]["author"]["date"] != proof["commits"][r]["author"]["date"]
                or proof["commits"][l]["message"].rsplit("@", 1)[-1] !=
                   proof["commits"][r]["message"].rsplit("@", 1)[-1]):
            raise ValueError("SVN cross-publication identity drift")
    if (proof["commits"][ref("79096837")]["author"]["name"] != "jeroen"
            or proof["commits"][ref("f9f07314")]["author"]["name"] != "jeroen"
            or proof["commits"][ref("5967f6e2")]["author"]["name"] != "Jeroen van der Ham"):
        raise ValueError("Original contributor identity drift")
    old_license, new_license = read("24f9916c", "LICENSE"), read("f9f07314", "LICENSE")
    if old_license.replace(b"falls under", b"fall under") != new_license:
        raise ValueError("SVN permission chronology drift")
    directory = read("cba64d86", "tool/tmthemes/LICENSE")
    loc = b"repository (located at http://macromates.com/svn/Bundles/)"
    if new_license.replace(loc, b"directory").rstrip() != directory.rstrip():
        raise ValueError("Ace directory permission identity drift")
    if read("16c08470", "LICENSE") != old_license or read("2d50fd07", "LICENSE") != new_license:
        raise ValueError("Post-permission author witness drift")
    # Per-file rights exceptions checked in the complete immediate directory.
    rights = []
    for prefix, path in (("79096837", simple), ("24f9916c", setting),
                         ("22d77eaf", plist), ("16c08470", plist), ("f9f07314", plist),
                         ("2d50fd07", tm), ("58f102e8", tm), ("cba64d86", input_path),
                         ("3ed0053d", catalog), ("83b477b3", "iPlastic.tmTheme")):
        r = ref(prefix)
        listing = roots[r]
        parts = path.split("/")
        for name in parts[:-1]:
            listing = {x["path"]: x for x in proof["trees"][listing[name]["sha"]]}
        result = input_rights_indicators(read(prefix, path), parts[-1], listing)
        if result["rights_marker_hits"] or result["companion_candidates"]:
            raise ValueError("Theme-specific rights indicator drift")
        rights.append(dict(ref=r, path=path, **result))
    # Specific September author contribution remains in the current CSS.
    def role(raw, name):
        return next(x["settings"] for x in plistlib.loads(raw)["settings"] if x.get("name") == name)
    prior = read("5e904a75", plist)
    if (role(prior, "Tag Attribute") != {"fontStyle": "italic"}
            or role(september, "Tag Attribute") != {"fontStyle": "italic", "foreground": "#3366CC"}
            or role(canonical, "Tag Attribute") != role(september, "Tag Attribute")):
        raise ValueError("Original-author September attribute delta drift")
    if (role(original, "Keywords")["foreground"] != role(canonical, "Keyword")["foreground"]
            or role(original, "Numbers")["foreground"] != role(canonical, "Number")["foreground"]):
        raise ValueError("Original April color lineage drift")
    later_author, reverted = read("58f102e8", tm), read("98aec6a4", tm)
    if (plistlib.loads(later_author)["settings"][0]["settings"]["background"] != "#EEEEEE"
            or plistlib.loads(reverted)["settings"][0]["settings"]["background"] != "#EEEEEEEB"
            or b"Permission to copy, use, modify, sell and distribute" not in read("58f102e8", "README.mdown")):
        raise ValueError("Later original-author participation drift")

    copies = [read(p, catalog) for p in ("98d89d26", "3ed0053d", "c825bedc", "35bb2455")]
    copies += [read(p, "iPlastic.tmTheme") for p in ("83b477b3", "49e791bf")]
    copies += [read(p, input_path) for p in ("cba64d86", "a2e05ac4", "22f802a9", "fb5f272f", "68d7fd1c")]
    catalog_result = iplastic_catalog_relation(canonical, copies, read("3ed0053d", "themes.json"),
        read("3ed0053d", "README.md"), read("3ed0053d", "LICENSE"), read("35bb2455", "LICENSE"))
    if (b"Apache License" not in read("6ac26583", "LICENSE")
            or read("98d89d26", "LICENSE") != read("3ed0053d", "LICENSE")
            or read("c825bedc", "LICENSE") != read("3ed0053d", "LICENSE")
            or b"previous part of Sublime Text 2" not in read("83b477b3", "readme.md")):
        raise ValueError("Catalog/legacy license chronology drift")
    if (read("a2e05ac4", "CONTRIBUTING.md") != read("fb5f272f", "CONTRIBUTING.md")
            or b"require contributors to sign" not in read("fb5f272f", "CONTRIBUTING.md")
            or read("a2e05ac4", "LICENSE") != read("fb5f272f", "LICENSE")):
        raise ValueError("Historical Ace policy drift")

    first_css = read("22f802a9", "lib/ace/theme/sublime.css")
    middle_css = read("c458f96d", "lib/ace/theme/sublime.css")
    final_css = read("fb5f272f", "lib/ace/theme/iplastic.css")
    before = read("17cce9b9", "src/theme/iplastic.css.js")
    after = read("f1f6517a", "src/theme/iplastic.css.js")
    current = read("68d7fd1c", "src/theme/iplastic-css.js")
    if current != after:
        raise ValueError("Current CSS witness drift")
    first_js = read("22f802a9", "lib/ace/theme/sublime.js")
    if (read("c458f96d", "lib/ace/theme/sublime.js") != first_js
            or first_js.replace(b"sublime", b"iplastic").replace(b"Sublime", b"iPlastic")
               != read("fb5f272f", "lib/ace/theme/iplastic.js")):
        raise ValueError("2015 wrapper rename drift")
    comparisons = {}
    for key, a, b, expected in (
        ("parent_monokai_first", read("a2e05ac4", "lib/ace/theme/monokai.css"), first_css, (38, 41, 38, 4)),
        ("first_middle", first_css, middle_css, (41, 41, 41, 39)),
        ("middle_renamed", middle_css, final_css, (41, 41, 41, 40)),
        ("renamed_current", final_css, current, (41, 42, 41, 41)),
        ("pre_active_current", before, current, (41, 42, 41, 41)),
    ):
        result = compare_standard_theme_css(a, b)
        if tuple(result[k] for k in ("earlier_rows", "later_rows", "common_rows", "equal_blocks")) != expected:
            raise ValueError("CSS lineage drift: " + key)
        comparisons[key] = result
    blocks = standard_css_blocks(current)
    role_matches = [
        (b".ace-theme .ace-keyword", b"color:#0000FF"),
        (b".ace-theme .ace-constant.ace-numeric", b"color:#0066FF;font-weight:700"),
        (b".ace-theme .ace-marker-layer .ace-selection", b"background:#BAD6FD"),
        (b".ace-theme .ace-entity.ace-other.ace-attribute-name", b"color:#3366cc;font-style:italic"),
    ]
    if any(x not in blocks for x in role_matches):
        raise ValueError("Retained original role mismatch")
    def pngs(raw):
        return [base64.b64decode(x, validate=True) for x in re.findall(rb"data:image/png;base64,([A-Za-z0-9+/=]+)", raw)]
    i, m, f, b, a = map(pngs, (first_css, middle_css, final_css, before, after))
    build = read("c9ea63c0", "src-min-noconflict/theme-iplastic.js")
    delivered = vendor()
    if ([len(x) for x in (i, m, f, b, a)] != [2, 2, 2, 2, 3]
            or i[0] not in pngs(read("a2e05ac4", "lib/ace/css/editor.css"))
            or i[1] not in pngs(read("a2e05ac4", "lib/ace/theme/monokai.css"))
            or i[1] in a or i[0] != f[0] or m != f or f != b or f != a[:2]
            or pngs(build) != a or transform_iplastic(build) != delivered
            or pngs(delivered) != [a[0], strip_iplastic_png(a[1]), a[2]]
            or a[0] not in pngs(core())):
        raise ValueError("PNG lineage/curated delivery drift")
    return {"status": "bounded-authority-evidence-not-release-clearance",
            "source_checkout": checkout, "commits_verified": len(roots),
            "trees_verified": len(proof["trees"]), "files": witnesses,
            "unique_bodies_verified": len(bodies), "absences": proof["absences"],
            "cross_publication_pairs": len(svn_pairs), "rights_indicators": rights,
            "catalog": catalog_result, "css_comparisons": comparisons,
            "original_role_matches": [[x.decode(), y.decode()] for x, y in role_matches],
            "png_sha256": [hashlib.sha256(x).hexdigest() for x in a],
            "delivered_png_sha256": [hashlib.sha256(x).hexdigest() for x in pngs(delivered)],
            "overlay_exact": True,
            "limitations": ["Original author's continued contribution under published TextMate policy is positive scoped evidence, not an individualized grant over all inherited material.",
                            "Colorsublime notices and Sublime publication do not prove original-holder authority.",
                            "Exact personal Sublime input and executed CLA not recovered.",
                            "Public use/include consent does not establish full BSD terms or rights to inherited/later graphics.",
                            "Historical absence and role comparisons are bounded, not copyrightability or release conclusions."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    package = ROOT / "hass_configurator/vendor/ace"
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda: (package / "theme-iplastic.js").read_bytes(),
                     lambda: (package / "ace.js").read_bytes(), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
