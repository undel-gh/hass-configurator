"""Bounded, offline PNG/ICC inventory; not a general image or rights validator."""
import argparse
import base64
import binascii
import hashlib
import json
from pathlib import Path
import re
import struct
import zlib

PNG = b"\x89PNG\r\n\x1a\n"
MAX_PROFILE = 16 * 1024 * 1024
DATA_START = re.compile(rb"data:image/", re.I)
DATA_BASE64 = re.compile(rb"data:image/([a-z0-9.+-]+);base64,([a-z0-9+/]+={0,2})", re.I)
TEXT_SUFFIXES = {".js", ".css", ".html", ".svg", ".py", ".json", ".xml", ".txt", ".md"}
RASTER_SUFFIXES = {".png", ".gif", ".jpg", ".jpeg", ".webp", ".ico", ".avif", ".bmp", ".tif", ".tiff"}
THEME = re.compile(r"vendor/ace/theme-[^/]+\.js\Z")
PROFILE_SHA = "3f6d674174f3804eb0dabdac90ae17486e898c5063a66f861c116ea033da8301"
ORIGINAL_SHA = "57e684600581437dffbfd4e56dad91b9ab9ee9092e4b0bd3e8bfe6040230003b"
STRIPPED_SHA = "04c89454e9be7b06913724f78b478b88b1362d6ebe246f55bcc9bf2346e7eba6"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def png_chunks(raw):
    if not raw.startswith(PNG):
        raise ValueError("Invalid PNG signature")
    pos = len(PNG)
    chunks = []
    while pos + 12 <= len(raw):
        size, kind = struct.unpack_from(">I4s", raw, pos)
        end = pos + 12 + size
        if end > len(raw):
            raise ValueError("Truncated PNG chunk")
        data = raw[pos + 8:end - 4]
        if zlib.crc32(kind + data) != struct.unpack_from(">I", raw, end - 4)[0]:
            raise ValueError("PNG CRC mismatch: " + repr(kind))
        chunks.append((kind, data, raw[pos:end]))
        pos = end
        if kind == b"IEND":
            if data or chunks[0][0] != b"IHDR" or len(chunks[0][1]) != 13:
                raise ValueError("Invalid PNG framing")
            if not any(k == b"IDAT" for k, _, _ in chunks):
                raise ValueError("Missing IDAT")
            return chunks, raw[pos:]
    raise ValueError("Missing IEND")


def inspect_iccp(data):
    name, sep, compressed = data.partition(b"\0")
    if not sep or not 1 <= len(name) <= 79 or not compressed or compressed[0] != 0:
        raise ValueError("Invalid iCCP header")
    decoder = zlib.decompressobj()
    profile = decoder.decompress(compressed[1:], MAX_PROFILE + 1)
    if (len(profile) > MAX_PROFILE or not decoder.eof or decoder.unused_data
            or decoder.unconsumed_tail):
        raise ValueError("Invalid or oversized iCCP stream")
    if (len(profile) < 128 or profile[36:40] != b"acsp"
            or struct.unpack_from(">I", profile)[0] != len(profile)):
        raise ValueError("Invalid ICC header")
    return {"name": name.decode("latin1"), "size": len(profile), "sha256": digest(profile)}


def inspect_png(raw):
    chunks, trailing = png_chunks(raw)
    profiles = [inspect_iccp(data) for kind, data, _ in chunks if kind == b"iCCP"]
    if len(profiles) > 1:
        raise ValueError("Multiple iCCP chunks")
    width, height = struct.unpack_from(">II", chunks[0][1])
    result = {"format": "png", "size": len(raw), "sha256": digest(raw),
              "width": width, "height": height, "profiles": profiles,
              "chunks": [kind.decode("ascii") for kind, _, _ in chunks],
              "trailing_bytes": len(trailing)}
    if profiles and not trailing:
        stripped = PNG + b"".join(block for kind, _, block in chunks if kind != b"iCCP")
        result["strip_candidate"] = {"size": len(stripped), "sha256": digest(stripped)}
    return result


