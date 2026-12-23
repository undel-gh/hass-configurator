#!/usr/bin/env python3
"""Replay idleFingers original authority, first Ace generation and Railscasts lineage.

Bounded source evidence; no historical code execution or license determination.
"""
import argparse
import codecs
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
    from .audit_external_themes import (
        compare_ordered_theme_scope_rows, compare_standard_theme_css, historic_header,
        idlefingers_input_relation, input_rights_indicators, ordered_theme_scope_rows, split_css_source)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (
        compare_ordered_theme_scope_rows, compare_standard_theme_css, historic_header,
        idlefingers_input_relation, input_rights_indicators, ordered_theme_scope_rows, split_css_source)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-idlefingers-authority.json"
AUTHOR = "idlefingers/idlefingers_textmate_theme"
BUNDLE = "textmate/idlefingers_textmate_theme"
SITE = "ryanb/railscasts"
BATES = "ryanb/textmate-themes"
SWASEY = "bryanjswift/tmthemes"
ACE = "ajaxorg/ace"
COLLECTION = "filmgirl/TextMate-Themes"
ORIGINALS = (
    "3ada1adf0eb45f3e47fe76ef89ac5236f0396a43",
    "094d026fccf9639991ee3f04084da0710852c2f9",
    "2cb6e798486acd547ab08103bb8bee20c95b1cd3",
    "a059734d666c9aa8a5e4c9da6967fabb0762a20b",
)
BUNDLES = (
    "02edd997da292fa6996e341738d311e16474b210",
    "604cf1f2023edc078475c8fcd729479f2719acfe",
    "165408ef68fc4340dab594f6f6124ddd4c12e916",
)
ABOUT_FIRST = "876881c297e8c56c9d6d10a90494a3063e47d5c2"
SITE_PRE_MIT = "f5d8e0863e8ba3aede9433dee0803bf06df3abb5"
SITE_MIT = "8647a7958bb1ccb2c0a6c236595be2f0e02502e5"
SITE_CC = "9685245274e896197c067f21b79d2256e9dc27ce"
SITE_CC_EDIT = "d91f2e0cd51b267c02d608366eb2c6ade01fce60"
ABOUT_PRE_LINK = "05395ba85d1d4baa4295112cb11b74d1635f8eb4"
ABOUT_LINK = "8612a74f9933884f8426d1eba5d8ec9376fd52e6"
BATES_REF = "d0bf68845043230e2e3623fd397b6393822ad03a"
SWASEY_RAIL = "476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e"
SWASEY_PAIR = "9a0aa6afe16768309602ba2ba64f288f8f4963c3"
GTK = "d3fca9392825805223f7a55fedc49ca4e60fb7ad"
FIRST = "242cfb76eb3eb68d3ad8806c98b1e79428eac336"
REFACTOR = "3adeac683d54f6285fbce72d79059ae805b520ce"
PRE_TRI_WITNESS = "fbcb00e129b4c335b8871f9f12ccccd12f2f7c60"
PRE_TRI = "b32d86fd609be6e625ce6fad4e759f55e600e23d"
TRI = "bb6854aeeb62efd0a5bf084175c170b100bcaa3c"
PRE_CORRECT = "6bcb9be1ba3a3abb7c66323e5eae39932b34014a"
CORRECT = "764452278351179b8c6c36666eb59814b72c9786"
PRE_SPLIT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
SPLIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
PRE_BSD = "c0b23a78b559c7fe1d286851c3f46b3ded5a9fb2"
BSD = "8b971619b73f23df37c8ef915bd76d656b711943"
CURRENT = chaos.CURRENT
INPUT = "idleFingers.tmTheme"
ABOUT = "app/views/info/about.html.erb"
FIRST_JS = "src/ace/theme/IdleFingers.js"
JS = "lib/ace/theme/idle_fingers.js"
CSS = "lib/ace/theme/idle_fingers.css"
TOOLS = ("tool/tmtheme.js", "tool/Theme.tmpl.css", "tool/theme.tmpl.js")
THEMES = ("idle_fingers", "merbivore", "merbivore_soft", "chaos")
EXPECTED = [
    (AUTHOR, ORIGINALS[0], ("README",)),
    *((AUTHOR, ref, ("README", INPUT)) for ref in ORIGINALS[1:]),
    *((BUNDLE, ref, ("README", "Themes/" + INPUT, "info.plist")) for ref in BUNDLES),
    *((SITE, ref, ("LICENSE", ABOUT)) for ref in
      (ABOUT_FIRST, SITE_PRE_MIT, SITE_MIT, ABOUT_PRE_LINK, ABOUT_LINK)),
    *((SITE, ref, (ABOUT,)) for ref in (SITE_CC, SITE_CC_EDIT)),
    (BATES, BATES_REF, ("LICENSE", "README", "railscasts.tmTheme")),
    ("mig/gedit-themes", GTK, ("railscasts.xml",)),
    (SWASEY, SWASEY_RAIL, ("Railscasts.tmTheme",)),
    (SWASEY, SWASEY_PAIR, ("Railscasts.tmTheme", "Merbivore.tmTheme", "Merbivore Soft.tmTheme")),
    (COLLECTION, "5f55dce00d448310305538795424ad352258ef47", (INPUT,)),
    (ACE, FIRST, ("LICENSE", FIRST_JS, "tool/tmthemes/" + INPUT) + TOOLS),
    *((ACE, ref, (JS,)) for ref in (REFACTOR, PRE_TRI_WITNESS, PRE_CORRECT, CORRECT, PRE_SPLIT)),
    *((ACE, ref, ("LICENSE", JS)) for ref in (PRE_TRI, TRI)),
    (ACE, SPLIT, (JS, CSS)),
    *((ACE, ref, ("LICENSE", JS, CSS)) for ref in (PRE_BSD, BSD)),
    (ACE, CURRENT, ("tool/tmthemes/" + INPUT,) + tuple(f"src/theme/{n}-css.js" for n in THEMES)),
]


