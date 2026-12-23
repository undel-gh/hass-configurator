"""Pinned Ambiance texture-only overlay and bounded removed-payload witnesses."""
import base64
import binascii
import hashlib
import json
from pathlib import Path
import re
import tarfile

try:
    from .generate_ambiance_texture import generate
except ImportError:
    from generate_ambiance_texture import generate

AMBIANCE = "theme-ambiance.js"
ORIGINAL_CARRIER = "6e312c0ce3b3118edd543b858c7aade7c53dbae222b4e92fe9014fe8b7d3ab60"
DELIVERED_CARRIER = "4f4e1a5668f1d65e4499f8a58293bc7a044f6c022f77107a5a640118fb19bdc0"
ORIGINAL_TEXTURE = "4ed23eedcffab565677aac0e6a13aa69b5a86b9bbb154a2be0018f2d23a308df"
DELIVERED_TEXTURE = "961b10c3f9f8370b7e6d93af56fe8c337a839f092fb85af005e7f40711113d1f"
GUIDES = (
    "b4de62917e8dbc886834b47f0af620bf0c6252f090ad0c29acfd0d10abf12fe7",
    "7302a6836a6f8913089eeca3d4b0ccb43179cfa1b475f9708987e339fd257ae8",
)
ORIGINAL_SIZE = 17742
ORIGINAL_BASE64_SIZE = 23656
PNG = b"\x89PNG\r\n\x1a\n"
B64_PNG = b"iVBORw0KGgo"
DATA = re.compile(rb"data:image/png;base64,([A-Za-z0-9+/]+={0,2})", re.I)
LOCK = Path(__file__).resolve().parents[1] / "docs/ace-builds-1.45.2-lock.json"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def images(raw):
    rows = []
    for match in DATA.finditer(raw):
        payload = base64.b64decode(match[1], validate=True)
        require(base64.b64encode(payload) == match[1], "Noncanonical Ambiance image")
        rows.append((match, payload))
    require(len(rows) == 3, "Ambiance image census drift")
    require(tuple(sha(png) for _, png in rows[1:]) == GUIDES,
            "Ambiance indent guides drift")
    return rows


def verify_delivered(raw):
    require(len(raw) == 6657 and sha(raw) == DELIVERED_CARRIER,
            "Ambiance delivered carrier drift")
    rows = images(raw)
    require(rows[0][1] == generate() and sha(rows[0][1]) == DELIVERED_TEXTURE,
            "Ambiance generated texture drift")
    require(not removed_hits(raw), "Removed Ambiance payload in delivered carrier")
    return rows


def transform_ambiance(raw):
    require(len(raw) == 28717 and sha(raw) == ORIGINAL_CARRIER,
            "Ambiance original carrier drift")
    rows = images(raw)
    match, old = rows[0]
    require(len(old) == ORIGINAL_SIZE and sha(old) == ORIGINAL_TEXTURE,
            "Ambiance original texture drift")
    prefix = b'background-image: url(\\"'
    suffix = b'\\");'
    require(raw[match.start()-len(prefix):match.start()] == prefix
            and raw[match.end():match.end()+len(suffix)] == suffix,
            "Ambiance declaration boundary drift")
    png = generate()
    require(len(png) == 1196 and sha(png) == DELIVERED_TEXTURE,
            "Ambiance generator output drift")
    result = raw[:match.start(1)] + base64.b64encode(png) + raw[match.end(1):]
    actual = verify_delivered(result)
    other = actual[0][0]
    require(result[:other.start(1)] == raw[:match.start(1)]
            and result[other.end(1):] == raw[match.end(1):]
            and [p for _, p in actual[1:]] == [p for _, p in rows[1:]],
            "Ambiance unrelated carrier bytes changed")
    return result


def historical_ambiance(archive):
    """Read only the exact old carrier from the verified full archive; never persist it."""
    lock = json.loads(LOCK.read_text("utf-8"))
    archive = Path(archive)
    raw = archive.read_bytes()
    require(sha(raw) == lock["sha256"]
            and "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode() == lock["npm_integrity"],
            "Ambiance historical archive identity drift")
    with tarfile.open(archive, "r:gz") as tar:
        name = "package/src-min-noconflict/" + AMBIANCE
        members = [member for member in tar.getmembers() if member.name == name]
        require(len(members) == 1 and members[0].isfile() and members[0].size == 28717,
                "Ambiance historical member drift")
        original = tar.extractfile(members[0]).read()
    require(sha(original) == ORIGINAL_CARRIER and lock["files_sha256"][AMBIANCE] == ORIGINAL_CARRIER,
            "Ambiance historical carrier pin drift")
    return original


def removed_hits(raw):
    """Exact raw PNG or canonical contiguous base64, independent of path/MIME.

    The known complete payloads fit the distribution scanner's 64 KiB overlap.
    Not a detector for arbitrary re-encoding, pixel similarity, or nested archives.
    """
    hits = set()
    if len(raw) == 28717 and sha(raw) == ORIGINAL_CARRIER:
        hits.add("original Ambiance JS")
    for marker, size, encoded in ((PNG, ORIGINAL_SIZE, False),
                                   (B64_PNG, ORIGINAL_BASE64_SIZE, True)):
        start = 0
        while True:
            pos = raw.find(marker, start)
            if pos < 0:
                break
            candidate = raw[pos:pos + size]
            start = pos + 1
            if len(candidate) != size:
                continue
            if encoded:
                try:
                    decoded = base64.b64decode(candidate, validate=True)
                except (ValueError, binascii.Error):
                    continue
                if base64.b64encode(decoded) != candidate:
                    continue
            else:
                decoded = candidate
            if sha(decoded) == ORIGINAL_TEXTURE:
                hits.add("original Ambiance PNG base64" if encoded else "original Ambiance PNG bytes")
    return sorted(hits)
