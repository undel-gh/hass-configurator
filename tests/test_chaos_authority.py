import copy
import json
import unittest

from scripts import research_chaos_authority as audit


class ChaosAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_and_complete_roster(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 26)
        self.assertEqual(len(self.proof["trees"]), 83)
        self.assertEqual(len(self.proof["files"]), 62)
        self.assertEqual(len(audit.BUNDLED), 23)
        self.assertEqual(len(audit.BACKUPS), 4)
        self.assertNotIn("LICENSE", roots[audit.INITIAL])
        self.assertEqual(self.proof["commits"][audit.ACTIVE_CHAIN[4]]["author"]["name"], "Adam")

    def test_mutated_commit_and_tree_rejected(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.INITIAL]["message"] += " altered"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        root = p["commits"][audit.INITIAL]["tree"]
        p["trees"][root].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_file_omission_injection_and_tamper(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            if op == "omit":
                p["files"].pop()
            elif op == "duplicate":
                p["files"].append(copy.deepcopy(p["files"][0]))
            else:
                p["files"][0]["sha"] = "0" * 40
            with self.subTest(op=op), self.assertRaises(ValueError):
                audit.graph(p)
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"tampered", self.fail)

    def test_literal_boundary_and_escape_controls(self):
        a = b'b.cssText=".x{color:red}"'
        b = b'var d=a("pilot/dom"),e=".tiny{color:blue}"'
        self.assertEqual(audit.legacy_literals(a + b, count=2),
                         [b".x{color:red}", b".tiny{color:blue}"])
        with self.assertRaises(ValueError):
            audit.legacy_literals(a + b)
        tab = b'b.cssText=".x{\\tcolor:red}"'
        with self.assertRaises(ValueError):
            audit.legacy_literals(tab)
        self.assertEqual(audit.legacy_literals(tab, allow_tab=True), [b".x{\tcolor:red}"])
        with self.assertRaises(ValueError):
            audit.legacy_literals(b'b.cssText=".x{\\ncolor:red}"', allow_tab=True)
        for raw in (b'module.exports = `x${y}`;\n', b'module.exports = `x\\n`;\n'):
            with self.assertRaises(ValueError):
                audit.current_literal(raw)

    def test_template_delta_is_exact_single_gutter_change(self):
        old = b".ace-merbivore .ace_gutter {  width: 50px;  background: #e8e8e8;  color: #333;  overflow : hidden;}"
        new = b".ace-chaos .ace_gutter {  width: 50px;  background: #141414;  color: #595959;  overflow : hidden; border-right: 1px solid #282828;}"
        extra = b".ace-merbivore .ace-keyword{color:red}"
        good = new + extra.replace(b"ace-merbivore", b"ace-chaos")
        audit.exact_template_change(old + extra, good)
        for different in (good.replace(b"red", b"blue"), good + b"\n"):
            with self.assertRaisesRegex(ValueError, "not exact"):
                audit.exact_template_change(old + extra, different)

    def test_current_delivery_rejects_duplicate_and_unobserved_escape(self):
        carrier = b'define("ace/theme/chaos-css",[],function(e,t,n){n.exports=".x{\\ncolor:red}\\u2023"'
        self.assertEqual(audit.delivered_literal(carrier, "chaos"), ".x{\ncolor:red}‣".encode())
        for bad in (carrier + carrier, carrier.replace(b"\\u2023", b"\\u0041")):
            with self.assertRaises(ValueError):
                audit.delivered_literal(bad, "chaos")


if __name__ == "__main__":
    unittest.main()
