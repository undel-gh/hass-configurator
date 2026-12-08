#!/usr/bin/env python3
"""Pinned scoped lineage witnesses; no copyright or license conclusion."""
import hashlib
import json
import plistlib
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PINS = {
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

def blocks(css, prefix):
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    result = {}
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        declarations = tuple(sorted(re.sub(r"\s+", "", item).lower()
                                    for item in body.split(";") if item.strip()))
        for part in selector.split(","):
            part = part.strip()
            if part == prefix or part.startswith(prefix + " ") or part.startswith(prefix + "."):
                result[part[len(prefix):].strip()] = declarations
    return result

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
    initial = blocks(raw["aceDraculaInitial"].decode(), ".ace-dracula")
    parent = blocks(raw["aceMonokaiParent"].decode(), ".ace-monokai")
    tomorrow = blocks(raw["aceTomorrowParent"].decode(), ".ace-tomorrow-night")
    current = blocks(raw["aceDraculaCurrent"].decode(), ".ace-dracula")
    shared = sorted(initial.keys() & parent.keys())
    equal = sorted(k for k in shared if initial[k] == parent[k])
    require(len(shared) == 32 and equal == [".ace_cursor", ".ace_support.ace_class", ".ace_support.ace_type"], "initial CSS witness drift")
    require(all(current.get(k) == initial[k] for k in equal), "current CSS role drift")
    t_shared = sorted(initial.keys() & tomorrow.keys())
    t_equal = sorted(k for k in t_shared if initial[k] == tomorrow[k])
    require(len(t_shared) == 32 and not t_equal, "Tomorrow negative comparison drift")
    print(json.dumps({
        "sourceCheckout": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "status": "research-only", "clearance": "not-granted", "witnesses": evidence,
        "historical": {"settings": [len(m), len(d)], "globalMatches": global_matches, "exactDictionaryIndices": exact, "normalizedDictionaryIndices": normalized},
        "ace": {"initialMonokaiSharedSelectors": len(shared), "equalRetainedRoles": {key: initial[key] for key in equal}, "initialTomorrowSharedSelectors": len(t_shared), "initialTomorrowEqual": t_equal},
        "recommendation": "Tomorrow Night primary research candidate; Dracula inherited Monokai scope unresolved",
        "limitations": ["Author credit plus pinned gallery snapshot, not proof of the exact HTTP response received in 2013.", "Normalized scoped settings and flat CSS declaration equality, not copyright protectability or semantic equivalence.", "No new license, runtime, exclusion or author outreach."]
    }, indent=2))

if __name__ == "__main__":
    main()
