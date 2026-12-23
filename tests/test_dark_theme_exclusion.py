"""R5.9a.5.4 production physical absence and exact metadata overlay."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.dark_theme_overlay import (
    CATALOG_PINS, EXCLUDED, excluded_theme_hits, scan_theme_tree, transform_catalog,
)
from scripts.check_removed_icc import inspect_stream
from scripts.ace_worker_profile import ROOT, LOCK, delivered_family, read_profile

TREE = "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c"
PACKAGE = ROOT / "hass_configurator"


def historical(name):
    return subprocess.check_output(["git", "show", TREE + ":hass_configurator/vendor/ace/" + name], cwd=ROOT)


class DarkThemeExclusionTests(unittest.TestCase):
    def test_catalog_exact_approved_overlay(self):
        manifest = json.loads((PACKAGE / "vendor/manifest.json").read_text())
        family = delivered_family(read_profile(), json.loads(LOCK.read_text()))
        for name, (upstream, delivered) in CATALOG_PINS.items():
            raw = historical(name)
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256(raw).hexdigest(), upstream)
                actual = transform_catalog(name, raw)
                self.assertEqual(actual, (PACKAGE / "vendor/ace" / name).read_bytes())
                self.assertEqual(hashlib.sha256(actual).hexdigest(), delivered)
                self.assertEqual(family[name], delivered)
                self.assertEqual(manifest["resources"]["vendor/ace/" + name], delivered)
                with self.assertRaisesRegex(ValueError, "upstream theme catalog"):
                    transform_catalog(name, raw + b" ")
                with self.assertRaises(ValueError):
                    transform_catalog(name, actual)

    def test_removed_theme_renamed_and_partial_markers(self):
        for name in ("theme-monokai.js", "theme-dracula.js"):
            raw = historical(name)
            self.assertIn("excluded dark theme carrier digest", excluded_theme_hits(raw))
            self.assertTrue(excluded_theme_hits(b"renamed " + raw))
            hits, _ = inspect_stream(io.BytesIO(raw), len(raw))
            self.assertIn("excluded dark theme carrier digest", hits)
        for name in EXCLUDED:
            theme = name[6:-3]
            marker = ("ace.define('ace/theme/" + theme + "', function() {})").encode()
            self.assertTrue(excluded_theme_hits(marker))
            css = (".ace-" + theme.replace("_", "-") + " .ace_gutter { color:red }").encode()
            self.assertTrue(excluded_theme_hits(css))
            self.assertFalse(excluded_theme_hits(("ace/theme/" + theme).encode()))

    def test_application_scan_all_paths_and_shared_guides(self):
        result = scan_theme_tree(PACKAGE)
        self.assertEqual(result["hits"], [])
        self.assertTrue((PACKAGE / "vendor/ace/theme-tomorrow_night.js").is_file())
        for name in EXCLUDED:
            self.assertFalse((PACKAGE / "vendor/ace" / name).exists())
        with tempfile.TemporaryDirectory() as root:
            target = Path(root) / "renamed.bin"
            target.write_bytes(historical("theme-dracula.js"))
            with self.assertRaisesRegex(ValueError, "Excluded theme payload"):
                scan_theme_tree(Path(root))

    def test_active_inventory_has_no_dracula_identity_or_notice(self):
        embedded = json.loads((PACKAGE / "third_party/embedded.json").read_text())
        self.assertNotIn("ace-theme-dracula", {r["id"] for r in embedded["components"]})
        self.assertFalse(any(loc["file"].endswith(EXCLUDED) for row in embedded["components"] for loc in row["locations"]))
        self.assertNotIn("third_party/licenses/embedded/dracula-theme-mit.txt", embedded["notices"])
        self.assertFalse((PACKAGE / "third_party/licenses/embedded/dracula-theme-mit.txt").exists())

    def test_artifact_and_lower_layer_controls(self):
        import tarfile
        from scripts.check_curated_image_layers import inspect
        from scripts.check_offline_artifacts import verify_removed_icc
        from scripts.check_removed_icc import BLOCK, inspect_stream
        from unittest.mock import patch
        raw = historical("theme-monokai.js")
        with self.assertRaisesRegex(RuntimeError, "excluded dark theme carrier digest"):
            verify_removed_icc(io.BytesIO(raw), len(raw), "renamed.bin", "sdist")
        # No exception for a modified historical unit-test witness.
        fixture = (ROOT / "tests/test_dracula_monokai_lineage.py").read_bytes()
        name = "package/tests/test_dracula_monokai_lineage.py"
        verify_removed_icc(io.BytesIO(fixture), len(fixture), name, "sdist")
        tampered = fixture + raw
        with self.assertRaisesRegex(RuntimeError, "excluded theme definition"):
            verify_removed_icc(io.BytesIO(tampered), len(tampered), name, "sdist")
        # Exercise bounded streaming across a block boundary without allocating
        # a large artificial image. Exact old carriers remain positive controls.
        dirty = b" " * (BLOCK - 10) + raw
        with patch("scripts.check_removed_icc.MAX_MEMBER", BLOCK):
            hits, bounded = inspect_stream(io.BytesIO(dirty), len(dirty))
        self.assertTrue(bounded)
        self.assertIn("excluded theme definition: monokai", hits)
        def tar(members):
            stream = io.BytesIO()
            with tarfile.open(fileobj=stream, mode="w") as archive:
                for name, data in members.items():
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    archive.addfile(info, io.BytesIO(data))
            return stream.getvalue()
        with tempfile.TemporaryDirectory() as root:
            image = Path(root) / "image.tar"
            lock = json.loads(LOCK.read_text())
            excluded = {name: lock["files_sha256"][name] for name in EXCLUDED}
            for data, expected in ((raw, True), (b"harmless", False)):
                image.write_bytes(tar({
                    "manifest.json": json.dumps([{"Layers":["lower.tar","upper.tar"]}]).encode(),
                    "lower.tar": tar({"application/renamed.bin": data}),
                    "upper.tar": tar({"application/.wh.renamed.bin": b""}),
                }))
                result = inspect(image, excluded)
                self.assertEqual(bool(result["hits"]), expected)
                if expected:
                    self.assertTrue(all(hit["layer"] == 0 for hit in result["hits"]))

    def test_exact_runtime_change_matches_reviewed_research(self):
        report = json.loads(subprocess.check_output(
            ["node", str(ROOT / "scripts/research_combined_dark_theme_migration.cjs")],
            cwd=ROOT, text=True))
        self.assertEqual(sum(report["counts"].values()), 211)
        self.assertEqual(report["historicalTree"], TREE)
        overlays = {r["name"]: r["sha256"] for r in report["candidateOverlays"]}
        self.assertEqual(hashlib.sha256((PACKAGE / "ace-bootstrap.js").read_bytes()).hexdigest(),
                         overlays["ace-bootstrap.js"])
        for name in CATALOG_PINS:
            self.assertEqual(hashlib.sha256((PACKAGE / "vendor/ace" / name).read_bytes()).hexdigest(),
                             overlays[name])
        dev = subprocess.check_output(["git", "show", TREE+":hass_configurator/dev.html"], cwd=ROOT)
        # Production removes the whole obsolete selector line rather than
        # leaving the research prototype's trailing whitespace.
        expected = dev.replace(b'                          <option value="ace/theme/monokai">Monokai</option>\n', b'')
        expected = expected.replace(b"'dark':  'ace/theme/monokai'", b"'dark':  'ace/theme/tomorrow_night'")
        self.assertEqual((PACKAGE / "dev.html").read_bytes(), expected)
