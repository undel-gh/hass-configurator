"""Priority remediation proposals are bounded and non-authorizing."""
import base64
import copy
import json
import os
from scripts.ambiance_texture_overlay import historical_ambiance
import unittest

from scripts.research_priority_remediation import (
    REGISTER, METHODS, read_pinned, check_decisions, texture_candidate,
    exide_candidate, dark_candidates,
)


class PriorityRemediationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.register = json.loads(REGISTER.read_text("utf-8"))
        cls.data = read_pinned(cls.register)

    def test_decisions_not_authorized(self):
        check_decisions(self.register)
        bad = copy.deepcopy(self.register)
        bad["decisions"][0]["maintainer_decision"] = "approved"
        with self.assertRaisesRegex(ValueError, "decision authorization drift"):
            check_decisions(bad)

    def test_source_pin_drift(self):
        bad = copy.deepcopy(self.register)
        bad["source_pins"]["hass_configurator/dev.html"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "source pin drift"):
            read_pinned(bad)

    def test_parent_register_priority_coverage_and_no_authorization(self):
        path = "docs/ace-residual-rights-assessment.json"
        parent = json.loads(self.data[path])
        self.assertEqual({row["id"] for row in parent["tasks"] if row["priority"] == "A"},
                         {row["id"] for row in self.register["decisions"]}
                         | set(self.register["remaining_A_tasks"]))
        self.assertEqual((parent["clearance"], parent["merge"]), ("not-granted", "hold"))
        self.assertIs(parent["runtime_change_authorized"], False)
        self.assertIs(parent["outreach_authorized"], False)
        self.assertTrue(all(row["decision"] == "pending-maintainer"
                            and row["clearance"] == "not-granted"
                            and row["runtime_change_authorized"] is False
                            and row["outreach_authorized"] is False
                            for row in parent["tasks"]))
        bad = copy.deepcopy(self.register)
        bad["source_pins"][path] = "4d18c4dc903cbab4ca2268989cdd0e16e3894929"
        with self.assertRaisesRegex(ValueError, "source pin drift: docs/ace-residual-rights-assessment.json"):
            read_pinned(bad)

    def original_texture_carrier(self):
        archive = os.environ.get("HC_ACE_UPSTREAM_ARCHIVE")
        if not archive:
            self.skipTest("Set HC_ACE_UPSTREAM_ARCHIVE to pinned historical archive")
        return historical_ambiance(archive)

    def test_texture_exact_declaration_and_guides(self):
        raw = self.original_texture_carrier()
        candidate, row = texture_candidate(raw)
        self.assertEqual(row["texture_bytes"], 17742)
        self.assertEqual(len(row["other_png_sha256"]), 2)
        self.assertIn(b"background-image: none;", candidate)
        self.assertLess(len(candidate), len(raw))
        with self.assertRaisesRegex(ValueError, "image census drift"):
            texture_candidate(candidate)
        with self.assertRaisesRegex(ValueError, "declaration boundary drift"):
            texture_candidate(raw.replace(b"background-image: url(", b"background: url(", 1))

    def test_texture_duplicate_or_wrong_identity_rejected(self):
        raw = self.original_texture_carrier()
        with self.assertRaisesRegex(ValueError, "identity drift"):
            texture_candidate(raw, "0" * 64)
        with self.assertRaisesRegex(ValueError, "image census drift"):
            texture_candidate(raw + b"data:image/png;base64," + base64.b64encode(b"extra"))

    def test_exide_same_span_and_preserved_worker(self):
        spans = []
        for name in ("mode-xquery.js", "mode-jsoniq.js"):
            raw = self.data["hass_configurator/vendor/ace/" + name]
            candidate, span = exide_candidate(raw)
            spans.append(span)
            self.assertEqual(len(span), 738)
            self.assertEqual(len(raw) - len(candidate), 738)
            self.assertEqual(candidate.count(b"this.createWorker=function("), 1)
            for method in METHODS:
                self.assertNotIn(b"this." + method + b"=function(", candidate)
            with self.assertRaisesRegex(ValueError, "marker census drift"):
                exide_candidate(candidate)
        self.assertEqual(spans[0], spans[1])

    def test_exide_partial_or_duplicate_span_rejected(self):
        raw = self.data["hass_configurator/vendor/ace/mode-xquery.js"]
        with self.assertRaisesRegex(ValueError, "span boundary drift"):
            exide_candidate(raw.replace(b"this.checkOutdent=function(", b"this.checkOutdent=function( ", 1))
        with self.assertRaisesRegex(ValueError, "assignment census drift"):
            exide_candidate(raw + b"this.checkOutdent=function(")

    def test_dark_candidates_distinguish_retained_from_selectable(self):
        dev = self.data["hass_configurator/dev.html"]
        rows = dark_candidates(self.data, dev)
        self.assertEqual({r["id"]: r["selector_present"] for r in rows},
                         {"dracula": False, "one_dark": False,
                          "nord_dark": False, "tomorrow_night": True})
        self.assertTrue(all(r["retained"] and r["clearance"] == "not-granted" for r in rows))
        with self.assertRaisesRegex(ValueError, "selector drift: dracula"):
            dark_candidates(self.data, dev + b'<option value="ace/theme/dracula">')
        with self.assertRaisesRegex(ValueError, "selector drift: tomorrow_night"):
            dark_candidates(self.data, dev.replace(b'value="ace/theme/tomorrow_night"', b''))
        bad = dict(self.data)
        name = "hass_configurator/vendor/ace/theme-dracula.js"
        bad[name] = bad[name].replace(b"isDark=!0", b"isDark=!1")
        with self.assertRaisesRegex(ValueError, "module drift: dracula"):
            dark_candidates(bad, dev)
