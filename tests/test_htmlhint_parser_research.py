"""Negative controls for bounded HTMLHint parser evidence."""
import copy
import json
import unittest

from scripts.research_htmlhint_parser import (
    NAMES, PREFIX, PARSER, REGISTER, expressions, verify_carrier, verify_census,
)


class HTMLHintParserResearchTests(unittest.TestCase):
    def test_expression_boundaries(self):
        text = "const regTag = /a/g;\nconst regAttr =\n // comment\n /b/g\nconst regLine = /c/g\n"
        self.assertEqual(expressions(text), dict(zip(NAMES, ("/a/g", "/b/g", "/c/g"))))
        with self.assertRaisesRegex(ValueError, "duplicate parser expression"):
            expressions(text + "\nregTag = /d/g\n")
        with self.assertRaisesRegex(ValueError, "parser expression"):
            expressions(text.replace("regAttr", "other"))

    def test_carrier_scope(self):
        regexes = dict(zip(NAMES, ("/a/g", "/b/g", "/c/g")))
        start = "../../node_modules/htmlhint/dist/core/htmlparser.js"
        end = "../../node_modules/htmlhint/dist/core/reporter.js"
        good = start + '/a/g,/b/g,/c/g,indexOf("text/ng-template")' + end
        verify_carrier(good, regexes)
        with self.assertRaisesRegex(ValueError, "expression drift"):
            verify_carrier(good.replace("/a/g", "") + "/a/g", regexes)
        with self.assertRaisesRegex(ValueError, "boundary drift"):
            verify_carrier(good + start, regexes)
        with self.assertRaisesRegex(ValueError, "Angular template witness"):
            verify_carrier(good.replace("text/ng-template", "other"), regexes)

    def test_archive_census_and_scope(self):
        register = json.loads(REGISTER.read_text("utf-8"))
        archive = {PREFIX + "rules/" + n + ".js": {"archive_member_verified": True}
                   for n in register["all_rules"]}
        archive.update({p: {"archive_member_verified": True} for p in
                        (PREFIX + "rules/index.js", PREFIX + "core.js", PARSER, PREFIX + "reporter.js")})
        verify_census(register, archive)
        bad = copy.deepcopy(register)
        bad["other_rules"][0] = bad["reviewed_rules"][0]
        with self.assertRaisesRegex(ValueError, "rule disposition census drift"):
            verify_census(bad, archive)
        archive[PARSER]["archive_member_verified"] = False
        with self.assertRaisesRegex(ValueError, "archive member closure drift"):
            verify_census(register, archive)