def graph(proof):
    expected_commits = {ref: repo for repo, ref, _ in EXPECTED}
    if (proof["schema"] != 1 or set(proof["commits"]) != set(expected_commits)
            or len(proof["trees"]) != 88):
        raise ValueError("Unexpected idleFingers proof scope")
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
    chain = ORIGINALS + BUNDLES
    for i, ref in enumerate(chain):
        c = proof["commits"][ref]
        if c["parents"] != ([chain[i-1]] if i else []):
            raise ValueError("Original/bundle history mismatch")
        if i < len(ORIGINALS):
            if (c["author"]["name"] not in ("Damien", "Damien Timewell")
                    or not c["author"]["email"].endswith("@fluidsyntax.com")):
                raise ValueError("Original author identity mismatch")
            if set(roots[ref]) != ({"README", INPUT} if i else {"README"}):
                raise ValueError("Unexpected author root rights-file candidate")
        else:
            if (set(roots[ref]) != {"README", "Themes", "info.plist"}
                    or set(trees[roots[ref]["Themes"]["sha"]]) != {INPUT}):
                raise ValueError("Unexpected bundle rights-file candidate")
    for before, after in ((SITE_PRE_MIT, SITE_MIT), (SITE_CC, SITE_CC_EDIT),
                          (ABOUT_PRE_LINK, ABOUT_LINK), (PRE_TRI, TRI),
                          (PRE_CORRECT, CORRECT), (PRE_SPLIT, SPLIT), (PRE_BSD, BSD)):
        if proof["commits"][after]["parents"] != [before]:
            raise ValueError("Direct parent mismatch")
    return roots


def color(value):
    if re.fullmatch(r"#[a-fA-F0-9]{6}", value):
        return value
    m = re.fullmatch(r"#([a-fA-F0-9]{2})([a-fA-F0-9]{2})([a-fA-F0-9]{2})([a-fA-F0-9]{2})", value)
    if not m:
        raise ValueError("Unexpected original color encoding")
    rgb = [int(x, 16) for x in m.groups()]
    # Only the observed alpha is within this bounded replay; do not pretend
    # Python's formatting implements all JS toPrecision edge cases.
    if rgb[3] != 224:
        raise ValueError("Unexpected alpha outside original replay scope")
    return f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, {rgb[3] / 255:.2g})"


