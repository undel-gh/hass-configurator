import copy
import json
import plistlib
import unittest

from scripts import research_mono_industrial_authority as audit


class MonoIndustrialAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_and_historical_earliest_collection(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 26)
        self.assertEqual(len(self.proof["trees"]), 83)
        self.assertEqual(len(self.proof["files"]), 36)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 24)
        self.assertEqual(len(self.proof["absences"]), 6)
        self.assertNotIn(audit.PLIST, roots[audit.COLLECTION_PARENT])
        for r in (audit.COLLECTION, audit.REPLAYED_COLLECTION, audit.FILMGIRL_REF):
            self.assertEqual(roots[r][audit.PLIST]["sha"], "3596802a4ad5740fa2fd608ceddad35fba9d46f4")

    def test_tampered_commit_and_tree(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.COLLECTION]["author"]["name"] = "Original author"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["trees"][p["commits"][audit.COLLECTION]["tree"]] = [
            x for x in p["trees"][p["commits"][audit.COLLECTION]["tree"]] if x["path"] != audit.PLIST]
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

    def test_composite_floor_not_round_to_nearest(self):
        for value, bg, expected in (("#91999466", "#222C28", "#4e5753"),
                                    ("#0C0D0C40", "#222C28", "#1c2420"),
                                    ("#FFFFFF00", "#222C28", "#222c28"),
                                    ("#0F0103FF", "#222C28", "#0f0103")):
            with self.subTest(value=value):
                self.assertEqual(audit.composite_floor(value, bg), expected)
        for value, bg in (("#fff", "#222C28"), ("#FFFFFFFF", "#222C2880"),
                          ("#QQQQQQFF", "#222C28")):
            with self.assertRaises(ValueError):
                audit.composite_floor(value, bg)

    def test_original_port_roles_and_negative_control(self):
        raw = plistlib.dumps({"settings": [
            {"settings": {"selection": "#91999466", "lineHighlight": "#0C0D0C40", "background": "#222C28"}},
            {"scope": "constant.character.escaped, string source - string.unquoted.embedded, string string source",
             "settings": {"foreground": "#E9470000", "background": "#1A0700"}}]})
        xml = b'''<style-scheme>
          <style name="selection" background="#4e5753"/>
          <style name="current-line" background="#1c2420"/>
          <style name="ruby:simple-interpolation" foreground="#e94700" background="#1a0700"/>
        </style-scheme>'''
        roles, interpolation = audit.gmate_relations(raw, xml)
        self.assertEqual(len(roles), 2)
        self.assertFalse(interpolation["alpha_preserved"])
        for old, new in ((b"#4e5753", b"#4e5853"), (b"#e94700", b"#e94701")):
            with self.assertRaises(ValueError):
                audit.gmate_relations(raw, xml.replace(old, new))


if __name__ == "__main__":
    unittest.main()
