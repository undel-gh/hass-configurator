"""Bounded HTMLHint rule replay negative controls."""
import unittest
from scripts.research_htmlhint_rules import camel, svg_keys, vocabulary, compare_vocab, class_members, unsafe_class


class HTMLHintResearchTests(unittest.TestCase):
    def test_literal_vocabulary(self):
        text = "const names = ['viewBox', 'refX']"
        self.assertEqual(compare_vocab(text, text, '["viewBox","refX"]', "names", 2, 1),
                         ["viewBox", "refX"])
        for bad in ("const names = ['refX','viewBox']", "const names = ['viewBox','viewBox']",
                    "const names = ['viewBox', dynamic]"):
            with self.assertRaises(ValueError):
                compare_vocab(text, bad, '["viewBox","refX"]', "names", 2, 1)
        with self.assertRaisesRegex(ValueError, "Delivered"):
            compare_vocab(text, text, '["refX","viewBox"]', "names", 2, 1)

    def test_direct_svg_keys_only(self):
        data = {"svg": {"elements": {"clipPath": {"clipPathUnits": {}, "nested": {"viewBox": {}}},
                                     "a": {"__compat": {"otherName": "x"}}},
                        "global_attributes": {"textLength": {}, "on-load": {}}}}
        self.assertEqual(svg_keys(data), (["clipPath"], ["clipPathUnits", "textLength"]))
        self.assertFalse(camel("on-load"))
        self.assertFalse(camel("SVG"))

    def test_class_boundary(self):
        self.assertEqual(class_members(r"[\u0000-\u0002\x04]"), {0, 1, 2, 4})
        with self.assertRaises(ValueError):
            class_members("[a-z]")

    def test_source_regex_comment(self):
        pattern = r"[\u0000-\u0002]"
        self.assertEqual(unsafe_class("const regUnsafe =\n// lint comment\n/" + pattern + "/", "regUnsafe"), pattern)
        self.assertEqual(unsafe_class("const regUnsafe = /" + pattern + "/", "regUnsafe"), pattern)
