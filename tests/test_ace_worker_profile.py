"""Pin the agreed #37 subset and reject incomplete or inconsistent profiles."""
import copy
import json
import unittest
from pathlib import Path
import tempfile

from scripts.ace_worker_profile import LOCK, read_profile, selected_family, delivered_family, validate_manifest, verify_vendor_tree


class AceWorkerProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = read_profile()
        self.lock = json.loads(LOCK.read_text("utf-8"))

    def test_agreed_profile_preserves_all_other_upstream_assets(self):
        selected = selected_family(self.profile, self.lock)
        excluded = {"worker-coffee.js", "worker-lua.js", "worker-php.js",
                    "worker-xml.js", "worker-xquery.js", "theme-kr_theme.js", "theme-kuroir.js", "theme-monokai.js", "theme-dracula.js",
                    "snippets/abc.js", "snippets/cedar.js", "snippets/cedarschema.js", "snippets/csound_document.js", "snippets/csound_orchestra.js", "snippets/drools.js", "snippets/edifact.js", "snippets/fsl.js", "snippets/gobstones.js", "snippets/jsoniq.js", "snippets/lsl.js", "snippets/maze.js", "snippets/razor.js", "snippets/velocity.js", "snippets/wollok.js", "snippets/xquery.js"}
        self.assertEqual(self.profile["excluded_themes"], ["theme-kr_theme.js", "theme-kuroir.js", "theme-monokai.js", "theme-dracula.js"])
        self.assertEqual(set(self.lock["files_sha256"]) - set(selected), excluded)
        self.assertEqual(set(self.profile["languages"]), {"ace/mode/" + name for name in
                         ("yaml", "json", "javascript", "css", "html")})
        self.assertEqual(len(selected), 470)
        self.assertEqual(self.profile["excluded_snippets"], ["snippets/abc.js","snippets/cedar.js","snippets/cedarschema.js","snippets/csound_document.js","snippets/csound_orchestra.js","snippets/drools.js","snippets/edifact.js","snippets/fsl.js","snippets/gobstones.js","snippets/jsoniq.js","snippets/lsl.js","snippets/maze.js","snippets/razor.js","snippets/velocity.js","snippets/wollok.js","snippets/xquery.js"])
        self.assertEqual(selected, {n: h for n, h in self.lock["files_sha256"].items() if n not in excluded})

    def test_reject_unclassified_or_duplicate_workers(self):
        for excluded in (self.profile["excluded"][1:], self.profile["excluded"] + ["worker-yaml.js"],
                         self.profile["excluded"] + [self.profile["excluded"][0]]):
            with self.subTest(excluded=excluded):
                profile = copy.deepcopy(self.profile)
                profile["excluded"] = excluded
                with self.assertRaisesRegex(ValueError, "partition"):
                    selected_family(profile, self.lock)

    def test_reject_invalid_theme_exclusions(self):
        for excluded in (["ace.js"], ["theme-missing.js"], ["theme-tomorrow_night.js"], self.profile["excluded_themes"][:-1],
                         ["theme-kr_theme.js", "theme-kr_theme.js"], ["../theme-kr_theme.js"]):
            with self.subTest(excluded=excluded):
                profile = copy.deepcopy(self.profile)
                profile["excluded_themes"] = excluded
                with self.assertRaisesRegex(ValueError, "theme exclusions"):
                    selected_family(profile, self.lock)

    def test_reject_invalid_snippet_exclusions(self):
        for excluded in ([], ["snippets/yaml.js"], self.profile["excluded_snippets"][:-1],
                         self.profile["excluded_snippets"] + ["snippets/abc.js"], ["../abc.js"]):
            profile = copy.deepcopy(self.profile)
            profile["excluded_snippets"] = excluded
            with self.assertRaisesRegex(ValueError, "snippet exclusions"):
                selected_family(profile, self.lock)

    def test_reject_wrong_module_or_version(self):
        profile = copy.deepcopy(self.profile)
        profile["languages"]["ace/mode/yaml"]["module"] = "ace/mode/xml_worker"
        with self.assertRaisesRegex(ValueError, "mapping"):
            selected_family(profile, self.lock)
        profile = copy.deepcopy(self.profile)
        profile["ace_version"] = "1.9.6"
        with self.assertRaisesRegex(ValueError, "version"):
            selected_family(profile, self.lock)

    def test_manifest_rejects_reintroduced_worker_and_drift(self):
        expected = {"vendor/ace/" + n: h for n, h in delivered_family(self.profile, self.lock).items()}
        validate_manifest(self.profile, self.lock, {"resources": expected})
        original = {"vendor/ace/" + n: h for n, h in selected_family(self.profile, self.lock).items()}
        with self.assertRaises(ValueError):
            validate_manifest(self.profile, self.lock, {"resources": original})
        for change in ({**expected, "vendor/ace/worker-xml.js": self.lock["files_sha256"]["worker-xml.js"]},
                       {**expected, "vendor/ace/theme-kr_theme.js": self.lock["files_sha256"]["theme-kr_theme.js"]},
                       {**expected, "vendor/ace/theme-kuroir.js": self.lock["files_sha256"]["theme-kuroir.js"]},
                       {**expected, "vendor/ace/snippets/abc.js": self.lock["files_sha256"]["snippets/abc.js"]},
                       {**expected, "vendor/ace/ace.js": "0" * 64}):
            with self.assertRaisesRegex(ValueError, "Curated Ace manifest"):
                validate_manifest(self.profile, self.lock, {"resources": change})

    def test_tree_rejects_reintroduction_and_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "vendor/ace").mkdir(parents=True)
            (root / "vendor/manifest.json").touch()
            (root / "vendor/ace/ace.js").touch()
            resources = {"vendor/ace/ace.js": "unused"}
            verify_vendor_tree(root, resources)
            extra = root / "vendor/ace/worker-xml.js"
            extra.touch()
            with self.assertRaisesRegex(ValueError, "Untracked or absent"):
                verify_vendor_tree(root, resources)
            extra.unlink()
            try:
                extra.symlink_to(root / "not-present")
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks unavailable")
            with self.assertRaisesRegex(ValueError, "Unsafe vendor entry"):
                verify_vendor_tree(root, resources)

    def test_delivered_profile_rejects_missing_or_wrong_php_upstream_pin(self):
        for name in ("mode-php.js", "mode-php_laravel_blade.js"):
            for missing in (True, False):
                lock = copy.deepcopy(self.lock)
                if missing:
                    del lock["files_sha256"][name]
                else:
                    lock["files_sha256"][name] = "0" * 64
                with self.assertRaisesRegex(ValueError, "Unexpected PHP upstream lock digest"):
                    delivered_family(self.profile, lock)

    def test_delivered_profile_rejects_missing_or_wrong_autoit_upstream_pin(self):
        for missing in (True, False):
            lock = copy.deepcopy(self.lock)
            if missing:
                del lock["files_sha256"]["mode-autohotkey.js"]
            else:
                lock["files_sha256"]["mode-autohotkey.js"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "Unexpected AutoIt upstream lock digest"):
                delivered_family(self.profile, lock)

    def test_delivered_profile_rejects_missing_or_wrong_ambiance_upstream_pin(self):
        for missing in (True, False):
            lock = copy.deepcopy(self.lock)
            if missing:
                del lock["files_sha256"]["theme-ambiance.js"]
            else:
                lock["files_sha256"]["theme-ambiance.js"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "Unexpected Ambiance upstream lock digest"):
                delivered_family(self.profile, lock)
