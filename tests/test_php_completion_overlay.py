"""Pinned PHP completion overlay and negative distribution controls."""
import io
import json
import os
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

from scripts import ace_asset_overlay as overlay
from scripts.audit_embedded_image_profiles import digest
from scripts.check_removed_icc import inspect_bytes
from scripts.check_offline_artifacts import verify_removed_icc
from scripts.check_curated_image_layers import inspect

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "hass_configurator/vendor/ace"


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
    members["manifest.json"] = json.dumps([{"Layers": names}]).encode()
    path.write_bytes(tar_bytes(members))


class PhpCompletionOverlayTests(unittest.TestCase):
    def test_committed_targets(self):
        for name, (_, expected) in overlay.PHP_PINS.items():
            raw = (VENDOR / name).read_bytes()
            self.assertEqual(digest(raw), expected)
            matches = list(overlay.PHP_ROW.finditer(raw))
            self.assertEqual(len(matches), 4)
            self.assertEqual({m["key"] for m in matches}, set(overlay.PHP_ROW_PINS))
            self.assertTrue(all(m["desc"] == b'""' and not m["sig"].endswith(b' */"') for m in matches))
            metadata = {m["key"]: m for m in overlay.PHP_METADATA_ROW.finditer(raw)}
            self.assertEqual(set(metadata), set(overlay.PHP_METADATA_PINS) - overlay.PHP_REMOVED_KEYS)
            for key in overlay.PHP_LOCALE_KEYS:
                self.assertEqual(metadata[key]["desc"], b'""')
                self.assertFalse(metadata[key]["sig"].endswith(b' {"'))
            self.assertEqual(metadata[b"ucfirst"]["desc"], overlay.PHP_UCFIRST_DESCRIPTION)
            self.assertEqual(overlay.removed_php_rows(raw), [])
            with self.assertRaises(ValueError):
                overlay.transform_php(name, raw)

    def test_pinned_archive_overlay_and_distribution(self):
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to the pinned npm archive")
        with tarfile.open(archive, "r:gz") as tar:
            for name, (original, expected) in overlay.PHP_PINS.items():
                with self.subTest(name=name):
                    raw = tar.extractfile("package/src-min-noconflict/" + name).read()
                    self.assertEqual(digest(raw), original)
                    self.assertEqual(len(overlay.removed_php_rows(raw)), 9)
                    with patch.dict(overlay.PHP_INTERMEDIATE, {name: "0" * 64}):
                        with self.assertRaisesRegex(ValueError, "intermediate PHP"):
                            overlay.transform_php(name, raw)
                    clean = overlay.apply_overlay(name, raw)
                    self.assertEqual(digest(clean), expected)
                    self.assertEqual(clean, (VENDOR / name).read_bytes())
                    with self.assertRaises(ValueError):
                        overlay.transform_php(name, raw + b"\n")
                    with patch.dict(overlay.PHP_PINS, {name: (original, "0" * 64)}):
                        with self.assertRaisesRegex(ValueError, "delivered PHP"):
                            overlay.transform_php(name, raw)
                    for label in ("wheel", "sdist"):
                        with self.assertRaisesRegex(RuntimeError, "removed PHP completion description"):
                            verify_removed_icc(io.BytesIO(raw), len(raw), "renamed.bin", label)
                        verify_removed_icc(io.BytesIO(clean), len(clean), "renamed.bin", label)
                    self.assertIn("removed PHP completion description", inspect_bytes(raw))
                    self.assertNotIn("removed PHP completion description", inspect_bytes(clean))
                    with tempfile.TemporaryDirectory() as tmp:
                        path = Path(tmp) / "image.tar"
                        docker_save(path, [{"app/renamed.bin": raw},
                                           {"app/.wh.renamed.bin": b"", "app/" + name: clean}])
                        hits = inspect(path, {})["hits"]
                        self.assertTrue(any(x["layer"] == 0 and x["reason"] ==
                                            "removed PHP completion description" for x in hits))
                        self.assertFalse(any(x["layer"] == 1 for x in hits))
