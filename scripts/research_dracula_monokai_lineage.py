#!/usr/bin/env python3
"""Pinned scoped lineage witnesses; no copyright or license conclusion."""
import ast
import hashlib
import json
import plistlib
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "originalMonokaiMirror": ("pluton1/vibrant-ink-textmate", "0ef01203b304de02afdc610d16a8d3c964aa5965", "others/Monokai.tmTheme", "c7e77687990a26c389a6408783908fc47082fc30"),
    "aceMonokaiCurrent": ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/theme/monokai-css.js", "26b925e3f929baa0a7dd74cc8340c2316bc16146"),
    "aceTomorrowCurrent": ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/theme/tomorrow_night-css.js", "abea28029c47b8023f658160c4eaed4cad44e729"),
    "credit": ("dracula/dracula-theme", "bcdf954e7de8295e23791f7bc5ac781f5561156e", "README.md", "f3dd9ec6e30466af6b374b319c29c76e66a037b5"),
    "dracula2013": ("dracula/dracula-theme", "bcdf954e7de8295e23791f7bc5ac781f5561156e", "Dracula.tmTheme", "3cd876b9603bd3f3cccc5d3bbbc3c95f0852b994"),
    "gallery": ("aziz/tmTheme-Editor", "5657e6fd0b0ca468b10fb2c72ca713084e5a0a57", "public/gallery.json", "aa76a6d0b70f2aefdc2108bb2bda3b9876937c50"),
    "monokaiSublime": ("aziz/tmTheme-Editor", "5657e6fd0b0ca468b10fb2c72ca713084e5a0a57", "themes/Monokai-sublime.tmTheme", "fe226c81cda11caf9dd8c76451501e8eb54f19e1"),
    "draculaSublime2017": ("dracula/sublime", "8d2df907bd83da857fb850e491b748918a35f1cc", "Dracula.tmTheme", "6c70256e28a9b282af5f8cfa1550307af80b5f0f"),
    "draculaTextmate2017": ("dracula/textmate", "fce318cab3e2c778ba0cfd63def11e95d516cf42", "Dracula.tmTheme", "b45d2f988b3798ed55fd15919a5ca6b88fa9d15e"),
    "aceMonokai2010": ("ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67", "tool/tmthemes/Monokai.tmTheme", "fb01ff36d194c6d24a9d68ba6c32ea06e01c109e"),
    "aceMonokaiParent": ("ajaxorg/ace", "a3759634d124b7f7b537a67eaf05b87011c4e3c5", "lib/ace/theme/monokai.css", "bcc26ef47c62f15961372a251cf55cc82c9dfcd6"),
    "aceTomorrowParent": ("ajaxorg/ace", "a3759634d124b7f7b537a67eaf05b87011c4e3c5", "lib/ace/theme/tomorrow_night.css", "e98a6580102761cc8ca388b8bf6043a79fe5e989"),
    "aceDraculaInitial": ("ajaxorg/ace", "3f3faa50800f19f395de95b64be6789cc7665a64", "lib/ace/theme/dracula.css", "17d7df82f626314e7ffafecb96f61e61d61c6373"),
    "aceDraculaCurrent": ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/theme/dracula-css.js", "ff467e926e173a3be791988a081dc27a0d3da9ce"),
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def plist(data):
    # The historical author file has a comment before its XML declaration.
    # Pin raw bytes first; parse from the declaration, not a rewritten source.
    start = data.find(b"<?xml")
    require(start >= 0, "missing plist XML declaration")
    return plistlib.loads(data[start:])["settings"]

def norm(value):
    if isinstance(value, dict):
        return {key: norm(val) for key, val in value.items()}
    if isinstance(value, list):
        return [norm(val) for val in value]
    if isinstance(value, str):
        value = value.strip()
        return value.lower() if re.fullmatch(r"#[0-9a-fA-F]+", value) else value
    return value

