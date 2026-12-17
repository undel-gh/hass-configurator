"""Bounded comparisons and live scoped attribution controls."""
import json
import unittest
from scripts.research_eslint_rules import REGISTER, compare_function, extract_function, sha, PACKAGE
from scripts.audit_supply_chain import source_inventory, sbom, scan_queries


class EslintRuleResearchTests(unittest.TestCase):
    def test_exact_and_reject_body_drift(self):
        upstream = "    function isReadRef(ref) {\n        return ref.isRead();\n    }\n"
        local = "export function isReadRef(ref) {\n    // annotation\n    return ref.isRead();\n}\n"
        self.assertEqual(compare_function("isReadRef", "exact", upstream, upstream,
                         local, local, upstream)["relation"], "exact")
        with self.assertRaisesRegex(ValueError, "Historical function relation drift"):
            compare_function("isReadRef", "exact", upstream, upstream, local,
                             local.replace("isRead()", "isWrite()"), upstream)
        with self.assertRaisesRegex(ValueError, "Published function relation drift"):
            compare_function("isReadRef", "exact", upstream, upstream, local, local,
                             upstream.replace("isRead()", "isWrite()"))
        with self.assertRaisesRegex(ValueError, "Missing or duplicate function"):
            extract_function(local + local, "isReadRef")

    def test_explicit_transform_only(self):
        raw = "function isInside(inner, outer) {\n    return (inner.range[0] >= outer.range[0] && inner.range[1] <= outer.range[1]);\n}"
        plain = raw.replace("return (", "return ").replace(");", ";")
        self.assertEqual(compare_function("isInside", "return-parentheses-removal",
                         raw, raw, raw, raw, plain)["relation"], "return-parentheses-removal")
        with self.assertRaisesRegex(ValueError, "Unexpected transformation"):
            compare_function("isInside", "exact", raw, raw, raw, raw, plain)
        with self.assertRaisesRegex(ValueError, "Published function relation drift"):
            compare_function("isInside", "return-parentheses-removal", raw, raw, raw, raw,
                             plain.replace("<=", "<"))

    def test_live_scoped_record_and_notice(self):
        register = json.loads(REGISTER.read_text("utf-8"))
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"] if c["id"] == register["record_id"])
        self.assertEqual((record["status"], record["license"], record["ecosystem"], record["version"]),
                         ("partial", "MIT", None, None))
        raw = (PACKAGE / register["carrier"]).read_bytes()
        self.assertEqual(sha(raw), register["minified_sha256"])
        self.assertEqual(sha((PACKAGE / register["notice"]).read_bytes()), register["notice_sha256"])
        markers = {r["minified_marker"] for r in register["mapping"]} | {register["constant_marker"]}
        self.assertEqual(len(markers), 15)
        self.assertEqual({(l["file"], l["marker"]) for l in record["locations"]},
                         {(register["carrier"], m) for m in markers})
        for marker in markers:
            self.assertEqual(raw.count(marker.encode()), 1)
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:" + record["id"])
        self.assertEqual(component["licenses"], [{"expression": "MIT"}])
        self.assertNotIn("version", component)
        self.assertNotIn("purl", component)
        self.assertFalse(any(q["package"]["name"] in {record["name"], "eslint"}
                             for q in scan_queries(inv, [])))
