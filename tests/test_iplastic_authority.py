import copy
import json
import unittest

from scripts import research_iplastic_authority as audit


class IPlasticAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_scope_and_historical_copy(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 35)
        self.assertEqual(len(self.proof["trees"]), 80)
        self.assertEqual(len(self.proof["files"]), 71)
        self.assertEqual(len(self.proof["absences"]), 25)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 34)
        files = {(f["ref"], f["path"]): f["sha"] for f in self.proof["files"]}
        self.assertEqual(files["22d77eaf89b35a61f3e48e8c65ea816fcaf57e12", "Themes/iPlastic.plist"],
                         files["24f9916c478ba2534032005c91e662130908d2f6", "Settings/iPlastic colors.tmScopeSettings"])
        self.assertEqual(files["2d50fd07b0d9db37cb1af01629f82f5fb2504653", "Themes/iPlastic.tmTheme"],
                         files["cba64d86be96864665b26e109603f021e1141e67", "tool/tmthemes/iPlastic.tmTheme"])

    def test_commit_and_tree_tamper(self):
        proof = copy.deepcopy(self.proof)
        proof["commits"]["f9f07314dedcceb1edcc2cc1a14ef832124adbe5"]["author"]["name"] = "changed"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(proof)
        proof = copy.deepcopy(self.proof)
        proof["trees"][next(iter(proof["trees"]))].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(proof)

    def test_scope_and_body_hash_mutation(self):
        for key in ("files", "absences"):
            for action in ("omit", "duplicate", "change"):
                with self.subTest(key=key, action=action):
                    proof = copy.deepcopy(self.proof)
                    if action == "omit":
                        proof[key].pop()
                    elif action == "duplicate":
                        proof[key].append(copy.deepcopy(proof[key][0]))
                    else:
                        proof[key][0]["path"] = "unrelated"
                    with self.assertRaisesRegex(ValueError, "Incomplete witness scope"):
                        audit.graph(proof)
        proof = copy.deepcopy(self.proof)
        proof["files"][0]["sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "File witness tree mismatch"):
            audit.graph(proof)
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"bad", self.fail, self.fail, "local")

    def test_no_license_scope_promotion(self):
        dispositions = json.loads((audit.ROOT / "docs/ace-theme-dispositions.json").read_text())
        row = next(r for r in dispositions["rows"] if r["theme"] == "iplastic")
        self.assertEqual((row["distribution"], row["review_priority"], row["disposition"],
                          row["historical_declaration"], row["additional_components"]),
                         ("retained", "elevated", "retained-review-open", "ajax-bsd", []))
