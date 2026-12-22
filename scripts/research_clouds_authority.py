#!/usr/bin/env python3
"""Replay bounded Clouds family authority and Atom-port scope; not clearance."""
import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import re
import subprocess

try:
    from . import research_chaos_authority as chaos
    from .research_textmate_svn_authority import verify_tree, fetch_body
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import compare_standard_theme_css, historic_header, split_css_source, input_rights_indicators
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import compare_standard_theme_css, historic_header, split_css_source, input_rights_indicators
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-clouds-authority.json"
AUTHOR = "fredleblanc/Clouds"
ATOM = "Rob-ot/Clouds"
ACE = "ajaxorg/ace"
COLLECTION = "filmgirl/TextMate-Themes"
ORIGINALS = (
    "813edfdc9df3fb67ea4398010c41b7523b6cc698",
    "5dec5c1d7f40a8aac22eede1dcc0f37a718de8b1",
    "4c2f0f521561bed8470efc0831978f89aab1fb32",
    "5483d693b4501a8ea637ed3076d758905ba13ecb",
)
PORTS = (
    "cd02cb1f0c7631bb329385f51dad581bb3e53821",
    "092bf7520e15a16d6f74db6e339c6bd98d969808",
    "25c221a01d54df1128f9bf9fb07d26f8918bf0d4",
    "699128e4e541237880e6e7ce4b14012986e8c396",
    "1ea20d5219142ec495561e8a3b486708fe27b1f9",
    "a23a93e332990c0521e5882b2946e10b3f41229c",
    "5f0390dfd5d5a43679c8da510845edf1abb89685",
    "45ff0cf7adc1ad438a3a297826196943e4e0f1d7",
    "0a04b03e47bf552cdc005809a33f420ab906d5c1",
)
COLLECTION_REF = "5f55dce00d448310305538795424ad352258ef47"
FIRST = "c654ffacd01e4dcdaf5d93cfeabdaa97087036ec"
INPUT = "cba64d86be96864665b26e109603f021e1141e67"
PRE_TRI = "b32d86fd609be6e625ce6fad4e759f55e600e23d"
TRI = "bb6854aeeb62efd0a5bf084175c170b100bcaa3c"
PRE_SPLIT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
SPLIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
PRE_BSD = "c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2"
BSD = "8b971619b73f23df37c8ef915bd76d656b711943"
CURRENT = chaos.CURRENT
NAMES = ("Clouds", "Clouds Midnight")
IDS = ("clouds", "clouds_midnight")
PLISTS = tuple(n + ".tmTheme" for n in NAMES)
TOOLS = ("tool/tmtheme.js", "tool/Theme.tmpl.css", "tool/theme.tmpl.js")
PORT_FILES = ("README.md", "package.json", "CHANGELOG.md", "index.less",
              "stylesheets/base.less", "stylesheets/syntax-variables.less")
OLD_PATHS = ("lib/ace/theme/clouds.js", "lib/ace/theme/clouds_mignight.js")
JS = tuple("lib/ace/theme/" + n + ".js" for n in IDS)
CSS = tuple("lib/ace/theme/" + n + ".css" for n in IDS)
EXPECTED = [
    (AUTHOR, ORIGINALS[0], ("info.plist", "Themes/" + PLISTS[0])),
    (AUTHOR, ORIGINALS[1], ("README", "info.plist", "Themes/" + PLISTS[0])),
    (AUTHOR, ORIGINALS[2], ("README.markdown", "info.plist", "Themes/" + PLISTS[0])),
    (AUTHOR, ORIGINALS[3], ("README.markdown", "info.plist") + tuple("Themes/" + p for p in PLISTS)),
    *((ATOM, r, PORT_FILES) for r in PORTS),
    (COLLECTION, COLLECTION_REF, PLISTS),
    (ACE, FIRST, ("LICENSE", "src/ace/theme/Clouds.js", "src/ace/theme/CloudsMidnight.js") + TOOLS),
    (ACE, INPUT, ("tool/tmthemes/LICENSE",) + tuple("tool/tmthemes/" + p for p in PLISTS)),
    *((ACE, r, ("LICENSE",) + OLD_PATHS) for r in (PRE_TRI, TRI)),
    (ACE, PRE_SPLIT, JS),
    (ACE, SPLIT, JS + CSS),
    *((ACE, r, ("LICENSE",) + JS + CSS) for r in (PRE_BSD, BSD)),
    (ACE, CURRENT, tuple("tool/tmthemes/" + p for p in PLISTS) + tuple(f"src/theme/{n}-css.js" for n in IDS)),
]


