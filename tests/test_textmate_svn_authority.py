import copy
import json
import unittest

from scripts import research_textmate_svn_authority as audit


class TextMateSvnAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_exact_commit_tree_objects_and_license_scope(self):
        trees, roots, crossed = audit.graph(self.proof)
        self.assertEqual(len(trees), 32)
        self.assertEqual(len(crossed), 8)
        self.assertNotIn("LICENSE", roots["pre_license"])
        self.assertEqual(roots["license_intro"]["LICENSE"]["sha"], audit.INTRO)
        self.assertEqual(crossed["pastels_edit"]["author"], "Mats Persson")
        self.assertEqual(crossed["twilight_first"]["author"], "Michael Sheets")
        self.assertEqual(crossed["dawn_first"]["author"], "David Powers")
        self.assertEqual(crossed["cobalt_import"]["author"], "Allan Odgaard")
        self.assertEqual(crossed["official_2007"]["themes_entries"], 21)

    def test_commit_mutation_rejected(self):
        for label in ("license_intro", "pastels_edit"):
            p = copy.deepcopy(self.proof)
            p["commits"][label]["message"] += " altered"
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, "Commit object digest"):
                audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["official_commits"]["theme_conversion"]["author"]["name"] = "Other author"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)

    def test_tree_omission_injection_or_duplicate_rejected(self):
        root = self.proof["commits"]["license_intro"]["tree"]
        theme = self.proof["trees"][self.proof["commits"]["pastels_edit"]["tree"]]
        oid = next(e["sha"] for e in theme if e["path"] == "Themes")
        for key in (root, oid):
            for operation in ("delete", "inject", "duplicate"):
                p = copy.deepcopy(self.proof)
                entries = p["trees"][key]
                if operation == "delete":
                    entries.pop()
                elif operation == "inject":
                    entry = dict(entries[0], path="Pastels on Dark-license.txt")
                    entries.append(entry)
                else:
                    entries.append(copy.deepcopy(entries[0]))
                with self.subTest(key=key, operation=operation), self.assertRaises(ValueError):
                    audit.graph(p)

    def test_license_exact_typo_and_repository_scope_change(self):
        notice = audit.NOTICE.read_bytes()
        fixed = notice.replace(b"files in this directory",
                               b"files in this repository (located at http://macromates.com/svn/Bundles/)") + b"\n"
        early = fixed.replace(b"fall under", b"falls under")
        self.assertEqual(audit.git_blob_sha1(early), audit.INTRO)
        self.assertEqual(audit.git_blob_sha1(fixed), audit.FIX)
        self.assertEqual(audit.license_relation(early, fixed, notice),
                         "one-word-correction-then-scope-wording-and-whitespace-only")
        for changed in (fixed.replace(b"sell", b"not sell"), fixed.replace(b"An exception", b"No exception")):
            with self.assertRaises(ValueError):
                audit.license_relation(early, changed, notice)

    def test_incomplete_file_scope_and_tampered_body_rejected(self):
        p = copy.deepcopy(self.proof)
        p["file_witnesses"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete file witness"):
            audit.analyze(p, self.fail, audit.NOTICE.read_bytes())
        with self.assertRaisesRegex(ValueError, "SVN witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"tampered", audit.NOTICE.read_bytes())


if __name__ == "__main__":
    unittest.main()
