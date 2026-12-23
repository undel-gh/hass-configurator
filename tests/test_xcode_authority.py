import copy
import json
import unittest

from scripts import research_xcode_authority as audit


class XcodeAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_and_original_first_import(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 33)
        self.assertEqual(len(audit.SIGNED), 5)
        self.assertEqual(len(self.proof["trees"]), 100)
        self.assertEqual(len(self.proof["files"]), 71)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 37)
        self.assertEqual(len(self.proof["absences"]), 12)
        files = {(f["ref"], f["path"]): f["sha"] for f in self.proof["files"]}
        for r in (audit.FIRST, audit.REBASE, audit.MERGED, audit.CURRENT):
            self.assertEqual(files[audit.FINAL, audit.PLIST], files[r, audit.INPUT])
        self.assertEqual(files[audit.BEFORE_NESTER, audit.CSS], files[audit.REVERT, audit.CSS])
        self.assertNotEqual(files[audit.BEFORE_NESTER, audit.CSS], files[audit.NESTER, audit.CSS])

    def test_tampered_commit_and_tree(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.FINAL]["author"]["name"] = "Original author"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["trees"][p["commits"][audit.FINAL]["tree"]] = [
            x for x in p["trees"][p["commits"][audit.FINAL]["tree"]] if x["path"] != audit.PLIST]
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

    def test_signed_metadata_and_payload_tamper(self):
        for key in ("signature", "signed_payload"):
            p = copy.deepcopy(self.proof)
            p["commits"][audit.NESTER][key] += "tamper"
            with self.subTest(key=key), self.assertRaises(ValueError):
                audit.graph(p)

    def test_bounded_formatter_preserves_declaration_order_and_duplicate(self):
        css = b"/* evidence */\n.a, .b { color: #fff; background: #000; } .a { color: #fff; }"
        self.assertEqual(audit.format_first(css), b"/* evidence */\n\n.a,\n.b {\n  color: #fff;\n  background: #000\n}\n\n.a {\n  color: #fff\n}")
        with self.assertRaises(ValueError):
            audit.format_first(b".a { color: #fff } stray")
