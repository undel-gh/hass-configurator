"""Bounded lexical ABAP comparisons and historical pin checks."""
import unittest
from unittest.mock import patch

from scripts import research_vim_abap as audit


class VimAbapResearchTests(unittest.TestCase):
    def test_literal_mapper_and_regex(self):
        raw = br'''var mapper = this.createKeywordMapper({
            "keyword":"ADD" + " WRITE",
            "constant.language":"TRUE",
            "support.type":"c",
            "keyword.operator":"abs"
        }, "text", true, " ");
        var compoundKeywords = "WITH\\W+(?:HEADER|KEY)|" + "READ";
        '''
        rules, compound = audit.ace_rules(raw)
        self.assertEqual(rules["keyword"], ["ADD", "WRITE"])
        self.assertEqual(audit.alternatives(compound), [r"WITH\W+(?:HEADER|KEY)", "READ"])
        for bad in (raw.replace(b'"ADD" + " WRITE"', b'execute()'),
                    raw.replace(b'"support.type":"c"', b'"support.type":"c","support.type":"i"')):
            with self.assertRaises(ValueError):
                audit.ace_rules(bad)

    def test_normalization_is_bounded(self):
        self.assertEqual(audit.normalize_vim(r"\<WITH\W\+\(HEADER\|KEY\)\>"),
                         r"WITH\W+(?:HEADER|KEY)")
        self.assertEqual(audit.alternatives(r"A[|]|B\|C|(?:D|E)"),
                         [r"A[|]", r"B\|C", "(?:D|E)"])
        for pattern in ("A|", "(A", "[A", "A\\"):
            with self.assertRaises(ValueError):
                audit.alternatives(pattern)
        with self.assertRaises(ValueError):
            audit.normalize_vim("NO-BOUNDARY")
        self.assertEqual(audit.lcs(["A", "C", "B"], ["A", "B", "C"]), 2)

    def test_pin_and_license_reference(self):
        raw = b"fixture"
        pin = ("example/repo", "1" * 40, "x", audit.blob(raw))
        with patch.dict(audit.PINS, {"fixture": pin}):
            self.assertEqual(audit.pinned("fixture", lambda url: raw), raw)
            with self.assertRaises(ValueError):
                audit.pinned("fixture", lambda url: raw + b"x")
        document = b"before\n=== begin of license ===\n\nVIM LICENSE\n\nI) text\n\n=== end of license ===\nafter\n"
        self.assertEqual(audit.license_excerpt(document), b"VIM LICENSE\n\nI) text\n\n")
        with self.assertRaises(ValueError):
            audit.license_excerpt(document + document)
