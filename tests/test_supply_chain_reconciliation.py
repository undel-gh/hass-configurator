"""NOTICE and SBOM projection checks; no network or new rights claims."""
import copy
import unittest

from scripts.audit_supply_chain import PACKAGE, source_inventory, sbom, scan_queries, read_lock
from scripts.reconcile_supply_chain import (
    BEGIN, END, NOTICE_PATH, render_notice_index, unique_properties, verify_metadata,
    verify_notice_index,
)


class SupplyChainReconciliationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv, cls.vendor = source_inventory()
        cls.bom = sbom(cls.inv, cls.vendor)
        cls.queries = scan_queries(cls.inv, [])
        cls.lock = read_lock()

    def verify(self, bom=None, queries=None):
        return verify_metadata(self.inv, self.vendor, self.bom if bom is None else bom,
                               self.queries if queries is None else queries, self.lock)

    def test_exact_pair_deduplication_preserves_order_and_values(self):
        a = {"name": "hc:notice", "value": "a"}
        b = {"name": "hc:notice", "value": "b"}
        c = {"name": "other", "value": "a"}
        original = [a, b, a, c, b]
        self.assertEqual(unique_properties(original), [a, b, c])
        self.assertEqual(original, [a, b, a, c, b])

    def test_live_notice_index_and_metadata(self):
        text = (PACKAGE / NOTICE_PATH).read_text("utf-8")
        verify_notice_index(text, self.inv, self.inv["embedded"])
        report = self.verify()
        self.assertEqual(report["clearance"], "not-granted")
        self.assertEqual(report["duplicate_property_pairs"], 0)
        self.assertEqual(report["components"], len(self.bom["components"]))
        self.assertEqual(self.bom, sbom(self.inv, self.vendor))
        self.assertTrue(report["review_only_notice_paths"])

    def test_notice_index_rejects_missing_row_or_duplicate_boundary(self):
        block = render_notice_index(self.inv, self.inv["embedded"])
        text = "Historical notes.\n\n" + block
        verify_notice_index(text, self.inv, self.inv["embedded"])
        with self.assertRaisesRegex(ValueError, "index drift"):
            verify_notice_index(text.replace("| " + chr(96) + "ace-htmlhint" + chr(96) + " |", "| missing |", 1),
                                self.inv, self.inv["embedded"])
        for bad in (text + END + "\n", text.replace(BEGIN, "")):
            with self.assertRaisesRegex(ValueError, "boundary drift"):
                verify_notice_index(bad, self.inv, self.inv["embedded"])

    def test_projection_rejects_duplicate_and_missing_notice(self):
        for duplicate in (True, False):
            bad = copy.deepcopy(self.bom)
            html = next(c for c in bad["components"] if c["bom-ref"] == "embedded:ace-htmlhint")
            p = next(p for p in html["properties"] if p["name"] == "hc:notice")
            if duplicate:
                html["properties"].append(p)
            else:
                html["properties"].remove(p)
            with self.assertRaisesRegex(ValueError, "Duplicate SBOM property pair|notice projection drift"):
                self.verify(bom=bad)

    def test_projection_rejects_fake_package_review_and_dangling_edge(self):
        bad = copy.deepcopy(self.bom)
        row = next(c for c in bad["components"] if c["bom-ref"] == "embedded:ace-worker-html-code-guide-order-source")
        row["purl"] = "pkg:npm/fake@1.0"
        with self.assertRaisesRegex(ValueError, "package identity drift"):
            self.verify(bom=bad)
        bad = copy.deepcopy(self.bom)
        bad["components"].append({"bom-ref": "embedded:ace-worker-html-json-js-unsafe-class-review"})
        with self.assertRaisesRegex(ValueError, "component identity drift"):
            self.verify(bom=bad)
        bad = copy.deepcopy(self.bom)
        bad["dependencies"][0]["dependsOn"].append("missing")
        with self.assertRaisesRegex(ValueError, "dependency/containment projection drift"):
            self.verify(bom=bad)

    def test_projection_rejects_missing_evidence_and_osv_identity(self):
        bad = copy.deepcopy(self.bom)
        row = next(c for c in bad["components"] if c["bom-ref"] == "embedded:ace-htmlhint")
        row["properties"].remove(next(p for p in row["properties"] if p["name"].startswith("hc:source:git-blob:")))
        with self.assertRaisesRegex(ValueError, "embedded property projection drift"):
            self.verify(bom=bad)
        with self.assertRaisesRegex(ValueError, "OSV query identity drift"):
            self.verify(queries=self.queries[:-1])
