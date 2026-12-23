import unittest

from scripts.research_dracula_monokai_lineage import blocks


class DraculaLineageTests(unittest.TestCase):
    def test_strict_selector_identity_and_data_uri(self):
        css = """
ace-dracula .ace_gutter { color: #FFFFFF }
.ace-dracula { color: #F8F8F2 }
.ace-dracula.ace_multiselect { color: #FFFFFF }
.ace-dracula .ace_multiselect { color: #000000 }
.ace-dracula .ace_indent-guide {
  background: url(data:image/png;base64,AbC) right repeat-y;
}
"""
        result = blocks(css, ".ace-dracula")
        self.assertEqual(set(result), {"", ".ace_multiselect",
                                       " .ace_multiselect", " .ace_indent-guide"})
        self.assertEqual(dict(result[""])["color"], "#f8f8f2")
        self.assertEqual(dict(result[" .ace_indent-guide"])["background"],
                         "url(data:image/png;base64,AbC) right repeat-y")
        self.assertNotEqual(result[".ace_multiselect"], result[" .ace_multiselect"])

    def test_pinned_tomorrow_repeat_order(self):
        css = """
.ace-tomorrow-night .ace_support.ace_type {color:#B294BB}
.ace-tomorrow-night .ace_variable {color:#81A2BE}
.ace-tomorrow-night .ace_support.ace_type {color:#F0C674}
.ace-tomorrow-night .ace_variable {color:#CC6666}
"""
        result = blocks(css, ".ace-tomorrow-night")
        self.assertEqual(dict(result[" .ace_support.ace_type"])["color"], "#f0c674")
        self.assertEqual(dict(result[" .ace_variable"])["color"], "#cc6666")
        with self.assertRaisesRegex(ValueError, "duplicate pinned selector"):
            blocks(css.replace("#CC6666", "#000000"), ".ace-tomorrow-night")
        with self.assertRaisesRegex(ValueError, "duplicate pinned selector"):
            blocks(css + ".ace-tomorrow-night .ace_variable {color:#CC6666}",
                   ".ace-tomorrow-night")
        with self.assertRaisesRegex(ValueError, "expected Tomorrow Night"):
            blocks(css.split(".ace-tomorrow-night .ace_support.ace_type {color:#F0C674}")[0],
                   ".ace-tomorrow-night")

    def test_duplicate_selector_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate pinned selector"):
            blocks(".ace-dracula {color:red} .ace-dracula {color:blue}",
                   ".ace-dracula")


if __name__ == "__main__":
    unittest.main()
