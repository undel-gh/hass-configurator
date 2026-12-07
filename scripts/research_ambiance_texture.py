#!/usr/bin/env python3
"""R5.9a.1 independent texture candidate; never write a transformed Ace bundle."""
import argparse
import base64
from collections import Counter
import json
from pathlib import Path
import struct
import subprocess
import zlib

try:
    from . import generate_ambiance_texture as generator
    from .ambiance_texture_overlay import historical_ambiance, transform_ambiance, verify_delivered, removed_hits
    from .audit_embedded_image_profiles import png_chunks
    from .research_priority_remediation import (
        ROOT, REGISTER, TEXTURE, read_pinned, pngs, require, sha, syntax_only,
        texture_candidate,
    )
except ImportError:
    import generate_ambiance_texture as generator
    from ambiance_texture_overlay import historical_ambiance, transform_ambiance, verify_delivered, removed_hits
    from audit_embedded_image_profiles import png_chunks
    from research_priority_remediation import (
        ROOT, REGISTER, TEXTURE, read_pinned, pngs, require, sha, syntax_only,
        texture_candidate,
    )

NEW_SHA = "961b10c3f9f8370b7e6d93af56fe8c337a839f092fb85af005e7f40711113d1f"
OLD_CARRIER = "6e312c0ce3b3118edd543b858c7aade7c53dbae222b4e92fe9014fe8b7d3ab60"
GENERATOR_SHA = "1a7a0e86c756c138377654b82b2c2879021fb230d0b215ea3e5f87a3135eda7b"


def verify_texture(raw):
    require(len(raw) == 1196 and sha(raw) == NEW_SHA, "Independent texture identity drift")
    chunks, trailing = png_chunks(raw)
    require(not trailing and [k for k, _, _ in chunks] ==
            [b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND"], "Independent PNG framing drift")
    data = {k: v for k, v, _ in chunks}
    require(struct.unpack(">IIBBBBB", data[b"IHDR"]) == (64, 64, 2, 3, 0, 0, 0),
            "Independent PNG dimensions/format drift")
    require(data[b"PLTE"] == bytes((0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255))
            and data[b"tRNS"] == bytes((3, 6, 3, 6)), "Independent palette/alpha drift")
    rows = zlib.decompress(data[b"IDAT"])
    require(len(rows) == 64 * 17 and all(rows[i] == 0 for i in range(0, len(rows), 17)),
            "Independent PNG rows drift")
    counts = Counter((value >> shift) & 3 for i, value in enumerate(rows)
                     if i % 17 for shift in (6, 4, 2, 0))
    require(counts == {0: 1001, 1: 1013, 2: 1066, 3: 1016}, "Independent pixel census drift")
    return {"size": len(raw), "sha256": sha(raw), "width": 64, "height": 64,
            "pixel_counts": dict(sorted(counts.items())), "alpha_values": [3, 6],
            "chunks": [k.decode() for k, _, _ in chunks]}


def candidate(original, generated):
    require(sha(original) == OLD_CARRIER, "Ambiance baseline carrier drift")
    verify_texture(generated)
    _, old = texture_candidate(original)
    images = pngs(original)
    first, source = images[0]
    require(sha(source) == TEXTURE and len(source) == 17742, "Ambiance original texture drift")
    output = original[:first.start(1)] + base64.b64encode(generated) + original[first.end(1):]
    actual = [image for _, image in pngs(output)]
    require(actual == [generated, images[1][1], images[2][1]]
            and source not in output and first[1] not in output,
            "Ambiance candidate image closure drift")
    # Prove exactly the encoded payload changed; no CSS declaration/guide edits.
    out_first = pngs(output)[0][0]
    require(output[:out_first.start(1)] == original[:first.start(1)]
            and output[out_first.end(1):] == original[first.end(1):],
            "Ambiance unrelated carrier bytes changed")
    return output, {"original_sha256": sha(original), "candidate_sha256": sha(output),
                    "original_bytes": len(original), "candidate_bytes": len(output),
                    "removed_texture_sha256": TEXTURE, "remaining_guide_sha256": old["other_png_sha256"],
                    "syntax": syntax_only(output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--ace", type=Path, required=True)
    args = parser.parse_args()
    require(sha(Path(generator.__file__).read_bytes()) == GENERATOR_SHA, "Generator source drift")
    generated = generator.generate()
    require(generated == generator.generate(), "Texture reproducibility drift")
    report = verify_texture(generated)
    data = read_pinned(json.loads(REGISTER.read_text("utf-8")))
    original = historical_ambiance(args.ace)
    live = data["hass_configurator/vendor/ace/theme-ambiance.js"]
    derived, carrier = candidate(original, generated)
    require(derived == transform_ambiance(original) == live, "Ambiance delivered/research overlay mismatch")
    verify_delivered(live)
    # Full regular application-tree scan; include metadata/notices, not caches.
    hits = []
    files = 0
    for path in sorted((ROOT / "hass_configurator").rglob("*")):
        require(not path.is_symlink(), "Unexpected application symlink")
        if not path.is_file() or "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        require(path.stat().st_size <= 16 * 1024 * 1024, "Oversized application member")
        files += 1
        reasons = removed_hits(path.read_bytes())
        if reasons:
            hits.append({"path": path.relative_to(ROOT).as_posix(), "reasons": reasons})
    require(not hits, "Original Ambiance texture remains in application")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    preview = args.output.with_name("ambiance-independent-texture.png")
    preview.write_bytes(generated)
    result = {"source_checkout": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "status": "delivered-texture-overlay-verified", "clearance": "not-granted",
        "application_scan": {"files": files, "hits": hits},
        "generator_sha256": GENERATOR_SHA, "texture": report, "carrier": carrier,
        "inputs": ["first-party functional specification", "fixed public seed", "Python standard library"],
        "limitations": ["Original pixels not used by generator; overlay probe reads only to verify exact target.",
                        "Source overlay and bounded application scan only; installed, layer, browser and legal review separate."]}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
