"""Bounded negative gate for identified iPlastic ICC, PHP, AutoIt and Ambiance payloads.

Inspect every supplied regular member, regardless of filename. Literal
base64 PNGs and standalone PNGs are parsed; arbitrary nested archives and
dynamic encodings are outside this gate. No payload bytes enter reports.
"""
import base64
import binascii
import hashlib
import zlib
import struct

try:
    from .audit_embedded_image_profiles import (
        DATA_BASE64, PNG, PROFILE_SHA, ORIGINAL_SHA, inspect_png, digest,
    )
    from .ace_asset_overlay import UPSTREAM_SHA, PHP_PINS, PHP_INTERMEDIATE, removed_php_rows, AUTOIT_PINS, removed_autoit_vocabulary
except ImportError:
    from audit_embedded_image_profiles import (
        DATA_BASE64, PNG, PROFILE_SHA, ORIGINAL_SHA, inspect_png, digest,
    )
    from ace_asset_overlay import UPSTREAM_SHA, PHP_PINS, PHP_INTERMEDIATE, removed_php_rows, AUTOIT_PINS, removed_autoit_vocabulary

try:
    from .ambiance_texture_overlay import removed_hits as removed_ambiance_hits
except ImportError:
    from ambiance_texture_overlay import removed_hits as removed_ambiance_hits

try:
    from .dark_theme_overlay import excluded_theme_hits
except ImportError:
    from dark_theme_overlay import excluded_theme_hits

MAX_MEMBER = 32 * 1024 * 1024
BLOCK = 1024 * 1024
OVERLAP = 64 * 1024
# Exact canonical URI prefix of the removed PNG; not just its profile name.
ORIGINAL_URI_MARKER = b"AAALEwEAmpwYAAAKT2lDQ1BQaG90b3Nob3AgSUNDIHByb2ZpbGUAAHja"


def png_hit(raw):
    if digest(raw) == ORIGINAL_SHA:
        return "original iPlastic PNG"
    if b"iCCP" not in raw:
        return None
    try:
        row = inspect_png(raw)
    except (ValueError, UnicodeError, zlib.error, struct.error):
        # A damaged unrelated image is not evidence of this particular ICC.
        # The exact old URI marker is checked separately.
        return None
    if any(p["sha256"] == PROFILE_SHA for p in row["profiles"]):
        return "removed ICC in PNG"
    return None


def inspect_bytes(raw):
    """Known original JS/PNG/profile or an ICC inside a literal PNG URI."""
    hits = set(removed_ambiance_hits(raw)) | set(excluded_theme_hits(raw))
    value = digest(raw)
    if value == UPSTREAM_SHA:
        hits.add("original iPlastic JS")
    if value in {original for original, _ in PHP_PINS.values()} | set(PHP_INTERMEDIATE.values()):
        hits.add("original PHP completion JS")
    if removed_php_rows(raw):
        hits.add("removed PHP completion description")
    if value in {original for original, _ in AUTOIT_PINS.values()}:
        hits.add("original AutoIt vocabulary JS")
    if removed_autoit_vocabulary(raw):
        hits.add("removed AutoIt vocabulary")
    if value == PROFILE_SHA:
        hits.add("removed standalone ICC")
    if raw.startswith(PNG):
        hit = png_hit(raw)
        if hit:
            hits.add(hit)
    for match in DATA_BASE64.finditer(raw):
        if match[1].lower() != b"png":
            continue
        if ORIGINAL_URI_MARKER in match[2]:
            hits.add("original iPlastic PNG marker")
        try:
            image = base64.b64decode(match[2], validate=True)
        except (ValueError, binascii.Error):
            continue
        hit = png_hit(image)
        if hit:
            hits.add(hit)
    return sorted(hits)


def inspect_stream(stream, size, archive_sha=None):
    """Read all bytes; large members use bounded overlapping literal scans.

    A large standalone PNG is explicitly rejected as uninspected, rather
    than silently claiming its ICC absence. Overlap covers the known small
    PNG and its canonical literal URI across chunk boundaries, not arbitrary
    encodings or arbitrarily long PNGs.
    """
    if size <= MAX_MEMBER:
        raw = stream.read()
        if len(raw) != size:
            raise ValueError("Truncated artifact member")
        hits = inspect_bytes(raw)
        if archive_sha and digest(raw) == archive_sha:
            hits.append("full upstream Ace archive")
        return sorted(set(hits)), False
    sha = hashlib.sha256()
    previous = b""
    hits = set()
    first = True
    count = 0
    for block in iter(lambda: stream.read(BLOCK), b""):
        if first and block.startswith(PNG):
            hits.add("oversized standalone PNG requires ICC inspection")
        first = False
        count += len(block)
        sha.update(block)
        window = previous + block
        hits.update(inspect_bytes(window))
        previous = window[-OVERLAP:]
    if count != size:
        raise ValueError("Truncated artifact member")
    if archive_sha and sha.hexdigest() == archive_sha:
        hits.add("full upstream Ace archive")
    if sha.hexdigest() in {original for original, _ in PHP_PINS.values()} | set(PHP_INTERMEDIATE.values()):
        hits.add("original PHP completion JS")
    if sha.hexdigest() in {original for original, _ in AUTOIT_PINS.values()}:
        hits.add("original AutoIt vocabulary JS")
    return sorted(hits), True
