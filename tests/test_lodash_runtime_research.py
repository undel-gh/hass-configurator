"""Lodash disposition controls; findings must not be hidden by a filename change."""
import tempfile
from pathlib import Path
import unittest

from scripts.research_lodash_runtime import (
    MARKERS, markers, family_path, lock_rows, scan_package, require_clean,
    installed_comparison, positive_control,
)


class LodashRuntimeResearchTests(unittest.TestCase):
    def test_markers_survive_renaming_and_case(self):
        for name, literal in MARKERS.items():
            with self.subTest(name=name):
                self.assertIn(name, markers(b"prefix" + literal + b"suffix"))
        self.assertIn("case-insensitive-family-name", markers(b"LoDaSh.Merge"))
        self.assertEqual(markers(b"ordinary map and merge; __wrapped__"), [])

    def test_source_lock_distinguishes_family_paths(self):
        self.assertTrue(family_path("pkg/node_modules/lodash.merge/index.js"))
        self.assertTrue(family_path("node_modules/lodash-es/lodash.js"))
        self.assertFalse(family_path("node_modules/not-lodash/index.js"))
        self.assertFalse(family_path("src/lodash.js"))
        self.assertEqual(lock_rows({"node_modules/lodash": {"version": "4.17.21"},
                                    "node_modules/foo": {"version": "1"}}),
                         {"node_modules/lodash": "4.17.21"})

    def test_historical_metadata_not_treated_as_runtime(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "third_party").mkdir()
            (root / "third_party/NOTICE.md").write_bytes(b"lodash")
            (root / "app.js").write_bytes(b"clean")
            self.assertEqual([r["file"] for r in scan_package(root)], ["app.js"])
            (root / "renamed.bin").write_bytes(MARKERS["core-js-error-message"])
            with self.assertRaisesRegex(ValueError, "requires review"):
                require_clean(scan_package(root), "Test")

    def test_installed_closure_fails_on_changed_or_extra_file(self):
        with tempfile.TemporaryDirectory() as folder:
            source, installed = (Path(folder) / n for n in ("source", "installed"))
            for root in (source, installed):
                root.mkdir()
                (root / "app.js").write_bytes(b"clean")
            self.assertEqual(installed_comparison(source, installed)["files"], 1)
            (installed / "app.js").write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "closure drift"):
                installed_comparison(source, installed)
            (installed / "app.js").write_bytes(b"clean")
            (installed / "extra.js").write_bytes(b"clean")
            with self.assertRaisesRegex(ValueError, "closure drift"):
                installed_comparison(source, installed)

    def test_positive_control_rejects_unpinned_or_truncated_xml(self):
        with self.assertRaisesRegex(ValueError, "Git blob drift"):
            positive_control(b" ".join(MARKERS.values()), "minified")

    def test_excluded_worker_filename_detected_even_without_markers(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "worker-xml.js").write_bytes(b"unrelated")
            self.assertIn("historical-xml-filename", scan_package(root)[0]["hits"])