def replay_first_carrier(raw, converter, css_template, js_template):
    """Independent equivalent of the inspected 2010 converter, not JS eval."""
    mapping_raw = converter.split(b"var supportedScopes = {", 1)[1].split(b"};", 1)[0]
    pairs = re.findall(rb'"([^"]+)": "([^"]+)"', mapping_raw)
    if len(pairs) != 18 or len(dict(pairs)) != len(pairs):
        raise ValueError("Unexpected historical supported-scope mapping")
    mapping = {k.decode(): v.decode() for k, v in pairs}
    settings = plistlib.loads(raw)["settings"]
    g = settings[0]["settings"]
    styles = {"printMargin": "#e8e8e8", "background": color(g["background"]),
              "foreground": color(g["foreground"]), "overwrite": color(g["caret"]),
              "gutter": "#e8e8e8", "selection": color(g["selection"]), "step": "rgb(198, 219, 174)",
              "bracket": color(g["invisibles"]), "active_line": color(g["lineHighlight"]),
              "cursor": color(g["caret"]), "invisible": "color: " + color(g["invisibles"]) + ";",
              "cssClass": "ace-idle-fingers"}
    for row in settings[1:]:
        data = row["settings"]
        declarations = []
        for mark, val in (("underline", "text-decoration:underline;"), ("italic", "font-style:italic;")):
            if mark in data.get("fontStyle", ""):
                declarations.append(val)
        for field, css in (("foreground", "color"), ("background", "background-color")):
            if data.get(field):
                declarations.append(css + ":" + color(data[field]) + ";")
        for scope in re.split(r"\s*[|,]\s*", row["scope"]):
            if scope in mapping:
                styles[mapping[scope]] = "\n".join(declarations)
    template = css_template.decode()
    literal = re.sub(r"%(.+?)%", lambda m: styles.get(m[1], ""), template)
    if "\\" in literal:
        raise ValueError("Unexpected original template backslash")
    carrier = {"name": "IdleFingers", "cssClass": styles["cssClass"],
               "css": '"' + literal.replace('"', '\\"').replace("\n", "\\\n") + '"'}
    result = re.sub(r"%(.+?)%", lambda m: carrier[m[1]], js_template.decode()).encode()
    return result, literal.encode()


def field_map(raw):
    return {key[0]: entry["settings"] for key, entry in ordered_theme_scope_rows(raw).items()}


def original_roles(raw, css, stable):
    """Explicit field-to-declaration matches, not ownership or cascade equivalence."""
    # The first nine blocks are byte-normalized matches from initial CSS to current.
    mappings = [
        (".ace-marker-layer .ace-selection", "<global>", "selection", "#5a647ee0", "background:rgba(90,100,126,0.88)", True),
        (".ace-marker-layer .ace-bracket", "<global>", "invisibles", "#404040", "border:1px solid #404040", True),
        (".ace-marker-layer .ace-active-line", "<global>", "lineHighlight", "#353637", "background:#353637", True),
        (".ace-invisible", "<global>", "invisibles", "#404040", "color:#404040", True),
        (".ace-keyword", "keyword", "foreground", "#cc7833", "color:#CC7833", True),
        (".ace-constant", "constant, support.constant", "foreground", "#6c99bb", "color:#6C99BB", True),
        (".ace-invalid", "invalid", "foreground", "#ffffff", "color:#FFFFFF", True),
        (".ace-invalid", "invalid", "background", "#ff0000", "background-color:#FF0000", True),
        (".ace-string", "string", "foreground", "#a5c261", "color:#A5C261", True),
        (".ace-comment", "comment", "fontStyle", "italic", "font-style:italic", True),
        (".ace-comment", "comment", "foreground", "#bc9458", "color:#BC9458", True),
        ("", "<global>", "background", "#323232", "background-color:#323232", False),
        ("", "<global>", "foreground", "#ffffff", "color:#FFFFFF", False),
        (".ace-cursor", "<global>", "caret", "#91ff00", "color:#91FF00", False),
        (".ace-gutter-active-line", "<global>", "lineHighlight", "#353637", "background-color:#353637", False),
        (".ace-support.ace-constant", "constant, support.constant", "foreground", "#6c99bb", "color:#6C99BB", False),
        (".ace-support.ace-function", "support.function", "foreground", "#b83426", "color:#B83426", False),
        (".ace-variable.ace-parameter", "variable.parameter", "fontStyle", "italic", "font-style:italic", False),
        (".ace-string.ace-regexp", "string.regexp", "foreground", "#cccc33", "color:#CCCC33", False),
        (".ace-meta.ace-tag", "meta.tag, declaration.tag, meta.doctype", "foreground", "#ffe5bb", "color:#FFE5BB", False),
        (".ace-entity.ace-name", "entity.name", "foreground", "#ffc66d", "color:#FFC66D", False),
    ]
    plist = field_map(raw)
    current = chaos.rows(css)
    report = []
    for sel, scope, field, value, decl, inherited in mappings:
        selector = (".ace-theme" + (" " + sel if sel else "")).encode()
        matches = [(s, v) for s, v in current if s == selector and decl.encode() in v.split(b";")]
        if (len(matches) != 1 or current[matches[0]] != 1 or plist[scope][field] != value
                or (matches[0] in stable) != inherited):
            raise ValueError("Original idleFingers role correspondence drift")
        report.append({"selector": selector.decode(), "scope": scope, "field": field, "value": value,
                       "declaration": decl, "exact_initial_block_retained": inherited})
    return report


