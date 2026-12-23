#!/usr/bin/env python3
"""Replay bounded Mono Industrial history, not original-rights clearance."""
import argparse
import hashlib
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
        split_css_source, input_rights_indicators, mono_industrial_input_relation,
        mono_industrial_research)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_katzenmilch_authority import color
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (compare_standard_theme_css, historic_header,
        split_css_source, input_rights_indicators, mono_industrial_input_relation,
        mono_industrial_research)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-mono-industrial-authority.json"
ACE = "ajaxorg/ace"
GM = "gmate/gmate"
NPP = "notepad-plus-plus/notepad-plus-plus"
GARSIDE = "geoffgarside/TextMate-Themes"
BRYAN = "bryanjswift/tmthemes"
FILMGIRL = "filmgirl/TextMate-Themes"
PLIST = "monoindustrial.tmTheme"
INPUT_PATH = "tool/tmthemes/" + PLIST
FIRST_JS = "src/ace/theme/MonoIndustrial.js"
JS = "lib/ace/theme/mono_industrial.js"
CSS = "lib/ace/theme/mono_industrial.css"
NEW = "src/theme/mono_industrial.css.js"
CURRENT_CSS = "src/theme/mono_industrial-css.js"
GM_PATH = "styles/Mono Industrial.xml"
NPP_BIN = "PowerEditor/bin/themes/Mono Industrial.xml"
NPP_INSTALL = "PowerEditor/installer/themes/Mono Industrial.xml"
TOOLS = ("tool/tmtheme.js", "tool/Theme.tmpl.css", "tool/theme.tmpl.js")
GM_FIRST = "7800175a9f685f92ea9e6a834fb2293968b6863d"
GM_PARENT = "ed3b62abacf43c0d257fcb6e13e4c4db30f40c98"
NPP_FIRST = "5b23ddeefb7dd5cec85e70ab65d309f1f001a952"
NPP_PARENT = "215b5c0049c63c1be99a28677ca323ffc587dbb3"
NPP_PRE_RENAME = "b186f2a0550d9fb3371446d31801531723a4a7d7"
NPP_RENAME = "56a236af40108b0c736797e4631ad513fb182110"
COLLECTION = "7f5ecffcd410e8a8c4e25ad1c788ad4cdb12bc96"
COLLECTION_PARENT = "20997d008a6e21754723d93ec7d0650004b88333"
REPLAYED_COLLECTION = "d8a070da882ffe0b064c86905315744852b65a0b"
FILMGIRL_REF = "5f55dce00d448310305538795424ad352258ef47"
FIRST = "c654ffacd01e4dcdaf5d93cfeabdaa97087036ec"
FIRST_PARENT = "7f3ed94cc56a6180f02258df3af18376f99d6019"
INPUT = "cba64d86be96864665b26e109603f021e1141e67"
INPUT_PARENT = "6b2e5da48282f17f33b14b318c0527a251153437"
PRE_TRI = "b32d86fd609be6e625ce6fad4e759f55e600e23d"
TRI = "bb6854aeeb62efd0a5bf084175c170b100bcaa3c"
PRE_SPLIT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
SPLIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
PRE_BSD = "c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2"
BSD = "8b971619b73f23df37c8ef915bd76d656b711943"
GUIDE = "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9"
NORMAL = "0c1a22b3db602536878724f2a66963192f248ec7"
ACTIVE_PARENT = "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612"
ACTIVE = "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a"
REPLACE = "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a"
CURRENT = "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"

