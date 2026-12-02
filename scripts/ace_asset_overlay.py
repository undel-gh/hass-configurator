"""Deterministic, fail-closed Ace 1.45.2 asset overlays.

Remove only the pinned PNG iCCP chunk and nine reviewed PHP completion
rows (four DOM repairs, two deletions, three metadata corrections). No generic sanitization or upstream lock change.
"""
import base64
import re

try:
    from .audit_embedded_image_profiles import (
        DATA_BASE64, PNG, PROFILE_SHA, ORIGINAL_SHA, STRIPPED_SHA,
        digest, inspect_iccp, png_chunks,
    )
except ImportError:
    from audit_embedded_image_profiles import (
        DATA_BASE64, PNG, PROFILE_SHA, ORIGINAL_SHA, STRIPPED_SHA,
        digest, inspect_iccp, png_chunks,
    )

THEME = "theme-iplastic.js"
UPSTREAM_SHA = "8c98884b6bd39df240807826d4691b8614b92ec196b7e01cd30148406c89a4de"
DELIVERED_SHA = "7efb1f02234af4fa71dda3ecddbda80a476dd3e4bcbf0ef4974e6c973c2e5f0f"


def strip_iplastic_png(raw):
    """Remove exactly the reviewed iCCP chunk; keep all other bytes."""
    if len(raw) != 2798 or digest(raw) != ORIGINAL_SHA:
        raise ValueError("Unexpected iPlastic upstream PNG")
    chunks, trailing = png_chunks(raw)
    if trailing or [kind for kind, _, _ in chunks] != [
            b"IHDR", b"pHYs", b"iCCP", b"cHRM", b"IDAT", b"IEND"]:
        raise ValueError("Unexpected iPlastic PNG framing")
    profile = inspect_iccp(chunks[2][1])
    if profile != {"name": "Photoshop ICC profile", "size": 3144,
                   "sha256": PROFILE_SHA} or len(chunks[2][2]) != 2651:
        raise ValueError("Unexpected iPlastic ICC profile")
    delivered = PNG + b"".join(block for kind, _, block in chunks
                              if kind != b"iCCP")
    if len(delivered) != 147 or digest(delivered) != STRIPPED_SHA:
        raise ValueError("Unexpected delivered iPlastic PNG")
    return delivered


def transform_iplastic(raw):
    """Accept only the exact upstream JS, never an already overlaid file."""
    if digest(raw) != UPSTREAM_SHA:
        raise ValueError("Unexpected iPlastic upstream JS")
    matches = list(DATA_BASE64.finditer(raw))
    if len(matches) != 3 or any(m[1].lower() != b"png" for m in matches):
        raise ValueError("Unexpected iPlastic image inventory")
    candidates = []
    for match in matches:
        payload = base64.b64decode(match[2], validate=True)
        if base64.b64encode(payload) != match[2]:
            raise ValueError("Noncanonical iPlastic image encoding")
        if digest(payload) == ORIGINAL_SHA:
            candidates.append((match, payload))
    if len(candidates) != 1 or candidates[0][0] is not matches[1]:
        raise ValueError("Expected exactly one pinned iPlastic indent guide")
    match, payload = candidates[0]
    delivered = (raw[:match.start(2)] +
                 base64.b64encode(strip_iplastic_png(payload)) +
                 raw[match.end(2):])
    if digest(delivered) != DELIVERED_SHA:
        raise ValueError("Unexpected delivered iPlastic JS")
    return delivered


