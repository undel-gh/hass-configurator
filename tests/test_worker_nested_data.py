"""Negative controls for inert nested CSS archive replay."""
import io
import tarfile
import unittest

from scripts.research_worker_nested_data import members, replay, sri, status_of


class NestedDataTests(unittest.TestCase):
    def test_archive_integrity_and_duplicate(self):
        def archive(duplicate=False):
            out = io.BytesIO()
            with tarfile.open(fileobj=out, mode="w:gz") as tar:
                for _ in range(2 if duplicate else 1):
                    info = tarfile.TarInfo("package/LICENSE")
                    info.size = 3
                    tar.addfile(info, io.BytesIO(b"CC0"))
            return out.getvalue()
        raw = archive()
        self.assertEqual(members(raw, sri(raw), ["LICENSE"]), {"LICENSE": b"CC0"})
        with self.assertRaisesRegex(ValueError, "integrity"):
            members(raw, "sha512-invalid", ["LICENSE"])
        with self.assertRaisesRegex(ValueError, "Missing"):
            members(raw, sri(raw), ["data.json"])
        raw = archive(True)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            members(raw, sri(raw), ["LICENSE"])

    def test_status_precedence(self):
        compat = {"__compat": {"status": {"experimental": True,
                                           "deprecated": True, "standard_track": True}}}
        self.assertIsNone(status_of({"status": "standard"}, compat))
        self.assertEqual(status_of({"status": "nonstandard"}, compat), "experimental")
        compat["__compat"]["status"]["experimental"] = False
        self.assertEqual(status_of({"status": "experimental"}, compat), "obsolete")
        compat["__compat"]["status"]["deprecated"] = False
        self.assertIsNone(status_of({"status": "experimental"}, compat))

    def test_replay_collision_and_literal_at_rule_lookup(self):
        props = {"a": {"status": "standard"}}
        rules = {"@font-face": {"descriptors": {"a": {"status": "obsolete"}}}}
        bcd = {"css": {"properties": {}, "at-rules": {"font-face": {
            "a": {"__compat": {"status": {"experimental": True,
                   "deprecated": False, "standard_track": True}}}}}}}
        schema = {"css": {"properties": {"entry": []}, "atDirectives": {"entry": []}}}
        out = {"properties": [{"name": "a", "status": "obsolete"}],
               "atDirectives": [{"name": "@font-face"}]}
        self.assertEqual(replay(props, rules, bcd, schema, out)["collisions"],
                         [["@font-face", "a"]])
        out["properties"][0]["status"] = "experimental"
        with self.assertRaisesRegex(ValueError, "status drift"):
            replay(props, rules, bcd, schema, out)
        out["properties"][0]["name"] = "b"
        with self.assertRaisesRegex(ValueError, "name drift"):
            replay(props, rules, bcd, schema, out)

    def test_schema_missing_browsers_and_explicit_none(self):
        # The pinned Microsoft schema has shape-rendering without browsers.
        schema = {"css": {"properties": {"entry": [
            {"$": {"name": "shape-rendering"}},
            {"$": {"name": "hidden", "browsers": "none"}},
            {"$": {"name": "visible", "browsers": "all"}},
        ]}, "atDirectives": {"entry": []}}}
        out = {"properties": [{"name": "shape-rendering"}, {"name": "visible"}],
               "atDirectives": []}
        bcd = {"css": {"properties": {}, "at-rules": {}}}
        self.assertEqual(replay({}, {}, bcd, schema, out)["schema_only"], 2)
        out["properties"].append({"name": "hidden"})
        with self.assertRaisesRegex(ValueError, "Property name drift"):
            replay({}, {}, bcd, schema, out)

    def test_scoped_cc0_records(self):
        from scripts.audit_supply_chain import source_inventory, sbom, scan_queries
        inv, vendor = source_inventory()
        rows = {r["id"]: r for r in inv["embedded"]["components"]}
        components = {r["bom-ref"]: r for r in sbom(inv, vendor)["components"]}
        queries = scan_queries(inv, [])
        for cid in ("ace-worker-css-mdn-data-source", "ace-worker-css-bcd-data-source"):
            row = rows[cid]
            self.assertEqual((row["status"], row["license"], row["ecosystem"], row["version"]),
                             ("partial", "CC0-1.0", None, None))
            self.assertEqual(row["notices"], ["third_party/licenses/embedded/mdn-data-bcd-cc0.txt"])
            self.assertEqual({l["file"] for l in row["locations"]}, {"vendor/ace/worker-css.js"})
            component = components["embedded:" + cid]
            self.assertEqual(component["licenses"], [{"expression": "CC0-1.0"}])
            self.assertNotIn("version", component)
            self.assertNotIn("purl", component)
            self.assertFalse(any(q["package"]["name"] == row["name"] for q in queries))
        self.assertFalse(any(q["package"]["name"] in ("mdn-data", "@mdn/browser-compat-data")
                             for q in queries))