# Explicit independent path scope, including first-addition parent absences.
EXPECTED = (
    (GM, GM_FIRST, ('styles/Mono Industrial.xml',), ()),
    (GM, GM_PARENT, (), ('styles/Mono Industrial.xml',)),
    (NPP, NPP_FIRST, ('PowerEditor/bin/themes/Mono Industrial.xml',), ()),
    (NPP, NPP_PARENT, (), ('PowerEditor/bin/themes/Mono Industrial.xml',)),
    (NPP, NPP_PRE_RENAME, ('PowerEditor/bin/themes/Mono Industrial.xml',), ()),
    (NPP, NPP_RENAME, ('PowerEditor/installer/themes/Mono Industrial.xml',), ('PowerEditor/bin/themes/Mono Industrial.xml',)),
    (GARSIDE, COLLECTION, ('monoindustrial.tmTheme',), ()),
    (GARSIDE, COLLECTION_PARENT, (), ('monoindustrial.tmTheme',)),
    (BRYAN, REPLAYED_COLLECTION, ('monoindustrial.tmTheme',), ()),
    (FILMGIRL, FILMGIRL_REF, ('monoindustrial.tmTheme',), ()),
    (ACE, FIRST, ('LICENSE', 'src/ace/theme/MonoIndustrial.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js', 'tool/tmtheme.js'), ()),
    (ACE, FIRST_PARENT, (), ('src/ace/theme/MonoIndustrial.js',)),
    (ACE, INPUT, ('tool/tmtheme.js', 'tool/tmthemes/LICENSE', 'tool/tmthemes/monoindustrial.tmTheme'), ()),
    (ACE, INPUT_PARENT, (), ('tool/tmthemes/monoindustrial.tmTheme',)),
    (ACE, PRE_TRI, ('lib/ace/theme/mono_industrial.js', 'LICENSE'), ()),
    (ACE, TRI, ('lib/ace/theme/mono_industrial.js', 'LICENSE'), ()),
    (ACE, PRE_SPLIT, ('lib/ace/theme/mono_industrial.js',), ()),
    (ACE, SPLIT, ('lib/ace/theme/mono_industrial.css', 'lib/ace/theme/mono_industrial.js'), ()),
    (ACE, PRE_BSD, ('lib/ace/theme/mono_industrial.css', 'lib/ace/theme/mono_industrial.js', 'LICENSE'), ()),
    (ACE, BSD, ('lib/ace/theme/mono_industrial.css', 'lib/ace/theme/mono_industrial.js', 'LICENSE'), ()),
    (ACE, GUIDE, ('lib/ace/theme/mono_industrial.css',), ()),
    (ACE, NORMAL, ('lib/ace/theme/mono_industrial.css',), ()),
    (ACE, ACTIVE_PARENT, ('src/theme/mono_industrial.css.js',), ()),
    (ACE, ACTIVE, ('src/theme/mono_industrial.css.js',), ()),
    (ACE, REPLACE, ('src/theme/mono_industrial.css.js',), ()),
    (ACE, CURRENT, ('src/theme/mono_industrial-css.js', 'tool/tmthemes/LICENSE', 'tool/tmthemes/monoindustrial.tmTheme'), ()),
)