def scan_tree(root):
    if not root.is_dir():
        raise ValueError("Missing scan root")
    images, issues, themes, opaque = [], [], [], []
    files = 0

    def inspect(raw, mime, path, location, depth=0):
        entry = {"path": path, "location": location}
        try:
            if mime == "png":
                images.append({**entry, **inspect_png(raw)})
            elif mime in {"svg", "svg+xml"}:
                images.append({**entry, "format": "svg", "sha256": digest(raw)})
                if re.search(rb"color-profile|icc-color|data:application/[^,;]*icc", raw, re.I):
                    issues.append({**entry, "reason": "SVG color-profile reference requires review"})
                if depth >= 3:
                    issues.append({**entry, "reason": "SVG nesting limit"})
                else:
                    scan_text(raw, path, location, depth + 1)
            elif mime == "gif":
                if not raw.startswith((b"GIF87a", b"GIF89a")):
                    raise ValueError("Invalid GIF signature")
                images.append({**entry, "format": "gif", "sha256": digest(raw)})
                if b"ICCRGBG1012" in raw:
                    issues.append({**entry, "reason": "GIF ICC application identifier requires review"})
            else:
                images.append({**entry, "format": mime, "sha256": digest(raw)})
                issues.append({**entry, "reason": "Image format not parsed for ICC"})
        except (ValueError, UnicodeError, zlib.error, struct.error) as exc:
            issues.append({**entry, "reason": str(exc)})

    def scan_text(raw, path, location, depth=0):
        for start in DATA_START.finditer(raw):
            where = location + ":" + str(start.start())
            match = DATA_BASE64.match(raw, start.start())
            if not match:
                issues.append({"path": path, "location": where,
                               "reason": "Nonliteral/non-base64 image URI"})
                continue
            try:
                payload = base64.b64decode(match[2], validate=True)
                if base64.b64encode(payload) != match[2]:
                    raise ValueError("Noncanonical base64")
            except (ValueError, binascii.Error) as exc:
                issues.append({"path": path, "location": where, "reason": str(exc)})
                continue
            inspect(payload, match[1].decode("ascii").lower(), path, where, depth)

    for file in sorted(root.rglob("*")):
        if file.is_symlink():
            raise ValueError("Unexpected symlink: " + str(file))
        if not file.is_file() or "__pycache__" in file.parts or file.suffix == ".pyc":
            continue
        files += 1
        path = file.relative_to(root).as_posix()
        raw = file.read_bytes()
        suffix = file.suffix.lower()
        if THEME.fullmatch(path):
            themes.append(path)
        if raw.startswith(PNG) or suffix == ".png":
            inspect(raw, "png", path, "file")
        elif suffix in {".icc", ".icm"} or raw[36:40] == b"acsp":
            issues.append({"path": path, "location": "file", "reason": "Standalone ICC candidate",
                           "sha256": digest(raw)})
        elif suffix in RASTER_SUFFIXES:
            inspect(raw, suffix[1:], path, "file")
        elif suffix == ".svg":
            inspect(raw, "svg", path, "file")
        elif suffix in TEXT_SUFFIXES:
            scan_text(raw, path, "text")
        else:
            opaque.append(path)
    return {"files_read": files, "theme_files": themes, "images": images,
            "issues": issues, "opaque_files": opaque,
            "limitations": ["Literal base64 image URIs and standalone image candidates only; no JS execution.",
                            "PNG CRC/framing and ICC header/hash checks, not full raster validation.",
                            "GIF/SVG marker review only; other image formats, fonts, archives and dynamic encodings not cleared.",
                            "No license clearance, package/image layer inspection or browser equivalence implied."]}


