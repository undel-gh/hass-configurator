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

    def test_duplicate_selector_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate pinned selector"):
            blocks(".ace-dracula {color:red} .ace-dracula {color:blue}",
                   ".ace-dracula")


if __name__ == "__main__":
    unittest.main()
