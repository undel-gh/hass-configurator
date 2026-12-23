#!/usr/bin/env python3
"""Replay bounded Xcode history, not original-rights clearance."""
import argparse
import hashlib
import base64
from datetime import datetime
import json
from pathlib import Path
import plistlib
import re
import subprocess

try:
    from . import research_chaos_authority as chaos
    from .research_katzenmilch_authority import color
    from .research_textmate_svn_authority import verify_tree, fetch_body
    from .research_early_ace_theme_authority import verify_commit
    from .audit_external_themes import (compare_standard_theme_css, historic_header,
        compare_theme_scope_rows, standard_css_blocks, input_rights_indicators)
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    import research_chaos_authority as chaos
    from research_katzenmilch_authority import color
    from research_textmate_svn_authority import verify_tree, fetch_body
    from research_early_ace_theme_authority import verify_commit
    from audit_external_themes import (compare_standard_theme_css, historic_header,
        compare_theme_scope_rows, standard_css_blocks, input_rights_indicators)
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-xcode-authority.json"
ACE = "ajaxorg/ace"
AUTHOR = "crmne/xcode-default.tmtheme"
FORK = "ElDeveloper/xcode-theme"
ORIGINAL = "f6ccc8166a1bc198788b46943ee3fae95abf32c6"
FINAL = "88df84daf46d6d5e57742f5c9e82ac0a408cbd67"
MARKUP = "55471b5557c87a18d0fa60e475e8b33c8f0a3457"
FORK_BROKEN = "b5bdae77071caccb20c125f22f3e309d072ffcb9"
FORK_FINAL = "5e0b010e1d506955fe2f1b166174a18e6e102d2a"
ATOM = "9a351d77424d3f19c430adf1f500ac94cb8eb113"
CREDITS = "ed49b5d99ef800b89c2e823b1539ce35f5278e35"
FORK_CURRENT = "514ec73207bd46daef6ae706561f1aa95e9c9922"
FIRST = "58ace81fd54d95913adae40d9b2b5b71ffe59c27"
REBASE = "d05ecaafeaade33853164b8127c83f88c4e1774a"
MERGED = "ecfdc5fbc4691b7d3933416b65da340768111f04"
GUIDE = "a6ce721d92867ac5791814076f9da79f642de287"
MERGE_HEAD = "3aca398f1d68acc41af768d839fd7d9ac6eb4625"
OLD = "0abd9ec30e4bc6225cb01b62e34cc5ba1fd23b1f"
BEFORE_NESTER = "375498a12ff28cf955224baf60d242421817220d"
NESTER = "87ad55daf243bdc619e15fbf220dc5ded235ed4c"
BEFORE_REVERT = "7a4f9e29b90a5f923f89a28dda678c728e3f94f6"
REVERT = "9e81bdafc3d563421cae458259d4c4e1b449a237"
ACTIVE_PARENT = "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612"
ACTIVE = "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a"
RENAME_PARENT = "5eb78ad5611d5693a7887c143fd0aade3ae7b31e"
RENAME = "e14902e0c2b281346d062d6a5c84d05bd3590fe3"
CURRENT = "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"
PLIST = "Xcode default.tmTheme"
INPUT = "tool/tmthemes/Xcode_default.tmTheme"
CSS = "lib/ace/theme/xcode.css"
JS = "lib/ace/theme/xcode.js"
NEW = "src/theme/xcode.css.js"
LATEST = "src/theme/xcode-css.js"
TOOLS = ("tool/tmtheme.js", "tool/Theme.tmpl.css", "tool/theme.tmpl.js")
SIGNED = {BEFORE_NESTER: "+0200", NESTER: "+0200", REVERT: "+0200",
          RENAME_PARENT: "+0400", RENAME: "+0400"}

