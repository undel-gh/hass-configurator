import copy
import json
import tempfile
from pathlib import Path
import unittest

from scripts import research_vibrant_ink_authority as audit


class VibrantInkAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_and_sourcekit_predecessor(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 44)
        self.assertEqual(len(audit.VIM_ROOTS), 4)
        self.assertEqual(len(self.proof["trees"]), 146)
        self.assertEqual(len(self.proof["files"]), 85)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 53)
        self.assertEqual(len(self.proof["absences"]), 15)
        files = {(f["ref"], f["path"]): f["sha"] for f in self.proof["files"]}
        for theme in ("vibrant_ink", "merbivore", "merbivore_soft"):
            self.assertEqual(files[audit.SOURCEKIT_FIRST, "src/ace/theme/" + theme + ".js"],
                             files[audit.FIRST, "lib/ace/theme/" + theme + ".js"])

    def test_tampered_commit_and_tree(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.COLLECTION]["author"]["name"] = "Original author"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["trees"][p["commits"][audit.COLLECTION]["tree"]] = [
            x for x in p["trees"][p["commits"][audit.COLLECTION]["tree"]] if x["path"] != "Vibrant Ink.tmTheme"]
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_witness_omission_duplicate_and_hash_drift(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            if op == "omit":
                p["files"].pop(0)
            elif op == "duplicate":
                p["files"].append(copy.deepcopy(p["files"][0]))
            else:
                p["files"][0]["sha"] = "0" * 40
            with self.subTest(op=op), self.assertRaises(ValueError):
                audit.graph(p)

    def test_absence_omission_and_substitution(self):
        for op in ("omit", "duplicate", "change"):
            p = copy.deepcopy(self.proof)
            if op == "omit":
                p["absences"].pop()
            elif op == "duplicate":
                p["absences"].append(copy.deepcopy(p["absences"][0]))
            else:
                p["absences"][0]["path"] = "not-a-real-path"
            with self.subTest(op=op), self.assertRaisesRegex(ValueError, "Incomplete witness scope"):
                audit.graph(p)

    def test_body_tamper(self):
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"bad", self.fail, "head")

    def test_vim_api_root_substitution_rejected(self):
        p = copy.deepcopy(self.proof)
        first = next(iter(audit.VIM_ROOTS))
        p["commits"][first]["tree"] = p["commits"][audit.FIRST]["tree"]
        with self.assertRaisesRegex(ValueError, "Vim API-reported root drift"):
            audit.graph(p)

    def test_private_archive_digest_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tampered.zip"
            path.write_bytes(b"not the original archive")
            with self.assertRaisesRegex(ValueError, "Private archive digest mismatch"):
                audit.verify_private_archive(path, b"")
