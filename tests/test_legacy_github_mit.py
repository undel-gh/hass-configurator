import unittest

from scripts.research_legacy_github_mit import blocks, value


class LegacyGithubMitTests(unittest.TestCase):
    def test_hex_and_selector_normalization(self):
        old = ".highlight .c {color: #999988; font-style: italic}"
        new = "#template .highlight .c {font-style: italic; color: #998}"
        self.assertEqual(blocks(old, ".highlight"), blocks(new, "#template .highlight"))
        self.assertEqual(value("#800080"), "#800080")
        self.assertEqual(value("#880088"), "#808")
        self.assertEqual(value("teal"), "#008080")
        self.assertEqual(value("url(data:image/png;base64,AbC)"), "url(data:image/png;base64,AbC)")
        self.assertEqual(blocks(".ace-github.ace_focus {color:red} .ace-github .ace_focus {color:blue}",
                                ".ace-github").keys(), {".ace_focus", " .ace_focus"})

    def test_duplicate_rules_and_properties_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate selector"):
            blocks(".highlight .c {color:red} .highlight .c {color:blue}", ".highlight")
        with self.assertRaisesRegex(ValueError, "duplicate property"):
            blocks(".highlight .c {color:red;color:blue}", ".highlight")


if __name__ == "__main__":
    unittest.main()
