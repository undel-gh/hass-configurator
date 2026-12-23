import copy
import json
import unittest

from scripts import research_early_ace_theme_authority as audit


class EarlyAceThemeAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_exact_commit_tree_objects(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 20)
        self.assertEqual(len(self.proof["files"]), 54)
        self.assertNotIn("LICENSE", roots["first_tm"])
        self.assertNotIn("LICENSE", roots["first_eclipse"])
        self.assertEqual(roots["lgpl"]["LICENSE"]["sha"], "02bbb60bc49afc2d6a1bedf96288eab236d80fbd")
        self.assertEqual(roots["bsd_root"]["LICENSE"]["sha"], roots["current"]["LICENSE"]["sha"])
        self.assertEqual(self.proof["commits"]["initial"]["author"]["name"], "Fabian Jakobs")

    def test_commit_and_tree_mutations_rejected(self):
        for label in ("initial", "corrected_headers", "bsd_headers"):
            p = copy.deepcopy(self.proof)
            p["commits"][label]["message"] += " altered"
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, "Commit object digest"):
                audit.graph(p)
        p = copy.deepcopy(self.proof)
        root = p["commits"]["first_tm"]["tree"]
        p["trees"][root].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_file_scope_and_tampered_body_rejected(self):
        p = copy.deepcopy(self.proof)
        p["files"].pop()
        with self.assertRaisesRegex(ValueError, "Incomplete file witness"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["files"][0]["sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "File witness tree mismatch"):
            audit.graph(p)
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"tampered", self.fail)

    def test_comparison_counts_repeated_rows_and_declarations(self):
        a = b".ace_line .ace_string {color: red; color: blue;} .ace_line .ace_string {color:red}"
        b = b".line .string {color:red} .line .string {color:blue;color:red}"
        self.assertEqual(audit.comparison(a, b), {
            "left_rows": 2, "right_rows": 2, "common_selector_occurrences": 2, "equal_blocks": 1})
        self.assertEqual(audit.comparison(b".attribute{color:rbg(1,2,3)}",
                                          b".attribute{color:rgb(1,2,3)}")["equal_blocks"], 0)

    def test_inline_and_delivered_literal_fail_closed(self):
        self.assertEqual(audit.inline_source(b'var cssText = ".x {\\\ncolor:red\\\n}";\n'),
                         b".x {\ncolor:red\n}")
        with self.assertRaises(ValueError):
            audit.inline_source(b'var cssText = "\\t";\n')
        carrier = b'define("ace/theme/eclipse-css",[],function(e,t,n){n.exports=\'.x{\\ncolor:red}\''
        self.assertEqual(audit.delivered_css(carrier, "eclipse"), b".x{\ncolor:red}")
        for bad in (carrier + carrier, carrier.replace(b"\\n", b"\\t")):
            with self.assertRaises(ValueError):
                audit.delivered_css(bad, "eclipse")


if __name__ == "__main__":
    unittest.main()
