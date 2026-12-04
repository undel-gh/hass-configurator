"""Exact AutoIt overlay and negative distribution checks."""
import io
import os
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

from scripts import ace_asset_overlay as overlay
from scripts.audit_embedded_image_profiles import digest
from scripts.check_removed_icc import inspect_bytes, inspect_stream, BLOCK
from scripts.check_offline_artifacts import verify_removed_icc
from scripts.check_curated_image_layers import inspect
from test_php_completion_overlay import docker_save

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "hass_configurator/vendor/ace"


class AutoItVocabularyOverlayTests(unittest.TestCase):
    def test_committed_target(self):
        raw = (VENDOR / overlay.AUTOIT_MODE).read_bytes()
        self.assertEqual(len(raw), 13293)
        self.assertEqual(digest(raw), overlay.AUTOIT_PINS[overlay.AUTOIT_MODE][1])
        self.assertFalse(overlay.removed_autoit_vocabulary(raw))
        self.assertNotIn(b"keywordMap:", raw)
        self.assertIn(br'{token:"text",regex:"\\w+\\b"}', raw)
        self.assertIn(br'{token:"text",regex:"@\\w+\\b"}', raw)
        with self.assertRaisesRegex(ValueError, "AutoIt upstream"):
            overlay.transform_autoit(raw)

    def test_exact_pinned_archive_and_negative_distribution(self):
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to pinned npm archive")
        with tarfile.open(archive, "r:gz") as tar:
            raw = tar.extractfile("package/src-min-noconflict/" + overlay.AUTOIT_MODE).read()
            plain = tar.extractfile("package/src-noconflict/" + overlay.AUTOIT_MODE).read()
        old, new = overlay.AUTOIT_PINS[overlay.AUTOIT_MODE]
        self.assertEqual(digest(raw), old)
        clean = overlay.apply_overlay(overlay.AUTOIT_MODE, raw)
        self.assertEqual(digest(clean), new)
        self.assertEqual(clean, (VENDOR / overlay.AUTOIT_MODE).read_bytes())
        self.assertEqual(len(raw) - len(clean), 50701)
        self.assertIn("removed AutoIt vocabulary", inspect_bytes(raw))
        self.assertIn("removed AutoIt vocabulary", inspect_bytes(plain))
        self.assertNotIn("removed AutoIt vocabulary", inspect_bytes(clean))
        with self.assertRaises(ValueError):
            overlay.transform_autoit(raw + b"\n")
        with patch.dict(overlay.AUTOIT_PINS, {overlay.AUTOIT_MODE: (old, "0" * 64)}):
            with self.assertRaisesRegex(ValueError, "delivered AutoIt"):
                overlay.transform_autoit(raw)
        match = overlay.AUTOIT_DECLARATIONS.search(raw)
        self.assertIsNotNone(match)
        for payload in (match["words"], match["macros"],
                        match["words"][:128], match["macros"][:128], raw, plain):
            self.assertTrue(overlay.removed_autoit_vocabulary(payload))
            for label in ("wheel", "sdist"):
                with self.assertRaisesRegex(RuntimeError, "removed AutoIt vocabulary"):
                    verify_removed_icc(io.BytesIO(payload), len(payload), "renamed.bin", label)
        for label in ("wheel", "sdist"):
            verify_removed_icc(io.BytesIO(clean), len(clean), "renamed.bin", label)
        payload = b"x" * (BLOCK - 20) + match["words"] + b"x" * BLOCK
        with patch("scripts.check_removed_icc.MAX_MEMBER", BLOCK):
            hits, bounded = inspect_stream(io.BytesIO(payload), len(payload))
        self.assertTrue(bounded)
        self.assertIn("removed AutoIt vocabulary", hits)
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "image.tar"
            docker_save(image, [{"app/renamed.bin": raw},
                                {"app/.wh.renamed.bin": b"", "app/" + overlay.AUTOIT_MODE: clean}])
            hits = inspect(image, {})["hits"]
            self.assertTrue(any(x["layer"] == 0 and x["reason"] ==
                                "removed AutoIt vocabulary" for x in hits))
            self.assertFalse(any(x["layer"] == 1 for x in hits))
