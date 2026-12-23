import copy
import json
import unittest

from scripts import research_merbivore_authority as audit


class MerbivoreAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_original_history(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 29)
        self.assertEqual(len(self.proof["trees"]), 76)
        self.assertEqual(len(self.proof["files"]), 58)
        prior, original, soft = (roots[r] for r in audit.ORIGINALS[3:6])
        self.assertNotIn(audit.NAMES[0], prior)
        self.assertNotIn(audit.NAMES[1], original)
        self.assertEqual(soft[audit.NAMES[0]]["sha"], "ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96")
        self.assertEqual(soft[audit.NAMES[1]]["sha"], "0a4c97cea018e77e834e22c4e749cb9126274038")
        self.assertEqual(prior[audit.NAMES[2]], soft[audit.NAMES[2]])
        self.assertEqual(self.proof["commits"][audit.HEADER]["author"]["name"], "Garen Torikian")

    def test_original_tree_and_author_tamper_rejected(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.ORIGINALS[4]]["author"]["name"] = "Not Swasey"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        root = p["commits"][audit.ORIGINALS[5]]["tree"]
        p["trees"][root].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_mirror_witness_omission_duplicate_and_hash_drift(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            i = next(i for i, f in enumerate(p["files"]) if f["repo"] == audit.SECOND)
            if op == "omit":
                p["files"].pop(i)
            elif op == "duplicate":
                p["files"].append(copy.deepcopy(p["files"][i]))
            else:
                p["files"][i]["sha"] = "0" * 40
            with self.subTest(op=op), self.assertRaises(ValueError):
                audit.graph(p)

    def test_bad_source_body_rejected_before_projection(self):
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"tampered", self.fail, {}, "head")


if __name__ == "__main__":
    unittest.main()
