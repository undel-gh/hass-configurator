#!/usr/bin/env python3
"""Replay bounded Vibrant Ink history, not original-rights clearance."""
import argparse
import hashlib
import zipfile
import json
from pathlib import Path
import plistlib
import re
import subprocess
import xml.etree.ElementTree as ET
from urllib.parse import quote

try:
    from . import research_chaos_authority as chaos
    from .research_katzenmilch_authority import color
    from .research_textmate_svn_authority import verify_tree, fetch_body
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import (compare_standard_theme_css, historic_header,
        split_css_source, vibrant_ink_research)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_katzenmilch_authority import color
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (compare_standard_theme_css, historic_header,
        split_css_source, vibrant_ink_research)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-vibrant-ink-authority.json"
ACE = "ajaxorg/ace"
SOURCEKIT = "mjschwart/sourcekit"
VIM = "vim-scripts/vibrantink"
JS = "lib/ace/theme/vibrant_ink.js"
CSS = "lib/ace/theme/vibrant_ink.css"
INPUT = "tool/tmthemes/Vibrant Ink.tmTheme"
CURRENT = "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"
SOURCEKIT_FIRST = "33b15335f88b6845e248d1930a7d1891e7ba54f2"
SOURCEKIT_PARENT = "237acc9de0beb10f24b569806ff2bf95b1d1403b"
FIRST = "1c6de6babe4b8e031feab04dbda818384b978d3d"
FIRST_PARENT = "8c35a0718f0902c1e4a1089b351dceaf67ef7bd7"
IMPORT = "2eea795ed9d70a8126c6527621b00040d32d32f4"
COLLECTION = "476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e"
UPDATED = "9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea"
PRE_UPDATE = "b6fbe5b6bb7f1b0b3079f7103219cbf51e22b9a3"
PRE_HEADER = "1178b03f37bced5243f6dc984acfd885b6b320dc"
HEADER = "a0038069b89d5a9775355d94eb8055f208788d16"
SPLIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
PRE_SPLIT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
PRE_BSD = "c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2"
BSD = "8b971619b73f23df37c8ef915bd76d656b711943"
TOOLS = ("tool/tmtheme.js", "tool/Theme.tmpl.css", "tool/theme.tmpl.js")
# GitHub normalized Vim scraper commit metadata cannot reconstruct raw commit
# preimages. Verify the independently pinned API-reported roots/trees and blobs,
# but do not count these four as cryptographically verified commit objects.
VIM_ROOTS = {
    "dfaf57ad6a5d57b18a0ae2d8abf86dd2f53a5ca4": "37c6f0c649cc868b01706889b552c598d04c255e",
    "f7777656a73b7209b111e9cbd71945c315220500": "7055e9ad57b26a483fa18ccfd2e4aaa347438ae0",
    "05223ee166b5acdfbde503618d8e56f47fa68dd9": "2abcb7240652ff88f6bb3c755e7b20370a2e4aea",
    "a9d783fcd7976a76b9b967ceb160244fb1c7238c": "730366196f8f30fd615f7f8ccbd9c31378b2ca77",
}

