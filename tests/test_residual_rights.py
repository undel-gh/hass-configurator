"""R5.9 planning register must not silently lose scope or authorize remediation."""
import copy
import json
import unittest

from scripts.verify_residual_rights import REGISTER, read_sources, verify


class ResidualRightsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.register = json.loads(REGISTER.read_text("utf-8"))
        cls.sources = read_sources(cls.register)

    def test_live_register(self):
        self.assertEqual(verify(self.register, self.sources), self.register["counts"])

    def test_missing_or_duplicate_catalog_row(self):
        for duplicate in (True, False):
            bad = copy.deepcopy(self.register)
            rows = bad["catalogs"]["grammars"]
            if duplicate:
                rows.append(rows[0])
            else:
                rows.pop()
            with self.assertRaisesRegex(ValueError, "catalog coverage drift"):
                verify(bad, self.sources)

    def test_no_silent_authorization(self):
        for key in ("outreach_authorized", "runtime_change_authorized"):
            bad = copy.deepcopy(self.register)
            bad["tasks"][0][key] = True
            with self.assertRaisesRegex(ValueError, "task authorization"):
                verify(bad, self.sources)
        bad = copy.deepcopy(self.register)
        bad["clearance"] = "granted"
        with self.assertRaisesRegex(ValueError, "authorization boundary"):
            verify(bad, self.sources)

    def test_exclusion_and_focused_scope_drift(self):
        bad = copy.deepcopy(self.register)
        next(r for r in bad["catalogs"]["themes"] if r["distribution"] == "excluded")["task"] = "theme-scoped"
        with self.assertRaisesRegex(ValueError, "excluded component restoration"):
            verify(bad, self.sources)
        bad = copy.deepcopy(self.register)
        bad["catalogs"]["htmlhint"][0]["focused"] = not bad["catalogs"]["htmlhint"][0]["focused"]
        with self.assertRaisesRegex(ValueError, "focused scope drift"):
            verify(bad, self.sources)

    def test_contact_and_source_pin_drift(self):
        bad = copy.deepcopy(self.register)
        bad["theme_contact_register"][0]["authorization"] = "sent"
        with self.assertRaisesRegex(ValueError, "contact or authorization drift"):
            verify(bad, self.sources)
        bad = copy.deepcopy(self.register)
        bad["source_pins"]["themes"]["git_blob"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "source pin drift"):
            read_sources(bad)
