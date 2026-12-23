import copy
import json
import plistlib
import unittest

from scripts import research_clouds_authority as audit


class CloudsAuthorityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.proof = json.loads(audit.REGISTER.read_text("utf-8"))

    def test_graph_complete_original_and_port_history(self):
        roots = audit.graph(self.proof)
        self.assertEqual(len(roots), 23)
        self.assertEqual(len(self.proof["trees"]), 54)
        self.assertEqual(len(self.proof["files"]), 103)
        self.assertEqual(len({f["sha"] for f in self.proof["files"]}), 44)
        self.assertEqual(set(roots[audit.ORIGINALS[0]]), {"info.plist", "Themes"})
        self.assertEqual(self.proof["commits"][audit.PORTS[0]]["author"]["date"],
                         "2014-09-18T18:33:05Z")

    def test_tampered_commit_and_tree(self):
        p = copy.deepcopy(self.proof)
        p["commits"][audit.ORIGINALS[0]]["author"]["name"] = "Unknown"
        with self.assertRaisesRegex(ValueError, "Commit object digest"):
            audit.graph(p)
        p = copy.deepcopy(self.proof)
        p["trees"][p["commits"][audit.PORTS[0]]["tree"]].pop()
        with self.assertRaisesRegex(ValueError, "Tree object digest"):
            audit.graph(p)

    def test_witness_omission_duplicate_and_hash_drift(self):
        for op in ("omit", "duplicate", "hash"):
            p = copy.deepcopy(self.proof)
            i = next(i for i, f in enumerate(p["files"]) if f["ref"] == audit.PORTS[0])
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

    def test_bounded_color(self):
        self.assertEqual(audit.color("#D7D7D708"), "rgba(215, 215, 215, 0.031)")
        self.assertEqual(audit.color("#AbcDEF"), "#AbcDEF")
        for value in ("#aabbccff", "#dummy", "#abc"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                audit.color(value)

    def test_bounded_converter_synthetic_exact_output(self):
        data = {"settings": [{"settings": {"background": "#111111", "foreground": "#222222",
                          "caret": "#333333", "selection": "#444444", "invisibles": "#555555",
                          "lineHighlight": "#D7D7D708"}},
                         {"scope": "keyword, unused", "settings": {"foreground": "#ABCDEF"}}]}
        pairs = ['"keyword": "keyword"'] + [f'"x{i}": "x{i}"' for i in range(20)]
        converter = ("var supportedScopes = {" + ",".join(pairs) + "};").encode()
        css = b".%cssClass% { color:%foreground%; }\n.%cssClass% .ace_keyword { %keyword% }"
        js = b'var cssText = %css%;'
        raw = plistlib.dumps(data)
        out, literal = audit.replay(raw, "CloudsMidnight", converter, css, js)
        self.assertEqual(literal, b".ace-clouds-midnight { color:#222222; }\n.ace-clouds-midnight .ace_keyword { color:#ABCDEF; }")
        self.assertEqual(out, b'var cssText = "' + literal.replace(b'\n', b'\\\n') + b'";')
        with self.assertRaisesRegex(ValueError, "scope mapping"):
            audit.replay(raw, "CloudsMidnight", converter.replace(b'"x1":', b'"x0":'), css, js)

    def test_single_quoted_delivered_literal(self):
        source = b"""ace.define("ace/theme/clouds-css",[],function(e,t,n){n.exports='a\\nb'})"""
        self.assertEqual(audit.delivered_literal(source, "clouds"), b"a\nb")
        for bad in (source + source, source.replace(b"\\n", b"\\t")):
            with self.assertRaises(ValueError):
                audit.delivered_literal(bad, "clouds")


if __name__ == "__main__":
    unittest.main()
