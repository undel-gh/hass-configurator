"""Retained-worker reconciliation: live inventory, BOM and negative controls."""
import copy
import unittest

from scripts.audit_supply_chain import source_inventory, sbom, scan_queries
from scripts.reconcile_retained_workers import (
    REGISTER, load, verify_inventory, verify_native,
)


class RetainedWorkerReconciliationTests(unittest.TestCase):
    def test_live_worker_inventory_and_bom(self):
        matrix = load(REGISTER)
        inv, vendor = source_inventory()
        verify_inventory(matrix, inv["embedded"], vendor)
        components = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        queries = scan_queries(inv, [])
        for record in matrix["records"]:
            ref = "embedded:" + record["id"]
            if record["kind"] == "review":
                self.assertNotIn(ref, components)
                self.assertIsNone(record["version"])
                self.assertIsNone(record["ecosystem"])
                continue
            comp = components[ref]
            if record["status"] == "partial":
                self.assertIn(record["id"], {"ace-worker-eslint-rule-adaptations",
                    "ace-worker-document-bootstrap-source", "ace-worker-min-textdocument-source",
                    "ace-worker-css-data-manager-source", "ace-worker-css-web-data-source",
                    "ace-worker-css-mdn-data-source", "ace-worker-css-bcd-data-source",
                    "ace-worker-html-whatwg-obsolete-source", "ace-worker-html-code-guide-order-source"})
                self.assertEqual(comp["licenses"], [{"expression": record["license"]}])
                self.assertIsNone(record["version"])
                self.assertIsNone(record["ecosystem"])
                self.assertNotIn("version", comp)
                self.assertNotIn("purl", comp)
                self.assertFalse(any(q["package"]["name"] == record["name"] for q in queries))
                continue
            self.assertEqual(record["status"], "identified")
            self.assertEqual(comp["version"], record["version"])
            self.assertEqual(comp["licenses"], [{"expression": record["license"]}])
            self.assertIn("purl", comp)
            self.assertIn({"package": {"ecosystem": "npm", "name": record["name"]},
                           "version": record["version"]}, queries)
        self.assertEqual(len(matrix["records"]), 27)
        self.assertEqual(len(matrix["notice_sha256"]), 29)
        self.assertEqual(len(matrix["archives"]), 16)
        self.assertEqual(len({a["record_id"] for a in matrix["archives"].values()}), 15)
        self.assertEqual(len(matrix["build_only_paths"]), 15)
        self.assertEqual(sum(r["input_occurrences"] or 0 for r in matrix["workers"]), 231)
        self.assertEqual(sum(r["archive_verified_input_occurrences"] or 0 for r in matrix["workers"]), 205)

    def test_htmlhint_scoped_authority_boundary(self):
        inv, vendor = source_inventory()
        rows = {r["id"]: r for r in inv["embedded"]["components"]}
        bom = sbom(inv, vendor)
        components = {r["bom-ref"]: r for r in bom["components"]}
        queries = scan_queries(inv, [])
        expected = {
            "ace-worker-html-json-js-unsafe-class-review": ("review", None, "third_party/licenses/embedded/json-js-2010-public-domain-reference.txt"),
            "ace-worker-html-whatwg-obsolete-source": ("library", "BSD-3-Clause", "third_party/licenses/embedded/whatwg-html-2021-license.txt"),
            "ace-worker-html-code-guide-order-source": ("library", "MIT", "third_party/licenses/embedded/mark-otto-code-guide-mit.txt"),
        }
        for cid, (kind, license_id, notice) in expected.items():
            row = rows[cid]
            self.assertEqual((row["kind"], row["license"], row["status"],
                              row["ecosystem"], row["version"]),
                             (kind, license_id, "partial", None, None))
            self.assertEqual(row["notices"], [notice])
            self.assertEqual({l["file"] for l in row["locations"]},
                             {"vendor/ace/worker-html.js"})
            self.assertFalse(any(q["package"]["name"] == row["name"] for q in queries))
            ref = "embedded:" + cid
            if kind == "review":
                self.assertNotIn(ref, components)
            else:
                self.assertEqual(components[ref]["licenses"], [{"expression": license_id}])
                self.assertNotIn("version", components[ref])
                self.assertNotIn("purl", components[ref])
        self.assertEqual(rows["ace-htmlhint"]["license"], "MIT")
        self.assertEqual(rows["ace-htmlhint"]["version"], "1.9.2")
        self.assertIn("third_party/licenses/embedded/htmlhint-2013-root-mit.txt", rows["ace-htmlhint"]["notices"])
        self.assertIn("third_party/licenses/embedded/htmlhint-2013-parser-header.txt", rows["ace-htmlhint"]["notices"])

    def test_inventory_rejects_clearance_and_notice_drift(self):
        original = load(REGISTER)
        inv, vendor = source_inventory()
        for field, value in (("clearance", "granted"), ("sha256", "0" * 64)):
            bad = copy.deepcopy(original)
            bad["workers"][0][field] = value
            with self.assertRaisesRegex(ValueError, "Worker file/record/clearance drift"):
                verify_inventory(bad, inv["embedded"], vendor)
        bad = copy.deepcopy(original)
        bad["notice_sha256"][next(iter(bad["notice_sha256"]))] = "0" * 64
        with self.assertRaisesRegex(ValueError, "Worker notice bytes drift"):
            verify_inventory(bad, inv["embedded"], vendor)

    def test_native_report_boundary(self):
        matrix = load(REGISTER)
        row = next(r for r in matrix["workers"] if r["file"].endswith("/worker-base.js"))
        report = {
            "source_checkout": matrix["baseline"],
            "status": "native-source-mapped-payload-review-open",
            "ace_source_commit": matrix["ace_source_commit"],
            "native": {"bootstrap_exact_prefix": True, "all_source_relations_match": True,
                       "exact_module_closure": True,
                       "bootstrap_sha256": matrix["native_bootstrap_sha256"],
                       "top_level_modules": matrix["native_modules"],
                       "modules": [{"ast_equal": True} for _ in range(9)]},
            "assets": [{"file": "worker-base.js", "distribution": "retained",
                        "distribution_relation": "exact", "shipped_minified_sha256": row["sha256"],
                        "upstream_minified_sha256": row["sha256"],
                        "published_unminified_sha256": row["published_unminified_sha256"]}],
        }
        verify_native(matrix, report, matrix["baseline"])
        with self.assertRaisesRegex(ValueError, "checkout/status drift"):
            verify_native(matrix, report, "0" * 40)
        report["native"]["modules"][0]["ast_equal"] = False
        with self.assertRaisesRegex(ValueError, "source closure drift"):
            verify_native(matrix, report, matrix["baseline"])