PHP_PINS = {
    "mode-php.js": ("86f8ab514746c51ab83bc5eb7d7e51fb72d6f5743eec2c69de1ba635815ecd07",
                    "ff69c89ea870eee2e076c8aeba2133622175a2d7aed8a44a1a9fd60365f7a242"),
    "mode-php_laravel_blade.js": ("ade0216ba1b8723bbf22b34193b4fff2dd55253c22032247a9d4039e6508098e",
                                  "a47828d6e593818abd4f89fc4c441660aff34d215d0507d785b3c3d537faa3e1"),
}
# Preserve the first remediation checkpoint as a separately verified boundary.
PHP_INTERMEDIATE = {
    "mode-php.js": "093329320651ac0650335c7578f8c056d04c88f354daa5e6ca160eed8aea54fc",
    "mode-php_laravel_blade.js": "811e660d800527b656a905488d72e825da244a9fcbc4d90ddb55e937157c751d",
}
PHP_METADATA_PINS = {
    b"confirm_extname_compiled": "0703e7b513abfbfa3b2bbd08eea790419d775b32e8dbc8df329a61ba4fe7c40f",
    b'"delete"': "a391b53e89651c4197c98f0479beb484f9451604df98d5b8864db5d9b777cf56",
    b"ucfirst": "8fdc117f4f4b35b4a300f61fbfc21a51721198384a9b7974add22c10deb683af",
    b"getKeywords": "a556b84372e56c4aecbf69d8802c7ddeb079cccbc2f2c7a92cd44b5e5da3229f",
    b"locale_get_keywords": "2fe553216c02320cfb1bd331f1a132e10b0db4055b1ce4576b9109a3f894840e",
}
PHP_REMOVED_KEYS = {b"confirm_extname_compiled", b'"delete"'}
PHP_LOCALE_KEYS = {b"getKeywords", b"locale_get_keywords"}
PHP_UCFIRST_DESCRIPTION = b'"Uppercase the first character of a string."'
PHP_ROW_PINS = {
    b"dom_document_schema_validate_file": "b2597b18244d0684f00a1bbf2d7a41a5a1c2e94955c642996fa440dfe6985676",
    b"dom_document_schema_validate": "f1dd432eed2472f994b0a7e78f2bcb1406c8d6b81dc6f769502de997be3f88c8",
    b"dom_document_relaxNG_validate_file": "55b856396d726375f63fb62d83ea9fdb447f6903e7f9dcc5c4625136eace5c8e",
    b"dom_document_relaxNG_validate_xml": "81f4ba17889ae89cbfcc894ecfe9e5b4d08d611c0383786a582fa8399c22ffb3",
}
# Exact minified JS row framing. No parsing or execution of arbitrary JS.
PHP_STRING = rb'"(?:[^"\\]|\\.)*"'
PHP_ROW = re.compile(
    rb'(?<=[,{])(?P<key>' + b"|".join(PHP_ROW_PINS) +
    rb'):\[(?P<sig>' + PHP_STRING + rb'),(?P<desc>' + PHP_STRING + rb')\]'
)


PHP_METADATA_ROW = re.compile(
    rb'(?<=[,{])(?P<key>' + b"|".join(PHP_METADATA_PINS) +
    rb'):\[(?P<sig>' + PHP_STRING + rb'),(?P<desc>' + PHP_STRING + rb')\]'
)


def removed_php_rows(raw):
    """Return exact obsolete row identities, including renamed carriers."""
    hits = []
    for pattern, pins in ((PHP_ROW, PHP_ROW_PINS),
                          (PHP_METADATA_ROW, PHP_METADATA_PINS)):
        if not any(key in raw for key in pins):
            continue
        hits.extend(match["key"] for match in pattern.finditer(raw)
                    if digest(match[0]) == pins[match["key"]])
    return hits


def transform_php_metadata(raw):
    """Apply the five exact metadata dispositions to the first overlay."""
    matches = list(PHP_METADATA_ROW.finditer(raw))
    if (len(matches) != len(PHP_METADATA_PINS)
            or {m["key"] for m in matches} != set(PHP_METADATA_PINS)
            or any(digest(m[0]) != PHP_METADATA_PINS[m["key"]]
                   for m in matches)):
        raise ValueError("Unexpected PHP metadata row inventory")
    for match in reversed(matches):
        key = match["key"]
        start, end = match.span()
        if key in PHP_REMOVED_KEYS:
            if raw[start-1:start] != b",":
                raise ValueError("Unexpected PHP metadata row separator")
            start -= 1
            replacement = b""
        elif key in PHP_LOCALE_KEYS:
            if not match["sig"].endswith(b' {"'):
                raise ValueError("Unexpected PHP locale signature suffix")
            replacement = key + b':[' + match["sig"][:-3] + b'",""]'
        else:
            replacement = key + b':[' + match["sig"] + b',' + PHP_UCFIRST_DESCRIPTION + b']'
        raw = raw[:start] + replacement + raw[end:]
    return raw


def transform_php(name, raw):
    """Apply both reviewed stages, verifying each exact byte boundary."""
    original, expected = PHP_PINS[name]
    if digest(raw) != original:
        raise ValueError("Unexpected PHP upstream JS: " + name)
    matches = list(PHP_ROW.finditer(raw))
    if (len(matches) != len(PHP_ROW_PINS)
            or {m["key"] for m in matches} != set(PHP_ROW_PINS)
            or any(digest(m[0]) != PHP_ROW_PINS[m["key"]]
                   or not m["sig"].endswith(b' */"') for m in matches)):
        raise ValueError("Unexpected malformed PHP row inventory")
    delivered = PHP_ROW.sub(lambda m: m["key"] + b':[' + m["sig"][:-4] + b'",""]', raw)
    if digest(delivered) != PHP_INTERMEDIATE[name]:
        raise ValueError("Unexpected intermediate PHP JS: " + name)
    delivered = transform_php_metadata(delivered)
    if digest(delivered) != expected or removed_php_rows(delivered):
        raise ValueError("Unexpected delivered PHP JS: " + name)
    return delivered


def apply_overlay(name, raw):
    """Transform only approved upstream members; all others are exact."""
    if name == THEME:
        return transform_iplastic(raw)
    if name in PHP_PINS:
        return transform_php(name, raw)
    return raw