def replay(raw, name, converter, css_template, js_template):
    """Independent restricted 2010 converter replay, no execution of upstream JS."""
    if name not in ("MonoIndustrial",):
        raise ValueError("Unexpected converter name")
    pairs = re.findall(rb'"([^"]+)": "([^"]+)"', converter.split(b"var supportedScopes = {", 1)[1].split(b"};", 1)[0])
    if len(pairs) != 21 or len(dict(pairs)) != 21:
        raise ValueError("Unexpected historical scope mapping")
    mapping = {k.decode(): v.decode() for k, v in pairs}
    settings = plistlib.loads(raw)["settings"]
    g = settings[0]["settings"]
    theme_class = "ace" + re.sub(r"[A-Z]", lambda m: "-" + m[0].lower(), name)
    styles = {"printMargin": "#e8e8e8", "background": color(g["background"]),
              "foreground": color(g["foreground"]), "overwrite": color(g["caret"]),
              "gutter": "#e8e8e8", "selection": color(g["selection"]), "step": "rgb(198, 219, 174)",
              "bracket": color(g["invisibles"]), "active_line": color(g["lineHighlight"]),
              "cursor": color(g["caret"]), "invisible": "color: " + color(g["invisibles"]) + ";",
              "cssClass": theme_class}
    for r in settings[1:]:
        data = r["settings"]
        declarations = [val for mark, val in (("underline", "text-decoration:underline;"), ("italic", "font-style:italic;"))
                        if mark in data.get("fontStyle", "")]
        for field, css in (("foreground", "color"), ("background", "background-color")):
            if data.get(field):
                declarations.append(css + ":" + color(data[field]) + ";")
        for scope in re.split(r"\s*[|,]\s*", r.get("scope", "")):
            if scope in mapping:
                styles[mapping[scope]] = "\n".join(declarations)
    literal = re.sub(r"%(.+?)%", lambda m: styles.get(m[1], ""), css_template.decode())
    if "\\" in literal:
        raise ValueError("Unexpected original template backslash")
    carrier = {"name": name, "cssClass": theme_class,
               "css": '"' + literal.replace('"', '\\"').replace("\n", "\\\n") + '"'}
    return re.sub(r"%(.+?)%", lambda m: carrier[m[1]], js_template.decode()).encode(), literal.encode()