def source_css(text):
    match = re.fullmatch(r"module\.exports = `([\s\S]*)`;\s*", text)
    require(match is not None, "unexpected pinned CSS wrapper")
    return match.group(1)


def delivered_css(text):
    match = re.search(r"n\.exports=('(?:\\.|[^'\\])*')\}\),ace\.define", text)
    require(match is not None, "unexpected Dracula carrier")
    # Pinned carrier uses only ordinary quoted-string escapes.
    # Parse a literal, never execute vendor JavaScript.
    return ast.literal_eval(match.group(1))


def blocks(css, prefix):
    """Bounded flat-rule comparator for these pinned inputs, not a CSS parser."""
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    result = {}
    repeated = {}
    # Only the two exact ordered repeats in pinned Tomorrow Night CSS.
    expected_repeats = {
        " .ace_support.ace_type": (("color", "#b294bb"), ("color", "#f0c674")),
        " .ace_variable": (("color", "#81a2be"), ("color", "#cc6666")),
    } if prefix == ".ace-tomorrow-night" else {}
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        declarations = []
        # Preserve the data URI semicolon and case; these pinned rules have
        # only simple flat declarations and nonnested URL parentheses.
        for item in re.split(r";(?![^()]*\))", body):
            if not item.strip():
                continue
            key, value = item.split(":", 1)
            key, value = key.strip(), re.sub(r"\s+", " ", value.strip())
            if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
                value = value.lower()
            declarations.append((key, value))
        for part in selector.split(","):
            part = part.strip()
            if part == prefix or part.startswith(prefix + " ") or part.startswith(prefix + "."):
                suffix = part[len(prefix):]
                normalized = tuple(sorted(declarations))
                require(len(dict(declarations)) == len(declarations),
                        "duplicate declaration property: " + suffix)
                if suffix in result:
                    expected = expected_repeats.get(suffix)
                    require(expected is not None and suffix not in repeated and
                            result[suffix] == (expected[0],) and
                            normalized == (expected[1],),
                            "duplicate pinned selector: " + suffix)
                    repeated[suffix] = (result[suffix], normalized)
                result[suffix] = normalized
    require(set(repeated) == set(expected_repeats),
            "expected Tomorrow Night repeated selector drift")
    return result


# Each entry maps one original plist value to one actual Ace declaration.
# Deliberately omit unsupported/implicit scopes rather than infer a mapping
# from an incidental color match.
COLOR_ROLES = (
    (0, "background", "", "background-color"),
    (0, "caret", " .ace_cursor", "color"),
    (0, "foreground", "", "color"),
    (0, "invisibles", " .ace_invisible", "color"),
    (0, "lineHighlight", " .ace_marker-layer .ace_active-line", "background"),
    (0, "selection", " .ace_marker-layer .ace_selection", "background"),
    (1, "foreground", " .ace_comment", "color"),
    (2, "foreground", " .ace_string", "color"),
    (3, "foreground", " .ace_constant.ace_numeric", "color"),
    (4, "foreground", " .ace_constant.ace_language", "color"),
    (5, "foreground", " .ace_constant.ace_character", "color"),
    (5, "foreground", " .ace_constant.ace_other", "color"),
    (7, "foreground", " .ace_keyword", "color"),
    (8, "foreground", " .ace_storage", "color"),
    (9, "foreground", " .ace_storage.ace_type", "color"),
    (12, "foreground", " .ace_entity.ace_name.ace_function", "color"),
    (13, "foreground", " .ace_variable.ace_parameter", "color"),
    (14, "foreground", " .ace_entity.ace_name.ace_tag", "color"),
    (15, "foreground", " .ace_entity.ace_other.ace_attribute-name", "color"),
    (16, "foreground", " .ace_support.ace_function", "color"),
    (17, "foreground", " .ace_support.ace_constant", "color"),
    (18, "foreground", " .ace_support.ace_class", "color"),
    (18, "foreground", " .ace_support.ace_type", "color"),
    (20, "foreground", " .ace_invalid", "color"),
    (20, "background", " .ace_invalid", "background-color"),
    (21, "foreground", " .ace_invalid.ace_deprecated", "color"),
    (21, "background", " .ace_invalid.ace_deprecated", "background-color"),
)
STYLE_ROLES = (
    (9, "fontStyle", " .ace_storage.ace_type", "font-style"),
    (13, "fontStyle", " .ace_variable.ace_parameter", "font-style"),
    (18, "fontStyle", " .ace_support.ace_class", "font-style"),
    (18, "fontStyle", " .ace_support.ace_type", "font-style"),
)


