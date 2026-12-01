"""Deterministic, fail-closed Ace 1.45.2 iPlastic asset overlay.

Only the pinned PNG iCCP chunk is removed. No image re-encoding, generic
metadata sanitization, network access or changes to the upstream npm lock.
"""
import base64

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


def apply_overlay(name, raw):
    """Transform the one approved upstream member; all others are exact."""
    return transform_iplastic(raw) if name == THEME else raw
