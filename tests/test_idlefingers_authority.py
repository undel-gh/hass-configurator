import copy
import json
import plistlib
import unittest

from scripts import research_idlefingers_authority as audit


class IdleFingersAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_original_and_bundle_history(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 31)
        self.assertEqual(len(self.proof["trees"]), 88)
        self.assertEqual(len(self.proof["files"]), 65)
        self.assertEqual(set(roots[audit.ORIGINALS[0]]), {"README"})
        self.assertEqual(roots[audit.ORIGINALS[1]][audit.INPUT]["sha"],
                         "6f1797caac6c3680fe14839d127a627c821be067")
        self.assertEqual(roots[audit.ORIGINALS[2]][audit.INPUT]["sha"],
                         "0c517a203ecf65153c8f9bf49e536956eb9ace4d")
        self.assertEqual(self.proof["commits"][audit.ABOUT_LINK]["author"]["name"], "Ryan Bates")

    def test_original_tree_and_author_tamper_rejected(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.ORIGINALS[1]]["author"]["name"] = "Not Timewell"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        root = p["commits"][audit.ORIGINALS[2]]["tree"]
        p["trees"][root].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_witness_omission_duplicate_and_hash_drift(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            i = next(i for i, f in enumerate(p["files"]) if f["ref"] == audit.ABOUT_LINK)
            if op == "omit":
                p["files"].pop(i)
            elif op == "duplicate":
                p["files"].append(copy.deepcopy(p["files"][i]))
            else:
                p["files"][i]["sha"] = "0" * 40
            with self.subTest(op=op), self.assertRaises(ValueError):
                audit.graph(p)

    def test_bad_source_body_rejected(self):
        with self.assertRaisesRegex(ValueError, "Witness body mismatch"):
            audit.analyze(self.proof, lambda *_: b"tampered", self.fail, "head")

    def test_color_encoding_and_alpha_guard(self):
        self.assertEqual(audit.color("#5A647EE0"), "rgba(90, 100, 126, 0.88)")
        self.assertEqual(audit.color("#AaBbCc"), "#AaBbCc")
        self.assertEqual(audit.color("#5A647E"), "#5A647E")
        for raw in ("#5A647EFF", "#XYZ123", "#fff"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                audit.color(raw)

    def test_bounded_converter_synthetic_exact_output_and_drift(self):
        # The real 2010 source is replayed from immutable witnesses in CI.
        g = {"background": "#111111", "foreground": "#222222", "caret": "#333333",
             "selection": "#5A647EE0", "invisibles": "#444444", "lineHighlight": "#555555"}
        raw = {"settings": [{"settings": g}, {"scope": "constant, ignored",
                        "settings": {"foreground": "#ABCDEF", "fontStyle": "italic"}}]}
        pairs = ['"constant": "constant"'] + [f'"x{i}": "x{i}"' for i in range(17)]
        converter = ("var supportedScopes = {" + ",".join(pairs) + "};").encode()
        css = b'.%cssClass% { color:%foreground%; }\n.%cssClass% .ace_constant { %constant% }'
        js = b'var cssText = %css%;'
        out, literal = audit.replay_first_carrier(plistlib.dumps(raw), converter, css, js)
        self.assertEqual(literal, b'.ace-idle-fingers { color:#222222; }\n.ace-idle-fingers .ace_constant { font-style:italic;\ncolor:#ABCDEF; }')
        self.assertEqual(out, b'var cssText = "' + literal.replace(b'\n', b'\\\n') + b'";')
        raw["settings"][1]["settings"]["foreground"] = "#000000"
        changed, _ = audit.replay_first_carrier(plistlib.dumps(raw), converter, css, js)
        self.assertNotEqual(out, changed)
        with self.assertRaisesRegex(ValueError, "supported-scope mapping"):
            audit.replay_first_carrier(plistlib.dumps(raw), converter.replace(b'"x1":', b'"x0":'), css, js)


if __name__ == "__main__":
    unittest.main()