def graph(proof):
    expected = {r: repo for repo, r, _, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 83:
        raise ValueError("Unexpected Mono Industrial proof scope")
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
                if e is None or (e["type"], e["mode"], e["sha"]) != ("blob", "100644", f["sha"]):
                    raise ValueError("File witness tree mismatch")
            elif e is not None:
                raise ValueError("Historical absence mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for old, new in ((GM_PARENT, GM_FIRST), (NPP_PARENT, NPP_FIRST), (NPP_PRE_RENAME, NPP_RENAME),
                     (COLLECTION_PARENT, COLLECTION), (FIRST_PARENT, FIRST), (INPUT_PARENT, INPUT),
                     (PRE_TRI, TRI), (PRE_SPLIT, SPLIT), (PRE_BSD, BSD), (ACTIVE_PARENT, ACTIVE)):
        if proof["commits"][new]["parents"] != [old]:
            raise ValueError("Transition parent drift")
    for r in (COLLECTION, REPLAYED_COLLECTION, FILMGIRL_REF):
        # Record root-level rights-file candidates separately from plist contents.
        if any(re.match(r"^(licen[cs]e|copying|copyright)([._-]|$)", k, re.I) for k in roots[r]):
            raise ValueError("Unexpected collection root license candidate")
    return roots


def composite_floor(color_value, background):
    """Bounded integer alpha composition; not a replay of the whole GMate tool."""
    if not re.fullmatch(r"#[a-fA-F0-9]{8}", color_value) or not re.fullmatch(r"#[a-fA-F0-9]{6}", background):
        raise ValueError("Unexpected RGB/alpha framing")
    rgba = bytes.fromhex(color_value[1:])
    a = rgba[3]
    bg = bytes.fromhex(background[1:])
    return "#" + bytes((v * a + w * (255 - a)) // 255 for v, w in zip(rgba[:3], bg)).hex()


def gmate_relations(raw, port):
    settings = plistlib.loads(raw)["settings"]
    g = settings[0]["settings"]
    styles = {x.attrib["name"]: x.attrib for x in ET.fromstring(port).findall("style")}
    report = []
    for field, role in (("selection", "selection"), ("lineHighlight", "current-line")):
        actual = styles[role]["background"]
        calculated = composite_floor(g[field], g["background"])
        if actual != calculated:
            raise ValueError("GMate alpha-composite relation drift")
        report.append({"source_field": field, "source": g[field], "background": g["background"],
                       "port_role": role, "calculated": calculated, "actual": actual})
    # An additional scoped port witness retains the RGB of an alpha-zero source;
    # explicitly distinguish RGB identity from retention of its alpha.
    scope = "constant.character.escaped, string source - string.unquoted.embedded, string string source"
    source = next(x["settings"] for x in settings if x.get("scope") == scope)
    ruby = styles["ruby:simple-interpolation"]
    if (source["foreground"], source["background"]) != ("#E9470000", "#1A0700") or (
            ruby["foreground"], ruby["background"]) != ("#e94700", "#1a0700"):
        raise ValueError("GMate interpolation role mismatch")
    return report, {"source_scope": scope, "source": source, "port": ruby,
                    "alpha_preserved": False}


def analyze(proof, fetch, vendor, checkout):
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

    def source(repo, r, path):
        return data[repo, r, path]

    def ace(r, path):
        return source(ACE, r, path)

    collection = source(GARSIDE, COLLECTION, PLIST)
    raw = ace(INPUT, INPUT_PATH)
    if collection != source(BRYAN, REPLAYED_COLLECTION, PLIST) or collection != source(FILMGIRL, FILMGIRL_REF, PLIST):
        raise ValueError("Collection input identity drift")
    # Same author timestamp, distinct committer timestamp and parent in fork;
    # do not count this history replay as independent original authorship.
    a, b = [proof["commits"][r] for r in (COLLECTION, REPLAYED_COLLECTION)]
    if a["author"] != b["author"] or a["message"] != b["message"] or a["parents"] == b["parents"] or a["committer"]["date"] >= b["committer"]["date"]:
        raise ValueError("Collection replay history drift")
    relation = mono_industrial_input_relation(raw, collection)
    for r in (INPUT, CURRENT):
        if ace(r, INPUT_PATH) != raw:
            raise ValueError("Ace input identity drift")
        tool = proof["trees"][roots[r]["tool"]["sha"]]
        inputs = proof["trees"][next(x["sha"] for x in tool if x["path"] == "tmthemes")]
        rights = input_rights_indicators(raw, PLIST, [x["path"] for x in inputs])
        if rights["metadata"] != {"name": "monoindustrial"} or rights["rights_marker_hits"] or rights["companion_candidates"]:
            raise ValueError("Original input rights indicators drift")
    for r in (COLLECTION, REPLAYED_COLLECTION, FILMGIRL_REF):
        rights = input_rights_indicators(collection, PLIST, roots[r])
        if rights["rights_marker_hits"] or rights["companion_candidates"]:
            raise ValueError("Unexpected collection rights indicators")
    if ace(INPUT, "tool/tmthemes/LICENSE") != ace(CURRENT, "tool/tmthemes/LICENSE") or b"An exception is made" not in ace(INPUT, "tool/tmthemes/LICENSE"):
        raise ValueError("Directory license drift")
    if not ace(FIRST, "LICENSE").startswith(b"                   GNU LESSER GENERAL PUBLIC LICENSE"):
        raise ValueError("Historical root license drift")
    npp = source(NPP, NPP_FIRST, NPP_BIN)
    if npp != source(NPP, NPP_PRE_RENAME, NPP_BIN) or npp != source(NPP, NPP_RENAME, NPP_INSTALL):
        raise ValueError("Notepad++ renamed port identity drift")
    if not all(x in npp for x in (b"Copyright (c) 2008 Fabio Zendhi Nagao",
                                  b"Thanks for the original Textmate theme author.",
                                  b"Thanks for Fabio Zendhi Nagao for the tmTheme2nppStyler.",
                                  b"Thanks for the user for the tmTheme source.",
                                  b"Permission is hereby granted")):
        raise ValueError("Notepad++ creator/converter/source-user distinction drift")
    gm = source(GM, GM_FIRST, GM_PATH)
    if not all(x in gm for x in (b"tm2gtksw2(Alexandre da Silva)", b"GNU Library General Public",
                                b"version 2 of the License, or (at your option) any later version.")):
        raise ValueError("GMate notice drift")
    alpha, interpolation = gmate_relations(raw, gm)
    first, css = replay(raw, "MonoIndustrial", *(ace(FIRST, p) for p in TOOLS))
    if first != ace(FIRST, FIRST_JS):
        raise ValueError("First carrier replay mismatch")
    tri, body = historic_header(ace(TRI, JS), chaos.OLD)
    if b"Fabian Jakobs" not in tri or body != ace(PRE_TRI, JS) or ace(PRE_TRI, "LICENSE") != ace(TRI, "LICENSE"):
        raise ValueError("Tri-license source transition drift")
    if split_css_source(ace(PRE_SPLIT, JS).replace(b'var cssText = "', b'exports.cssText = "')) != ace(SPLIT, CSS):
        raise ValueError("CSS split changed")
    if (historic_header(ace(PRE_BSD, JS), chaos.OLD)[1] != historic_header(ace(BSD, JS), chaos.BSD)[1]
            or ace(PRE_BSD, CSS) != ace(BSD, CSS) or ace(PRE_BSD, "LICENSE") != ace(BSD, "LICENSE")):
        raise ValueError("BSD header transition drift")
    current = chaos.current_literal(ace(CURRENT, CURRENT_CSS))
    if current != chaos.delivered_literal(vendor(), "mono_industrial") or ace(REPLACE, NEW) != ace(CURRENT, CURRENT_CSS):
        raise ValueError("Current delivered CSS identity drift")
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    guide, normal, before, active, replacement = [re.findall(png, x) for x in (
        ace(GUIDE, CSS), ace(NORMAL, CSS), ace(ACTIVE_PARENT, NEW), ace(ACTIVE, NEW), ace(REPLACE, NEW))]
    if re.findall(png, first) or re.findall(png, ace(SPLIT, CSS)) or [len(x) for x in (guide, normal, before, active, replacement)] != [1, 1, 1, 2, 2] or (
            guide[0] == normal[0] or normal != before or before != active[:1] or active[:1] != replacement[:1] or active[1] == replacement[1]):
        raise ValueError("Guide lineage drift")

    comparison = compare_standard_theme_css(css, current)
    if comparison != {"earlier_rows": 35, "later_rows": 38, "common_rows": 17,
                       "equal_blocks": 12, "equal_nonempty_blocks": 12}:
        raise ValueError("First/current CSS comparison census drift")

    # Reuse the earlier independent pin/palette checks, sourcing every byte
    # exclusively from the verified graph, not another unpinned network lookup.
    def source_file(_, path):
        body = ace(CURRENT, path)
        return body, git_blob_sha1(body)
    urls = {f"https://raw.githubusercontent.com/{repo}/{ref}/{quote(path, safe='/')}": body
            for (repo, ref, path), body in data.items()}
    prior = mono_industrial_research(None, urls.__getitem__, source_file)
    return {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
            "commits_verified": len(proof["commits"]), "trees_verified": len(proof["trees"]),
            "files": witnesses, "unique_bodies_verified": len(bodies), "absences": proof["absences"],
            "collection_input_relation": relation, "first_carrier_exact": True,
            "first_carrier_bytes": len(first), "first_carrier_sha256": hashlib.sha256(first).hexdigest(),
            "first_current_css_comparison": comparison,
            "first_current_equal_blocks": chaos.row_report(chaos.rows(css) & chaos.rows(current)),
            "gmate_alpha_composition": alpha, "gmate_interpolation_role": interpolation,
            "previous_research_replay": prior,
            "limitations": ["Original author and original grant are still unknown.",
                            "GMate and Notepad++ grants do not establish original-theme authority.",
                            "Fork/replayed commit is not independent authorship; Git dates do not prove first public release.",
                            "Bounded composition is not a full GMate converter replay.",
                            "Historical Ace headers and directory declaration do not establish upstream original rights."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda: (ROOT / "hass_configurator/vendor/ace/theme-mono_industrial.js").read_bytes(), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