def check_iplastic_baseline(report):
    themes = report["theme_files"]
    images = [row for row in report["images"] if THEME.fullmatch(row["path"])]
    if (len(themes) != 46 or len(images) != 83 or any(row["format"] != "png" for row in images)
            or any(THEME.fullmatch(row["path"]) for row in report["issues"])
            or any(row["trailing_bytes"] for row in images)):
        raise ValueError("Retained theme image coverage drift")
    hits = [row for row in images if row["profiles"]]
    if (len(hits) != 1 or hits[0]["path"] != "vendor/ace/theme-iplastic.js"
            or hits[0]["sha256"] != ORIGINAL_SHA
            or hits[0]["profiles"] != [{"name": "Photoshop ICC profile", "size": 3144, "sha256": PROFILE_SHA}]
            or hits[0].get("strip_candidate") != {"size": 147, "sha256": STRIPPED_SHA}):
        raise ValueError("iPlastic profile baseline drift")
    return {"themes": len(themes), "png_occurrences": len(images), "profile_occurrences": len(hits),
            "license_status": "review-open"}


def check_iplastic_delivered(report):
    """Pin delivered theme coverage and reject parsed ICCs in the package."""
    themes = report["theme_files"]
    images = [row for row in report["images"] if THEME.fullmatch(row["path"])]
    if (len(themes) != 46 or len(images) != 83 or any(row["format"] != "png" for row in images)
            or any(THEME.fullmatch(row["path"]) for row in report["issues"])
            or any(row["trailing_bytes"] for row in images)):
        raise ValueError("Retained theme image coverage drift")
    if any(row.get("profiles") or row["sha256"] == ORIGINAL_SHA for row in report["images"]):
        raise ValueError("Unexpected ICC-bearing or original iPlastic PNG")
    if any(row["reason"] == "Standalone ICC candidate" for row in report["issues"]):
        raise ValueError("Unexpected standalone ICC profile")
    target = [row for row in images if row["path"] == "vendor/ace/theme-iplastic.js"]
    if len(target) != 3 or sum(row["sha256"] == STRIPPED_SHA for row in target) != 1:
        raise ValueError("Delivered iPlastic PNG identity drift")
    return {"themes": len(themes), "png_occurrences": len(images),
            "profile_occurrences": 0, "license_status": "review-open"}


def check_ambiance_delivered(report):
    try:
        from .ambiance_texture_overlay import ORIGINAL_TEXTURE, DELIVERED_TEXTURE, GUIDES
    except ImportError:
        from ambiance_texture_overlay import ORIGINAL_TEXTURE, DELIVERED_TEXTURE, GUIDES
    images = report["images"]
    target = [row for row in images if row["path"] == "vendor/ace/theme-ambiance.js"]
    if ([row["sha256"] for row in target] != [DELIVERED_TEXTURE, *GUIDES]
            or any(row["sha256"] == ORIGINAL_TEXTURE for row in images)
            or sum(row["sha256"] == DELIVERED_TEXTURE for row in images) != 1
            or any(row.get("profiles") or row.get("trailing_bytes") for row in target)):
        raise ValueError("Delivered Ambiance PNG identity/absence drift")
    return {"texture_sha256": DELIVERED_TEXTURE, "guide_sha256": list(GUIDES),
            "old_texture_occurrences": 0, "license_status": "review-open"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1] / "hass_configurator")
    parser.add_argument("--output", type=Path, required=True)
    checks = parser.add_mutually_exclusive_group()
    checks.add_argument("--check-iplastic-baseline", action="store_true")
    checks.add_argument("--check-iplastic-delivered", action="store_true")
    parser.add_argument("--check-ambiance-delivered", action="store_true")
    args = parser.parse_args()
    report = scan_tree(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.check_iplastic_baseline:
        report["iplastic_baseline"] = check_iplastic_baseline(report)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.check_iplastic_delivered:
        report["iplastic_delivered"] = check_iplastic_delivered(report)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.check_ambiance_delivered:
        report["ambiance_delivered"] = check_ambiance_delivered(report)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Image inventory:", len(report["images"]), "images;", len(report["issues"]), "review candidates")


if __name__ == "__main__":
    main()
