"""Fail-closed lexical XML/HTML standards comparisons."""
import unittest
from unittest.mock import patch

from scripts import research_xml_html as audit


class XmlHtmlResearchTests(unittest.TestCase):
    def test_static_map(self):
        for text in ('var attributeMap = {"a":{"href":1,"target":{"_blank":1}}};',
                     'x={a:{href:1,target:{_blank:1}}},y=1;'):
            self.assertEqual(audit.attribute_map(text),
                             {"a": {"href": 1, "target": {"_blank": 1}}})
        for bad in ('x={a:{href:run()}}', 'x={a:{href:1,href:2}}',
                    'x={a:{href:1,target:{get:run()}}}', 'x={a:{href:1,...y}}'):
            with self.assertRaises(ValueError):
                audit.attribute_map(bad)

    def test_entity_normalization_and_dtd(self):
        self.assertEqual(audit.entity_names("var a=['&Aacute;', '&amp;'];"),
                         ["Aacute", "amp"])
        self.assertEqual(audit.entity_names('var a=["Aacute;","amp;"];'),
                         ["Aacute", "amp"])
        with self.assertRaises(ValueError):
            audit.entity_names('var a=["Aacute;","Aacute;"];')
        self.assertEqual(audit.dtd_names(b'<!ENTITY amp CDATA "&#38;">\n'
                                        b'<!ENTITY % external SYSTEM "http://example.invalid/">\n'
                                        b'<!ENTITY Aacute CDATA "&#193;">'),
                         ["amp", "Aacute"])
        with self.assertRaises(ValueError):
            audit.string_array('x=["area", run()]', "area")

    def test_xml_comparison(self):
        source = r'var tagRegex = "[_:a-zA-Z\xc0-\uffff][-_:.a-zA-Z0-9\xc0-\uffff]*";'
        mini = r'var t="[_:a-zA-Z\u00c0-\uffff][-_:.a-zA-Z0-9\u00c0-\uffff]*";'
        self.assertEqual(audit.xml_regex(source), audit.xml_regex(mini))
        report = audit.xml_comparison(audit.xml_regex(source))
        self.assertEqual(report["NameStartChar"]["ace_only"], 11396)
        self.assertEqual(report["NameChar"]["w3c_only_points"], ["U+00B7"])

    def test_pin_and_module_duplicate(self):
        raw = b"fixture"
        with patch.dict(audit.PINS, {"fixture": ("owner/repo", "1"*40, "x", audit.git_blob(raw))}):
            self.assertEqual(audit.pinned("fixture", lambda url: raw), raw)
            with self.assertRaises(ValueError):
                audit.pinned("fixture", lambda url: raw + b"x")
        module = b'ace.define("ace/mode/html",[],function(){});'
        self.assertIn(audit.HTML_MODULE, audit.modules(module))
        with self.assertRaises(ValueError):
            audit.modules(module + module)
