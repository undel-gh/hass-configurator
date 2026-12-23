"""External theme evidence must not hide changes or imply license clearance."""
import plistlib
import unittest
from scripts.audit_external_themes import compare_plist, verify_blob, reference, verify_historical_import, textmate_license_relation, verify_expected_comparison, input_rights_indicators, converter_input_status, historic_header, split_css_source, krtheme_input_relation, later_wrapper_declaration, verify_theme_history_coverage, verify_theme_dispositions, idlefingers_input_relation
from scripts.audit_supply_chain import git_blob_sha1
from scripts.audit_external_themes import compare_theme_scope_rows, theme_scope_rows, mono_industrial_input_relation, vibrant_ink_input_relation, compare_ordered_theme_scope_rows, ordered_theme_scope_rows


class ExternalThemeTests(unittest.TestCase):
    def test_xml_format_only(self):
        value = {"name": "example", "settings": [{"settings": {"foreground": "#123456"}}]}
        xml = plistlib.dumps(value)
        binary = plistlib.dumps(value, fmt=plistlib.FMT_BINARY)
        result = compare_plist(xml, binary)
        self.assertFalse(result["raw_equal"])
        self.assertTrue(result["parsed_equal"])
        self.assertTrue(result["settings_equal"])

    def test_metadata_and_settings_changes_distinguished(self):
        a = {"name": "A", "settings": [{"scope": "x"}, {"scope": "y"}]}
        b = {"name": "B", "settings": a["settings"]}
        result = compare_plist(plistlib.dumps(a), plistlib.dumps(b))
        self.assertEqual(result["differing_top_level_keys"], ["name"])
        self.assertTrue(result["settings_equal"])
        b["settings"] = list(reversed(a["settings"]))
        self.assertFalse(compare_plist(plistlib.dumps(a), plistlib.dumps(b))["settings_equal"])

    def test_type_and_color_changes(self):
        for a, b in ((True, 1), ("#123456", "#123457")):
            x = plistlib.dumps({"settings": [a]})
            y = plistlib.dumps({"settings": [b]})
            self.assertFalse(compare_plist(x, y)["settings_equal"])

    def test_blob_drift_rejected_including_license(self):
        raw = b"original license\n"
        pin = git_blob_sha1(raw)
        self.assertEqual(verify_blob(raw, pin)["git_blob"], pin)
        with self.assertRaisesRegex(ValueError, "blob mismatch"):
            reference("owner/repo", "a" * 40, "LICENSE", pin, lambda _: raw + b" ")
        with self.assertRaisesRegex(ValueError, "blob mismatch"):
            verify_blob(b"changed theme", pin)

    def test_invalid_shape(self):
        with self.assertRaises(ValueError):
            compare_plist(plistlib.dumps({"name": "missing"}), plistlib.dumps({"settings": []}))

    def test_historical_import_requires_exact_bytes(self):
        a = {"settings": [{"scope": "x"}]}
        raw = plistlib.dumps(a)
        self.assertTrue(verify_historical_import(raw, raw)["raw_equal"])
        with self.assertRaisesRegex(ValueError, "import bytes differ"):
            verify_historical_import(raw, plistlib.dumps(a, fmt=plistlib.FMT_BINARY))

    def test_textmate_license_scope_only(self):
        readme = b"Intro\n\n# License\n\nfiles in this repository fall under these terms.\nException applies."
        local = b"files in this directory fall under these terms.\n\nException applies."
        self.assertEqual(textmate_license_relation(readme, local),
                         "scope-wording-and-whitespace-only")
        for changed in (local.replace(b"Exception applies.", b""), local.replace(b"directory", b"project")):
            with self.assertRaisesRegex(ValueError, "terms differ"):
                textmate_license_relation(readme, changed)
        with self.assertRaisesRegex(ValueError, "unique TextMate license"):
            textmate_license_relation(b"Missing", local)

    def test_external_port_expected_byte_relation(self):
        raw = plistlib.dumps({"settings": [{"scope": "x"}]})
        changed = plistlib.dumps({"settings": [{"scope": "y"}]})
        self.assertTrue(verify_expected_comparison(raw, raw, True)["raw_equal"])
        self.assertFalse(verify_expected_comparison(raw, changed, False)["raw_equal"])
        with self.assertRaisesRegex(ValueError, "Unexpected external port byte relation"):
            verify_expected_comparison(raw, changed, True)
        with self.assertRaisesRegex(ValueError, "Unexpected external port byte relation"):
            verify_expected_comparison(raw, raw, False)

    def test_idlefingers_historical_relation_fails_closed(self):
        value = {"name": "idleFingers", "uuid": "example",
                 "settings": [{"scope": "constant", "settings": {"foreground": "#6C99BB"}}]
                             + [{"name": str(i)} for i in range(30)]}
        initial = plistlib.dumps(value).replace(b"-//Apple//DTD", b"-//Apple Computer//DTD")
        self.assertIn(b"-//Apple Computer//DTD", initial)
        july = initial.replace(b"<string>constant</string>",
                               b"<string>constant, support.constant</string>")
        imported = july.replace(b"-//Apple Computer//DTD", b"-//Apple//DTD")
        current_value = plistlib.loads(imported)
        current_value["settings"].append({"name": "User1", "scope": "collab.user1",
                                          "settings": {"background": "#FFF980", "foreground": "#323232"}})
        current = plistlib.dumps(current_value)
        result = idlefingers_input_relation(initial, july, imported, current)
        self.assertEqual(result["license_status"], "review-open")
        self.assertTrue(result["july_import_comparison"]["parsed_equal"])
        self.assertFalse(result["july_import_comparison"]["raw_equal"])
        for bad in ((initial, july.replace(b"#6C99BB", b"#6C99BA"), imported, current),
                    (initial, july, imported + b"\n", current),
                    (initial, july, imported, current.replace(b"#FFF980", b"#FFF981"))):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    idlefingers_input_relation(*bad)

    def test_grouped_input_indicators_do_not_clear_license(self):
        raw = plistlib.dumps({"author": "Example", "comment": "All rights reserved",
                              "settings": []})
        result = input_rights_indicators(raw, "Example.tmTheme",
                                         ["Example-license.txt", "other-license.txt"])
        self.assertEqual(result["metadata"]["author"], "Example")
        self.assertEqual(result["companion_candidates"], ["Example-license.txt"])
        self.assertTrue(result["rights_marker_hits"])
        self.assertEqual(result["license_status"], "review-open")
        empty = input_rights_indicators(plistlib.dumps({"settings": []}), "A.tmTheme", [])
        self.assertEqual(empty["rights_marker_hits"], [])
        self.assertEqual(empty["license_status"], "review-open")

    def test_grouped_converter_mapping_is_not_assumed(self):
        converter = 'var themes = {\n    "a": "A",\n    //"b": "B"\n};'
        self.assertEqual(converter_input_status(converter, "a", "A.tmTheme"), "active")
        self.assertEqual(converter_input_status(converter, "b", "B.tmTheme"), "commented")
        self.assertEqual(converter_input_status(converter, "c", "C.tmTheme"), "unmapped")
        with self.assertRaisesRegex(ValueError, "Unexpected converter mapping"):
            converter_input_status(converter, "a", "Wrong.tmTheme")

    def test_historic_header_scope_and_boundary(self):
        header = (b"/* ***** BEGIN LICENSE BLOCK *****\n * Version: MPL 1.1/GPL 2.0/LGPL 2.1\n"
                  b" * ***** END LICENSE BLOCK ***** */\n\n")
        body = b'define(function() {});\n'
        self.assertEqual(historic_header(header + body, b"Version: MPL"), (header, body))
        for raw in (body, header + b"other()", header + header + body):
            with self.assertRaises(ValueError):
                historic_header(raw, b"Version: MPL")
        with self.assertRaises(ValueError):
            historic_header(header + body, b"BSD")

    def test_historic_css_transfer_is_physical_source_text(self):
        raw = b'exports.cssText = "\\\n.a {\\\n  color: red;\\\n}";'
        self.assertEqual(split_css_source(raw), b"\n.a {\n  color: red;\n}")
        for bad in (raw + raw, b'exports.cssText = "a\\nb";',
                    b'exports.cssText = "a"; extra";'):
            with self.assertRaises(ValueError):
                split_css_source(bad)

    def test_historical_css_literal_ignores_later_statement_terminators(self):
        raw = b'exports.cssText = "\\\n.a {}";\nvar name = "other";\n'
        self.assertEqual(split_css_source(raw), b"\n.a {}")

    def test_krtheme_relation_rejects_unrelated_edits(self):
        original = plistlib.dumps({"settings": [{"settings": {
            "background": "#000000", "invisibles": "#E97A5459", "foreground": "#FCFFE0"}}]})
        imported = original.replace(b"#000000", b"#0B0A09").replace(b"#E97A5459", b"#FFB16F52")
        self.assertEqual(krtheme_input_relation(original, imported)["exact_except"],
                         ["background", "invisibles"])
        with self.assertRaisesRegex(ValueError, "Unexpected krTheme input relation"):
            krtheme_input_relation(original, imported.replace(b"#FCFFE0", b"#FFFFFF"))

    def test_later_wrapper_declaration_does_not_infer_bsd_from_label(self):
        mit = (b"Distributed under the BSD license:\n"
               b"Copyright 2011 Irakli Gozalishvili.\nPermission is hereby granted")
        bsd = (b"Distributed under the BSD license:\nCopyright (c) 2010, Ajax.org B.V.\n"
               b"Redistribution and use in source and binary forms\nNeither the name of Ajax.org")
        self.assertEqual(later_wrapper_declaration(mit), "mit-labelled-bsd")
        self.assertEqual(later_wrapper_declaration(bsd), "ajax-bsd")
        self.assertEqual(later_wrapper_declaration(b"exports.isDark = true;"), "root-only")
        with self.assertRaisesRegex(ValueError, "Unclassified"):
            later_wrapper_declaration(b"Distributed under the BSD license:")

    def test_theme_history_coverage_rejects_missing_and_duplicate_rows(self):
        early = [{"theme": "kr_theme"}, {"theme": "kuroir"}, {"theme": "monokai"}, {"theme": "dracula"}, {"theme": "a"}]
        additional = [{"theme": "b"}]
        later = [{"theme": "c"}]
        self.assertEqual(verify_theme_history_coverage({"a", "b", "c"}, early, additional, later)["retained_count"], 3)
        for retained, extra in (({"a", "b"}, later), ({"a", "b", "c"}, later + later)):
            with self.assertRaises(ValueError):
                verify_theme_history_coverage(retained, early, additional, extra)

    def test_disposition_matrix_rejects_notice_and_clearance_drift(self):
        history = {"historical_ace_theme_licenses": {"themes": [{"theme": "kr_theme"}, {"theme": "kuroir"}, {"theme": "monokai"}, {"theme": "dracula"}]},
                   "additional_bsd_theme_wrappers": [],
                   "post_bsd_themes": {"themes": [{"theme": "a", "wrapper_declaration": "root-only"}]},
                   "theme_history_coverage": {"retained": ["a"]}}
        inventory = {"components": [{"id": "external-a", "kind": "library",
                                      "locations": [{"file": "vendor/ace/theme-a.js"}]}]}
        def row(theme, decl, excluded, components):
            return {"theme": theme, "historical_declaration": decl,
                    "distribution": "excluded" if excluded else "retained",
                    "disposition": "excluded-reassessment-open" if excluded else "retained-review-open",
                    "additional_components": components, "review_priority": "standard",
                    "remaining_review": "verify rights"}
        matrix = {"schema": 1, "review_status": "independent-review-pending",
                  "ace_source_commit": "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
                  "rows": [row("kr_theme", "ajax-bsd", True, []),
                           row("kuroir", "ajax-bsd", True, []),
                           row("monokai", "ajax-bsd", True, []),
                           row("dracula", "ajax-bsd", True, []),
                           row("a", "root-only", False, ["external-a"])]}
        self.assertEqual(verify_theme_dispositions(matrix, inventory, history), matrix)
        matrix["rows"][-1]["additional_components"] = []
        with self.assertRaisesRegex(ValueError, "notice mapping"):
            verify_theme_dispositions(matrix, inventory, history)
        matrix["rows"][-1]["additional_components"] = ["external-a"]
        matrix["rows"][-1]["disposition"] = "cleared"
        with self.assertRaisesRegex(ValueError, "Unexpected theme disposition"):
            verify_theme_dispositions(matrix, inventory, history)


    def test_theme_scope_comparison_distinguishes_order_names_and_settings(self):
        def raw(rows):
            return plistlib.dumps({"settings": rows})
        global_row = {"settings": {"selection": "#6405D044"}}
        a = {"scope": "x", "name": "X", "settings": {"foreground": "#aabbcc"}}
        b = {"scope": "y", "name": "Y", "settings": {"foreground": "#123456"}}
        target = raw([global_row, a, b])
        peer = raw([{"settings": {"selection": "#6405d0"}},
                    {"scope": "y", "name": "Different", "settings": {"foreground": "#123456"}},
                    {"scope": "x", "name": "X", "settings": {"foreground": "#AABBCC"}}])
        relation = compare_theme_scope_rows(target, peer)
        self.assertEqual(relation["common_scopes"], ["<global>", "x", "y"])
        self.assertFalse(relation["common_order_equal"])
        self.assertEqual(relation["common_names_equal"], ["<global>", "x"])
        self.assertEqual(relation["equal_settings"], ["x", "y"])
        self.assertEqual(len(relation["equal_hex_settings"]), 2)
        with self.assertRaisesRegex(ValueError, "Duplicate theme scope"):
            theme_scope_rows(raw([global_row, a, a]))
        with self.assertRaisesRegex(ValueError, "Expected theme scope settings"):
            theme_scope_rows(raw([global_row, {"scope": "x"}]))


    def test_mono_industrial_exact_doctype_only_relation(self):
        value = {"settings": [{"settings": {"foreground": "#FFFFFF"}}] * 34}
        apple = plistlib.dumps(value)
        computer = apple.replace(b"-//Apple//DTD PLIST 1.0//EN",
                                 b"-//Apple Computer//DTD PLIST 1.0//EN")
        result = mono_industrial_input_relation(computer, apple)
        self.assertTrue(result["parsed_equal"])
        self.assertFalse(result["raw_equal"])
        self.assertEqual(result["external_settings_count"], 34)
        for changed in (apple.replace(b"#FFFFFF", b"#FFFFFE", 1),
                        apple + b"\n", computer):
            with self.assertRaisesRegex(ValueError, "beyond DOCTYPE"):
                mono_industrial_input_relation(computer, changed)
        short = plistlib.dumps({"settings": []})
        with self.assertRaisesRegex(ValueError, "parsed input"):
            mono_industrial_input_relation(
                short.replace(b"-//Apple//DTD", b"-//Apple Computer//DTD"), short)


    def test_vibrant_ink_exact_mirror_relations_reject_other_changes(self):
        collection = plistlib.dumps({"settings": [{"settings": {"selection": "#35493CE0"}}]})
        initial = collection.replace(b"-//Apple//DTD", b"-//Apple Computer//DTD")
        mirror = initial.replace(b"#35493CE0", b"#3833E3E0")
        result = vibrant_ink_input_relation(initial, mirror, collection)
        self.assertFalse(result["mirror_plist"]["parsed_equal"])
        self.assertTrue(result["collection_plist"]["parsed_equal"])
        self.assertFalse(result["collection_plist"]["raw_equal"])
        for changed in (mirror + b"\n", initial, mirror.replace(b"#3833E3E0", b"#3833E3E1")):
            with self.assertRaisesRegex(ValueError, "beyond selection"):
                vibrant_ink_input_relation(initial, changed, collection)
        for changed in (collection + b"\n", initial, collection.replace(b"#35493CE0", b"#35493CE1")):
            with self.assertRaisesRegex(ValueError, "beyond DOCTYPE"):
                vibrant_ink_input_relation(initial, mirror, changed)


    def test_ordered_scope_comparison_preserves_duplicate_and_unscoped_rows(self):
        rows = [{"settings": {"background": "#ABCDEF"}},
                {"name": "attribute", "scope": "keyword.markup.attribute-name",
                 "settings": {"foreground": "#123456", "fontStyle": ""}},
                {"name": "separator", "settings": {}},
                {"name": "second attribute", "scope": "keyword.markup.attribute-name",
                 "settings": {"foreground": "#123456"}}]
        original = plistlib.dumps({"settings": rows})
        changed_rows = [dict(row) for row in rows]
        changed_rows[1] = {**rows[1], "settings": {"foreground": "#123456"}}
        result = compare_ordered_theme_scope_rows(
            original, plistlib.dumps({"settings": changed_rows}))
        self.assertEqual(result["earlier_rows"], 4)
        self.assertEqual(result["later_rows"], 4)
        self.assertEqual(len(result["common_rows"]), 4)
        self.assertEqual(len(result["equal_settings"]), 3)
        self.assertEqual(result["changed"][0]["scope"], "keyword.markup.attribute-name")
        self.assertEqual(result["changed"][0]["occurrence"], 1)
        self.assertIn({"scope": "<unscoped>", "occurrence": 1}, result["equal_settings"])
        self.assertIn({"scope": "keyword.markup.attribute-name", "occurrence": 2},
                      result["equal_settings"])
        self.assertTrue(result["common_order_equal"])
        # Dropping one occurrence must not be hidden by a dictionary overwrite.
        removed = compare_ordered_theme_scope_rows(
            original, plistlib.dumps({"settings": rows[:3]}))
        self.assertEqual(removed["removed"],
                         [{"scope": "keyword.markup.attribute-name", "occurrence": 2}])
        self.assertEqual(len(ordered_theme_scope_rows(original)), 4)


    def test_consolidated_action_plan_covers_canonical_theme_matrix(self):
        import json
        from collections import Counter
        from pathlib import Path
        docs = Path(__file__).resolve().parents[1] / "docs"
        matrix = json.loads((docs / "ace-theme-dispositions.json").read_text(encoding="utf-8"))
        plan = json.loads((docs / "ace-theme-clarification-plan.json").read_text(encoding="utf-8"))
        self.assertEqual(plan["ace_source_commit"], matrix["ace_source_commit"])
        self.assertEqual(plan["status"], "round-1-outreach-in-progress-review-open")
        canonical = {row["theme"]: row for row in matrix["rows"]}
        self.assertEqual(len(plan["rows"]), len(canonical))
        self.assertEqual({row["theme"] for row in plan["rows"]}, set(canonical))
        self.assertEqual(Counter(row["action_group"] for row in plan["rows"]),
                         Counter({group["id"]: group["count"] for group in plan["groups"]}))
        self.assertEqual(Counter(row["action_group"] for row in plan["rows"]),
                         {"standard-retain-review": 31,
                          "core-linked-review": 2,
                          "existing-clarification": 4, "new-clarification-candidate": 7,
                          "excluded-no-restore": 4})
        dracula = canonical["dracula"]
        self.assertEqual((dracula["distribution"], dracula["review_priority"],
                          dracula["disposition"], dracula["additional_components"]),
                         ("excluded", "elevated", "excluded-reassessment-open", []))
        dracula_plan = next(row for row in plan["rows"] if row["theme"] == "dracula")
        self.assertEqual(dracula_plan["action_group"], "excluded-no-restore")
        self.assertEqual(dracula_plan["first_action_contacts"], [])
        self.assertEqual(dracula_plan["evidence_document"], "docs/ACE_DRACULA_INHERITED_RIGHTS.md")
        github = canonical["github"]
        self.assertEqual((github["distribution"], github["review_priority"],
                          github["disposition"], github["additional_components"]),
                         ("retained", "standard", "retained-review-open",
                          ["ace-theme-github-gollum", "ace-theme-github-smeagol"]))
        github_plan = next(row for row in plan["rows"] if row["theme"] == "github")
        self.assertEqual(github_plan["action_group"], "standard-retain-review")
        self.assertEqual(github_plan["first_action_contacts"], ["github-port", "smeagol"])
        self.assertIn("59/60", github["remaining_review"])
        self.assertEqual(canonical["cobalt"]["additional_components"],
                         ["ace-theme-slate-original"])
        self.assertEqual(canonical["cobalt"]["disposition"], "retained-review-open")
        self.assertEqual(canonical["cobalt"]["review_priority"], "elevated")
        vibrant = canonical["vibrant_ink"]
        self.assertEqual(vibrant["additional_components"], ["ace-theme-vibrant-ink-original"])
        self.assertEqual((vibrant["distribution"], vibrant["review_priority"],
                          vibrant["disposition"], vibrant["historical_declaration"]),
                         ("retained", "elevated", "retained-review-open", "ajax-bsd"))
        vibrant_plan = next(row for row in plan["rows"] if row["theme"] == "vibrant_ink")
        self.assertEqual(vibrant_plan["action_group"], "existing-clarification")
        self.assertEqual(vibrant_plan["first_action_contacts"], ["ace-maintainers"])
        self.assertIn("Schwartz port/relicensing", vibrant["remaining_review"])
        contacts = {item["id"]: item for item in plan["contacts"]}
        self.assertEqual(contacts["slate-miner"]["status"],
                         "attribution-integrated-review-pending")
        self.assertEqual(contacts["mortalis13"]["reply_url"],
                         "https://github.com/ajaxorg/ace/pull/2421#issuecomment-7458066447")
        iplastic = canonical["iplastic"]
        self.assertEqual((iplastic["distribution"], iplastic["review_priority"],
                          iplastic["disposition"], iplastic["additional_components"]),
                         ("retained", "elevated", "retained-review-open", []))
        self.assertEqual(next(row for row in plan["rows"] if row["theme"] == "iplastic")
                         ["action_group"], "existing-clarification")
        self.assertEqual(len(contacts), len(plan["contacts"]))
        self.assertEqual(sum(item["phase"] == "proposed-round-1"
                             for item in contacts.values()), 8)
        for row in plan["rows"]:
            theme = row["theme"]
            with self.subTest(theme=theme):
                for key in ("distribution", "review_priority", "disposition",
                            "additional_components"):
                    self.assertEqual(row[key], canonical[theme][key])
                self.assertEqual(bool(row["locations"]), row["distribution"] == "retained")
                self.assertTrue((docs.parent / row["evidence_document"]).is_file())
                for contact_id in row["first_action_contacts"]:
                    self.assertIn(theme, contacts[contact_id]["themes"])
                if row["action_group"] == "excluded-no-restore":
                    self.assertFalse(row["first_action_contacts"])
        for item in contacts.values():
            self.assertTrue(set(item["themes"]) <= set(canonical))
            if item["phase"].startswith("conditional"):
                self.assertTrue(item["status"].startswith("not-sent"))

        # The proposed-round phase records the original queue, not delivery.
        # Pin posted requests and scoped Palmer response while keeping other contacts
        # unsent; delivery alone does not change rights dispositions.
        self.assertEqual(contacts["smeagol"]["reply_url"],
                         "https://github.com/rubyunworks/smeagol/issues/55#issuecomment-7545196565")
        self.assertIn("Not a new grant", contacts["smeagol"]["reply_summary"])
        sent = {
            "smeagol": (
                "https://github.com/rubyworks/smeagol/issues/55",
                "reply-received-historical-scope-reconciled-review-pending-2026-12-09"),
            "monokai-existing": (
                "https://github.com/Monokai/monokai/issues/2#issuecomment-7324790885",
                "supplement-posted-no-new-reply-2026-12-01"),
            "ace-maintainers": (
                "https://github.com/ajaxorg/ace/issues/6038",
                "open-no-reply-2026-12-01"),
            "idlefingers": (
                "https://github.com/idlefingers/idlefingers_textmate_theme/issues/1",
                "open-no-reply-2026-12-02"),
            "eibbors": (
                "https://github.com/eibbors/Bubububububad/issues/4",
                "open-no-reply-2026-12-02"),
            "mortalis13": (
                "https://github.com/ajaxorg/ace/pull/2421#issuecomment-7325612594",
                "reply-received-own-use-permission-scope-open-2026-12-06"),
            "fredleblanc": (
                "https://github.com/fredleblanc/Clouds/issues/2#issuecomment-7341048680",
                "posted-no-new-reply-2026-12-02"),
            "justin-palmer": (
                "Maintainer-supplied private email response, 2026-12-02; "
                "EML custody pin in docs/ACE_AUTHOR_ARCHIVE_RESEARCH.md",
                "attribution-integrated-review-pending"),
        }
        for contact_id, expected in sent.items():
            with self.subTest(contact=contact_id):
                item = contacts[contact_id]
                self.assertEqual((item["route"], item["status"]), expected)
        for contact_id, item in contacts.items():
            if item["phase"] == "proposed-round-1" and contact_id not in sent:
                with self.subTest(contact=contact_id):
                    self.assertTrue(item["status"].startswith("not-sent"))


    def test_iplastic_catalog_relation_does_not_assign_license(self):
        from scripts.audit_external_themes import iplastic_catalog_relation
        raw = plistlib.dumps({"author": "Jeroen van der Ham",
                              "uuid": "4FCFA210-B247-11D9-9D00-000D93347A42",
                              "settings": []})
        catalog = b'[{"FileName":"iPlastic.tmTheme","Author":"Jeroen van der Ham"}]'
        readme = b"Jeroen van der Ham"
        old = (b"Copyright (c) 2013, Colorsublime.com\n"
               b"All advertising materials mentioning features or use of this software\n"
               b"<COPYRIGHT HOLDER>")
        new = b"Copyright (c) 2015 Colorsublime.com\nPermission is hereby granted, free of charge"
        args = [raw, [raw, raw], catalog, readme, old, new]
        report = iplastic_catalog_relation(*args)
        self.assertEqual(report["copies_equal"], 2)
        self.assertEqual(report["license_status"], "review-open")
        self.assertEqual(report["catalog_license_scope"], "review-only")
        for i, bad in ((1, [raw + b" "]), (2, b"[]"), (3, b"Missing"),
                       (4, old.replace(b"All advertising materials", b"Other")),
                       (5, old)):
            with self.subTest(field=i), self.assertRaises(ValueError):
                changed = args.copy()
                changed[i] = bad
                iplastic_catalog_relation(*changed)

    def test_standard_css_multiset_does_not_hide_duplicates_or_declarations(self):
        from scripts.audit_external_themes import compare_standard_theme_css
        a = b'.ace-old .ace_keyword { color: red; } .ace-old .ace_keyword { color: blue; }'
        b = b'module.exports = `.ace-new .ace-keyword {color: red;}`;'
        self.assertEqual(compare_standard_theme_css(a, b), {
            'earlier_rows': 2, 'later_rows': 1, 'common_rows': 1,
            'equal_blocks': 1, 'equal_nonempty_blocks': 1})
        self.assertEqual(compare_standard_theme_css(a, a)['equal_blocks'], 2)
        changed = b.replace(b'red', b'green')
        self.assertEqual(compare_standard_theme_css(a, changed)['equal_blocks'], 0)
        with self.assertRaisesRegex(ValueError, 'Incomplete flat CSS'):
            compare_standard_theme_css(a, b'.ace-new { color: red; } trailing')

    def test_space_chaos_history_rejects_ambiguous_or_drifted_inputs(self):
        from scripts.audit_external_themes import space_chaos_css, space_chaos_history
        css = b'.ace-chaos .ace_keyword {color:red}'
        raw = b'b.cssText="' + css + b'",b.cssClass'
        self.assertEqual(space_chaos_css(raw), css)
        for bad in (b'', raw + raw, raw.replace(b'red', b'\\nred')):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, 'CSS literal'):
                space_chaos_css(bad)
        with self.assertRaisesRegex(ValueError, 'change point census'):
            space_chaos_history([raw] * 4, css, css)
        with self.assertRaisesRegex(ValueError, 'historical CSS relation'):
            space_chaos_history([raw] * 5, css, css)
