"""Actual old Ambiance controls acquired from pinned archive, never a shipped fixture."""
import base64
import io
import json
import os
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

from scripts import ambiance_texture_overlay as overlay
from scripts import check_removed_icc as scanner
from scripts.audit_embedded_image_profiles import check_ambiance_delivered
from scripts.check_curated_image_layers import inspect
from scripts.check_offline_artifacts import verify_removed_icc
from scripts.ace_asset_overlay import apply_overlay

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "hass_configurator/vendor/ace/theme-ambiance.js"


def tar_bytes(members):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode="w") as archive:
        for name, raw in members.items():
            entry = tarfile.TarInfo(name)
            entry.size = len(raw)
            archive.addfile(entry, io.BytesIO(raw))
    return output.getvalue()


class AmbianceDeliveredTests(unittest.TestCase):
    def test_delivered_exact_and_tamper_rejected(self):
        raw = LIVE.read_bytes()
        rows = overlay.verify_delivered(raw)
        self.assertEqual([overlay.sha(png) for _, png in rows],
                         [overlay.DELIVERED_TEXTURE, *overlay.GUIDES])
        self.assertEqual(scanner.inspect_bytes(raw), [])
        with self.assertRaisesRegex(ValueError, "delivered carrier drift"):
            overlay.verify_delivered(raw + b" ")
        with self.assertRaisesRegex(ValueError, "original carrier drift"):
            apply_overlay(overlay.AMBIANCE, raw)

    def test_image_census_rejects_old_duplicate_and_guide_drift(self):
        path = "vendor/ace/theme-ambiance.js"
        report = {"images": [{"path": path, "sha256": digest, "profiles": [], "trailing_bytes": 0}
                             for digest in (overlay.DELIVERED_TEXTURE, *overlay.GUIDES)]}
        self.assertEqual(check_ambiance_delivered(report)["old_texture_occurrences"], 0)
        for digest in (overlay.ORIGINAL_TEXTURE, overlay.DELIVERED_TEXTURE):
            bad = {"images": [*report["images"], {"path": "renamed.bin", "sha256": digest}]}
            with self.assertRaisesRegex(ValueError, "identity/absence drift"):
                check_ambiance_delivered(bad)
        with self.assertRaisesRegex(ValueError, "identity/absence drift"):
            check_ambiance_delivered({"images": report["images"][:2]})

    def test_synthetic_raw_and_bare_base64_scanner(self):
        # A generated positive control tests the detector even without npm archive.
        png = overlay.generate()
        with patch.multiple(overlay, ORIGINAL_TEXTURE=overlay.sha(png),
                            ORIGINAL_SIZE=len(png), ORIGINAL_BASE64_SIZE=len(base64.b64encode(png))):
            self.assertIn("original Ambiance PNG bytes", overlay.removed_hits(b"renamed:" + png + b":tail"))
            self.assertIn("original Ambiance PNG base64",
                          overlay.removed_hits(b"renamed:" + base64.b64encode(png) + b":tail"))
            self.assertEqual(overlay.removed_hits(b"PNG or base64 hash metadata only"), [])


class ExactHistoricalAmbianceTests(unittest.TestCase):
    def setUp(self):
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to pinned npm archive")
        self.raw = overlay.historical_ambiance(archive)
        self.png = overlay.images(self.raw)[0][1]
        self.clean = LIVE.read_bytes()

    def test_exact_reconstruction_and_no_original_bytes(self):
        self.assertEqual(apply_overlay(overlay.AMBIANCE, self.raw), self.clean)
        self.assertNotIn(self.png, self.clean)
        self.assertNotIn(base64.b64encode(self.png), self.clean)
        self.assertEqual(scanner.inspect_bytes(self.clean), [])
        with self.assertRaisesRegex(ValueError, "original carrier drift"):
            apply_overlay(overlay.AMBIANCE, self.raw + b" ")

    def test_all_packaging_boundaries_reject_exact_old_payload(self):
        for dirty, reason in ((self.raw, "original Ambiance JS"),
                              (b"prefix" + self.png + b"suffix", "original Ambiance PNG bytes"),
                              (b"prefix" + base64.b64encode(self.png) + b"suffix",
                               "original Ambiance PNG base64")):
            for label in ("wheel", "sdist"):
                with self.subTest(label=label, reason=reason):
                    with self.assertRaisesRegex(RuntimeError, reason):
                        verify_removed_icc(io.BytesIO(dirty), len(dirty), "renamed.bin", label)
                    verify_removed_icc(io.BytesIO(self.clean), len(self.clean), "renamed.bin", label)

    def test_chunk_boundary_and_lower_docker_layer(self):
        # Real detector windows: force large path, cross the 1 MiB boundary.
        for payload, reason in ((self.png, "original Ambiance PNG bytes"),
                                (base64.b64encode(self.png), "original Ambiance PNG base64")):
            raw = b"_" * (scanner.BLOCK - 9) + payload + b"_"
            with patch.object(scanner, "MAX_MEMBER", 1):
                hits, bounded = scanner.inspect_stream(io.BytesIO(raw), len(raw))
                self.assertTrue(bounded)
                self.assertIn(reason, hits)
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "image.tar"
            for dirty in (True, False):
                layers = ["lower.tar", "upper.tar"]
                image.write_bytes(tar_bytes({
                    "manifest.json": json.dumps([{"Layers": layers}]).encode(),
                    layers[0]: tar_bytes({"app/renamed.bin": self.raw if dirty else self.clean}),
                    layers[1]: tar_bytes({"app/.wh.renamed.bin": b"", "app/theme.js": self.clean}),
                }))
                result = inspect(image, {})
                self.assertEqual(result["layers"], 2)
                if dirty:
                    self.assertTrue(any(hit["layer"] == 0 and hit["reason"] == "original Ambiance JS"
                                        for hit in result["hits"]))
                    self.assertFalse(any(hit["layer"] == 1 for hit in result["hits"]))
                else:
                    self.assertEqual(result["hits"], [])
