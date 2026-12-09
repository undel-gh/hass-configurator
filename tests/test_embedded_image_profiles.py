import base64
import io
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch
import zlib

from scripts.audit_embedded_image_profiles import (
    PNG, PROFILE_SHA, ORIGINAL_SHA, STRIPPED_SHA, check_iplastic_baseline, check_iplastic_delivered,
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


    def test_delivered_gate_rejects_reintroduction_and_coverage_drift(self):
        clean = {"path": "vendor/ace/theme-iplastic.js", "format": "png",
                 "sha256": STRIPPED_SHA, "trailing_bytes": 0, "profiles": []}
        other = {**clean, "sha256": "0" * 64}
        report = {"theme_files": [str(i) for i in range(46)],
                  "images": [clean, other, other] +
                            [{**other, "path": "vendor/ace/theme-other.js"}] * 80,
                  "issues": []}
        self.assertEqual(check_iplastic_delivered(report)["profile_occurrences"], 0)
        report["images"].append({**other, "path": "renamed.bin",
                                 "profiles": [{"sha256": PROFILE_SHA}]})
        with self.assertRaisesRegex(ValueError, "Unexpected ICC"):
            check_iplastic_delivered(report)
        report["images"].pop()
        report["images"][0] = other
        with self.assertRaisesRegex(ValueError, "PNG identity drift"):
            check_iplastic_delivered(report)

    def test_artifact_scanner_detects_nested_png_and_renamed_profile(self):
        from scripts import check_removed_icc as check
        profile = bytearray(128)
        struct.pack_into(">I", profile, 0, len(profile))
        profile[36:40] = b"acsp"
        raw = sample(profile)
        uri = b'data:image/png;base64,' + base64.b64encode(raw)
        with patch.object(check, "PROFILE_SHA", digest(profile)):
            self.assertEqual(check.inspect_bytes(bytes(profile)), ["removed standalone ICC"])
            self.assertEqual(check.inspect_bytes(raw), ["removed ICC in PNG"])
            self.assertEqual(check.inspect_bytes(b"prefix " + uri + b'"'), ["removed ICC in PNG"])
            self.assertEqual(check.inspect_bytes(sample()), [])
            with patch.multiple(check, MAX_MEMBER=1, BLOCK=100, OVERLAP=512):
                wrapped = b"x" * 90 + uri + b'"'
                self.assertEqual(check.inspect_stream(io.BytesIO(wrapped), len(wrapped)),
                                 (["removed ICC in PNG"], True))
