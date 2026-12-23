#!/usr/bin/env python3
"""Replay Katzenmilch historical source and contribution evidence (not clearance)."""
import argparse
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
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
    from .audit_external_themes import compare_standard_theme_css, compare_theme_scope_rows, input_rights_indicators
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import compare_standard_theme_css, compare_theme_scope_rows, input_rights_indicators
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-katzenmilch-authority.json"
AUTHOR = "eibbors/Bubububububad"
COAL = "baskerville/Coal-Graal.tmTheme"
ACE = "ajaxorg/ace"
COLLECTION = "filmgirl/TextMate-Themes"
ORIGINALS = (
    "80cf31662aa83f1f0da55a67214ee071a667a75c",
    "f8ad2cf7d49c7eda1f7ee1505932dd5a38c739c6",
    "83b4afc606155d0f64ac78903fc45917a8842865",
    "e65c7e2a5454c554abe0f9fc3f597ff450e3c734",
    "9eaa8a2459c8a90658f9640193b7a22d936b862a",
    "e1c56ff65e0aa8de00f0a1ba02132c38d9b3ba85",
    "20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75",
)
COALS = (
    "eb1625098f944f6e119b7b81be93ea9b2b2199bc",
    "4acaa1b729b83badadb74111bbf1af1d3d9a53cc",
    "b75f0a772d3f3e89943abda186dfa0ed115161ca",
    "c0b902279c2936d2b2f7d02750d7b54a9ba36fe4",
    "bc291b864db15e1acd749920abf9bcab2137c482",
    "33d4a4f43745fb6acad755b172bfd8c7388e3e6a",
)
PRE = "29e183839444ccda3e1c7fa627943d8912220c72"
FIRST = "4d88770435f1700b8de66630d97fef8b3d82b890"
PR1702_HEAD = "c563f15e93e5a30533f0ef54504649d30b59f034"
PRE_INPUT = "14fc8adac2faeb342a1c45e0abb0a14918329994"
INPUT = "ab6aa3be5c59b2202a737f90b78c488b419a241d"
PR2175_HEAD = "6814187c510d43833993d1b23b83de94993d32f3"
PR2175_MERGE = "58a5afacbe1d46eb9ce2ea7eb4855911255cab8a"
CLEANUP = "6d3de383c09b7cf59bfd523908ac28a0d10d9473"
RENAME = "1fd13f5466bb6543971d4887148d73ab245dfe8c"
DISTRIBUTE = "bd8581c77249fc5a35fb3726b6c7b9ad5a4eb3c9"
GUIDE_PARENT = "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612"
GUIDE = "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a"
SIGNED = "e14902e0c2b281346d062d6a5c84d05bd3590fe3"
CURRENT = chaos.CURRENT
CAT = "Katzenmilch.tmTheme"
BUB = "Bubububububad.tmTheme"
COAL_THEME = "Coal Graal.tmTheme"
GPL = "gpl.txt"
CSS = "lib/ace/theme/katzenmilch.css"
JS = "lib/ace/theme/katzenmilch.js"
NEW_CSS = "src/theme/katzenmilch.css.js"
CURRENT_CSS = "src/theme/katzenmilch-css.js"
DIR = "tool/tmthemes/"
TPL = "tool/theme.tmpl.css"
TPL_JS = "tool/theme.tmpl.js"
CONVERTER = "tool/tmtheme.js"
COLLECTION_REF = "5f55dce00d448310305538795424ad352258ef47"
MONOKAI_2010 = "cba64d86be96864665b26e109603f021e1141e67"
BASE_FILES = (".gitattributes", ".gitignore", "README.md", BUB)
ALL_AUTHOR_FILES = BASE_FILES + ("Boneyfied.tmTheme", CAT, "Bone-a-kite.tmTheme", "Resesif Boned.tmTheme")
EXPECTED = [
    (AUTHOR, ORIGINALS[0], BASE_FILES),
    *((AUTHOR, r, BASE_FILES + ("Boneyfied.tmTheme",)) for r in ORIGINALS[1:4]),
    *((AUTHOR, r, ALL_AUTHOR_FILES) for r in ORIGINALS[4:]),
    (COAL, COALS[0], ("README.mdown",)),
    *((COAL, r, ("README.mdown", COAL_THEME, GPL)) for r in COALS[1:]),
    (COLLECTION, COLLECTION_REF, ("Text Ex Machina.tmTheme",)),
    (ACE, MONOKAI_2010, (DIR + "Monokai.tmTheme",)),
    (ACE, PRE, ("LICENSE", "CONTRIBUTING.md", DIR + "LICENSE", CONVERTER, TPL, TPL_JS, "lib/ace/theme/monokai.css")),
    (ACE, FIRST, ("LICENSE", "CONTRIBUTING.md", DIR + "LICENSE", CONVERTER, TPL, TPL_JS, CSS, JS, DIR + "Monokai.tmTheme")),
    (ACE, PR1702_HEAD, (CSS, JS, DIR + "LICENSE")),
    (ACE, PRE_INPUT, (DIR + "LICENSE", CONVERTER, "tool/templates/theme.css", CSS)),
    (ACE, INPUT, ("LICENSE", "CONTRIBUTING.md", DIR + "LICENSE", DIR + CAT, CONVERTER, "tool/templates/theme.css", CSS)),
    *((ACE, r, (DIR + CAT, CSS)) for r in (PR2175_HEAD, PR2175_MERGE)),
    *((ACE, r, (CSS,)) for r in ("0abd9ec30e4bc6225cb01b62e34cc5ba1fd23b1f", "c5602489f48071ca59ca90c60d2606fcc267db35", CLEANUP)),
    (ACE, RENAME, ("lib/ace/theme/katzenmilch.css.js",)),
    *((ACE, r, (NEW_CSS,)) for r in (DISTRIBUTE, GUIDE_PARENT, GUIDE)),
    *((ACE, r, (CURRENT_CSS, DIR + CAT)) for r in (SIGNED, CURRENT)),
]


