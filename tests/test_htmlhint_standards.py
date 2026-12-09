"""Fail-closed historical standards extraction and comparison controls."""
import unittest

from scripts.research_htmlhint_standards import (
    obsolete_names, void_names, svg_case_names, compare_obsolete, compare_void,
    HTML4_EMPTY, HTML_2011_VOID,
)


class HTMLHintStandardsTests(unittest.TestCase):
    def test_obsolete_section(self):
        text = ("Elements in the following list are entirely obsolete:</p><dl>"
                "<dt><dfn element><code>applet</code></dfn></dt>"
                "<dd>Use <code>object</code></dd><dt><code>frame</code></dt></dl>"
                "<dt><code>unrelated</code></dt>")
        self.assertEqual(obsolete_names(text), ["applet", "frame"])
        with self.assertRaisesRegex(ValueError, "duplicate section"):
            obsolete_names(text + text)
        with self.assertRaisesRegex(ValueError, "row boundary"):
            obsolete_names(text.replace("<code>frame</code>", "<span>frame</span>"))

    def test_svg_table(self):
        text = ('<dfn>adjust SVG attributes</dfn><table><tr><th>Title'
                '<tr> <td> <code data-x="">viewbox</code> <td> <code data-x="">viewBox</code></table>')
        self.assertEqual(svg_case_names(text), ["viewBox"])
        with self.assertRaisesRegex(ValueError, "case mapping"):
            svg_case_names(text.replace(">viewBox<", ">viewBOXES<"))
        with self.assertRaisesRegex(ValueError, "row boundary"):
            svg_case_names(text.replace("data-x=", "id=", 1))

    def test_void_policy_differences(self):
        pair = sorted(HTML4_EMPTY | HTML_2011_VOID)
        modern = sorted(HTML_2011_VOID - {"keygen", "command", "param"})
        earlier = sorted(set(modern) | {"param"})
        selfclose = sorted(set(pair) | {"bgsound"})
        self.assertEqual(void_names("<dt><dfn>Void elements</dfn></dt><dd><code>br</code></dd>"), ["br"])
        self.assertEqual(compare_void(earlier, modern, pair, selfclose, selfclose)["pair_extra_vs_2025"],
                         ["basefont", "command", "frame", "isindex", "keygen", "param"])
        with self.assertRaisesRegex(ValueError, "Self-closing policy"):
            compare_void(earlier, modern, pair, selfclose, pair)

    def test_obsolete_order_is_not_just_set(self):
        names = ["n" + str(i) for i in range(28)]
        compare_obsolete(names, names + ["param"], names)
        with self.assertRaisesRegex(ValueError, "Historical obsolete order"):
            compare_obsolete(list(reversed(names)), names + ["param"], names)