def linked_roles(plists, css):
    """Four common original roles, one not surviving across current descendants."""
    mappings = (
        ("<global>", "invisibles", "#404040", ".ace-invisible", "color:#404040"),
        ("invalid", "foreground", "#ffffff", ".ace-invalid", "color:#FFFFFF"),
        ("comment", "fontStyle", "italic", ".ace-comment", "font-style:italic"),
        ("<global>", "selection", "#5a647ee0", ".ace-marker-layer .ace-selection", "background:rgba(90,100,126,0.88)"),
    )
    report = []
    for scope, field, value, sel, declaration in mappings:
        original = [n for n, body in plists.items() if field_map(body).get(scope, {}).get(field) == value]
        retained = [n for n, body in css.items() if any(
            s == (".ace-theme " + sel).encode() and declaration.encode() in v.split(b";")
            for s, v in chaos.rows(body))]
        if field == "selection":
            if original != ["idle_fingers", "bates", "swasey_railscasts", "merbivore"] or retained != ["idle_fingers"]:
                raise ValueError("Selection lineage drift")
        elif original != list(plists) or retained != list(css):
            raise ValueError("Linked role lineage drift")
        report.append({"scope": scope, "field": field, "value": value, "original_matches": original,
                       "current_css_matches": retained, "declaration": declaration})
    return report


