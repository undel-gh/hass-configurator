#!/usr/bin/env python3
"""Independent, deterministic low-contrast texture; no upstream inputs."""
import argparse
import hashlib
from pathlib import Path
import struct
import zlib

WIDTH = HEIGHT = 64
SEED = b"hass-configurator:ambiance:neutral-grain:v1"
PALETTE = bytes((0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255))
ALPHA = bytes((3, 6, 3, 6))


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def packed_indices():
    # Four two-bit pixels per byte; SHA-256 counter stream, not source imagery.
    return b"".join(hashlib.sha256(SEED + struct.pack(">I", counter)).digest()
                    for counter in range(WIDTH * HEIGHT // 128))


def generate():
    pixels = packed_indices()
    stride = WIDTH // 4
    rows = b"".join(b"\0" + pixels[i:i + stride]
                    for i in range(0, len(pixels), stride))
    # Canonical single final stored DEFLATE block, independent of zlib's compressor.
    stream = (b"\x78\x01\x01" + struct.pack("<HH", len(rows), 0xffff ^ len(rows))
              + rows + struct.pack(">I", zlib.adler32(rows)))
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 2, 3, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"PLTE", PALETTE) + chunk(b"tRNS", ALPHA)
            + chunk(b"IDAT", stream) + chunk(b"IEND", b""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = generate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(raw)
    print(len(raw), hashlib.sha256(raw).hexdigest())


if __name__ == "__main__":
    main()
