"""R5.9a.5.4 exact catalog metadata-only overlays and excluded payload gates."""
import hashlib
import json
import re

EXCLUDED = ("theme-kr_theme.js", "theme-kuroir.js", "theme-monokai.js", "theme-dracula.js")
IDS = {name[6:-3] for name in EXCLUDED}
CATALOG_PINS = {
    "ext-themelist.js": (
        "a7f2c3971d3fb97c139a57a43eeb80eb77f27aed3dad23227114b132c90b2fa2",
        "46a9761e3d24e9ecc18c3fb3df1195c9bb69c1f53b6f36c2946af37aa66c18f7",
    ),
    "ext-options.js": (
        "f666b3d399021116628b1ebedb887850d468555f7d023ec1f7c5b79bc96bdf6d",
        "12a62eb29cbbca569b738808f834687c8023d74c1eb64298fde89143c1e50190",
    ),
    "ext-settings_menu.js": (
        "f8e80d1adee370523f52010ae697fdc126ca219cc38af4d0cef2dbea602e5526",
        "653593f541eab673a2ad3c225d5930aa4b7f8a25f7cd740a7d9c3d69d6c464a1",
    ),
    "ext-textarea.js": (
        "35bb441b3c78cbd1f4e2aad0d7549062615044b60d1f976900dbaaee3ba4c82e",
        "aa15f1b26c9f6f7ac202f10f9c930a32e334284ad7e4c947b11ef69bdc40c448",
    ),
}
REMOVED_SHA = {
    "theme-kr_theme.js": "f19940a65591c8da719215e6d3d206430892b74d295dc9abed7eda87cff07451",
    "theme-kuroir.js": "59e7d61d45d8018be08c23f4483de0e037fed151d499063a128469abe29370ee",
    "theme-monokai.js": "418b51182005d851256bdc39a7095a1202afb9fdd2100aa4f9075b9623fb1c15",
    "theme-dracula.js": "242d9d64ed144d21dfc624fcac105bbc49d167d98ae6e58dbd421632bbf659ac",
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def replace_once(raw, old, new):
    if raw.count(old) != 1:
        raise ValueError("Unexpected dark theme catalog anchor")
    return raw.replace(old, new, 1)


def transform_catalog(name, raw):
    original, delivered = CATALOG_PINS[name]
    if digest(raw) != original:
        raise ValueError("Unexpected upstream theme catalog: " + name)
    if name == "ext-textarea.js":
        result = replace_once(raw, b'kr_theme:"Kr Theme",', b'')
        result = replace_once(result, b'monokai:"Monokai"', b'tomorrow_night:"Tomorrow Night"')
    else:
        matches = list(re.finditer(rb'var r=(\[\["Chrome"\][\s\S]*?\]\]);t\.themesByName', raw))
        if len(matches) != 1:
            raise ValueError("Unexpected theme catalog array")
        entries = json.loads(matches[0][1])
        def theme_id(entry):
            return entry[1] if len(entry) > 1 and entry[1] else entry[0].replace(" ", "_").lower()
        filtered = [entry for entry in entries if theme_id(entry) not in IDS]
        if len(entries) != 43 or len(filtered) != 39 or sum(theme_id(e) == "tomorrow_night" for e in filtered) != 1:
            raise ValueError("Unexpected theme catalog partition")
        result = replace_once(raw, matches[0][1], json.dumps(filtered, ensure_ascii=False, separators=(",", ":")).encode())
    if digest(result) != delivered:
        raise ValueError("Unexpected delivered theme catalog: " + name)
    return result


def excluded_theme_hits(raw):
    """Bounded filename-independent exact carriers and CSS/module definitions.
    Names in migration metadata alone are not payloads. Shared guides are retained.
    """
    hits = []
    if digest(raw) in REMOVED_SHA.values():
        hits.append("excluded dark theme carrier digest")
    for theme in IDS:
        module = ("ace/theme/" + theme).encode()
        css = (".ace-" + theme.replace("_", "-")).encode()
        module_definition = module in raw and re.search(
            rb"""(?:ace\.)?define\s*\(\s*['"]""" + module + rb"""(?:-css)?['"]""", raw)
        css_marker = css in raw and re.search(
            re.escape(css) + rb"(?=[\s.{:#,\[>+~]|\\n)", raw)
        if module_definition or css_marker:
            hits.append("excluded theme definition: " + theme)
    return sorted(hits)


def scan_theme_tree(root):
    """Scan all application regular files, not only the vendor subtree."""
    count = 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("Unexpected application symlink during dark theme scan")
        if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.stat().st_size > 16 * 1024 * 1024:
            raise ValueError("Oversized application file during dark theme scan: " + str(path))
        raw = path.read_bytes()
        hits = excluded_theme_hits(raw)
        if path.name in EXCLUDED or hits:
            raise ValueError("Excluded theme payload: " + str(path.relative_to(root)) + " " + str(hits))
        count += 1
    return {"files": count, "hits": [], "status": "bounded-application-absence"}