# Independent bounded source/path scope, not inferred from the proof.
EXPECTED = (
    ('ElDeveloper/xcode-theme', '55471b5557c87a18d0fa60e475e8b33c8f0a3457', ('README.markdown', 'Xcode default.tmTheme'), ()),
    ('ElDeveloper/xcode-theme', 'b5bdae77071caccb20c125f22f3e309d072ffcb9', ('README.markdown', 'Xcode default.tmTheme'), ()),
    ('ElDeveloper/xcode-theme', '5e0b010e1d506955fe2f1b166174a18e6e102d2a', ('README.markdown', 'Xcode default.tmTheme'), ()),
    ('ElDeveloper/xcode-theme', '44b3c4bd70d9ebf3809fef783fc69383ca747e4b', ('README.markdown', 'Xcode default.tmTheme'), ('package.json', 'index.less')),
    ('ElDeveloper/xcode-theme', '9a351d77424d3f19c430adf1f500ac94cb8eb113', ('README.markdown', 'Xcode default.tmTheme', 'package.json', 'index.less'), ()),
    ('ElDeveloper/xcode-theme', '8c5b8316093877f1b52ede9e03bf9ad784b892f5', ('package.json',), ()),
    ('ElDeveloper/xcode-theme', 'ed49b5d99ef800b89c2e823b1539ce35f5278e35', ('package.json',), ()),
    ('ElDeveloper/xcode-theme', '514ec73207bd46daef6ae706561f1aa95e9c9922', ('README.md', 'Xcode default.tmTheme', 'package.json', 'index.less'), ()),
    ('ajaxorg/ace', 'cba64d86be96864665b26e109603f021e1141e67', ('tool/tmthemes/Mac Classic.tmTheme', 'tool/tmthemes/Dawn.tmTheme'), ()),
    ('ajaxorg/ace', '8b3f8c6c0642634b754cb41507d7d9224706ccc1', ('tool/tmthemes/LICENSE',), ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js')),
    ('ajaxorg/ace', 'e467665909332418e9c29d02785868536ddec48c', (), ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js')),
    ('ajaxorg/ace', 'd05ecaafeaade33853164b8127c83f88c4e1774a', ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js', 'tool/tmtheme.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js'), ()),
    ('ajaxorg/ace', '58ace81fd54d95913adae40d9b2b5b71ffe59c27', ('tool/tmthemes/LICENSE', 'tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js', 'LICENSE', 'tool/tmtheme.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js'), ()),
    ('ajaxorg/ace', 'ecfdc5fbc4691b7d3933416b65da340768111f04', ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js', 'tool/tmthemes/LICENSE', 'LICENSE', 'tool/tmtheme.js', 'tool/Theme.tmpl.css', 'tool/theme.tmpl.js'), ()),
    ('ajaxorg/ace', '021d169fbe4aee6b669d7c15847f02d4b8986757', (), ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js')),
    ('ajaxorg/ace', 'a6ce721d92867ac5791814076f9da79f642de287', ('lib/ace/theme/xcode.css', 'tool/tmtheme.js'), ()),
    ('ajaxorg/ace', '3aca398f1d68acc41af768d839fd7d9ac6eb4625', ('tool/tmthemes/Xcode_default.tmTheme', 'lib/ace/theme/xcode.css', 'lib/ace/theme/xcode.js'), ()),
    ('ajaxorg/ace', '968688fb4088e1b447e94f896cdf537b389b531d', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '4d88770435f1700b8de66630d97fef8b3d82b890', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '0abd9ec30e4bc6225cb01b62e34cc5ba1fd23b1f', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '375498a12ff28cf955224baf60d242421817220d', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '87ad55daf243bdc619e15fbf220dc5ded235ed4c', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '7a4f9e29b90a5f923f89a28dda678c728e3f94f6', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '9e81bdafc3d563421cae458259d4c4e1b449a237', ('lib/ace/theme/xcode.css',), ()),
    ('ajaxorg/ace', '1fd13f5466bb6543971d4887148d73ab245dfe8c', ('lib/ace/theme/xcode.css.js',), ()),
    ('ajaxorg/ace', 'bd8581c77249fc5a35fb3726b6c7b9ad5a4eb3c9', ('src/theme/xcode.css.js',), ()),
    ('ajaxorg/ace', '17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612', ('src/theme/xcode.css.js',), ()),
    ('ajaxorg/ace', 'f1f6517a30d6819d1c8ca045744cdeb2925ccf0a', ('src/theme/xcode.css.js',), ()),
    ('ajaxorg/ace', '5eb78ad5611d5693a7887c143fd0aade3ae7b31e', ('src/theme/xcode.css.js', 'src/theme/xcode.js'), ()),
    ('ajaxorg/ace', 'e14902e0c2b281346d062d6a5c84d05bd3590fe3', ('src/theme/xcode-css.js', 'src/theme/xcode.js'), ('src/theme/xcode.css.js',)),
    ('ajaxorg/ace', '68d7fd1c0f5ac50cdb610bf06b86074eab3be652', ('tool/tmthemes/Xcode_default.tmTheme', 'tool/tmthemes/LICENSE', 'src/theme/xcode-css.js', 'src/theme/xcode.js'), ()),
    ('crmne/xcode-default.tmtheme', 'f6ccc8166a1bc198788b46943ee3fae95abf32c6', ('README.markdown', 'Xcode default.tmTheme'), ()),
    ('crmne/xcode-default.tmtheme', '88df84daf46d6d5e57742f5c9e82ac0a408cbd67', ('README.markdown', 'Xcode default.tmTheme'), ()),
)
TRANSITIONS = (
    ('55471b5557c87a18d0fa60e475e8b33c8f0a3457', 'b5bdae77071caccb20c125f22f3e309d072ffcb9'),
    ('f6ccc8166a1bc198788b46943ee3fae95abf32c6', '88df84daf46d6d5e57742f5c9e82ac0a408cbd67'),
    ('88df84daf46d6d5e57742f5c9e82ac0a408cbd67', '55471b5557c87a18d0fa60e475e8b33c8f0a3457'),
    ('5e0b010e1d506955fe2f1b166174a18e6e102d2a', '44b3c4bd70d9ebf3809fef783fc69383ca747e4b'),
    ('44b3c4bd70d9ebf3809fef783fc69383ca747e4b', '9a351d77424d3f19c430adf1f500ac94cb8eb113'),
    ('8c5b8316093877f1b52ede9e03bf9ad784b892f5', 'ed49b5d99ef800b89c2e823b1539ce35f5278e35'),
    ('e467665909332418e9c29d02785868536ddec48c', 'd05ecaafeaade33853164b8127c83f88c4e1774a'),
    ('8b3f8c6c0642634b754cb41507d7d9224706ccc1', '58ace81fd54d95913adae40d9b2b5b71ffe59c27'),
    ('021d169fbe4aee6b669d7c15847f02d4b8986757', 'ecfdc5fbc4691b7d3933416b65da340768111f04'),
    ('ecfdc5fbc4691b7d3933416b65da340768111f04', 'a6ce721d92867ac5791814076f9da79f642de287'),
    ('a6ce721d92867ac5791814076f9da79f642de287', '3aca398f1d68acc41af768d839fd7d9ac6eb4625'),
    ('375498a12ff28cf955224baf60d242421817220d', '87ad55daf243bdc619e15fbf220dc5ded235ed4c'),
    ('7a4f9e29b90a5f923f89a28dda678c728e3f94f6', '9e81bdafc3d563421cae458259d4c4e1b449a237'),
    ('17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612', 'f1f6517a30d6819d1c8ca045744cdeb2925ccf0a'),
    ('5eb78ad5611d5693a7887c143fd0aade3ae7b31e', 'e14902e0c2b281346d062d6a5c84d05bd3590fe3'),
)

def verify_signed(c):
    """Check signed Git-object preimage, not PGP trust/verification."""
    header, message = c["signed_payload"].split("\n\n", 1)
    if message.rstrip("\n") != c["message"]:
        raise ValueError("Signed message mismatch")
    lines = ["tree " + c["tree"]] + ["parent " + p for p in c["parents"]]
    for actor, offset in (("author", SIGNED[c["sha"]]), ("committer", "+0200")):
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
    expected = {r: repo for repo, r, _, _ in EXPECTED}
    if proof["schema"] != 1 or set(proof["commits"]) != set(expected) or len(proof["trees"]) != 100:
        raise ValueError("Unexpected Xcode proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, visited = {}, set()
    for r, repo in expected.items():
        c = proof["commits"][r]
        (verify_signed if r in SIGNED else verify_commit)(c)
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
                mode = "100755" if f["path"] == "tool/tmtheme.js" else "100644"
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


def replay(raw, converter, template, merged):
    """Extract inspected scope styles and template without executing upstream JS."""
    pairs = re.findall(rb'"([^"]+)"\s*:\s*"([^"]+)"', converter.split(b"var supportedScopes = {", 1)[1].split(b"};", 1)[0])
    count = 53 if merged else 54
    if len(pairs) != count or len(dict(pairs)) != count:
        raise ValueError("Historical scope dictionary drift")
    mapping = {k.decode(): v.decode() for k, v in pairs}
    parsed = plistlib.loads(raw)
    settings = parsed["settings"]
    g = settings[0]["settings"]
    styles = {"printMargin": "#e8e8e8", "background": color(g["background"]),
              "foreground": color(g["foreground"]), "overwrite": color(g["caret"]),
              "gutter": "#e8e8e8", "selection": color(g["selection"]), "step": "rgb(198, 219, 174)",
              "bracket": color(g["invisibles"]), "active_line": color(g["lineHighlight"]),
              "cursor": color(g["caret"]), "invisible": "color: " + color(g["invisibles"]) + ";",
              "cssClass": "ace-xcode", "uuid": parsed["uuid"]}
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
    if merged:
        for a, b in re.findall(rb'"([^"]+)"\s*:\s*"([^"]+)"', converter.split(b"var fallbackScopes = {", 1)[1].split(b"};", 1)[0]):
            if not styles.get(a.decode()):
                styles[a.decode()] = styles.get(b.decode(), "")
    styles["fold"] = re.search(r":([^;]+)", styles.get("entity.name.function") or styles["keyword"])[1]
    styles["selected_word_highlight"] = "border: 1px solid " + styles["selection"] + ";"
    literal = re.sub(r"%(.+?)%", lambda m: styles.get(m[1], ""), template.decode())
    literal = re.sub(r"[^{}]+{\s*}", "", literal)
    if merged:
        for scope in mapping:
            if styles.get(scope):
                literal += ".ace-xcode " + re.sub(r"^|\.", ".ace_", scope) + "{" + styles[scope] + "}"
    return literal.encode()


def format_first(raw):
    """Restricted CSS formatter for the displayed first flat template only."""
    blocks, cursor = [], 0
    for m in re.finditer(rb'/\*[\s\S]*?\*/|([^{}]+?)\{([^{}]*)\}', raw):
        if raw[cursor:m.start()].strip():
            raise ValueError("Unparsed CSS template content")
        cursor = m.end()
        if m.group(0).lstrip().startswith(b"/*"):
            blocks.append(m.group(0).strip())
            continue
        sels = b",\n".join(x.strip() for x in m[1].strip().split(b","))
        decls = []
        for d in m[2].split(b";"):
            if d.strip():
                k, v = d.strip().split(b":", 1)
                decls.append(b"  " + k.strip() + b": " + v.strip())
        blocks.append(sels + b" {\n" + b";\n".join(decls) + b"\n}")
    if raw[cursor:].strip() or not blocks:
        raise ValueError("Incomplete CSS template formatting")
    return b"\n\n".join(blocks)


def original_roles(raw, css):
    """Role-specific matches, not a free-floating palette scan."""
    parsed = plistlib.loads(raw)
    g = parsed["settings"][0]["settings"]
    values = {scope: row["settings"].get("foreground") for row in parsed["settings"][1:]
              for scope in re.split(r"\s*,\s*", row["scope"])}
    rules = standard_css_blocks(css)
    report = []
    def add(source, value, selector, prop):
        hits = [v for k, v in rules if k == selector.encode() and
                (prop + ":" + value).encode().replace(b", ", b",") in v.split(b";")]
        if len(hits) != 1:
            raise ValueError("Retained role mismatch: " + source)
        report.append({"source": source, "value": value, "selector": selector, "property": prop})
    for source, selector, prop in (
            ("background", "", "background-color"), ("foreground", "", "color"),
            ("caret", " .ace-cursor", "color"), ("selection", " .ace-marker-layer .ace-selection", "background"),
            ("lineHighlight", " .ace-marker-layer .ace-active-line", "background"),
            ("lineHighlight", " .ace-gutter-active-line", "background-color"),
            ("invisibles", " .ace-invisible", "color")):
        add("global." + source, color(g[source]), ".ace-theme" + selector, prop)
    for scope in ("comment", "string", "constant.numeric", "constant.language", "constant.character",
                  "constant.other", "variable.language", "keyword", "storage", "entity.name.tag",
                  "entity.other.attribute-name", "support.function", "support.constant", "support.type", "support.class"):
        add(scope, values[scope], ".ace-theme .ace-" + scope.replace(".", ".ace-"), "color")
    return report


def delivered_literal(raw):
    pattern = rb"""define\("ace/theme/xcode-css",[^\n]*?n\.exports='((?:\\.|[^'\\])*)'"""
    matches = re.findall(pattern, raw)
    if len(matches) != 1 or set(re.findall(rb"\\.", matches[0])) - {b"\\n"}:
        raise ValueError("Unexpected Xcode delivered CSS literal")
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

    def ace(r, path):
        return data[ACE, r, path]

    def fork(r, path):
        return data[FORK, r, path]

    initial, original = [data[AUTHOR, r, PLIST] for r in (ORIGINAL, FINAL)]
    if not (original == ace(FIRST, INPUT) == ace(REBASE, INPUT) == ace(MERGED, INPUT) == ace(MERGE_HEAD, INPUT) == ace(CURRENT, INPUT)):
        raise ValueError("Exact original theme/import identity drift")
    for r, raw in ((ORIGINAL, initial), (FINAL, original)):
        if set(roots[r]) != {"README.markdown", PLIST}:
            raise ValueError("Original repository tree changed")
        rights = input_rights_indicators(raw, PLIST, roots[r])
        if rights["metadata"] != {"comment": "Carmine Paolino", "name": "Xcode default"} or rights["rights_marker_hits"] or rights["companion_candidates"]:
            raise ValueError("Original input rights markers changed")
        if b"theme based on the default [Xcode]" not in data[AUTHOR, r, "README.markdown"]:
            raise ValueError("First-party source description drift")
    paolino_initial, paolino_final = [plistlib.loads(x) for x in (initial, original)]
    if paolino_initial["uuid"] != paolino_final["uuid"] or paolino_final["uuid"] != "EE3AD170-2B7F-4DE1-B724-C75F13FE0085":
        raise ValueError("Original theme UUID mismatch")
    expected = plistlib.loads(initial)
    for row in expected["settings"]:
        if row.get("scope") in ("entity.name.tag", "entity.other.attribute-name"):
            row["settings"]["foreground"] = {"entity.name.tag": "#790EAD", "entity.other.attribute-name": "#450084"}[row["scope"]]
    if expected != paolino_final:
        raise ValueError("Paolino original two-role change drift")
    markup = plistlib.loads(fork(MARKUP, PLIST))
    if markup["settings"][:21] != paolino_final["settings"] or [x["scope"] for x in markup["settings"][21:]] != ["markup.quote", "markup.list", "markup.heading"]:
        raise ValueError("Intermediate fork ancestry drift")
    # This historical plist is genuinely structurally invalid. Do not repair
    # or silently drop its malformed setting to make a positive replay pass.
    malformed = fork(FORK_BROKEN, PLIST)
    if malformed.count(b"<string>#5C2699</string>>") != 1:
        raise ValueError("Malformed fork witness drift")
    try:
        plistlib.loads(malformed)
    except ValueError:
        pass
    else:
        raise ValueError("Historically malformed fork unexpectedly parsed")
    fork_final = fork(FORK_FINAL, PLIST)
    if fork_final != fork(ATOM, PLIST) or fork_final != fork(FORK_CURRENT, PLIST):
        raise ValueError("Fork plist later identity drift")
    for r in (MARKUP, FORK_BROKEN, FORK_FINAL, ATOM, FORK_CURRENT):
        if any(re.match(r"^(licen[cs]e|copying|copyright)([._-]|$)", k, re.I) for k in roots[r]):
            raise ValueError("Unexpected fork standalone license file")
    atom, credit, last = [json.loads(fork(r, "package.json")) for r in (ATOM, CREDITS, FORK_CURRENT)]
    if (atom["license"], credit["license"], last["license"]) != ("MIT", "MIT", "MIT") or "credits" in atom or credit["credits"] != {
            "Carmine Paolino": "@crmne", "Adam Lickel": "@lickel", "Yoshiki Vazquez-Baeza": "@ElDeveloper"}:
        raise ValueError("Atom license/credit chronology drift")
    if json.loads(fork("8c5b8316093877f1b52ede9e03bf9ad784b892f5", "package.json"))["license"] != "MIT":
        raise ValueError("Atom pre-credit license marker drift")
    # Verify scope-specific Atom colors from the exact fork .tmTheme, not
    # infer that its later MIT declaration establishes Paolino's permission.
    atom_css = fork(ATOM, "index.less")
    same_fork = 0
    atom_rows = {x["scope"]: x["settings"] for x in plistlib.loads(fork_final)["settings"][1:]}
    for scope, settings in atom_rows.items():
        if "foreground" in settings:
            selector = ", ".join("." + s for s in scope.split(", ")).encode()
            pattern = rb"(?m)^" + re.escape(selector) + rb"\s*\{[^}]*?\bcolor:\s*" + settings["foreground"].encode() + rb";"
            if not re.search(pattern, atom_css):
                raise ValueError("Atom named-role correspondence drift: " + scope)
            same_fork += 1
    if same_fork != 26:
        raise ValueError("Unexpected Atom role count")

    collection = {}
    for file in ("Mac Classic.tmTheme", "Dawn.tmTheme"):
        raw = ace("cba64d86be96864665b26e109603f021e1141e67", "tool/tmthemes/" + file)
        cmp = compare_theme_scope_rows(initial, raw)
        collection[file] = cmp
    if [(len(x["common_scopes"]), len(x["equal_settings"])) for x in collection.values()] != [(13, 0), (6, 0)]:
        raise ValueError("TextMate comparator drift")
    first, merged, current = ace(FIRST, CSS), ace(MERGED, CSS), chaos.current_literal(ace(CURRENT, LATEST))
    if current != delivered_literal(vendor()):
        raise ValueError("Current delivered CSS identity drift")
    if first != ace(REBASE, CSS) or ace(FIRST, JS) != ace(REBASE, JS) or ace(FIRST, JS) != ace(MERGED, JS):
        raise ValueError("First PR/replay wrapper lineage drift")
    if ace(FIRST, "LICENSE") != ace(MERGED, "LICENSE") or ace(FIRST, "tool/tmthemes/LICENSE") != ace(CURRENT, "tool/tmthemes/LICENSE"):
        raise ValueError("Historical license declaration drift")
    comparisons = []
    for label, raw in (("initial", initial), ("final", original), ("markup-fork", fork(MARKUP, PLIST)), ("august-fork", fork_final)):
        for version, ref, actual in (("first", FIRST, first), ("merged", MERGED, merged)):
            modeled = replay(raw, ace(ref, TOOLS[0]), ace(ref, TOOLS[1]), version == "merged")
            comparisons.append({"input": label, "template": version, "census": compare_standard_theme_css(modeled, actual),
                                "actual_only": chaos.row_report(chaos.rows(actual) - chaos.rows(modeled)),
                                "candidate_only": chaos.row_report(chaos.rows(modeled) - chaos.rows(actual))})
    if [x["census"]["equal_nonempty_blocks"] for x in comparisons] != [32, 29, 34, 31, 34, 31, 20, 18]:
        raise ValueError("Converter comparison drift")
    first_candidate = format_first(replay(original, ace(FIRST, TOOLS[0]), ace(FIRST, TOOLS[1]), False))
    duplicate = b".ace-xcode .ace_editor {\n  border: 2px solid rgb(159, 159, 159)\n}\n\n"
    if len(first_candidate) != 2296 or duplicate + first_candidate != first or first_candidate == first:
        raise ValueError("First formatted CSS + explicit duplicate relation drift")
    for ref in (FIRST, MERGED):
        template = ace(ref, TOOLS[2]).decode()
        values = {"isDark": "false", "cssClass": "ace-xcode", "css": "require('ace/requirejs/text!./xcode.css')", "name": "xcode"}
        result = re.sub(r"%(.+?)%", lambda m: values[m[1]], template).encode()
        if result != ace(ref, JS):
            raise ValueError("Historical wrapper replay mismatch")
    before_merge = compare_standard_theme_css(first, merged)
    retained = compare_standard_theme_css(first, current)
    if before_merge != {"earlier_rows": 35, "later_rows": 35, "common_rows": 35, "equal_blocks": 35, "equal_nonempty_blocks": 35} or retained != {
            "earlier_rows": 35, "later_rows": 31, "common_rows": 27, "equal_blocks": 26, "equal_nonempty_blocks": 26}:
        raise ValueError("First/merged/current CSS census drift")
    roles = original_roles(original, current)
    if len(roles) != 22:
        raise ValueError("Original role census drift")

    # Two explicitly permitted 2022 contributions are exact inverse edits in
    # Xcode; their grant is not a license for the previous input/entire theme.
    if not (ace(OLD, CSS) == ace(BEFORE_NESTER, CSS) == ace(REVERT, CSS) == ace("1fd13f5466bb6543971d4887148d73ab245dfe8c", "lib/ace/theme/xcode.css.js")) or ace(NESTER, CSS) != ace(BEFORE_REVERT, CSS):
        raise ValueError("Nester CSS restore drift")
    old_text = b".ace-xcode .ace_support.ace_function {"
    new_text = b".ace-xcode .ace_support.ace_function, \n.ace-xcode .ace_variable:not(.ace_parameter),\n.ace-xcode .ace_constant:not(.ace_numeric) {"
    if ace(OLD, CSS).count(old_text) != 1 or ace(OLD, CSS).replace(old_text, new_text) != ace(NESTER, CSS):
        raise ValueError("2022 exact two-selector delta drift")
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    if re.findall(png, first) or re.findall(png, merged):
        raise ValueError("Unexpected initial PNG")
    guide, older, prior_guide, active_guide = [re.findall(png, x) for x in (ace(GUIDE, CSS), ace(OLD, CSS), ace(ACTIVE_PARENT, NEW), ace(ACTIVE, NEW))]
    if len(guide) != 1 or guide != older or guide != prior_guide or len(active_guide) != 2 or active_guide[:1] != guide:
        raise ValueError("Indent guide lineage drift")
    if ace(ACTIVE, NEW) != ace(RENAME_PARENT, NEW) or ace(ACTIVE, NEW) != ace(RENAME, LATEST) or ace(RENAME, LATEST) != ace(CURRENT, LATEST):
        raise ValueError("Current CSS rename lineage drift")
    return {"status": "bounded-authority-evidence-not-release-clearance", "source_checkout": checkout,
            "commits_verified": len(proof["commits"]), "signed_object_preimages_verified": len(SIGNED),
            "trees_verified": len(proof["trees"]), "files": witnesses, "unique_bodies_verified": len(bodies),
            "absences": proof["absences"], "paolino_initial_final": compare_theme_scope_rows(initial, original),
            "fork_markup_relation": compare_theme_scope_rows(original, fork(MARKUP, PLIST)),
            "fork_august_relation": compare_theme_scope_rows(original, fork_final),
            "fork_malformed_plist_rejected": True, "atom_fork_foreground_roles": same_fork,
            "atom_package_license_metadata": atom["license"], "atom_credits": credit["credits"],
            "textmate_comparators": collection, "converter_comparisons": comparisons,
            "first_wrapper_exact": True, "first_formatted_css_bytes": len(first_candidate),
            "first_css_with_explicit_duplicate_exact": True, "first_css_bytes": len(first),
            "first_merged_css_comparison": before_merge, "first_current_css_comparison": retained,
            "first_current_equal_blocks": chaos.row_report(chaos.rows(first) & chaos.rows(current)),
            "original_current_role_matches": roles, "nester_2022_exact_reversal": True,
            "indent_guide_sha256": [hashlib.sha256(base64.b64decode(x, validate=True)).hexdigest() for x in active_guide],
            "limitations": ["Original express grant not recovered; visual inspiration does not identify a proprietary input file.",
                            "Signed Git object digest verification, not independent PGP signature trust.",
                            "The first CSS duplicate is an observed adjustment, not an explanation of the historical generation sequence.",
                            "The later template candidate does not reproduce the entire merged CSS from scratch; history preserves old rules.",
                            "Atom MIT metadata is downstream, not Paolino or Lickel authority.",
                            "Public PR permissions apply to own contributions, not underlying theme rights."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    report = analyze(json.loads(REGISTER.read_text("utf-8")), fetch_body,
                     lambda: (ROOT / "hass_configurator/vendor/ace/theme-xcode.js").read_bytes(), checkout)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {report['commits_verified']} commits, {report['trees_verified']} trees, {len(report['files'])} file witnesses")


if __name__ == "__main__":
    main()
