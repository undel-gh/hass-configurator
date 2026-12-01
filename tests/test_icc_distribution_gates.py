"""Negative controls at the actual distribution gate boundaries.

The historical HP payload is never checked in as a test fixture. Exact old
bytes come from the already pinned upstream npm archive in CI. Synthetic
controls also run when the archive is unavailable.
"""
import base64
import io
import json
import os
from pathlib import Path
import struct
import tarfile
import tempfile
import unittest
from unittest.mock import patch
import zlib

from scripts import check_removed_icc as scanner
from scripts.ace_asset_overlay import UPSTREAM_SHA, transform_iplastic
from scripts.audit_embedded_image_profiles import DATA_BASE64, PNG, digest, png_chunks
from scripts.check_curated_image_layers import inspect
from scripts.check_offline_artifacts import ACE_ARCHIVE_SHA, verify_removed_icc


def chunk(kind, raw):
    return struct.pack(">I", len(raw)) + kind + raw + struct.pack(">I", zlib.crc32(kind + raw))


def synthetic_png(profile=None):
    header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
    data = chunk(b"IDAT", zlib.compress(b"\0\x82\x82\x82\xff"))
    iccp = chunk(b"iCCP", b"test\0\0" + zlib.compress(profile)) if profile is not None else b""
    return PNG + header + iccp + data + chunk(b"IEND", b"")


def tar_bytes(members):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode="w") as archive:
        for name, raw in members.items():
            entry = tarfile.TarInfo(name)
            entry.size = len(raw)
            archive.addfile(entry, io.BytesIO(raw))
    return output.getvalue()


def docker_save(path, layers):
    names = ["layer-%d/layer.tar" % i for i in range(len(layers))]
    members = {name: tar_bytes(layer) for name, layer in zip(names, layers)}
    members["manifest.json"] = json.dumps([{"Layers": names}]).encode("utf-8")
    path.write_bytes(tar_bytes(members))


def uri(png):
    return b'const css = "data:image/png;base64,' + base64.b64encode(png) + b'";'


class DistributionGateTests(unittest.TestCase):
    def test_docker_lower_layer_is_checked_despite_whiteout(self):
        profile = bytearray(128)
        struct.pack_into(">I", profile, 0, len(profile))
        profile[36:40] = b"acsp"
        contaminated = uri(synthetic_png(profile))
        clean = uri(synthetic_png())
        with tempfile.TemporaryDirectory() as tmp, patch.object(scanner, "PROFILE_SHA", digest(profile)):
            path = Path(tmp) / "image.tar"
            docker_save(path, [{"app/renamed.bin": contaminated},
                               {"app/.wh.renamed.bin": b"", "app/theme.js": clean}])
            report = inspect(path, {})
            self.assertEqual(report["layers"], 2)
            self.assertEqual(report["regular_members_checked"], 3)
            self.assertEqual(report["hits"], [{"layer": 0, "path": "app/renamed.bin",
                                               "reason": "removed ICC in PNG"}])
            docker_save(path, [{"app/renamed.bin": clean},
                               {"app/.wh.renamed.bin": b"", "app/theme.js": clean}])
            self.assertEqual(inspect(path, {})["hits"], [])

    def test_wheel_and_sdist_gate_reject_renamed_literal_and_clean_control(self):
        profile = bytearray(128)
        struct.pack_into(">I", profile, 0, len(profile))
        profile[36:40] = b"acsp"
        dirty = uri(synthetic_png(profile))
        clean = uri(synthetic_png())
        with patch.object(scanner, "PROFILE_SHA", digest(profile)):
            for label in ("wheel", "sdist"):
                with self.subTest(label=label):
                    with self.assertRaisesRegex(RuntimeError, "removed ICC in PNG"):
                        verify_removed_icc(io.BytesIO(dirty), len(dirty), "renamed.bin", label)
                    verify_removed_icc(io.BytesIO(clean), len(clean), "renamed.bin", label)


class ExactHistoricalDistributionGateTests(unittest.TestCase):
    def setUp(self):
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to the pinned npm archive")
        self.archive = Path(archive)
        with tarfile.open(archive, "r:gz") as tar:
            self.raw = tar.extractfile("package/src-min-noconflict/theme-iplastic.js").read()
        self.assertEqual(digest(self.raw), UPSTREAM_SHA)
        match = list(DATA_BASE64.finditer(self.raw))[1]
        self.png = base64.b64decode(match[2], validate=True)
        self.clean = transform_iplastic(self.raw)

    def test_original_and_recompressed_profile_are_rejected(self):
        chunks, trailing = png_chunks(self.png)
        self.assertEqual(trailing, b"")
        data = next(raw for kind, raw, _ in chunks if kind == b"iCCP")
        _, _, compressed = data.partition(b"\0")
        profile = zlib.decompress(compressed[1:])
        self.assertEqual(digest(profile), scanner.PROFILE_SHA)
        # Different chunk name and compression, exact same decompressed ICC.
        alternative = PNG + b"".join(
            chunk(b"iCCP", b"renamed\0\0" + zlib.compress(profile, level=0))
            if kind == b"iCCP" else block for kind, _, block in chunks)
        self.assertNotEqual(digest(alternative), scanner.ORIGINAL_SHA)
        for raw, reason in ((self.raw, "original iPlastic JS"),
                            (self.png, "original iPlastic PNG"),
                            (profile, "removed standalone ICC"),
                            (alternative, "removed ICC in PNG"),
                            (uri(alternative), "removed ICC in PNG")):
            with self.subTest(reason=reason, length=len(raw)):
                self.assertIn(reason, scanner.inspect_bytes(raw))
        self.assertEqual(scanner.inspect_bytes(self.clean), [])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "image.tar"
            docker_save(path, [{"app/theme.js": self.raw},
                               {"app/theme.js": self.clean}])
            hits = inspect(path, {})["hits"]
            self.assertTrue(any(row["layer"] == 0 and row["reason"] == "original iPlastic JS"
                                for row in hits))
            self.assertFalse(any(row["layer"] == 1 for row in hits))

    def test_full_upstream_archive_is_rejected_by_packaging_gate(self):
        for label in ("wheel", "sdist"):
            with self.subTest(label=label), self.archive.open("rb") as stream:
                with self.assertRaisesRegex(RuntimeError, "full upstream Ace archive"):
                    verify_removed_icc(stream, self.archive.stat().st_size, "renamed.bin", label)
        with self.archive.open("rb") as stream:
            hits, _ = scanner.inspect_stream(stream, self.archive.stat().st_size, ACE_ARCHIVE_SHA)
        self.assertIn("full upstream Ace archive", hits)