def analyze(proof, fetch, vendor, checkout):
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

    readme = source(AUTHOR, ORIGINALS[0], "README")
    if readme != b"Theme for Textmate. Install in ~/Library/Application Support/TextMate/Themes/":
        raise ValueError("Unexpected original README")
    for repo, chain in ((AUTHOR, ORIGINALS), (BUNDLE, BUNDLES)):
        if any(source(repo, ref, "README") != readme for ref in chain):
            raise ValueError("Original README changed")
    june, july, later = [source(AUTHOR, ref, INPUT) for ref in ORIGINALS[1:]]
    indicators = [input_rights_indicators(body, INPUT, roots[ref]) for ref, body in zip(ORIGINALS[1:], (june, july, later))]
    if any(v["rights_marker_hits"] or v["companion_candidates"] for v in indicators):
        raise ValueError("Unexpected original rights indicator")
    before = plistlib.loads(later)
    before["semanticClass"] = "theme.dark.idlefingers"
    if (source(BUNDLE, BUNDLES[0], "Themes/" + INPUT) != later
            or source(BUNDLE, BUNDLES[1], "Themes/" + INPUT) != later
            or plistlib.loads(source(BUNDLE, BUNDLES[2], "Themes/" + INPUT)) != before):
        raise ValueError("TextMate bundle source relation changed")
    for ref in BUNDLES:
        info = plistlib.loads(source(BUNDLE, ref, "info.plist"))
        if (info["contactName"] != "Damien Timewell"
                or not codecs.decode(info["contactEmailRot13"], "rot_13").endswith("@fluidsyntax.com")
                or "http://railscasts.com/" not in info["description"]):
            raise ValueError("Bundle attribution/link drift")
    late = compare_ordered_theme_scope_rows(july, later)
    if (len(late["common_rows"]), len(late["equal_settings"]), late["common_order_equal"]) != (31, 28, True):
        raise ValueError("Later author change census drift")
    imported = ace(FIRST, "tool/tmthemes/" + INPUT)
    if imported != source(COLLECTION, "5f55dce00d448310305538795424ad352258ef47", INPUT):
        raise ValueError("First Ace collection identity changed")
    relation = idlefingers_input_relation(june, july, imported, ace(CURRENT, "tool/tmthemes/" + INPUT))
    forum = b"http://railsforum.com/viewtopic.php?pid=4378#p4378"
    blog = b"http://fluidsyntax.com/blog/articles/idlefingers-textmate-theme"
    download = b"http://media.railscasts.com/resources/textmate_theme.zip"
    for ref in (ABOUT_FIRST, SITE_PRE_MIT, SITE_MIT, SITE_CC, SITE_CC_EDIT, ABOUT_PRE_LINK, ABOUT_LINK):
        page = source(SITE, ref, ABOUT)
        if (b"based off of the theme by" not in page or download not in page
                or (blog if ref == ABOUT_LINK else forum) not in page):
            raise ValueError("Historical first-person theme source pointer drift")
    if source(SITE, ABOUT_PRE_LINK, ABOUT).replace(forum, blog) != source(SITE, ABOUT_LINK, ABOUT):
        raise ValueError("About link change not exact")
    if (source(SITE, ABOUT_FIRST, "LICENSE") != source(SITE, SITE_PRE_MIT, "LICENSE")
            or source(SITE, SITE_MIT, ABOUT) != source(SITE, SITE_PRE_MIT, ABOUT)
            or source(SITE, SITE_MIT, "LICENSE") != source(SITE, ABOUT_PRE_LINK, "LICENSE")
            or source(SITE, SITE_MIT, "LICENSE") != source(SITE, ABOUT_LINK, "LICENSE")
            or b"intended for educational use" not in source(SITE, SITE_PRE_MIT, "LICENSE")
            or b"Permission is hereby granted" not in source(SITE, SITE_MIT, "LICENSE")):
        raise ValueError("Site license context drift")
    for ref in (SITE_CC, SITE_CC_EDIT, ABOUT_LINK):
        page = source(SITE, ref, ABOUT)
        if b"All Railscasts episodes are under" not in page or b"by-nc-nd/3.0/us/" not in page:
            raise ValueError("CC episode-specific scope drift")
    bates_lic = source(BATES, BATES_REF, "LICENSE")
    if hashlib.sha256(bates_lic).hexdigest() != "88ace283fc2c29172e5d2b49b35a91e2194588cb0a0f7a6c985a9640896004bc":
        raise ValueError("Bates scoped MIT witness drift")
    gtk = source("mig/gedit-themes", GTK, "railscasts.xml")
    if b"A clone of the RailsCasts TextMate theme by Ryan Bates" not in gtk or b"GNU Library General Public" not in gtk:
        raise ValueError("Early Swasey GTK clone context drift")
    sibling = source(SWASEY, SWASEY_RAIL, "Railscasts.tmTheme")
    if sibling != source(SWASEY, SWASEY_PAIR, "Railscasts.tmTheme"):
        raise ValueError("Swasey sibling identity drift")
    plists = {"idle_fingers": july, "bates": source(BATES, BATES_REF, "railscasts.tmTheme"),
              "swasey_railscasts": sibling, "merbivore": source(SWASEY, SWASEY_PAIR, "Merbivore.tmTheme"),
              "merbivore_soft": source(SWASEY, SWASEY_PAIR, "Merbivore Soft.tmTheme")}
    comparisons = {}
    for i, (label, original) in enumerate((("june", june), ("july", july))):
        for name in list(plists)[1:]:
            comp = compare_ordered_theme_scope_rows(original, plists[name])
            rail = name in ("bates", "swasey_railscasts")
            expected = (8-i if rail else 10-i, 5-i, 1 if rail else 0, rail)
            actual = (len(comp["common_rows"]), len(comp["equal_names"]),
                      len(comp["equal_settings"]), comp["common_order_equal"])
            if actual != expected or (rail and comp["equal_settings"] != [{"scope": "comment", "occurrence": 1}]):
                raise ValueError("Original Railscasts scope comparison drift")
            comparisons[label + ":" + name] = comp
    # Separate explicit semantic scope aliases; do not count as exact scope rows.
    aliases = []
    for src, dst, value in (("keyword", "keyword, storage", "#cc7833"),
                             ("entity.name", "entity.name.function, keyword.other.name-of-parameter.objc", "#ffc66d")):
        if field_map(july)[src]["foreground"] != value or any(
                field_map(plists[n])[dst]["foreground"] != value for n in ("bates", "swasey_railscasts")):
            raise ValueError("Historical role alias drift")
        aliases.append({"idle_scope": src, "railscasts_scope": dst, "foreground": value})
    first = ace(FIRST, FIRST_JS)
    emitted, css_first = replay_first_carrier(imported, *(ace(FIRST, p) for p in TOOLS))
    if emitted != first:
        raise ValueError("Exact first Ace carrier generation mismatch")
    june_emitted, _ = replay_first_carrier(june, *(ace(FIRST, p) for p in TOOLS))
    if june_emitted != first:
        raise ValueError("June/July converter-equivalent control drift")
    if not ace(FIRST, "LICENSE").startswith(
            b"                   GNU LESSER GENERAL PUBLIC LICENSE\n                       Version 3, 29 June 2007"):
        raise ValueError("First Ace root license drift")
    tri, body = historic_header(ace(TRI, JS), chaos.OLD)
    if (b"Fabian Jakobs" not in tri or body != ace(PRE_TRI, JS) or body != ace(PRE_TRI_WITNESS, JS)
            or ace(PRE_TRI, "LICENSE") != ace(TRI, "LICENSE")):
        raise ValueError("First tri-license header transition drift")
    h1, b1 = historic_header(ace(PRE_CORRECT, JS), chaos.OLD)
    h2, b2 = historic_header(ace(CORRECT, JS), chaos.OLD)
    if h1.replace(b"Ajax.org Services B.V.", b"Ajax.org B.V.") != h2 or b1 != b2:
        raise ValueError("Header correction changed source body")
    if split_css_source(ace(PRE_SPLIT, JS).replace(b'var cssText = "', b'exports.cssText = "')) != ace(SPLIT, CSS):
        raise ValueError("CSS split changed")
    if (historic_header(ace(PRE_BSD, JS), chaos.OLD)[1] != historic_header(ace(BSD, JS), chaos.BSD)[1]
            or ace(PRE_BSD, CSS) != ace(BSD, CSS) or ace(PRE_BSD, "LICENSE") != ace(BSD, "LICENSE")):
        raise ValueError("BSD header change altered source body/CSS")
    current = {}
    for name in THEMES:
        current[name] = chaos.current_literal(ace(CURRENT, f"src/theme/{name}-css.js"))
        if current[name] != chaos.delivered_literal(vendor(f"theme-{name}.js"), name):
            raise ValueError("Delivered source identity mismatch: " + name)
    comparison = compare_standard_theme_css(css_first, current["idle_fingers"])
    stable = chaos.rows(css_first) & chaos.rows(current["idle_fingers"])
    if (comparison["earlier_rows"], comparison["later_rows"], comparison["equal_nonempty_blocks"]) != (33, 31, 9):
        raise ValueError("Initial/current retained CSS census drift")
    roles = original_roles(july, current["idle_fingers"], stable)
    link = linked_roles(plists, current)
    return {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
            "commits_verified": len(proof["commits"]), "trees_verified": len(proof["trees"]),
            "files": witnesses, "author_and_bundle_history": len(ORIGINALS + BUNDLES),
            "author_rights_indicators": indicators, "original_input_relation": relation,
            "later_author_changes": late, "historical_railscasts_comparisons": comparisons,
            "specific_semantic_aliases": aliases,
            "about_link_change_exact": True, "site_mit_separate_from_theme": True,
            "first_carrier_exact": True, "first_carrier_sha256": hashlib.sha256(first).hexdigest(),
            "june_july_converter_equivalent": True, "header_transitions": "verified",
            "initial_current_css_comparison": comparison, "stable_initial_blocks": chaos.row_report(stable),
            "original_idlefingers_roles": roles, "linked_roles": link,
            "limitations": ["Original author, later bundle credits and contributor headers are not grants.",
                            "Bates' site license and episode-specific CC terms do not establish original theme rights.",
                            "Exact role and source relations do not decide protectability or prove all intermediate edits.",
                            "Unrecovered RailsForum/FluidSyntax material and individual downstream authority remain open."]}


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