# Explicit bounded path/absence scope independent of the loaded register.
EXPECTED = (
    ('ajaxorg/ace', '8c35a0718f0902c1e4a1089b351dceaf67ef7bd7', ('LICENSE', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js', 'tool/tmtheme.js'), ('lib/ace/theme/merbivore_soft.js', 'lib/ace/theme/merbivore.js', 'lib/ace/theme/vibrant_ink.js')),
    ('ajaxorg/ace', '1c6de6babe4b8e031feab04dbda818384b978d3d', ('LICENSE', 'lib/ace/theme/merbivore.js', 'lib/ace/theme/merbivore_soft.js', 'lib/ace/theme/vibrant_ink.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js', 'tool/tmtheme.js'), ('lib/ace/theme/textmate/Vibrant Ink.tmTheme',)),
    ('ajaxorg/ace', '2eea795ed9d70a8126c6527621b00040d32d32f4', ('LICENSE', 'lib/ace/theme/textmate/Vibrant Ink.tmTheme', 'lib/ace/theme/vibrant_ink.js'), ()),
    ('ajaxorg/ace', 'e408fb40c01333cdc556778a109d0c38f0bfcfef', ('lib/ace/theme/textmate/Vibrant Ink.tmTheme',), ('tool/tmthemes/Vibrant Ink.tmTheme',)),
    ('ajaxorg/ace', 'abd7a158583ae06fa95d14716977f119d8b89d15', ('lib/ace/theme/vibrant_ink.js', 'tool/tmthemes/LICENSE', 'tool/tmthemes/Vibrant Ink.tmTheme'), ('lib/ace/theme/textmate/Vibrant Ink.tmTheme',)),
    ('ajaxorg/ace', 'b6fbe5b6bb7f1b0b3079f7103219cbf51e22b9a3', ('lib/ace/theme/vibrant_ink.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js', 'tool/tmtheme.js', 'tool/tmthemes/Vibrant Ink.tmTheme'), ()),
    ('ajaxorg/ace', '9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea', ('lib/ace/theme/vibrant_ink.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js', 'tool/tmtheme.js', 'tool/tmthemes/Vibrant Ink.tmTheme'), ()),
    ('ajaxorg/ace', '1178b03f37bced5243f6dc984acfd885b6b320dc', ('lib/ace/theme/vibrant_ink.js',), ()),
    ('ajaxorg/ace', 'a0038069b89d5a9775355d94eb8055f208788d16', ('lib/ace/theme/vibrant_ink.js', 'tool/tmtheme.js'), ()),
    ('ajaxorg/ace', '0e6bf2bd822015eeaa26d9133c2de199c59fbfdf', ('lib/ace/theme/vibrant_ink.js',), ()),
    ('ajaxorg/ace', '8a3e7b0f00e7cf7e0f10e693f0502a3da6920576', ('lib/ace/theme/vibrant_ink.css', 'lib/ace/theme/vibrant_ink.js'), ()),
    ('ajaxorg/ace', '4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9', ('lib/ace/theme/vibrant_ink.css',), ()),
    ('ajaxorg/ace', 'c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2', ('LICENSE', 'lib/ace/theme/vibrant_ink.css', 'lib/ace/theme/vibrant_ink.js'), ()),
    ('ajaxorg/ace', '8b971619b73f23df37c8ef915bd76d656b711943', ('LICENSE', 'lib/ace/theme/vibrant_ink.css', 'lib/ace/theme/vibrant_ink.js'), ()),
    ('ajaxorg/ace', '2e55b85a9745861db0ffa4cfe618d9c992f32647', ('lib/ace/theme/vibrant_ink.css',), ()),
    ('ajaxorg/ace', '0c1a22b3db602536878724f2a66963192f248ec7', ('lib/ace/theme/vibrant_ink.css',), ()),
    ('ajaxorg/ace', '4d88770435f1700b8de66630d97fef8b3d82b890', ('lib/ace/theme/vibrant_ink.css',), ()),
    ('ajaxorg/ace', '0abd9ec30e4bc6225cb01b62e34cc5ba1fd23b1f', ('lib/ace/theme/vibrant_ink.css',), ()),
    ('ajaxorg/ace', '1fd13f5466bb6543971d4887148d73ab245dfe8c', ('lib/ace/theme/vibrant_ink.css.js',), ()),
    ('ajaxorg/ace', 'bd8581c77249fc5a35fb3726b6c7b9ad5a4eb3c9', ('src/theme/vibrant_ink.css.js',), ()),
    ('ajaxorg/ace', '17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612', ('src/theme/vibrant_ink.css.js',), ()),
    ('ajaxorg/ace', 'f1f6517a30d6819d1c8ca045744cdeb2925ccf0a', ('src/theme/vibrant_ink.css.js',), ()),
    ('ajaxorg/ace', '7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a', ('src/theme/vibrant_ink.css.js',), ()),
    ('ajaxorg/ace', '68d7fd1c0f5ac50cdb610bf06b86074eab3be652', ('src/theme/vibrant_ink-css.js', 'tool/tmthemes/LICENSE', 'tool/tmthemes/Vibrant Ink.tmTheme'), ()),
    ('codemirror/codemirror5', '255062964df4770223ce3c31eafcb6a7a3e7da5b', ('LICENSE',), ('theme/vibrant-ink.css',)),
    ('codemirror/codemirror5', '1156123453ae99a814aa5b1d99d728d3afeddce0', ('LICENSE', 'theme/vibrant-ink.css'), ()),
    ('filmgirl/TextMate-Themes', '5f55dce00d448310305538795424ad352258ef47', ('Vibrant Ink.tmTheme',), ()),
    ('geoffgarside/TextMate-Themes', '0fb7c92743cde2ec87770a99df6e250dc4db426f', (), ('Vibrant Ink.tmTheme',)),
    ('geoffgarside/TextMate-Themes', '476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e', ('Railscasts.tmTheme', 'Vibrant Ink.tmTheme'), ()),
    ('gmate/gmate', 'ed3b62abacf43c0d257fcb6e13e4c4db30f40c98', (), ('styles/Vibrant Ink.xml',)),
    ('gmate/gmate', '7800175a9f685f92ea9e6a834fb2293968b6863d', ('styles/Vibrant Ink.xml',), ()),
    ('mig/gedit-themes', '550c05902e30b304b17a996daa81bb835d042253', ('vibrant_fun.xml', 'vibrant_nerd.xml'), ('vibrant_ink.xml',)),
    ('mig/gedit-themes', '7b9f2e7d2949decc68aad392a0b57729e5237428', ('vibrant_fun.xml', 'vibrant_ink.xml', 'vibrant_nerd.xml'), ()),
    ('mjschwart/sourcekit', '237acc9de0beb10f24b569806ff2bf95b1d1403b', ('README.md', 'src/sourcekit/editor/theme_options.js'), ('src/ace/theme/merbivore_soft.js', 'src/ace/theme/merbivore.js', 'src/ace/theme/vibrant_ink.js')),
    ('mjschwart/sourcekit', '33b15335f88b6845e248d1930a7d1891e7ba54f2', ('README.md', 'manifest.json', 'src/ace/theme/merbivore.js', 'src/ace/theme/merbivore_soft.js', 'src/ace/theme/vibrant_ink.js', 'src/sourcekit/editor/theme_options.js'), ()),
    ('notepad-plus-plus/notepad-plus-plus', '215b5c0049c63c1be99a28677ca323ffc587dbb3', (), ('PowerEditor/bin/themes/Vibrant Ink.xml',)),
    ('notepad-plus-plus/notepad-plus-plus', '5b23ddeefb7dd5cec85e70ab65d309f1f001a952', ('PowerEditor/bin/themes/Vibrant Ink.xml',), ()),
    ('notepad-plus-plus/notepad-plus-plus', 'b186f2a0550d9fb3371446d31801531723a4a7d7', ('PowerEditor/bin/themes/Vibrant Ink.xml',), ()),
    ('notepad-plus-plus/notepad-plus-plus', '56a236af40108b0c736797e4631ad513fb182110', ('PowerEditor/installer/themes/Vibrant Ink.xml',), ('PowerEditor/bin/themes/Vibrant Ink.xml',)),
    ('pluton1/vibrant-ink-textmate', '0ef01203b304de02afdc610d16a8d3c964aa5965', ('VibrantInk.tmTheme',), ()),
    ('vim-scripts/vibrantink', 'a9d783fcd7976a76b9b967ceb160244fb1c7238c', ('README', 'colors/vibrantink.vim'), ()),
    ('vim-scripts/vibrantink', 'dfaf57ad6a5d57b18a0ae2d8abf86dd2f53a5ca4', ('README', 'colors/vibrantink.vim'), ()),
    ('vim-scripts/vibrantink', '05223ee166b5acdfbde503618d8e56f47fa68dd9', ('README', 'colors/vibrantink.vim'), ()),
    ('vim-scripts/vibrantink', 'f7777656a73b7209b111e9cbd71945c315220500', ('README', 'colors/vibrantink.vim'), ()),
)
TRANSITIONS = (
    ('b186f2a0550d9fb3371446d31801531723a4a7d7', '56a236af40108b0c736797e4631ad513fb182110'),
    ('1178b03f37bced5243f6dc984acfd885b6b320dc', 'a0038069b89d5a9775355d94eb8055f208788d16'),
    ('215b5c0049c63c1be99a28677ca323ffc587dbb3', '5b23ddeefb7dd5cec85e70ab65d309f1f001a952'),
    ('0fb7c92743cde2ec87770a99df6e250dc4db426f', '476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e'),
    ('237acc9de0beb10f24b569806ff2bf95b1d1403b', '33b15335f88b6845e248d1930a7d1891e7ba54f2'),
    ('550c05902e30b304b17a996daa81bb835d042253', '7b9f2e7d2949decc68aad392a0b57729e5237428'),
    ('ed3b62abacf43c0d257fcb6e13e4c4db30f40c98', '7800175a9f685f92ea9e6a834fb2293968b6863d'),
    ('255062964df4770223ce3c31eafcb6a7a3e7da5b', '1156123453ae99a814aa5b1d99d728d3afeddce0'),
    ('8c35a0718f0902c1e4a1089b351dceaf67ef7bd7', '1c6de6babe4b8e031feab04dbda818384b978d3d'),
    ('b6fbe5b6bb7f1b0b3079f7103219cbf51e22b9a3', '9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea'),
    ('e408fb40c01333cdc556778a109d0c38f0bfcfef', 'abd7a158583ae06fa95d14716977f119d8b89d15'),
    ('1c6de6babe4b8e031feab04dbda818384b978d3d', '2eea795ed9d70a8126c6527621b00040d32d32f4'),
    ('0e6bf2bd822015eeaa26d9133c2de199c59fbfdf', '8a3e7b0f00e7cf7e0f10e693f0502a3da6920576'),
    ('17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612', 'f1f6517a30d6819d1c8ca045744cdeb2925ccf0a'),
    ('c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2', '8b971619b73f23df37c8ef915bd76d656b711943'),
)

def graph(proof):
    expected = {r: repo for repo, r, _, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 146:
        raise ValueError("Unexpected Vibrant Ink proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for r, repo in expected.items():
        c = proof["commits"][r]
        if r in VIM_ROOTS:
            if c["tree"] != VIM_ROOTS[r]:
                raise ValueError("Vim API-reported root drift")
        else:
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
                if e is None or (e["type"], e["mode"], e["sha"]) != ("blob", "100644", f["sha"]):
                    raise ValueError("File witness tree mismatch")
            elif e is not None:
                raise ValueError("Historical absence mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for old, new in TRANSITIONS:
        if proof["commits"][new]["parents"] != [old]:
            raise ValueError("Transition parent drift")
    return roots


def replay(raw, converter, template, modern):
    """Bounded independent replay of observed extractor/template operations."""
    pairs = re.findall(rb'"([^"]+)": "([^"]+)"', converter.split(b"var supportedScopes = {", 1)[1].split(b"};", 1)[0])
    count = 36 if modern else 22
    if len(pairs) != count or len(dict(pairs)) != count:
        raise ValueError("Unexpected historical scope mapping")
    mapping = {k.decode(): v.decode() for k, v in pairs}
    settings = plistlib.loads(raw)["settings"]
    g = settings[0]["settings"]
    styles = {"printMargin": "#e8e8e8", "background": color(g["background"]),
              "foreground": color(g["foreground"]), "overwrite": color(g["caret"]),
              "gutter": "#e8e8e8", "selection": color(g["selection"]), "step": "rgb(198, 219, 174)",
              "bracket": color(g["invisibles"]), "active_line": color(g["lineHighlight"]),
              "cursor": color(g["caret"]), "invisible": "color: " + color(g["invisibles"]) + ";",
              "cssClass": "ace-vibrant-ink"}
    for row in settings[1:]:
        data = row["settings"]
        declarations = [val for mark, val in (("underline", "text-decoration:underline;"), ("italic", "font-style:italic;"))
                        if mark in data.get("fontStyle", "")]
        for field, css in (("foreground", "color"), ("background", "background-color")):
            if data.get(field):
                declarations.append(css + ":" + color(data[field]) + ";")
        for scope in re.split(r"\s*[|,]\s*", row.get("scope", "")):
            if scope in mapping:
                styles[mapping[scope]] = "\n".join(declarations)
    if modern:
        styles["fold"] = re.search(r":([^;]+)", styles.get("entity.name.function") or styles["keyword"])[1]
        styles["selected_word_highlight"] = "border: 1px solid " + styles["selection"] + ";"
    literal = re.sub(r"%(.+?)%", lambda m: styles.get(m[1], ""), template.decode())
    if modern:
        literal = re.sub(r"[^{}]+{\s*}", "", literal)
    return literal.encode()


def verify_private_archive(path, original):
    """Opt-in local custody check; never require or retain private ZIP in CI."""
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != "283b009d54ca286bd56a4be647e6f95ae47b951813cfb91f615ccce8849ede6b":
        raise ValueError("Private archive digest mismatch")
    expected = {
        "Archive/Vibrant Ink.tmTheme": (9942, "a45025e30fa0bfaae06456201f3243fb79cc66b05d97e0168a05486cb5e6f08a"),
        "Archive/Prototype and Scriptaculous.tmbundle/info.plist": (428, "159738db294c6c180568e8704185c6708fce93add3755671552b03b6ad3ec6ee"),
        "Archive/Prototype and Scriptaculous.tmbundle/Syntaxes/Prototype and Scriptaculous.plist": (3623, "d28620cb267be0225f6709f73850ed0d3310384766998f611588cc1b26b2685d"),
    }
    with zipfile.ZipFile(path) as archive:
        files = [x for x in archive.infolist() if not x.is_dir()]
        if len(archive.infolist()) != 6 or len(files) != 3 or {x.filename for x in files} != expected.keys() or archive.testzip() is not None:
            raise ValueError("Private archive framing/CRC mismatch")
        for entry in files:
            body = archive.read(entry)
            if (len(body), hashlib.sha256(body).hexdigest()) != expected[entry.filename]:
                raise ValueError("Private archive entry digest mismatch")
        if archive.read("Archive/Vibrant Ink.tmTheme") != original:
            raise ValueError("Private archive original input mismatch")
    return {"archive_sha256": digest, "crc_ok": True, "files_verified": 3, "original_theme_exact": True,
            "original_http_provenance_verified": False, "syntax_addon_in_grant": False}


def analyze(proof, fetch, vendor, checkout, private_archive=None):
    roots = graph(proof)
    data, witnesses, bodies = {}, [], {}
    for f in proof["files"]:
        key = f["repo"], f["ref"], f["path"]
        if f["sha"] not in bodies:
            bodies[f["sha"]] = fetch(*key)
        body = bodies[f["sha"]]
        if not 0 < len(body) <= 2 * 1024 * 1024 or git_blob_sha1(body) != f["sha"]:
            raise ValueError("Witness body mismatch: " + f["path"])
        data[key] = body
        witnesses.append(dict(f, sha256=hashlib.sha256(body).hexdigest(), bytes=len(body)))

    def ace(r, path):
        return data[ACE, r, path]

    original = ace(IMPORT, "lib/ace/theme/textmate/Vibrant Ink.tmTheme")
    updated = ace(UPDATED, INPUT)
    if original != ace(PRE_UPDATE, INPUT) or updated != ace(CURRENT, INPUT):
        raise ValueError("Historical input transition drift")
    same = []
    for theme in ("vibrant_ink", "merbivore", "merbivore_soft"):
        source = data[SOURCEKIT, SOURCEKIT_FIRST, "src/ace/theme/" + theme + ".js"]
        imported = ace(FIRST, "lib/ace/theme/" + theme + ".js")
        if source != imported or b"Michael Schwartz" not in historic_header(source, chaos.OLD)[0]:
            raise ValueError("SourceKit first-port identity/credit drift")
        options = data[SOURCEKIT, SOURCEKIT_FIRST, "src/sourcekit/editor/theme_options.js"]
        old = data[SOURCEKIT, SOURCEKIT_PARENT, "src/sourcekit/editor/theme_options.js"]
        if ("'ace/theme/" + theme + "'").encode() not in options or ("'ace/theme/" + theme + "'").encode() in old:
            raise ValueError("SourceKit catalog transition drift")
        same.append({"theme": theme, "git_blob": git_blob_sha1(source), "sha256": hashlib.sha256(source).hexdigest()})
    if proof["commits"][SOURCEKIT_FIRST]["author"]["name"] != proof["commits"][FIRST]["author"]["name"] or (
            proof["commits"][SOURCEKIT_FIRST]["author"]["email"] != proof["commits"][FIRST]["author"]["email"]):
        raise ValueError("SourceKit author relation drift")
    if any(re.match(r"^(licen[cs]e|copying|copyright)([._-]|$)", k, re.I) for k in roots[SOURCEKIT_FIRST]):
        raise ValueError("Unexpected SourceKit root rights file")
    collection = data["geoffgarside/TextMate-Themes", COLLECTION, "Vibrant Ink.tmTheme"]
    if collection != data["filmgirl/TextMate-Themes", "5f55dce00d448310305538795424ad352258ef47", "Vibrant Ink.tmTheme"] or plistlib.loads(collection) != plistlib.loads(original):
        raise ValueError("Earlier collection source mismatch")
    vims = ["a9d783fcd7976a76b9b967ceb160244fb1c7238c", "dfaf57ad6a5d57b18a0ae2d8abf86dd2f53a5ca4",
            "05223ee166b5acdfbde503618d8e56f47fa68dd9", "f7777656a73b7209b111e9cbd71945c315220500"]
    for i, r in enumerate(vims):
        body = data[VIM, r, "colors/vibrantink.vim"]
        if (b"License:      public domain" in body) != (i >= 2) or not all(x in body for x in (b"John Lam", b"Justin Palmer")):
            raise ValueError("Vim port credit/permission scope drift")
    npp = "notepad-plus-plus/notepad-plus-plus"
    if data[npp, "5b23ddeefb7dd5cec85e70ab65d309f1f001a952", "PowerEditor/bin/themes/Vibrant Ink.xml"] != data[npp, "56a236af40108b0c736797e4631ad513fb182110", "PowerEditor/installer/themes/Vibrant Ink.xml"]:
        raise ValueError("Notepad++ renamed port mismatch")
    gedit = data["mig/gedit-themes", "7b9f2e7d2949decc68aad392a0b57729e5237428", "vibrant_ink.xml"]
    xml = ET.fromstring(gedit)
    roles = {x.attrib["name"]: x.attrib["value"] for x in xml.findall("color")}
    shared = {"comment": "#9933CC", "keyword": "#FF6600", "function": "#FFCC00", "constant": "#339999", "string": "#66FF00"}
    if xml.findtext("author") != "Matthew Swasey" or xml.findtext("_description") != "A clone of VibrantInk" or any(roles[k] != v for k, v in shared.items()):
        raise ValueError("Gedit port role/author drift")
    cm = "codemirror/codemirror5"
    r = "1156123453ae99a814aa5b1d99d728d3afeddce0"
    cm_css = data[cm, r, "theme/vibrant-ink.css"]
    if not all(x in cm_css for x in (b"Visual Studio Vibrant Ink Schema", b".cm-keyword {  color: #CC7832", b".cm-string { color:  #A5C25C", b".cm-comment { color: gray")) or data[cm, r, "LICENSE"] != data[cm, "255062964df4770223ce3c31eafcb6a7a3e7da5b", "LICENSE"]:
        raise ValueError("CodeMirror separate port comparator drift")

    first = split_css_source(ace(FIRST, JS).replace(b'var cssText = "', b'exports.cssText = "'))
    dec = split_css_source(ace(UPDATED, JS))
    current = chaos.current_literal(ace(CURRENT, "src/theme/vibrant_ink-css.js"))
    if current != chaos.delivered_literal(vendor(), "vibrant_ink"):
        raise ValueError("Current delivered CSS identity drift")
    comparisons = []
    for label, raw in (("original", original), ("updated", updated)):
        for version, ref, actual in (("march", FIRST, first), ("december", UPDATED, dec)):
            candidate = replay(raw, ace(ref, TOOLS[0]), ace(ref, TOOLS[1]), version == "december")
            comparisons.append({"input": label, "template": version, "exact": candidate == actual,
                                "candidate_bytes": len(candidate), "actual_bytes": len(actual),
                                "census": compare_standard_theme_css(candidate, actual),
                                "actual_only": chaos.row_report(chaos.rows(actual) - chaos.rows(candidate)),
                                "candidate_only": chaos.row_report(chaos.rows(candidate) - chaos.rows(actual))})
    if [(x["exact"], x["census"]["equal_nonempty_blocks"]) for x in comparisons] != [(False, 14), (False, 19), (False, 21), (True, 27)]:
        raise ValueError("Historical converter replay census drift")
    if b"Fabian Jakobs" not in ace(UPDATED, TOOLS[2]) or b"Michael Schwartz" not in historic_header(ace(UPDATED, JS), chaos.OLD)[0]:
        raise ValueError("December historical contributor distinction drift")
    h1, body1 = historic_header(ace(PRE_HEADER, JS), chaos.OLD)
    h2, body2 = historic_header(ace(HEADER, JS), chaos.OLD)
    if (b"Michael Schwartz" not in h1 or b"Fabian Jakobs" not in h2 or body1 == body2
            or split_css_source(body1) != split_css_source(body2)
            or body1.replace(b'\nvar dom =', b'\n    var dom =').replace(b'\ndom.importCssString', b'\n    dom.importCssString') != body2):
        raise ValueError("March 2012 header/indentation transition drift")
    if split_css_source(ace(PRE_SPLIT, JS)) != ace(SPLIT, CSS):
        raise ValueError("CSS split changed")
    if (historic_header(ace(PRE_BSD, JS), chaos.OLD)[1] != historic_header(ace(BSD, JS), chaos.BSD)[1]
            or ace(PRE_BSD, CSS) != ace(BSD, CSS) or ace(PRE_BSD, "LICENSE") != ace(BSD, "LICENSE")):
        raise ValueError("BSD header transition drift")
    comparison = compare_standard_theme_css(first, current)
    if comparison != {"earlier_rows": 35, "later_rows": 32, "common_rows": 18, "equal_blocks": 10, "equal_nonempty_blocks": 10}:
        raise ValueError("First/current CSS comparison census drift")

    def source_file(_, path):
        body = ace(CURRENT, path)
        return body, git_blob_sha1(body)
    urls = {f"https://raw.githubusercontent.com/{repo}/{ref}/{quote(path, safe='/')}": body
            for (repo, ref, path), body in data.items()}
    prior = vibrant_ink_research(None, urls.__getitem__, source_file)
    result = {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
              "commits_verified": len(proof["commits"]) - len(VIM_ROOTS), "vim_api_reported_commit_roots": VIM_ROOTS,
              "trees_verified": len(proof["trees"]), "files": witnesses, "unique_bodies_verified": len(bodies),
              "absences": proof["absences"], "sourcekit_exact_three_ports": same,
              "gedit_named_role_matches": shared, "converter_comparisons": comparisons,
              "first_current_css_comparison": comparison,
              "first_current_equal_blocks": chaos.row_report(chaos.rows(first) & chaos.rows(current)),
              "previous_research_replay": prior,
              "limitations": ["Vim API-reported commit roots are pinned, but original commit preimages were not recovered.",
                              "December CSS literal only is exactly reproduced; historical template filename case differs.",
                              "Port-specific permissions do not extend to others' material.",
                              "Palmer MIT grant is limited to his own original theme, separately integrated in R5.6e.4c.",
                              "Historical Ace tri-license and BSD header do not establish original or individual downstream authority.",
                              "Public PR discussion evaluated separately; no CLA or new grant authenticated."]}
    if private_archive is not None:
        result["local_private_archive"] = verify_private_archive(private_archive, original)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--private-archive", type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda: (ROOT / "hass_configurator/vendor/ace/theme-vibrant_ink.js").read_bytes(),
                     checkout, args.private_archive)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses; 4 Vim API roots separately pinned")


if __name__ == "__main__":
    main()
