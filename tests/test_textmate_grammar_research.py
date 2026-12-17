"""Historical bundle tree scope and exact retained witness regression."""
import unittest
from scripts import research_textmate_grammars as tree
from scripts import research_imported_grammars as grammar


class TextmateGrammarResearchTests(unittest.TestCase):
    def test_scoped_sidecars(self):
        names = ["README.mdown", "LICENSE.txt", "Syntaxes/Io.plist",
                 "Syntaxes/Io-license.txt", "Syntaxes/Io.plist-LICENSE.html",
                 "Syntaxes/COPYING", "Syntaxes/Other-license.txt",
                 "Support/Io-license.txt"]
        self.assertEqual(tree.exception_candidates(names, "Syntaxes/Io.plist"),
                         ["LICENSE.txt", "Syntaxes/COPYING",
                          "Syntaxes/Io-license.txt", "Syntaxes/Io.plist-LICENSE.html"])

    def test_inspect_grammar_inline_and_includes(self):
        raw = (b'<plist version="1.0"><dict><key>uuid</key><string>abc</string>'
               b'<key>patterns</key><array><dict><key>include</key><string>source.js</string>'
               b'<key>comment</key><string>Based on earlier grammar</string></dict>'
               b'<dict><key>include</key><string>#local</string></dict>'
               b'</array></dict></plist>')
        findings = tree.inspect_grammar(raw)
        self.assertEqual(findings["grammar_uuid"], ["abc"])
        self.assertEqual(findings["external_includes"], ["source.js"])
        self.assertEqual(len(findings["inline_rights_candidates"]), 1)

    def test_tree_rejects_duplicate_and_noncanonical(self):
        row = b"100644 blob " + b"1"*40 + b"\tSyntaxes/Io.plist\0"
        self.assertEqual(list(tree.parse_tree(row)), ["Syntaxes/Io.plist"])
        for bad in (row+row, row.replace(b"Syntaxes/Io.plist", b"../Io.plist")):
            with self.assertRaises(ValueError):
                tree.parse_tree(bad)

    def test_specific_retained_conversion_not_general_equivalence(self):
        witness = {"origin": r"\b(a|b)\b", "current": r"\b(?:a|b)\b",
                   "relation": "one-capture-to-noncapture"}
        origin, current = [witness["origin"]], [witness["current"]]
        self.assertEqual(len(grammar.validate_retained_witnesses(
            [witness], origin, current, {"one": (current, current)})), 1)
        for changed in ({**witness, "relation": "exact"},
                        {**witness, "current": r"\b(?:a|c)\b"}):
            with self.assertRaises(ValueError):
                grammar.validate_retained_witnesses([changed], origin, current,
                                                    {"one": (current, current)})
        with self.assertRaises(ValueError):
            grammar.validate_retained_witnesses([witness], origin, current,
                                                {"one": (current, [])})

    def test_descendant_json_body_and_comment_delimiter(self):
        raw = br'''"uuid":"same","patterns":[{"begin":"a","end":"b",
                     "patterns":[{"match":"\\d+"}]}]'''
        self.assertEqual(grammar.descendant_json_body(raw),
                         ("same", ["a", "b", r"\d+"]))
        for bad in (b'"uuid":"a","uuid":"b","patterns":[]',
                    b'"uuid":"a","patterns":[{"match":3}]',
                    b'uuid: "a"\npatterns: []'):
            with self.assertRaises(ValueError):
                grammar.descendant_json_body(bad)
        raw_js = br"""{ regex: '\\d+'
                        // retained original comment
                      },{regex: 'x' + 'y'}"""
        self.assertEqual(grammar.lexical_patterns(raw_js), ([], 0))
        self.assertEqual(grammar.lexical_patterns(raw_js, line_comments=True),
                         ([r"\d+"], 0))