def verify_signed(c):
    """Reconstruct signed Git object ID; does not validate PGP identity/signature."""
    if c["sha"] != SIGNED:
        raise ValueError("Unexpected signed object")
    header, message = c["signed_payload"].split("\n\n", 1)
    if message != c["message"]:
        raise ValueError("Signed message mismatch")
    lines = ["tree " + c["tree"]] + ["parent " + p for p in c["parents"]]
    for actor, offset in (("author", "+0400"), ("committer", "+0200")):
        a = c[actor]
        epoch = int(datetime.fromisoformat(a["date"].replace("Z", "+00:00")).timestamp())
        lines.append(f"{actor} {a['name']} <{a['email']}> {epoch} {offset}")
    if "\n".join(lines) != header:
        raise ValueError("Signed payload metadata mismatch")
    sig = c["signature"]
    if not sig.startswith("-----BEGIN PGP SIGNATURE-----\n") or not sig.endswith("-----END PGP SIGNATURE-----\n"):
        raise ValueError("Signed framing mismatch")
    raw = (header + "\ngpgsig " + sig.replace("\n", "\n ") + "\n\n" + message).encode()
    if hashlib.sha1(b"commit " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != c["sha"]:
        raise ValueError("Signed commit object digest mismatch")


def graph(proof):
    expected = {r: repo for repo, r, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 85:
        raise ValueError("Unexpected Katzenmilch proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for r, repo in expected.items():
        c = proof["commits"][r]
        (verify_signed if r == SIGNED else verify_commit)(c)
        if c["sha"] != r or c["repo"] != repo:
            raise ValueError("Unexpected source commit")
        roots[r] = trees[c["tree"]]
        visited.add(c["tree"])

    def directory(r, path):
        d = roots[r]
        for name in path.split("/"):
            entry = d[name]
            if entry["type"] != "tree":
                raise ValueError("Unexpected tree type")
            visited.add(entry["sha"])
            d = trees[entry["sha"]]
        return d

    paths = {(repo, r, p) for repo, r, ps in EXPECTED for p in ps}
    files = proof["files"]
    if len(files) != len(paths) or {(f["repo"], f["ref"], f["path"]) for f in files} != paths:
        raise ValueError("Incomplete witness scope")
    for f in files:
        parent, _, name = f["path"].rpartition("/")
        listing = directory(f["ref"], parent) if parent else roots[f["ref"]]
        entry = listing[name]
        if (entry["type"], entry["mode"], entry["sha"]) != ("blob", "100755" if f["path"] == CONVERTER else "100644", f["sha"]):
            raise ValueError("File witness tree mismatch")
    for chain, name in ((ORIGINALS, "Eibbor Srednuas"), (COALS, "Bastien Dejean")):
        for i, r in enumerate(chain):
            c = proof["commits"][r]
            if c["parents"] != ([chain[i-1]] if i else []) or c["author"]["name"] != name:
                raise ValueError("Original history chain drift")
    for i, r in enumerate(ORIGINALS):
        root = set(BASE_FILES if i == 0 else BASE_FILES + ("Boneyfied.tmTheme",) if i < 4 else ALL_AUTHOR_FILES)
        if i < 5:
            root.add("images")
            if set(directory(r, "images")) != {"screen_boneyfied.png", "screen_bububad.png"}:
                raise ValueError("Unexpected author image directory scope")
        if set(roots[r]) != root:
            raise ValueError("Unexpected Eibbor rights-file scope")
    for i, r in enumerate(COALS):
        if set(roots[r]) != ({"README.mdown"} if i == 0 else {"README.mdown", COAL_THEME, GPL}):
            raise ValueError("Coal Graal rights-file scope drift")
    for r in (PRE, FIRST, PR1702_HEAD, PRE_INPUT):
        if CAT in directory(r, "tool/tmthemes"):
            raise ValueError("Unexpected historical input before documented addition")
    if {"katzenmilch.css", "katzenmilch.js"} & set(directory(PRE, "lib/ace/theme")):
        raise ValueError("Unexpected historical first carrier")
    for r in (INPUT, CURRENT):
        d = directory(r, "tool/tmthemes")
        if any(n.lower().startswith("katzenmilch-license") for n in d):
            raise ValueError("Unexpected adjacent input license")
    for before, after in ((PRE, FIRST), (FIRST, PR1702_HEAD), (PRE_INPUT, INPUT), (GUIDE_PARENT, GUIDE)):
        if proof["commits"][after]["parents"] != [before]:
            raise ValueError("Direct parent mismatch")
    if proof["commits"][PR2175_MERGE]["parents"][-1] != PR2175_HEAD:
        raise ValueError("PR #2175 merge parent mismatch")
    if visited != trees.keys():
        raise ValueError("Unused tree witness")
    return roots


def color(value):
    """2013 converter subset, fixed-point JS toPrecision(2) for 8-bit alpha."""
    if re.fullmatch(r"#[a-fA-F0-9]{6}", value):
        return value
    m = re.fullmatch(r"#([a-fA-F0-9]{2})([a-fA-F0-9]{2})([a-fA-F0-9]{2})([a-fA-F0-9]{2})", value)
    if not m:
        raise ValueError("Unexpected historical color")
    r, g, b, a = (int(x, 16) for x in m.groups())
    if a == 0:
        alpha = "0.0"
    else:
        d = Decimal.from_float(a / 255)
        alpha = format(d.quantize(Decimal(1).scaleb(d.adjusted()-1), rounding=ROUND_HALF_UP), "f")
    return f"rgba({r}, {g}, {b}, {alpha})"


def roles(raw):
    return {row.get("scope", "<global>"): row["settings"] for row in plistlib.loads(raw)["settings"]}


def rgb_relation(source, target):
    """Same exact scope; same color field or foreground-to-background, no global cross-role search."""
    a, b = roles(source), roles(target)
    result = []
    for scope, fields in a.items():
        if scope not in b:
            continue
        for field in ("background", "foreground", "caret", "invisibles", "lineHighlight", "selection"):
            v = fields.get(field)
            if not isinstance(v, str) or not re.fullmatch(r"#[0-9a-fA-F]{6,8}", v):
                continue
            for other in (("foreground", "background") if field == "foreground" and scope != "<global>" else (field,)):
                u = b[scope].get(other)
                if isinstance(u, str) and re.fullmatch(r"#[0-9a-fA-F]{6,8}", u) and u[:7].lower() == v[:7].lower():
                    result.append({"scope": scope, "source_field": field, "target_field": other,
                                   "source": v, "target": u, "exact_color": v.lower() == u.lower()})
    return result


def converter_replay(raw, converter, template, wrapper):
    """Replay new-file branch only; not old-rule normalization or CSS execution."""
    pairs = re.findall(rb'"([^"]+)"\s*:\s*"([^"]+)"', converter.split(b"var supportedScopes = {", 1)[1].split(b"};", 1)[0])
    mapping = {k.decode(): v.decode() for k, v in pairs}
    if len(mapping) != len(pairs) or len(mapping) != 53:
        raise ValueError("Unexpected converter scope mapping")
    data = plistlib.loads(raw)
    g = data["settings"][0]["settings"]
    styles = {"printMargin": "#e8e8e8", "background": color(g["background"]), "foreground": color(g["foreground"]),
              "gutter": "#e8e8e8", "selection": color(g["selection"]), "step": "rgb(198, 219, 174)",
              "bracket": color(g["invisibles"]), "active_line": color(g["lineHighlight"]),
              "cursor": color(g["caret"]), "invisible": "color: " + color(g["invisibles"]) + ";",
              "cssClass": "ace-katzenmilch", "uuid": data.get("uuid", "")}
    for row in data["settings"][1:]:
        vals = row["settings"]
        v = [decl for mark, decl in (("underline", "text-decoration:underline;"), ("italic", "font-style:italic;"))
             if mark in vals.get("fontStyle", "")]
        for f, prop in (("foreground", "color"), ("background", "background-color")):
            if vals.get(f):
                v.append(prop + ":" + color(vals[f]) + ";")
        for scope in re.split(r"\s*[|,]\s*", row.get("scope", "")):
            if scope in mapping:
                styles[mapping[scope]] = "\n".join(v)
    for k, fallback in (("keyword", "meta"), ("support.type", "storage.type"), ("variable", "entity.name.function")):
        if not styles.get(k):
            styles[k] = styles.get(fallback, "")
    fold = styles.get("entity.name.function") or styles.get("keyword")
    if fold:
        styles["fold"] = re.search(r":([^;]+)", fold)[1]
    styles["selected_word_highlight"] = "border: 1px solid " + styles["selection"] + ";"
    css = re.sub(r"%(.+?)%", lambda m: styles.get(m[1], ""), template.decode())
    css = re.sub(r"[^{}]+{\s*}", "", css)
    for k in mapping:
        if styles.get(k):
            css += ".ace-katzenmilch " + re.sub(r"^|\.", ".ace_", k) + "{" + styles[k] + "}"
    if g["background"] != "#f3f2f3":
        raise ValueError("Unexpected historical light background")
    js = re.sub(r"%(.+?)%", lambda m: {"name": "katzenmilch", "cssClass": "ace-katzenmilch",
                "css": 'require("../requirejs/text!./katzenmilch.css")', "isDark": "false"}[m[1]], wrapper.decode())
    return css.encode(), js.encode(), mapping


def delivered(raw):
    matches = re.findall(rb"""define\("ace/theme/katzenmilch-css",[^\n]*?n\.exports='((?:\\.|[^'\\])*)'""", raw)
    if len(matches) != 1 or set(re.findall(rb"\\.", matches[0])) - {b"\\n"}:
        raise ValueError("Unexpected delivered CSS literal")
    return matches[0].replace(b"\\n", b"\n")


def retained_coal_relations(relations, mapping, first, current):
    """Trace original RGB role relations to actual historical and current declarations."""
    css = [chaos.rows(body) for body in (first, current)]
    result = []
    for row in relations:
        scope, field, target = row["scope"], row["target_field"], row["target"]
        if scope == "<global>" and field == "selection":
            probes = [(".ace-marker-layer .ace-selection", "background:" + color(target)),
                      (".ace-marker-layer .ace-selected-word", "border:1px solid " + color(target))]
        elif scope in ("invalid", "keyword"):
            probes = [(".ace-" + scope, ("color:" if field == "foreground" else "rbackground-color:") + color(target))]
        else:
            if scope in mapping:
                raise ValueError("Unexpected additional mapped Coal Graal scope")
            probes = []
        matches = []
        for sel, decl in probes:
            sel = (".ace-theme " + sel).encode()
            decl = re.sub(r"\s*([:;,])\s*", r"\1", decl).encode()
            amounts = [sum(n for (s, v), n in rules.items() if s == sel and decl in v.split(b";")) for rules in css]
            if amounts != [1, 1]:
                raise ValueError("Coal Graal retained declaration drift")
            matches.append({"selector": sel.decode(), "declaration": decl.decode(),
                            "nonoperative_property": decl.startswith(b"rbackground-color:")})
        result.append(dict(row, retained_css=matches, unsupported_scope=not probes))
    return result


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

    coal = source(COAL, COALS[1], COAL_THEME)
    gpl = source(COAL, COALS[1], GPL)
    if (len(gpl), hashlib.sha256(gpl).hexdigest()) != (35147, "8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903"):
        raise ValueError("Coal Graal GPLv3 text mismatch")
    for r in COALS[1:]:
        if source(COAL, r, COAL_THEME) != coal or source(COAL, r, GPL) != gpl:
            raise ValueError("Coal Graal license/theme history drift")
        if b"license" in source(COAL, r, "README.mdown").lower():
            raise ValueError("Unexpected explicit Coal Graal README license scope")
    if plistlib.loads(coal)["comment"] != "Created and tailored by Bastien Dejean":
        raise ValueError("Coal Graal creator drift")
    cat = source(AUTHOR, ORIGINALS[4], CAT)
    for r in ORIGINALS:
        readme = source(AUTHOR, r, "README.md")
        if not all(x in readme for x in (b"Text Ex Machina", b"Coal Graal", b"Monokai", b"Eibbor Srednuas")):
            raise ValueError("Author README lineage drift")
        if b"license" in readme.lower():
            raise ValueError("Unexpected author README license scope")
        for f in roots[r]:
            if f.endswith(".tmTheme"):
                raw = source(AUTHOR, r, f)
                if f == "Boneyfied.tmTheme" and r in ORIGINALS[1:3]:
                    # The exact two pre-fix trees contain a malformed closing string tag.
                    if git_blob_sha1(raw) != "c89ff5ce4870039b8c8aacc475768db0c485f380":
                        raise ValueError("Malformed author witness drift")
                    try:
                        plistlib.loads(raw)
                    except ValueError as exc:
                        if str(exc) != "unexpected key at line 9":
                            raise
                    else:
                        raise ValueError("Malformed author witness unexpectedly parsed")
                    if re.search(rb"copyright|licen[cs]e|all\s+rights\s+reserved|permission|redistribut|based\s+on|inspired\s+by", raw, re.I):
                        raise ValueError("Unexpected raw malformed author rights marker")
                else:
                    indicators = input_rights_indicators(raw, f, roots[r])
                    if indicators["rights_marker_hits"] or indicators["companion_candidates"]:
                        raise ValueError("Unexpected author-input rights marker")
    if b"A modification of the Bubububububad theme" not in source(AUTHOR, ORIGINALS[4], "README.md"):
        raise ValueError("Author Katzenmilch relationship drift")
    if any(source(AUTHOR, r, CAT) != cat for r in ORIGINALS[4:]) or any(ace(r, DIR + CAT) != cat for r in (INPUT, PR2175_HEAD, PR2175_MERGE, SIGNED, CURRENT)):
        raise ValueError("Katzenmilch exact input relation drift")
    for path in ("LICENSE", "CONTRIBUTING.md", DIR + "LICENSE"):
        if not ace(PRE, path) == ace(FIRST, path) == ace(INPUT, path):
            raise ValueError("Historical contribution policy drift")
    if b"Contributors License Agreement" not in ace(FIRST, "CONTRIBUTING.md") or b"Permission to copy, use, modify, sell and distribute this" not in ace(FIRST, DIR + "LICENSE"):
        raise ValueError("Historical license declaration drift")
    first = ace(FIRST, CSS)
    if any(ace(r, CSS) != first for r in (PR1702_HEAD, PRE_INPUT, INPUT, PR2175_HEAD, PR2175_MERGE)):
        raise ValueError("First CSS carrier changed at input boundary")
    candidate, wrapper, mapping = converter_replay(cat, ace(FIRST, CONVERTER), ace(FIRST, TPL), ace(FIRST, TPL_JS))
    if wrapper != ace(FIRST, JS) or ace(PR1702_HEAD, JS) != wrapper:
        raise ValueError("2013 JS wrapper replay mismatch")
    if candidate == first:
        raise ValueError("Unexpected exact first CSS replay; investigate historical mismatch")
    current = chaos.current_literal(ace(CURRENT, CURRENT_CSS))
    if current != delivered(vendor()) or ace(SIGNED, CURRENT_CSS) != ace(CURRENT, CURRENT_CSS) or ace(GUIDE, NEW_CSS) != ace(CURRENT, CURRENT_CSS):
        raise ValueError("Current delivered CSS identity drift")
    if ace(CLEANUP, CSS) != ace(RENAME, "lib/ace/theme/katzenmilch.css.js"):
        raise ValueError("2022 extension rename changed CSS")
    if chaos.current_literal(ace(DISTRIBUTE, NEW_CSS)) != ace(CLEANUP, CSS) or ace(DISTRIBUTE, NEW_CSS) != ace(GUIDE_PARENT, NEW_CSS):
        raise ValueError("2022 module wrapper changed underlying CSS")
    # Guide additions are isolated exact rules, and not treated as original input material.
    after = ace(GUIDE, NEW_CSS)
    before = ace(GUIDE_PARENT, NEW_CSS)
    pattern = rb'\n\n\.ace-katzenmilch \.ace_indent-guide(?:-active)? \{\n  background: url\("data:image/png;base64,[A-Za-z0-9+/=]+"\) right repeat-y;\n\}'
    if len(re.findall(pattern, after)) != 2 or re.sub(pattern, b"", after).replace(b"\n`;", b"`;") != before:
        raise ValueError("2022 guide-only boundary drift")
    comparison = compare_standard_theme_css(candidate, first)
    # Diagnostic counterfactual only: normalize the observed nonoperative
    # property name in initial CSS, never in the shipped carrier.
    normalized = first.replace(b"rbackground-color:", b"background-color:")
    normalized_comparison = compare_standard_theme_css(candidate, normalized)
    current_comparison = compare_standard_theme_css(first, current)
    if (comparison != {"earlier_rows": 29, "later_rows": 31, "common_rows": 29, "equal_blocks": 9, "equal_nonempty_blocks": 9}
            or normalized_comparison["equal_nonempty_blocks"] != 26
            or first.count(b"rbackground-color:") != 15
            or current_comparison != {"earlier_rows": 31, "later_rows": 34, "common_rows": 31,
                                      "equal_blocks": 29, "equal_nonempty_blocks": 29}):
        raise ValueError("Historical CSS comparison census drift")
    cat_relations = rgb_relation(coal, cat)
    traced = retained_coal_relations(cat_relations, mapping, first, current)
    ancestry = {r: rgb_relation(coal, source(AUTHOR, r, BUB)) for r in ORIGINALS}
    if (len(traced), sum(bool(r["retained_css"]) for r in traced),
            sum(len(r["retained_css"]) for r in traced)) != (10, 4, 5):
        raise ValueError("Coal Graal role census drift")
    for r in traced:
        key = (r["scope"], r["source_field"], r["target_field"], r["source"].lower())
        if any(not any((x["scope"], x["source_field"], x["target_field"], x["source"].lower()) == key for x in rows)
               for rows in ancestry.values()):
            raise ValueError("Intermediate author palette relationship drift")
    if any(len(rows) != 20 for rows in ancestry.values()):
        raise ValueError("Intermediate Coal Graal role census drift")
    prior = {
        "bubububububad": source(AUTHOR, ORIGINALS[-1], BUB),
        "boneyfied": source(AUTHOR, ORIGINALS[-1], "Boneyfied.tmTheme"),
        "coal_graal": coal,
        "text_ex_machina": source(COLLECTION, COLLECTION_REF, "Text Ex Machina.tmTheme"),
        "monokai_2010": ace(MONOKAI_2010, DIR + "Monokai.tmTheme"),
        "monokai_2013": ace(FIRST, DIR + "Monokai.tmTheme"),
    }
    comparisons = {n: compare_theme_scope_rows(cat, raw) for n, raw in prior.items()}
    for n, expected in (("bubububububad", 27), ("coal_graal", 23)):
        c = comparisons[n]
        if len(c["common_scopes"]) != expected or len(c["common_names_equal"]) != expected or not c["common_order_equal"] or c["equal_settings"] != ["invalid"]:
            raise ValueError("Predecessor structure drift")
    controls = {n: rgb_relation(raw, cat) for n, raw in prior.items() if n.startswith(("text_", "monokai"))}
    if any(controls.values()):
        raise ValueError("Bounded alternative lineage control drift")
    return {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
            "commits_verified": len(proof["commits"]), "trees_verified": len(proof["trees"]),
            "files": witnesses, "unique_bodies_verified": len(bodies),
            "coal_gpl_v3_text": {"bytes": len(gpl), "sha256": hashlib.sha256(gpl).hexdigest(),
                                "co_committed_with_theme": 5, "scope": "review-open"},
            "predecessor_comparisons": comparisons, "coal_bubububububad_history": ancestry,
            "coal_katzenmilch_relations": traced, "limited_influence_controls": controls,
            "first_wrapper_exact": True, "first_css_exact": False, "candidate_first_css_comparison": comparison,
            "candidate_first_equal_blocks": chaos.row_report(chaos.rows(candidate) & chaos.rows(first)),
            "diagnostic_property_rename_only_comparison": normalized_comparison,
            "diagnostic_candidate_only": chaos.row_report(chaos.rows(candidate) - chaos.rows(normalized)),
            "diagnostic_initial_only": chaos.row_report(chaos.rows(normalized) - chaos.rows(candidate)),
            "historical_nonoperative_background_properties": 15,
            "malformed_historical_boneyfied_paths": 2,
            "first_current_css_comparison": current_comparison,
            "first_current_equal_blocks": chaos.row_report(chaos.rows(first) & chaos.rows(current)),
            "guide_addition_exact": True,
            "limitations": ["GPLv3 text presence is positive license-context evidence; scope and original authority not resolved.",
                            "PR and issue observations are documented separately as mutable records, not Git-object evidence.",
                            "Candidate converter replay differs from actual first CSS. No exact original conversion claimed.",
                            "No legal conclusion about protected expression or license compatibility based on bounded RGB/role relations."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda: (ROOT / "hass_configurator/vendor/ace/theme-katzenmilch.js").read_bytes(), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
