import copy
import json
import plistlib
import unittest

from scripts import research_katzenmilch_authority as audit


class KatzenmilchAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_and_co_committed_license(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 31)
        self.assertEqual(len(self.proof["trees"]), 85)
        self.assertEqual(len(self.proof["files"]), 106)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 45)
        self.assertNotIn(audit.GPL, roots[audit.COALS[0]])
        for r in audit.COALS[1:]:
            self.assertEqual(roots[r][audit.GPL]["sha"], "94a9ed024d3859793618152ea559a168bbcbb5e2")
            self.assertEqual(roots[r][audit.COAL_THEME]["sha"], "599f2e9aa4d62eb2f0f99aed493aef953f104ea5")

    def test_tampered_commit_and_tree(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.ORIGINALS[0]]["author"]["name"] = "Unknown"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["trees"][p["commits"][audit.COALS[1]]["tree"]] = [
            x for x in p["trees"][p["commits"][audit.COALS[1]]["tree"]] if x["path"] != audit.GPL]
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_signed_commit_object_tamper(self):
        p = copy.deepcopy(self.proof)
        c = p["commits"][audit.SIGNED]
        c["signature"] = c["signature"].replace("wsBc", "xsBc")
        with self.assertRaisesRegex(ValueError, "Signed commit object digest"):
            audit.graph(p)

    def test_witness_omission_duplicate_and_hash_drift(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            i = next(i for i, f in enumerate(p["files"]) if f["path"] == audit.GPL)
            if op == "omit":
                p["files"].pop(i)
            elif op == "duplicate":
                p["files"].append(copy.deepcopy(p["files"][i]))
            else:
                p["files"][i]["sha"] = "0" * 40
            with self.subTest(op=op), self.assertRaises(ValueError):
                audit.graph(p)

    def test_body_tamper(self):
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"bad", self.fail, "head")

    def test_bounded_color_preserves_case_and_alpha(self):
        for raw, out in (("#A3AAD80e", "rgba(163, 170, 216, 0.055)"),
                         ("#0F0009FF", "rgba(15, 0, 9, 1.0)"),
                         ("#6405D044", "rgba(100, 5, 208, 0.27)"),
                         ("#5f0fff02", "rgba(95, 15, 255, 0.0078)"),
                         ("#FFFFFF00", "rgba(255, 255, 255, 0.0)"),
                         ("#AbCdEf", "#AbCdEf")):
            with self.subTest(raw=raw):
                self.assertEqual(audit.color(raw), out)
        for raw in ("#abc", "#XYZ123", "#1234567"):
            with self.assertRaises(ValueError):
                audit.color(raw)

    def test_rgb_same_scope_and_foreground_to_background_only(self):
        def p(rows):
            return plistlib.dumps({"settings": rows})
        src = p([{"settings": {"selection": "#6405D0"}},
                 {"scope": "keyword", "settings": {"foreground": "#A3AAD8"}},
                 {"scope": "other", "settings": {"foreground": "#112233"}}])
        dst = p([{"settings": {"selection": "#6405D044"}},
                 {"scope": "keyword", "settings": {"background": "#A3AAD80e", "foreground": "#112233"}}])
        actual = audit.rgb_relation(src, dst)
        self.assertEqual([(x["scope"], x["source_field"], x["target_field"]) for x in actual],
                         [("<global>", "selection", "selection"), ("keyword", "foreground", "background")])
        self.assertFalse(any(x["exact_color"] for x in actual))

    def test_single_quoted_delivered_literal(self):
        source = b"""ace.define("ace/theme/katzenmilch-css",[],function(e,t,n){n.exports='a\\nb'})"""
        self.assertEqual(audit.delivered(source), b"a\nb")
        for bad in (source + source, source.replace(b"\\n", b"\\t")):
            with self.assertRaises(ValueError):
                audit.delivered(bad)


if __name__ == "__main__":
    unittest.main()
