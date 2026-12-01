import base64
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from scripts.audit_embedded_image_profiles import (
    PNG, PROFILE_SHA, ORIGINAL_SHA, STRIPPED_SHA, check_iplastic_baseline,
    digest, inspect_png, scan_tree,
)


def chunk(kind, raw):
    return struct.pack(">I", len(raw)) + kind + raw + struct.pack(">I", zlib.crc32(kind + raw))


def sample(profile=None):
    header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
    payload = chunk(b"IDAT", zlib.compress(b"\0\xff\xff\xff\x00"))
    iccp = chunk(b"iCCP", b"test\0\0" + zlib.compress(profile)) if profile is not None else b""
    return PNG + header + iccp + payload + chunk(b"IEND", b"")


class EmbeddedImageProfileTests(unittest.TestCase):
    def test_strip_preserves_all_other_chunks(self):
        profile = bytearray(128)
        struct.pack_into(">I", profile, 0, len(profile))
        profile[36:40] = b"acsp"
        raw = sample(profile)
        report = inspect_png(raw)
        self.assertEqual(report["profiles"], [{"name": "test", "size": 128, "sha256": digest(profile)}])
        self.assertEqual(report["strip_candidate"], {"size": len(sample()), "sha256": digest(sample())})
        self.assertNotIn("strip_candidate", inspect_png(raw + b"x"))
        self.assertEqual(inspect_png(raw + b"x")["trailing_bytes"], 1)

    def test_reject_crc_and_truncation_and_invalid_profile(self):
        raw = sample()
        for bad in (raw[:-1], raw[:25] + bytes([raw[25] ^ 1]) + raw[26:], sample(b"not an ICC profile")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                inspect_png(bad)

    def test_scan_inline_standalone_and_unresolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.png").write_bytes(sample())
            (root / "a.js").write_bytes(b"data:image/png;base64," + base64.b64encode(sample())
                                       + b"; data:image/png;base64,?; data:image/jpeg;base64,YQ==")
            report = scan_tree(root)
            self.assertEqual(report["files_read"], 2)
            self.assertEqual([x["format"] for x in report["images"]], ["png", "jpeg", "png"])
            self.assertEqual(len(report["issues"]), 2)

    def test_baseline_requires_unique_profile_and_exact_hash(self):
        row = {"path": "vendor/ace/theme-iplastic.js", "format": "png", "trailing_bytes": 0,
               "sha256": ORIGINAL_SHA,
               "profiles": [{"name": "Photoshop ICC profile", "size": 3144, "sha256": PROFILE_SHA}],
               "strip_candidate": {"size": 147, "sha256": STRIPPED_SHA}}
        others = [{"path": "vendor/ace/theme-example.js", "format": "png", "trailing_bytes": 0, "profiles": []}] * 82
        report = {"theme_files": [str(i) for i in range(46)], "images": [row] + others, "issues": []}
        self.assertEqual(check_iplastic_baseline(report)["license_status"], "review-open")
        report["images"][-1] = {**row, "path": "vendor/ace/theme-other.js"}
        with self.assertRaisesRegex(ValueError, "profile baseline drift"):
            check_iplastic_baseline(report)
        report["images"][-1] = others[0]
        row["profiles"][0]["sha256"] = "wrong"
        with self.assertRaisesRegex(ValueError, "profile baseline drift"):
            check_iplastic_baseline(report)
