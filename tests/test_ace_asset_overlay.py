"""Exact pinned source/target and fail-closed overlay checks."""
import base64
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts import ace_asset_overlay as overlay
from scripts.audit_embedded_image_profiles import (
    DATA_BASE64, digest, inspect_png, png_chunks,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "hass_configurator/vendor/ace/theme-iplastic.js"


class AceAssetOverlayTests(unittest.TestCase):
    def setUp(self):
        self.raw = SOURCE.read_bytes()
        self.matches = list(DATA_BASE64.finditer(self.raw))
        self.png = base64.b64decode(self.matches[1][2], validate=True)

    def test_exact_overlay_preserves_every_other_byte(self):
        self.assertEqual(digest(self.raw), overlay.UPSTREAM_SHA)
        target = overlay.transform_iplastic(self.raw)
        self.assertEqual(digest(target), overlay.DELIVERED_SHA)
        match = self.matches[1]
        stripped = overlay.strip_iplastic_png(self.png)
        self.assertEqual(target, self.raw[:match.start(2)] +
                         base64.b64encode(stripped) + self.raw[match.end(2):])
        before, tail = png_chunks(self.png)
        after, after_tail = png_chunks(stripped)
        self.assertEqual(after, [row for row in before if row[0] != b"iCCP"])
        self.assertEqual(tail, after_tail)
        self.assertEqual(inspect_png(stripped)["profiles"], [])
        self.assertEqual((inspect_png(stripped)["width"],
                          inspect_png(stripped)["height"]), (1, 2))

    def test_wrong_js_duplicate_and_repeat_rejected(self):
        transformed = overlay.transform_iplastic(self.raw)
        for candidate in (self.raw + b"\n", self.raw + self.matches[1][0],
                          transformed):
            with self.subTest(length=len(candidate)), self.assertRaises(ValueError):
                overlay.transform_iplastic(candidate)

    def test_wrong_png_and_corrupt_crc_rejected(self):
        corrupt = self.png[:-1] + bytes([self.png[-1] ^ 1])
        for candidate in (self.png + b"x", corrupt,
                          overlay.strip_iplastic_png(self.png)):
            with self.subTest(length=len(candidate)), self.assertRaises(ValueError):
                overlay.strip_iplastic_png(candidate)
        # Exercise the parser guard independently of the outer pinned digest.
        with patch.object(overlay, "ORIGINAL_SHA", digest(corrupt)):
            with self.assertRaisesRegex(ValueError, "CRC"):
                overlay.strip_iplastic_png(corrupt)

    def test_independent_profile_and_output_guards(self):
        with patch.object(overlay, "PROFILE_SHA", "0" * 64):
            with self.assertRaisesRegex(ValueError, "ICC profile"):
                overlay.strip_iplastic_png(self.png)
        with patch.object(overlay, "STRIPPED_SHA", "0" * 64):
            with self.assertRaisesRegex(ValueError, "delivered iPlastic PNG"):
                overlay.strip_iplastic_png(self.png)
        with patch.object(overlay, "DELIVERED_SHA", "0" * 64):
            with self.assertRaisesRegex(ValueError, "delivered iPlastic JS"):
                overlay.transform_iplastic(self.raw)

    def test_duplicate_guard_independent_of_upstream_js_pin(self):
        duplicate = self.raw + self.matches[1][0]
        with patch.object(overlay, "UPSTREAM_SHA", digest(duplicate)):
            with self.assertRaisesRegex(ValueError, "image inventory"):
                overlay.transform_iplastic(duplicate)
