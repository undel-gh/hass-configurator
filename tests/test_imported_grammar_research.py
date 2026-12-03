"""Synthetic negative controls for inert imported grammar research."""
import unittest

from scripts import research_imported_grammars as audit


class ImportedGrammarResearchTests(unittest.TestCase):
    def test_plist_literal_positions_and_reject_entities(self):
        raw = (b'<?xml version="1.0"?><plist version="1.0"><dict>'
               b'<key>patterns</key><array><dict><key>match</key><string>a&lt;b</string>'
               b'<key>begin</key><string>same</string><key>end</key><string>same</string>'
               b'</dict></array></dict></plist>')
        self.assertEqual(audit.plist_patterns(raw), ["a<b", "same", "same"])
        for bad in (b'<!DOCTYPE plist [<!ENTITY x "x">]>' + raw,
                    b'<!ENTITY x SYSTEM "file:///etc/passwd">' + raw,
                    raw.replace(b"<key>begin</key>", b"<string>begin</string>"),
                    raw.decode().encode("utf-16")):
            with self.assertRaises((ValueError, UnicodeError)):
                audit.plist_patterns(bad)

    def test_exact_mel_preamble_only(self):
        raw = (b'<?xml version="1.0"?><plist version="1.0"><dict>'
               b'<key>match</key><string>literal</string></dict></plist>')
        self.assertEqual(audit.grammar_patterns(audit.MEL_PREAMBLE + raw,
                                                "MEL.tmLanguage"), ["literal"])
        for path, prefix in (("other.tmLanguage", audit.MEL_PREAMBLE),
                             ("MEL.tmLanguage", b"<!-- different -->\\n"),
                             ("MEL.tmLanguage", audit.MEL_PREAMBLE.replace(b"a9a88", b"fffff"))):
            with self.assertRaises((ValueError, SyntaxError)):
                audit.grammar_patterns(prefix + raw, path)

    def test_json_grammar_patterns_and_fail_closed(self):
        raw = (b'{"scopeName":"source.example","patterns":[{"match":"a"},'
               b'{"begin":"b","end":"b"}],"repository":{"nested":'
               b'{"patterns":[{"while":"c"}]}}}')
        self.assertEqual(audit.grammar_patterns(raw, "example.json"),
                         ["a", "b", "b", "c"])
        self.assertEqual(audit.grammar_patterns(raw, "example.JSON-tmLanguage"),
                         ["a", "b", "b", "c"])
        for bad in (b'{"scopeName":"source.x","patterns":[{"match":"a","match":"b"}]}',
                    b'{"scopeName":"source.x","patterns":[{"match":3}]}',
                    b'{"scopeName":"source.x","patterns":[],"repository":[]}',
                    b'{"scopeName":"source.x","patterns":[{"match":NaN}]}',
                    b'{"scopeName":"source.x","patterns":{}}',
                    b'{"scopeName":"source.x","patterns":[' + b'['*65 + b'0' + b']'*65 + b']}'):
            with self.assertRaises((ValueError, UnicodeError)):
                audit.json_grammar_patterns(bad)

    def test_lexical_literals_only_and_bounded_normalization(self):
        raw = br'''{regex: 'a\\b'}, {regex: /a\/b/i}, {regex: "\\x"}, {regex: run()},
                   {regex: "one" + "two"}, {regex: "\u0041"}, {regex: "\123"}'''
        values, skipped = audit.lexical_patterns(raw)
        self.assertEqual(values, [r"a\b", "a/b", r"\x", "A"])
        self.assertEqual(skipped, 1)
        self.assertEqual(audit.candidate_key(r"\b(?i:DOC)\b"),
                         audit.candidate_key(r"\b(?:DOC)\b"))
        self.assertNotEqual(audit.candidate_key("foo"), audit.candidate_key("bar"))

    def test_distinct_sets_and_all_carriers(self):
        report = audit.stats(["a", "a", "b", "c"], ["a", "b", "b"], {
            "one": (["a", "b"], ["a", "b"]),
            "two": (["a", "b"], ["b"])})
        self.assertEqual((report["grammar_positions"], report["grammar_unique"],
                          report["exact_current"], report["exact_all_carriers"]),
                         (4, 3, 2, 1))
        self.assertEqual(report["all_carrier_witnesses"],
                         [{"sha256": audit.pattern_digest("b"), "characters": 1}])

    def test_pin_scope_and_tamper(self):
        raw = b"fixture"
        pin = {"repository": "owner/repo", "revision": "1"*40,
               "path": "Syntaxes/Space Name.tmLanguage",
               "git_blob": audit.git_blob_sha1(raw)}
        fetched = []
        def fetch(url):
            fetched.append(url)
            return raw
        self.assertEqual(audit.pinned(pin, fetch), raw)
        self.assertTrue(fetched[0].endswith("/Syntaxes/Space%20Name.tmLanguage"))
        with self.assertRaises(ValueError):
            audit.pinned(pin, lambda url: raw+b"x")
        for path in ("../x", "x%2fy", "x//y", "/x", "x?y"):
            with self.assertRaises(ValueError):
                audit.pinned({**pin, "path": path}, fetch)

    def test_module_requires_unique_definition(self):
        module = b'ace.define("ace/mode/x_highlight_rules",[],function(){});'
        self.assertEqual(audit.module_bytes(module, "ace/mode/x_highlight_rules"), module)
        for raw in (b"nothing", module+module):
            with self.assertRaises(ValueError):
                audit.module_bytes(raw, "ace/mode/x_highlight_rules")

    def test_assembly_x86_conversion_rejects_unrelated_witness(self):
        witness = {"origin": r"\b(?i)(aaa|aad|aam|x)\b",
                   "current": r"\b(?:aaa|aad|aam|x)\b",
                   "relation": "assembly-x86-inline-i-and-captures"}
        with self.assertRaises(ValueError):
            audit.validate_retained_witnesses([witness], [witness["origin"]],
                                               [witness["current"]],
                                               {"one": ([witness["current"]], [witness["current"]])})

    def test_quoted_historical_regex_keys_opt_in(self):
        raw = br'''{"regex":"a\\b"}, {'regex': 'c'}, {regex: /d/}'''
        self.assertEqual(audit.lexical_patterns(raw), (["d"], 0))
        self.assertEqual(audit.lexical_patterns(raw, quoted_keys=True),
                         ([r"a\b", "c", "d"], 0))
        self.assertEqual(audit.lexical_patterns(
            b'{"regex":"a" // note\n}', quoted_keys=True, line_comments=True), (["a"], 0))

    def test_plist_uuid_rejects_missing_or_ambiguous(self):
        field = b'<key>uuid</key><string>12345678-1234-1234-1234-123456789abc</string>'
        raw = b'<plist version="1.0"><dict>' + field + b'</dict></plist>'
        self.assertEqual(audit.plist_uuid(raw), "12345678-1234-1234-1234-123456789abc")
        for bad in (raw.replace(field, b""), raw.replace(field, field+field),
                    raw.replace(b"12345678-", b"xyz-")):
            with self.assertRaises(ValueError):
                audit.plist_uuid(bad)

    def test_plsql_dictionary_literal_only(self):
        self.assertEqual(audit.plsql_dictionary(
            b'var keywords = ("a|b|" + "c");', "keywords"), "a|b|c")
        for bad in (b'var keywords = ("a" + call());',
                    b'var keywords = ("a||b");',
                    b'var keywords = ("a"); var keywords = ("b");'):
            with self.assertRaises(ValueError):
                audit.plsql_dictionary(bad, "keywords")
        with self.assertRaises(ValueError):
            audit.plsql_dictionary(b'var unknown = ("a");', "unknown")