def role_census(original, historical, initial, current, mapping):
    rows = []
    for index, key, selector, prop in mapping:
        before = norm(original[index]["settings"][key])
        intermediate = norm(historical[index]["settings"][key])
        now = dict(current[selector])[prop]
        rows.append(dict(index=index, scope=original[index].get("scope", "global"),
                         source_key=key, selector=".ace-dracula"+selector,
                         property=prop, original=before, dracula2013=intermediate,
                         ace2017=dict(initial.get(selector, ())).get(prop),
                         current=now, same_original=before == now))
    return rows


def main():
    raw, evidence = {}, {}
    for name, (repo, commit, file, pin) in PINS.items():
        data = subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--location", "--retry", "2", "--max-time", "60", f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(file)}"])
        require(blob(data) == pin, "source pin drift: " + name)
        raw[name] = data
        evidence[name] = dict(repo=repo, commit=commit, path=file, blob=pin, sha256=hashlib.sha256(data).hexdigest(), size=len(data))
    require(b"Sublime Text theme built on top of [Monokai]" in raw["credit"], "author credit missing")
    require(b"Monokai-sublime" in raw["gallery"] and b"themes/Monokai-sublime.tmTheme" in raw["gallery"], "gallery path missing")
    m, d = (plist(raw[key]) for key in ("monokaiSublime", "dracula2013"))
    require(len(m) == len(d) == 30, "historical settings census")
    global_matches = sorted(k for k, v in m[0]["settings"].items() if k in d[0]["settings"] and norm(v) == norm(d[0]["settings"][k]))
    exact = [i for i, (a, b) in enumerate(zip(m, d)) if a == b]
    normalized = [i for i, (a, b) in enumerate(zip(m, d)) if norm(a) == norm(b)]
    require(len(m[0]["settings"]) == len(d[0]["settings"]) == 15 and len(global_matches) == 14, "global settings drift")
    require(normalized == [6, 18, 19, 22, 26, 28, 29], "normalized ordered dictionary drift")
    original = plist(raw["originalMonokaiMirror"])
    require(len(original) == 22, "original mirror dictionary count")
    require(all(norm(original[i]) == norm(m[i]) for i in range(1, 22)),
            "original-to-gallery ordered scope drift")
    original_global = sorted(k for k, v in original[0]["settings"].items()
                             if norm(v) == norm(m[0]["settings"].get(k))
                             and norm(v) == norm(d[0]["settings"].get(k)))
    original_equal = [i for i in range(1, 22) if norm(original[i]) == norm(d[i])]
    require(len(original_global) == 5 and original_equal == [6, 18, 19],
            "original-to-Dracula scope drift")

    initial_css = raw["aceDraculaInitial"].decode()
    require("\nace-dracula .ace_gutter {" in initial_css, "historical malformed selector drift")
    initial = blocks(initial_css, ".ace-dracula")
    parent = blocks(raw["aceMonokaiParent"].decode(), ".ace-monokai")
    tomorrow = blocks(raw["aceTomorrowParent"].decode(), ".ace-tomorrow-night")
    css = source_css(raw["aceDraculaCurrent"].decode())
    local_path = ROOT / "hass_configurator/vendor/ace/theme-dracula.js"
    local = subprocess.check_output(["git", "show", "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c:" + local_path.relative_to(ROOT).as_posix()], cwd=ROOT)
    require(blob(local) == "75ad12708e8827f8f50963c5e1c788633a04bfd0",
            "delivered Dracula pin drift")
    require(delivered_css(local.decode()) == css, "source/delivered CSS drift")
    current = blocks(css, ".ace-dracula")
    current_monokai = blocks(source_css(raw["aceMonokaiCurrent"].decode()), ".ace-monokai")
    current_tomorrow = blocks(source_css(raw["aceTomorrowCurrent"].decode()), ".ace-tomorrow-night")
    shared = sorted(initial.keys() & parent.keys())
    equal = sorted(k for k in shared if initial[k] == parent[k])
    require(len(initial) == 32 and len(shared) == 31 and
            equal == [" .ace_cursor", " .ace_support.ace_class", " .ace_support.ace_type"],
            "initial CSS witness drift")
    require(all(current.get(k) == initial[k] for k in equal), "current CSS role drift")
    t_shared = sorted(initial.keys() & tomorrow.keys())
    t_equal = sorted(k for k in t_shared if initial[k] == tomorrow[k])
    require(len(t_shared) == 31 and not t_equal, "Tomorrow negative comparison drift")
    current_shared = sorted(current.keys() & current_monokai.keys())
    current_equal = sorted(k for k in current_shared if current[k] == current_monokai[k])
    current_t_shared = sorted(current.keys() & current_tomorrow.keys())
    current_t_equal = sorted(k for k in current_t_shared if current[k] == current_tomorrow[k])
    require(len(current) == 36 and len(current_shared) == 35 and current_equal == equal,
            "current Monokai CSS census drift")
    require(len(current_t_shared) == 35 and current_t_equal == [" .ace_indent-guide"],
            "current Tomorrow CSS census drift")
    colors = role_census(original, d, initial, current, COLOR_ROLES)
    styles = role_census(original, d, initial, current, STYLE_ROLES)
    require(len(colors) == 27 and sum(x["same_original"] for x in colors) == 6,
            "mapped original color role drift")
    require(len(styles) == 4 and all(x["same_original"] for x in styles),
            "mapped original style role drift")
    print(json.dumps({
        "sourceCheckout": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "status": "research-only", "clearance": "not-granted", "witnesses": evidence,
        "historicalDeliveredTree": "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c",
        "recommendationScope": "Historical R5.9a.5.2; superseded by D5 physical exclusion",
        "historical": {"settings": [len(m), len(d)], "globalMatches": global_matches, "exactDictionaryIndices": exact, "normalizedDictionaryIndices": normalized},
        "originalMirror": {"originalSettings": len(original), "nonGlobalGalleryEqual": 21,
                           "nonGlobalDraculaEqualIndices": original_equal,
                           "globalEqualKeys": original_global},
        "ace": {"initialMalformedGutterExcluded": True, "initialValidSelectors": len(initial),
                "initialMonokaiSharedSelectors": len(shared),
                "equalRetainedRoles": {key: initial[key] for key in equal},
                "initialTomorrowSharedSelectors": len(t_shared), "initialTomorrowEqual": t_equal,
                "currentSelectors": len(current), "currentMonokaiShared": len(current_shared),
                "currentMonokaiEqual": current_equal, "currentTomorrowShared": len(current_t_shared),
                "currentTomorrowEqual": current_t_equal,
                "deliveredGitBlob": blob(local), "deliveredSha256": hashlib.sha256(local).hexdigest(),
                "colorRoles": colors, "styleRoles": styles},
        "recommendation": "Elevated linked review; await existing Monokai scope answer, otherwise prefer separately approved optional Dracula exclusion over partial recolor; no independent clearance",
        "limitations": ["Author credit plus pinned gallery snapshot, not proof of the exact HTTP response received in 2013.", "Normalized scoped settings and flat CSS declaration equality, not copyright protectability or semantic equivalence.", "No new license, runtime, exclusion or author outreach."]
    }, indent=2))

if __name__ == "__main__":
    main()