def graph(proof):
    expected = {r: repo for repo, r, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 54:
        raise ValueError("Unexpected Clouds proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for r, repo in expected.items():
        c = proof["commits"][r]
        verify_commit(c)
        if c["sha"] != r or c["repo"] != repo:
            raise ValueError("Unexpected source commit")
        roots[r] = trees[c["tree"]]
        visited.add(c["tree"])
    paths = {(repo, r, p) for repo, r, ps in EXPECTED for p in ps}
    files = proof["files"]
    if len(files) != len(paths) or {(f["repo"], f["ref"], f["path"]) for f in files} != paths:
        raise ValueError("Incomplete witness scope")
    for f in files:
        listing = roots[f["ref"]]
        parts = f["path"].split("/")
        for name in parts[:-1]:
            e = listing[name]
            if e["type"] != "tree":
                raise ValueError("Unexpected directory type")
            listing = trees[e["sha"]]
            visited.add(e["sha"])
        e = listing[parts[-1]]
        if (e["type"], e["mode"], e["sha"]) != ("blob", "100644", f["sha"]):
            raise ValueError("File witness tree mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    for chain, name, email in ((ORIGINALS, "Fred LeBlanc", "fred@fredhq.com"),
                               (PORTS, "Rob Middleton", "rob@middlerob.com")):
        for i, r in enumerate(chain):
            c = proof["commits"][r]
            if c["parents"] != ([chain[i-1]] if i else []) or (c["author"]["name"], c["author"]["email"]) != (name, email):
                raise ValueError("Original or port chain drift")
    for i, r in enumerate(ORIGINALS):
        expected_root = {"info.plist", "Themes"} | ({"README"} if i == 1 else {"README.markdown"} if i >= 2 else set())
        if set(roots[r]) != expected_root or set(trees[roots[r]["Themes"]["sha"]]) != set(PLISTS if i == 3 else PLISTS[:1]):
            raise ValueError("Author rights-file scope drift")
    for r in (INPUT, CURRENT):
        tool = trees[roots[r]["tool"]["sha"]]
        inputs = trees[tool["tmthemes"]["sha"]]
        for p in PLISTS:
            stem = p.rsplit(".", 1)[0].casefold() + "-license"
            if any(k.casefold() == stem or k.casefold().startswith(stem + ".") for k in inputs):
                raise ValueError("Unexpected theme-specific directory license")
    for r in PORTS:
        if set(roots[r]) != {".gitignore", "CHANGELOG.md", "README.md", "clouds.png", "index.less", "package.json", "stylesheets"}:
            raise ValueError("Atom root scope drift")
        if set(trees[roots[r]["stylesheets"]["sha"]]) != {"base.less", "syntax-variables.less"}:
            raise ValueError("Atom stylesheet scope drift")
    # The dates of the mutable issue observation are not Git-object evidence.
    # This check is only against the observed 2014 reply/publication timestamps.
    if not ("2014-09-18T16:31:19Z" < proof["commits"][PORTS[0]]["author"]["date"]
            <= proof["commits"][PORTS[-1]]["author"]["date"] < "2014-09-18T18:49:53Z"):
        raise ValueError("Atom chronology drift")
    for old, new in ((PRE_TRI, TRI), (PRE_SPLIT, SPLIT), (PRE_BSD, BSD)):
        if proof["commits"][new]["parents"] != [old]:
            raise ValueError("Transition parent drift")
    return roots


def color(value):
    if re.fullmatch(r"#[a-fA-F0-9]{6}", value):
        return value
    m = re.fullmatch(r"#([a-fA-F0-9]{2})([a-fA-F0-9]{2})([a-fA-F0-9]{2})(08)", value)
    if not m:
        raise ValueError("Unexpected historical color")
    rgb = [int(x, 16) for x in m.groups()]
    # Only the observed alpha 0x08; JS toPrecision(2) -> "0.031".
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, 0.031)"


def replay(raw, name, converter, css_template, js_template):
    """Independent restricted 2010 converter replay, no execution of upstream JS."""
    if name not in ("Clouds", "CloudsMidnight"):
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


def original_fields(raw):
    rows = plistlib.loads(raw)["settings"]
    return {r.get("scope", "<global>"): r["settings"] for r in rows}


# Explicit role comparisons, not a generic palette overlap or LESS compiler.
ATOM_ROLES = (
    ("<global>", "background", "@syntax-background-color"),
    ("<global>", "foreground", "@syntax-text-color"),
    ("<global>", "caret", "@syntax-cursor-color"),
    ("<global>", "selection", "@syntax-selection-color"),
    ("<global>", "invisibles", "@syntax-invisible-character-color"),
    ("<global>", "lineHighlight", "@syntax-gutter-background-color-selected"),
    ("comment", "foreground", ".comment"),
    ("string", "foreground", ".string"),
    ("constant.numeric", "foreground", ".constant.numeric"),
    ("constant.language", "foreground", ".constant.language"),
    ("variable.language, variable.other", "foreground", ".variable.language"),
    ("keyword, support.constant.property-value, constant.other.color", "foreground", ".keyword"),
    ("keyword.other.unit", "foreground", ".keyword.other.unit"),
    ("keyword.operator", "foreground", ".keyword.operator"),
    ("storage", "foreground", ".storage"),
    ("entity.other.inherited-class", "foreground", ".entity.other.inherited-class"),
    ("entity.name.tag", "foreground", ".entity.name.tag"),
    ("constant.character.entity", "foreground", ".constant.character.entity"),
    ("support.class.js", "foreground", ".support.class.js"),
    ("entity.other.attribute-name", "foreground", ".entity.other.attribute-name"),
    ("meta.selector.css, entity.name.tag.css, entity.other.attribute-name.id.css, entity.other.attribute-name.class.css", "foreground", ".meta.selector.css"),
    ("meta.property-name.css", "foreground", ".meta.property-name.css"),
    ("support.function", "foreground", ".support.function"),
    ("invalid", "background", ".invalid"),
    ("punctuation.section.embedded", "foreground", ".punctuation.section.embedded"),
    ("punctuation.definition.tag", "foreground", ".punctuation.definition.tag"),
    ("constant.other.color.rgb-value.css, support.constant.property-value.css", "foreground", ".constant.other.color.rgb-value.css"),
)


def atom_roles(light, dark, base, variables):
    fields = [original_fields(x) for x in (light, dark)]
    values = dict(re.findall(r"^(@[\w-]+):\s*(#[0-9A-Fa-f]{6});$", variables.decode(), re.M))
    for selectors, value in re.findall(r"^([^{}\n]+)\s*\{\s*(?:color|background-color):\s*(#[0-9A-Fa-f]{6});\s*\}", base.decode(), re.M):
        for selector in selectors.split(","):
            key = selector.strip()
            if key in values:
                raise ValueError("Duplicate Atom role")
            values[key] = value
    report = []
    for scope, field, role in ATOM_ROLES:
        a, b = [m.get(scope, {}).get(field) for m in fields]
        v = values[role]
        report.append({"scope": scope, "field": field, "atom_role": role, "atom": v, "clouds": a, "midnight": b,
                       "matches": [n for n, x in zip(IDS, (a, b)) if v == x]})
    return report


def delivered_literal(raw, theme):
    if theme != "clouds":
        return chaos.delivered_literal(raw, theme)
    pattern = rb"""define\("ace/theme/clouds-css",[^\n]*?n\.exports='((?:\\.|[^'\\])*)'"""
    matches = re.findall(pattern, raw)
    if len(matches) != 1 or set(re.findall(rb"\\.", matches[0])) - {b"\\n"}:
        raise ValueError("Unexpected Clouds delivered CSS literal")
    return matches[0].replace(b"\\n", b"\n")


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

    def source(repo, r, p):
        return data[repo, r, p]

    def ace(r, p):
        return source(ACE, r, p)

    original = [source(AUTHOR, ORIGINALS[-1], "Themes/" + p) for p in PLISTS]
    for r in ORIGINALS:
        info = plistlib.loads(source(AUTHOR, r, "info.plist"))
        if info["contactName"] != "Fred LeBlanc" or info["contactEmailRot13"] != "serq@serqud.pbz":
            raise ValueError("Author bundle attribution drift")
        if source(AUTHOR, r, "Themes/" + PLISTS[0]) != original[0]:
            raise ValueError("Clouds source changed in author history")
    if source(AUTHOR, ORIGINALS[1], "README") != source(AUTHOR, ORIGINALS[2], "README.markdown"):
        raise ValueError("README rename changed content")
    readme = source(AUTHOR, ORIGINALS[-1], "README.markdown")
    if b"Clouds & Clouds Midnight were created by Fred LeBlanc" not in readme or b"http://fredhq.com/projects/clouds" not in readme:
        raise ValueError("Combined source credit drift")
    for p, raw in zip(PLISTS, original):
        if not (raw == source(COLLECTION, COLLECTION_REF, p) == ace(INPUT, "tool/tmthemes/" + p)
                == ace(CURRENT, "tool/tmthemes/" + p)):
            raise ValueError("Input identity mismatch")
        if input_rights_indicators(raw, p, roots[ORIGINALS[-1]])["rights_marker_hits"]:
            raise ValueError("Unexpected original license marker")
    directory_license = ace(INPUT, "tool/tmthemes/LICENSE")
    if b"Permission to copy, use, modify, sell and distribute this" not in directory_license or b"An exception is made" not in directory_license:
        raise ValueError("Historical directory declaration drift")
    if not ace(FIRST, "LICENSE").startswith(b"                   GNU LESSER GENERAL PUBLIC LICENSE"):
        raise ValueError("Historical root license drift")
    first_port = PORTS[0]
    stable_port_files = PORT_FILES[2:]
    versions = []
    for i, r in enumerate(PORTS):
        pkg = json.loads(source(ATOM, r, "package.json"))
        if pkg["license"] != "MIT" or pkg["name"] != ("clouds" if i < 2 else "Clouds"):
            raise ValueError("Atom metadata drift")
        versions.append(pkg["version"])
        if b"[Clouds by Fred LeBlanc](https://github.com/fredleblanc/Clouds/)" not in source(ATOM, r, "README.md"):
            raise ValueError("Atom attribution drift")
        if any(source(ATOM, r, p) != source(ATOM, first_port, p) for p in stable_port_files):
            raise ValueError("Atom style/entry/changelog evolution drift")
    if versions != ["1.0.0", "1.0.1", "1.0.1", "1.0.2", "1.0.3", "1.0.3", "1.0.4", "1.0.4", "1.0.5"]:
        raise ValueError("Atom release history drift")
    roles = atom_roles(*original, source(ATOM, first_port, PORT_FILES[4]), source(ATOM, first_port, PORT_FILES[5]))
    role_counts = {n: sum(n in r["matches"] for r in roles) for n in IDS}
    shared = sum(len(r["matches"]) == 2 for r in roles)
    distinct = {n: sum(r["matches"] == [n] for r in roles) for n in IDS}
    if role_counts != {"clouds": 24, "clouds_midnight": 7} or shared != 7 or distinct != {"clouds": 17, "clouds_midnight": 0}:
        raise ValueError("Atom role census drift")
    theme_report = {}
    for i, (n, original_name, raw) in enumerate(zip(IDS, NAMES, original)):
        name = original_name.replace(" ", "")
        first = ace(FIRST, "src/ace/theme/" + name + ".js")
        carrier, css = replay(raw, name, *(ace(FIRST, p) for p in TOOLS))
        if first != carrier:
            raise ValueError("First carrier replay mismatch: " + n)
        tri, body = historic_header(ace(TRI, OLD_PATHS[i]), chaos.OLD)
        if b"Fabian Jakobs" not in tri or body != ace(PRE_TRI, OLD_PATHS[i]) or ace(PRE_TRI, "LICENSE") != ace(TRI, "LICENSE"):
            raise ValueError("Tri-license source transition drift")
        if split_css_source(ace(PRE_SPLIT, JS[i]).replace(b'var cssText = "', b'exports.cssText = "')) != ace(SPLIT, CSS[i]):
            raise ValueError("CSS split changed")
        if (historic_header(ace(PRE_BSD, JS[i]), chaos.OLD)[1] != historic_header(ace(BSD, JS[i]), chaos.BSD)[1]
                or ace(PRE_BSD, CSS[i]) != ace(BSD, CSS[i]) or ace(PRE_BSD, "LICENSE") != ace(BSD, "LICENSE")):
            raise ValueError("BSD header transition drift")
        current = chaos.current_literal(ace(CURRENT, f"src/theme/{n}-css.js"))
        if current != delivered_literal(vendor(f"theme-{n}.js"), n):
            raise ValueError("Delivered source identity mismatch")
        comp = compare_standard_theme_css(css, current)
        stable = chaos.rows(css) & chaos.rows(current)
        expected_equal = (12, 11)[i]
        if (comp["earlier_rows"], comp["later_rows"], comp["common_rows"], comp["equal_nonempty_blocks"]) != (35, 33, 15, expected_equal):
            raise ValueError("Initial/current retained CSS census drift")
        theme_report[n] = {"first_carrier_sha256": hashlib.sha256(carrier).hexdigest(),
                           "first_carrier_exact": True, "current_css_comparison": comp,
                           "stable_initial_blocks": chaos.row_report(stable)}
    return {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
            "commits_verified": len(proof["commits"]), "trees_verified": len(proof["trees"]), "files": witnesses,
            "unique_bodies_verified": len(bodies), "complete_author_history": len(ORIGINALS), "complete_port_history": len(PORTS),
            "atom_versions": versions, "atom_role_comparisons": roles, "atom_role_counts": role_counts,
            "atom_shared_matches": shared, "atom_distinct_matches": distinct, "themes": theme_report,
            "limitations": ["Original credits and directory declarations do not establish original rights authority.",
                            "Metadata MIT is the Atom port's declaration, not Fred's express grant.",
                            "Role comparisons are bounded, not full LESS or CSS semantics.",
                            "Mutable issue observations are documented separately and are not immutable Git proof."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda name: (ROOT / "hass_configurator/vendor/ace" / name).read_bytes(), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
