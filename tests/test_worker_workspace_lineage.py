"""Bounded workspace research controls and non-package attribution."""
import json
import shutil
import unittest

from scripts.audit_supply_chain import source_inventory, sbom, scan_queries
from scripts.research_worker_workspace import REGISTER, equal_methods, verify_projection, published_minified_data


class WorkspaceLineageTests(unittest.TestCase):
    def test_method_relation_and_tamper(self):
        old = "class Old {\n    getValue() { return this.value; }\n}"
        new = "class New {\n    getValue() {\n        return this.value;\n    }\n}"
        self.assertEqual(equal_methods(old, new, new, ["getValue"]), 1)
        with self.assertRaisesRegex(ValueError, "Historical method drift"):
            equal_methods(old, new, new.replace("this.value", "this.other"), ["getValue"])

    @unittest.skipUnless(shutil.which("node"), "Node required for exact locale ordering")
    def test_css_projection_and_nested_field_drift(self):
        data = {"version": 1.1, "properties": [{"name": "z", "description": "prose"},
                {"name": "a", "status": "obsolete", "relevance": 1}],
                "atDirectives": [{"name": "@media", "descriptors": ["x"]}],
                "pseudoClasses": [{"name": ":a"}], "pseudoElements": []}
        projected = {"version": 1.1, "properties": [{"name": "a", "status": "obsolete"},
                     {"name": "z"}], "atDirectives": [{"name": "@media"}],
                     "pseudoClasses": [], "pseudoElements": []}
        self.assertEqual(verify_projection(data, data, data, projected, projected, projected)["obsolete"], 1)
        bad = {**projected, "pseudoClasses": [{"name": ":a"}]}
        with self.assertRaisesRegex(ValueError, "Ordered CSS projection drift"):
            verify_projection(data, data, data, projected, projected, bad)
        with self.assertRaisesRegex(ValueError, "Full CSS source object drift"):
            verify_projection(data, {**data, "version": 2}, data, projected, projected, projected)
        raw = '{version:1.1,properties:[{name:"a"}],atDirectives:[],pseudoClasses:[],pseudoElements:[]}'
        out, _ = published_minified_data(raw, ['{version:1.1,properties:[{name:"a"}',
                                               'pseudoClasses:[],pseudoElements:[]}'])
        self.assertEqual(out["properties"], [{"name": "a"}])

    def test_live_scoped_records(self):
        register = json.loads(REGISTER.read_text("utf-8"))
        inv, vendor = source_inventory()
        actual = {c["id"]: c for c in inv["embedded"]["components"]}
        components = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        queries = scan_queries(inv, [])
        self.assertEqual(len(register["records"]), 4)
        for expected in register["records"]:
            record = actual[expected["id"]]
            self.assertEqual((record["status"], record["license"], record["ecosystem"], record["version"]),
                             ("partial", expected["license"], None, None))
            self.assertEqual(record["notices"], [expected["notice"]])
            self.assertEqual({l["file"] for l in record["locations"]},
                             {"vendor/ace/worker-" + n + ".js" for n in expected["carriers"]})
            comp = components["embedded:" + record["id"]]
            self.assertEqual(comp["licenses"], [{"expression": expected["license"]}])
            self.assertNotIn("version", comp)
            self.assertNotIn("purl", comp)
            self.assertFalse(any(q["package"]["name"] == record["name"] for q in queries))
        self.assertFalse(any(q["package"]["name"] == "@vscode/web-custom-data" for q in queries))
