"""Synthetic negative controls for inert imported grammar research."""
import unittest

from scripts import research_imported_grammars as audit


class ImportedGrammarResearchTests(unittest.TestCase):
    def test_logiql_residual_disposition_and_negative_boundaries(self):
        spec = {"family": "logiql", "route": "recover-tmbundle-and-original-authority",
                "status": "review-open", "license_assignment": None,
                "exclusion_authorized": False, "atom_readme": "readme",
                "atom_manifest": "manifest", "first_ace": "first"}
        raw = b"59bf5022-e261-453f-b1cb-9f9fa0712413"
        inputs = {"readme": b"Ported from the LogicBlox.tmBundle",
                  "manifest": b'{"license":"MIT"}', "first": raw}
        report = audit.check_residual_disposition(spec, inputs.__getitem__, raw,
                                                   {"mode": (raw, raw)})
        self.assertTrue(report["descendant_grant_only"])
        self.assertFalse(report["original_source_recovered"])
        for key, value in (("license_assignment", "MIT"),
                           ("exclusion_authorized", True),
                           ("route", "cleared"), ("status", "closed")):
            with self.assertRaisesRegex(ValueError, "boundary drift"):
                audit.check_residual_disposition(dict(spec, **{key: value}),
                    inputs.__getitem__, raw, {"mode": (raw, raw)})
        inputs["readme"] = b"Unrelated"
        with self.assertRaisesRegex(ValueError, "LogiQL descendant lineage boundary drift"):
            audit.check_residual_disposition(spec, inputs.__getitem__, raw, {"mode": (raw, raw)})

    def test_vala_reused_scoped_notices_exact_and_identity(self):
        spec = {"scoped_record_ids": ["ace-grammar-vala-java-textmate",
                                     "ace-grammar-vala-butcher"]}
        args = (b"intro\ncomplete grant", b"exact MIT", b"complete grant", b"exact MIT")
        self.assertTrue(all(audit.check_vala_scoped_notices(spec, *args).values()))
        for i in (2, 3):
            bad = list(args)
            bad[i] += b"\n"
            with self.assertRaisesRegex(ValueError, "notice mismatch"):
                audit.check_vala_scoped_notices(spec, *bad)
        with self.assertRaisesRegex(ValueError, "identity drift"):
            audit.check_vala_scoped_notices({"scoped_record_ids": ["whole-mode"]}, *args)

    def test_vala_inherited_rights_scoped_chain_and_negatives(self):
        import json
        from xml.sax.saxutils import escape

        def plist(values):
            return ("<plist><dict><key>patterns</key><array>" +
                    "".join("<dict><key>match</key><string>" + escape(p) +
                            "</string></dict>" for p in values) +
                    "</array></dict></plist>").encode()

        def js(values):
            return ("[" + ",".join("{regex:" + json.dumps(p) + "}" for p in values) + "]").encode()

        java = ["java-method", "java-return", "java-generic"]
        adapted = ["assert-old", "own-old", "interpolation-old"]
        converted = ["assert-new", "own-new", "interpolation-new"]
        redcar = plist([java[0]])
        redcar_grant = b"Permission to copy, use, modify, sell and distribute"
        data = {"redcar_original": redcar, "redcar_updated": plist([java[0], "var"]),
                "redcar_initial_grant": redcar_grant, "redcar_updated_grant": redcar_grant,
                "vala_initial": redcar, "vala_pre_rewrite": redcar,
                "java_early": plist(java), "java_licensed": plist(java + ["later-java"]),
                "java_grant": b"intro\ncomplete grant", "vala_mit":
                    b"Copyright (C) 2014 Matt Butcher\nPermission is hereby granted",
                "vala_rewrite": plist(java), "vala_delta1": plist(java + adapted[:2]),
                "vala_delta2": plist(java + adapted),
                "vala_pre_import": plist(java + adapted),
                "vala_licensed": plist(java + adapted + ["later-fix"]),
                "first_ace": js(java + converted)}
        spec = {name: {"path": name + ".plist", "name": name} for name in data}
        spec["java_witnesses"] = java
        spec["butcher_witnesses"] = [
            {"name": str(i), "before": "vala_rewrite" if i < 2 else "vala_delta1",
             "addition": "vala_delta1" if i < 2 else "vala_delta2",
             "origin": a, "converted": c} for i, (a, c) in enumerate(zip(adapted, converted))]
        cached = lambda pin: data[pin["name"]]
        current = js(java + converted)
        carriers = {"file": (current, current)}
        report = audit.check_vala_inherited_rights(spec, cached, current, carriers, b"complete grant")
        self.assertEqual(report["java_shared_unique"], 3)
        self.assertEqual(report["lucraft_retained_exact_unique"], 1)
        self.assertEqual(report["lucraft_distinctive_non_java_exact_unique"], 0)
        self.assertEqual(len(report["butcher_adaptations"]), 3)
        with self.assertRaisesRegex(ValueError, "Java pattern chain drift"):
            audit.check_vala_inherited_rights(
                spec, cached, current, {"file": (current, js(java[:2] + converted))},
                b"complete grant")
        with self.assertRaisesRegex(ValueError, "Butcher pattern chain drift"):
            audit.check_vala_inherited_rights(
                spec, cached, current, {"file": (current, js(java + converted[:2]))},
                b"complete grant")
        with self.assertRaisesRegex(ValueError, "authority witness drift"):
            audit.check_vala_inherited_rights(spec, cached, current, carriers, b"wrong grant")
        data["vala_delta1"] = plist(java)
        with self.assertRaisesRegex(ValueError, "Butcher pattern chain drift"):
            audit.check_vala_inherited_rights(spec, cached, current, carriers, b"complete grant")
        data["vala_delta1"] = plist(java + adapted[:2])
        for name in ("redcar_original", "redcar_updated", "vala_initial", "vala_pre_rewrite",
                     "vala_rewrite", "vala_pre_import", "vala_licensed"):
            # Keep original byte identity and the required distinct updated/licensed snapshots.
            values = (list(java) if name.startswith("vala_") and name not in ("vala_initial", "vala_pre_rewrite")
                      else [java[0]])
            if name in ("vala_pre_import", "vala_licensed"):
                values += adapted
            if name == "redcar_updated":
                values += ["var"]
            if name == "vala_licensed":
                values += ["later-fix"]
            data[name] = plist(values + ["unreviewed-original"])
        all_fields = js(java + converted + ["unreviewed-original"])
        data["first_ace"] = all_fields
        with self.assertRaisesRegex(ValueError, "Lucraft literal witness"):
            audit.check_vala_inherited_rights(
                spec, cached, all_fields, {"file": (all_fields, all_fields)}, b"complete grant")

    def test_rust_scoped_notices_exact_boundary_and_bytes(self):
        grant = b"* Additional copyright may be retained by contributors\nMIT grant\n"
        license_raw = b"Unrelated third-party notices\n" + grant
        rewrite = b"Exact MIT text"
        credits = b"## Credits\nOriginal authors\n## License\nMIT\n"
        readme = b"Unrelated installation\n" + credits
        notices = [grant, rewrite, credits]
        self.assertTrue(all(audit.check_rust_scoped_notices(
            license_raw, rewrite, readme, notices).values()))
        for i in range(3):
            bad = notices[:]
            bad[i] += b"\n"
            with self.assertRaisesRegex(ValueError, "notice mismatch"):
                audit.check_rust_scoped_notices(license_raw, rewrite, readme, bad)
        with self.assertRaisesRegex(ValueError, "boundary drift"):
            audit.check_rust_scoped_notices(license_raw + grant, rewrite, readme, notices)

    def test_rust_vim_libc_group_and_mapper_order(self):
        raw = b'" Types from libc\nsyn keyword   rustType c_float c_double\nsyn keyword rustType c_void\n\n'
        expected = ["c_float", "c_double", "c_void"]
        self.assertEqual(audit.rust_vim_group(raw, "Types from libc", "rustType"), expected)
        for bad in (raw + raw, raw.replace(b"c_void", b"c_float"), raw.replace(b"c_void", b"c_void()")):
            with self.assertRaises(ValueError):
                audit.rust_vim_group(bad, "Types from libc", "rustType")
        field = "storage.type.source.rust"
        for js in (b'{"storage.type.source.rust":"int|c_float|c_double|c_void"}',
                   b'{"storage.type.source.rust":"int|c_float|" + "c_double|c_void"}'):
            words = audit.rust_mapper_words(js, field)
            audit.rust_group_suffix(words, "c_float", expected)
            with self.assertRaisesRegex(ValueError, "ordered vocabulary drift"):
                audit.rust_group_suffix(words, "c_float", expected[::-1])
        for bad in (b'{"storage.type.source.rust":"a", "storage.type.source.rust":"b"}',
                    b'{"storage.type.source.rust":"a|" + external}',
                    b'{"storage.type.source.rust":"a||b"}'):
            with self.assertRaises(ValueError):
                audit.rust_mapper_words(bad, field)

    def test_rust_historical_regex_group_exact_scope(self):
        for converted, regex in ((False, r"\b(int|c_float|c_double)\b"),
                                 (True, r"\b(?:int|c_float|c_double)\b")):
            words = audit.rust_regex_group([regex], "c_float", converted)
            self.assertEqual(words, ["int", "c_float", "c_double"])
            with self.assertRaises(ValueError):
                audit.rust_regex_group([regex, regex], "c_float", converted)
            with self.assertRaises(ValueError):
                audit.rust_regex_group([regex.replace("c_double", "c_double.*")], "c_float", converted)

    def test_scoped_textmate_pattern_transformations_and_exclusions(self):
        for kind, members, additions, origin, mid, early, current in (
                ("forth-outer-case", "A|B", [], r"(?i:(?<=^|\s)(A|B)(?=\s))",
                 r"(?i:(?<=^|\s)(A|B)(?=\s))", r"(?<=^|\s)(?:A|B)(?=\s)",
                 r"(?:^|\s)(?:A|B)(?=\s|$)"),
                ("forth-inner-case", "A|B", [], r"(?<=^|\s)(?i:(A|B))(?=\s)",
                 r"(?<=^|\s)(?i:(A|B))(?=\s)", r"(?<=^|\s)(?:A|B)(?=\s)",
                 r"(?:^|\s)(?:A|B)(?=\s|$)"),
                ("smarty-modifiers", "a|b", [], r"\|(a|b)", r"\|(a|b)",
                 r"\|(?:a|b)", r"\|(?:a|b)"),
                ("smarty-control", "a|b", ["switch", "case", "break", "default"],
                 r"\b(a|b)\b", r"\b(a|b|switch|case|break|default)\b",
                 r"\b(?:a|b|switch|case|break|default)\b",
                 r"\b(?:a|b|switch|case|break|default)\b"),
                ("smarty-builtins", "a|html_[a-z_]*", ["constant", "block"],
                 r"\b(a|html_[a-z_]*)\b", r"\b(a|constant|block|html_[a-z_]*)\b",
                 r"\b(?:a|constant|block|html_[a-z_]*)\b",
                 r"\b(?:a|constant|block|html_[a-z_]*)\b")):
            group = {"kind": kind, "members": members, "additions": additions}
            self.assertEqual(audit.textmate_scoped_patterns(group), (origin, mid, early, current))
            group["additions"] = ["unexpected"]
            with self.assertRaisesRegex(ValueError, "Unreviewed scoped TextMate"):
                audit.textmate_scoped_patterns(group)

    def test_scoped_textmate_chain_rejects_missing_carrier_and_grant(self):
        import json
        from xml.sax.saxutils import escape
        groups = [{"kind": "forth-outer-case", "members": "A|B", "additions": []},
                  {"kind": "forth-inner-case", "members": "C|D", "additions": []}]
        patterns = [audit.textmate_scoped_patterns(g) for g in groups]
        def plist(values):
            return ("<plist><dict><key>patterns</key><array>" +
                    "".join("<dict><key>match</key><string>" + escape(p) +
                            "</string></dict>" for p in values) +
                    "</array></dict></plist>").encode()
        def js(values):
            return ("[" + ",".join("{regex:" + json.dumps(p) + "}" for p in values) + "]").encode()
        pin = lambda name: {"name": name, "path": name + ".plist"}
        data = {"orig": plist([x[0] for x in patterns]),
                "mid": plist([x[1] for x in patterns]),
                "early": js([x[2] for x in patterns]), "late": js([x[3] for x in patterns]),
                "grant": b"full grant"}
        spec = {"record_id": "ace-grammar-forth-textmate", "origin_pins": [pin("orig"), pin("orig")],
                "intermediate": pin("mid"), "ace_pins": [pin("early"), pin("late")],
                "grant": pin("grant"), "git_tree": "0"*40,
                "tree_review": "checked-no-exception-candidate", "groups": groups}
        cached = lambda p: data[p["name"]]
        values = [x[3] for x in patterns]
        result = audit.check_scoped_textmate_groups(spec, cached, values, {"file": (values, values)}, b"full grant")
        self.assertEqual(len(result["groups"]), 2)
        with self.assertRaisesRegex(ValueError, "pattern chain drift"):
            audit.check_scoped_textmate_groups(spec, cached, values, {"file": (values, values[:1])}, b"full grant")
        with self.assertRaisesRegex(ValueError, "notice does not match"):
            audit.check_scoped_textmate_groups(spec, cached, values, {"file": (values, values)}, b"wrong grant")

    def test_direct_descendant_review_requires_bytes_and_all_carriers(self):
        raw = (b'<plist><dict><key>patterns</key><array><dict>'
               b'<key>match</key><string>long_marker</string></dict>'
               b'</array></dict></plist>')
        pins = {"a": raw, "b": raw, "c": b"grant"}
        pin = {"path": "fixture.plist", "name": "a"}
        cached = lambda p: pins[p["name"]]
        spec = {"comparison_pins": [pin],
                "marker_groups": [{"needle": "long_marker", "pins": [pin], "delivery": True}],
                "byte_equal": [[pin, {"name": "b"}]],
                "byte_different": [[pin, {"name": "c"}]]}
        js = b'{regex: "long_marker"}'
        report = audit.check_direct_descendant_review(spec, cached, js, {"file": (js, js)})
        self.assertEqual(report["comparisons"][0]["comparison"]["exact_all_carriers"], 1)
        with self.assertRaisesRegex(ValueError, "Missing direct/descendant marker"):
            audit.check_direct_descendant_review(spec, cached, js, {"file": (js, b'{}')})
        pins["b"] = b"changed"
        with self.assertRaisesRegex(ValueError, "byte relation drift"):
            audit.check_direct_descendant_review(spec, cached, js, {"file": (js, js)})

    def test_direct_descendant_addition_is_not_original_delivery(self):
        old = b'"uuid":"same","patterns":[{"match":"base"}]'
        new = b'"uuid":"same","patterns":[{"match":"base"},{"match":"added"}]'
        spec = {"comparison_pins": [], "marker_groups": [], "byte_equal": [],
                "byte_different": [], "descendant_delta":
                    {"before": "old", "after": "new", "added": "added"}}
        cached = {"old": old, "new": new}.__getitem__
        js = b'{regex:"base"}'
        report = audit.check_direct_descendant_review(spec, cached, js, {"file": (js, js)})
        self.assertEqual(report["descendant_delta"]["after_positions"], 2)
        with self.assertRaisesRegex(ValueError, "additive pattern drift"):
            audit.check_direct_descendant_review(spec, cached, js, {"file": (js, b'{regex:"added"}')})

    def test_plist_literal_positions_and_reject_entities(self):
        raw = (b'<?xml version="1.0"?><plist version="1.0"><dict>'
               b'<key>patterns</key><array><dict><key>match</key><string>a&lt;b</string>'
               b'<key>begin</key><string>same</string><key>end</key><string>same</string>'
               b'</dict></array></dict></plist>')
        self.assertEqual(audit.plist_patterns(raw), ["a<b", "same", "same"])
        for bad in (b'<!DOCTYPE plist [<!ENTITY x "x">]>' + raw,
                    b'<!ENTITY x SYSTEM "file:///etc/passwd">' + raw,
                    raw.replace(b"<key>begin</key>", b"<string>begin</string>"),
                    raw.decode().encode("utf-16")):
            with self.assertRaises((ValueError, UnicodeError)):
                audit.plist_patterns(bad)

    def test_exact_mel_preamble_only(self):
        raw = (b'<?xml version="1.0"?><plist version="1.0"><dict>'
               b'<key>match</key><string>literal</string></dict></plist>')
        self.assertEqual(audit.grammar_patterns(audit.MEL_PREAMBLE + raw,
                                                "MEL.tmLanguage"), ["literal"])
        for path, prefix in (("other.tmLanguage", audit.MEL_PREAMBLE),
                             ("MEL.tmLanguage", b"<!-- different -->\\n"),
                             ("MEL.tmLanguage", audit.MEL_PREAMBLE.replace(b"a9a88", b"fffff"))):
            with self.assertRaises((ValueError, SyntaxError)):
                audit.grammar_patterns(prefix + raw, path)

    def test_json_grammar_patterns_and_fail_closed(self):
        raw = (b'{"scopeName":"source.example","patterns":[{"match":"a"},'
               b'{"begin":"b","end":"b"}],"repository":{"nested":'
               b'{"patterns":[{"while":"c"}]}}}')
        self.assertEqual(audit.grammar_patterns(raw, "example.json"),
                         ["a", "b", "b", "c"])
        self.assertEqual(audit.grammar_patterns(raw, "example.JSON-tmLanguage"),
                         ["a", "b", "b", "c"])
        for bad in (b'{"scopeName":"source.x","patterns":[{"match":"a","match":"b"}]}',
                    b'{"scopeName":"source.x","patterns":[{"match":3}]}',
                    b'{"scopeName":"source.x","patterns":[],"repository":[]}',
                    b'{"scopeName":"source.x","patterns":[{"match":NaN}]}',
                    b'{"scopeName":"source.x","patterns":{}}',
                    b'{"scopeName":"source.x","patterns":[' + b'['*65 + b'0' + b']'*65 + b']}'):
            with self.assertRaises((ValueError, UnicodeError)):
                audit.json_grammar_patterns(bad)

    def test_lexical_literals_only_and_bounded_normalization(self):
        raw = br'''{regex: 'a\\b'}, {regex: /a\/b/i}, {regex: "\\x"}, {regex: run()},
                   {regex: "one" + "two"}, {regex: "\u0041"}, {regex: "\123"}'''
        values, skipped = audit.lexical_patterns(raw)
        self.assertEqual(values, [r"a\b", "a/b", r"\x", "A"])
        self.assertEqual(skipped, 1)
        self.assertEqual(audit.candidate_key(r"\b(?i:DOC)\b"),
                         audit.candidate_key(r"\b(?:DOC)\b"))
        self.assertNotEqual(audit.candidate_key("foo"), audit.candidate_key("bar"))

    def test_distinct_sets_and_all_carriers(self):
        report = audit.stats(["a", "a", "b", "c"], ["a", "b", "b"], {
            "one": (["a", "b"], ["a", "b"]),
            "two": (["a", "b"], ["b"])})
        self.assertEqual((report["grammar_positions"], report["grammar_unique"],
                          report["exact_current"], report["exact_all_carriers"]),
                         (4, 3, 2, 1))
        self.assertEqual(report["all_carrier_witnesses"],
                         [{"sha256": audit.pattern_digest("b"), "characters": 1}])

    def test_pin_scope_and_tamper(self):
        raw = b"fixture"
        pin = {"repository": "owner/repo", "revision": "1"*40,
               "path": "Syntaxes/Space Name.tmLanguage",
               "git_blob": audit.git_blob_sha1(raw)}
        fetched = []
        def fetch(url):
            fetched.append(url)
            return raw
        self.assertEqual(audit.pinned(pin, fetch), raw)
        self.assertTrue(fetched[0].endswith("/Syntaxes/Space%20Name.tmLanguage"))
        with self.assertRaises(ValueError):
            audit.pinned(pin, lambda url: raw+b"x")
        for path in ("../x", "x%2fy", "x//y", "/x", "x?y"):
            with self.assertRaises(ValueError):
                audit.pinned({**pin, "path": path}, fetch)

    def test_module_requires_unique_definition(self):
        module = b'ace.define("ace/mode/x_highlight_rules",[],function(){});'
        self.assertEqual(audit.module_bytes(module, "ace/mode/x_highlight_rules"), module)
        for raw in (b"nothing", module+module):
            with self.assertRaises(ValueError):
                audit.module_bytes(raw, "ace/mode/x_highlight_rules")

    def test_assembly_x86_conversion_rejects_unrelated_witness(self):
        witness = {"origin": r"\b(?i)(aaa|aad|aam|x)\b",
                   "current": r"\b(?:aaa|aad|aam|x)\b",
                   "relation": "assembly-x86-inline-i-and-captures"}
        with self.assertRaises(ValueError):
            audit.validate_retained_witnesses([witness], [witness["origin"]],
                                               [witness["current"]],
                                               {"one": ([witness["current"]], [witness["current"]])})

    def test_quoted_historical_regex_keys_opt_in(self):
        raw = br'''{"regex":"a\\b"}, {'regex': 'c'}, {regex: /d/}'''
        self.assertEqual(audit.lexical_patterns(raw), (["d"], 0))
        self.assertEqual(audit.lexical_patterns(raw, quoted_keys=True),
                         ([r"a\b", "c", "d"], 0))
        self.assertEqual(audit.lexical_patterns(
            b'{"regex":"a" // note\n}', quoted_keys=True, line_comments=True), (["a"], 0))

    def test_plist_uuid_rejects_missing_or_ambiguous(self):
        field = b'<key>uuid</key><string>12345678-1234-1234-1234-123456789abc</string>'
        raw = b'<plist version="1.0"><dict>' + field + b'</dict></plist>'
        self.assertEqual(audit.plist_uuid(raw), "12345678-1234-1234-1234-123456789abc")
        for bad in (raw.replace(field, b""), raw.replace(field, field+field),
                    raw.replace(b"12345678-", b"xyz-")):
            with self.assertRaises(ValueError):
                audit.plist_uuid(bad)

    def test_plsql_dictionary_literal_only(self):
        self.assertEqual(audit.plsql_dictionary(
            b'var keywords = ("a|b|" + "c");', "keywords"), "a|b|c")
        for bad in (b'var keywords = ("a" + call());',
                    b'var keywords = ("a||b");',
                    b'var keywords = ("a"); var keywords = ("b");'):
            with self.assertRaises(ValueError):
                audit.plsql_dictionary(bad, "keywords")
        with self.assertRaises(ValueError):
            audit.plsql_dictionary(b'var unknown = ("a");', "unknown")

    def test_uuid_lineage_checks_includes_fragments_and_alternate(self):
        uid = "12345678-1234-1234-1234-123456789abc"
        raw = (b'<plist version="1.0"><dict><key>uuid</key><string>'
               + uid.encode() + b'</string><key>patterns</key><array><dict>'
               b'<key>include</key><string>source.x</string>'
               b'<key>match</key><string>literal</string></dict>'
               b'<dict><key>include</key><string>#local</string></dict>'
               b'</array></dict></plist>')
        early = b'/* ' + uid.encode() + b' */ {"regex":"literal"}'
        carrier = b'{regex:"literal"}'
        row = {"id": "test", "uuid_provenance": {
            "uuid": uid, "external_includes": ["source.x"],
            "retained_fragments": ["literal"], "byte_identical_alternate": True}}
        pin = {"git_blob": "1"*40}
        report = audit.check_uuid_provenance(
            row, raw, early, early, early, {"one": (carrier, carrier)}, [(pin, raw)])
        self.assertEqual(report["exact_to_uuid_ace_current_all_carriers"], 1)
        self.assertEqual(report["external_includes"], ["source.x"])
        with self.assertRaises(ValueError):
            audit.check_uuid_provenance(
                row, raw, early, early, early, {"one": (carrier, b"{regex:'other'}")}, [])
        with self.assertRaises(ValueError):
            audit.check_uuid_provenance(
                row, raw, early, early, early, {"one": (carrier, carrier)},
                [(pin, raw.replace(b"source.x", b"source.y"))])
        with self.assertRaises(ValueError):
            audit.check_uuid_provenance(
                row, raw.replace(b"source.x", b"source.y"), early, early, early,
                {"one": (carrier, carrier)}, [])

    def test_plsql_ordered_rules_and_dictionary_deltas(self):
        sql = b'{regex:"a"},{regex:"\x60.*?\x60"},{regex:"b"}'
        first = (b'var keywords = ("a|order,overlaps|public|b");'
                 b'var builtinConstants = ("true|false");'
                 b'var builtinFunctions = ("a|rownum|b");'
                 b'var dataTypes = ("x|" + "y");'
                 b'{regex:"a"},{regex:"b"}')
        current = first.replace(b"order,overlaps", b"order|overlaps").replace(
            b"|public|", b"|public|qualify|").replace(b"|rownum|", b"|row_number|rownum|")
        mini = current.replace(b'"x|" + "y"', b'"x|y"')
        row = {"ace_sql_lineage": {"sql_regex_count": 3, "original_regex_count": 2,
                                  "removed_sql_rule": "\x60.*?\x60",
                                  "dictionary_names": list(audit.PLSQL_DICTIONARIES)}}
        report = audit.compare_plsql(row, sql, first, current, {"one": (current, mini)})
        self.assertEqual(report["exact_ordered_retained"], 2)
        self.assertEqual(report["dictionaries"]["keywords"]["current_positions"], 6)
        for bad in (mini.replace(b'{regex:"a"},{regex:"b"}', b'{regex:"b"},{regex:"a"}'),
                    mini.replace(b"|row_number|", b"|other|")):
            with self.assertRaises(ValueError):
                audit.compare_plsql(row, sql, first, current, {"one": (current, bad)})

    def test_plsql_parent_vocabulary_witness(self):
        def raw(keywords, functions):
            return (f'var keywords = ("{keywords}");'
                    f'var builtinFunctions = ("{functions}");'
                    'var builtinConstants = ("true|false");'
                    'var dataTypes = ("int");').encode("ascii")
        parent = raw("a|join|order", "abs|sum")
        first = raw("a|join|order,overlaps", "abs|sum")
        current = raw("a|join|order|overlaps", "abs|round|sum")
        spec = {"parent_overlap": {"keywords": [3, 2, 3],
                                   "builtinConstants": [2, 2, 2],
                                   "builtinFunctions": [2, 2, 2],
                                   "dataTypes": [1, 1, 1]},
                "parent_keyword_additions": ["join"],
                "function_counts": [2, 3]}
        report = audit.plsql_vocabulary_witness(spec, parent, first, current)
        self.assertEqual(report["parent_keyword_additions"], 1)
        self.assertTrue(report["functions_unique_and_sorted"])
        for bad in (raw("a|join|order|overlaps", "sum|round|abs"),
                    raw("a|join|order|overlaps", "abs|abs|sum"),
                    raw("a|join|order|overlaps", "abs|sum"),
                    raw("a|other|order|overlaps", "abs|round|sum")):
            with self.assertRaises(ValueError):
                audit.plsql_vocabulary_witness(spec, parent, first, bad)
        with self.assertRaisesRegex(ValueError, "keyword additions drift"):
            audit.plsql_vocabulary_witness(
                dict(spec, parent_keyword_additions=["missing"]), parent, first, current)

    def test_plsql_reference_literal_scope_and_duplicates(self):
        header = (b"/** Licensed under the Apache License, Version 2.0 */\n"
                  b"lexer grammar PlSqlLexer;\noptions { caseInsensitive = true; }\n")
        body = b"A: 'A';\nNULL_: 'NULL';\n// COMMENT: 'COMMENT';\nX: 'A' 'B';\n"
        self.assertEqual(audit.plsql_reference_literals(header + body), {"a", "null"})
        for bad in (header.replace(b"Apache", b"Other") + body,
                    header + body + b"B: 'A';\n",
                    header + body + b"A: 'OTHER';\n", header):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                audit.plsql_reference_literals(bad)

    def test_plsql_reference_change_points_and_overlap_negative_controls(self):
        first = (b'var keywords = ("case|order,overlaps|public|extra");'
                 b'var builtinConstants = ("true|false");'
                 b'var builtinFunctions = ("case|rownum|sum");'
                 b'var dataTypes = ("int");')
        delimiter = first.replace(b"order,overlaps", b"order|overlaps") + b"\n"
        current = delimiter.replace(b"|public|", b"|public|qualify|").replace(
            b"|rownum|", b"|row_number|rownum|")
        lexer = (b"/** Licensed under the Apache License, Version 2.0 */\n"
                 b"lexer grammar PlSqlLexer;\noptions { caseInsensitive = true; }\n"
                 b"CASE: 'CASE';\nORDER: 'ORDER';\nOVERLAPS: 'OVERLAPS';\n"
                 b"PUBLIC: 'PUBLIC';\nTRUE: 'TRUE';\nFALSE: 'FALSE';\n"
                 b"ROWNUM: 'ROWNUM';\nROW_NUMBER: 'ROW_NUMBER';\n"
                 b"SUM: 'SUM';\nINT: 'INT';\n")
        overlap = {
            "early": {"keywords": {"matched": 2, "unmatched": ["extra", "order,overlaps"]},
                      "builtinConstants": {"matched": 2, "unmatched": []},
                      "builtinFunctions": {"matched": 3, "unmatched": []},
                      "dataTypes": {"matched": 1, "unmatched": []}},
            "current": {"keywords": {"matched": 4, "unmatched": ["extra", "qualify"]},
                        "builtinConstants": {"matched": 2, "unmatched": []},
                        "builtinFunctions": {"matched": 4, "unmatched": []},
                        "dataTypes": {"matched": 1, "unmatched": []}}
        }
        spec = {"delimiter": "delim", "qualify": "qualify", "current_positions": 13,
                "current_distinct": 12, "category_collisions": ["case"],
                "reference_lexers": [
                    {"lexer": "old", "readme": "old-readme", "literal_count": 10, "overlap": overlap},
                    {"lexer": "new", "readme": "new-readme", "literal_count": 11, "overlap": overlap}
                ]}
        cache = {"delim": delimiter, "qualify": current, "old": lexer,
                 "new": lexer + b"OTHER: 'OTHER';\n", "old-readme": b"PL/SQL",
                 "new-readme": b"PL/SQL"}
        row = {"plsql_reference_vocabulary": spec}
        report = audit.check_plsql_reference_vocabulary(row, cache.__getitem__, first, current)
        self.assertEqual(report["current_distinct"], 12)
        for key, bad in (("delim", delimiter + b" "),
                         ("qualify", current + b" "),
                         ("old", lexer.replace(b"SUM: 'SUM';", b"ZZ: 'ZZ';")),
                         ("new-readme", b"Other language")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                audit.check_plsql_reference_vocabulary(
                    row, dict(cache, **{key: bad}).__getitem__, first, current)

    def test_geshi_autoit_literal_groups_and_carrier_equality(self):
        php = (b"    'KEYWORDS' => array(1 => array('and'), 2 => array('@macro'),"
               b"3 => array('abs'), 4 => array('fn()'), 5 => array('include-once'),"
               b"6 => array('wrap')),\n    'SYMBOLS' => array(\n"
               b"        'KEYWORDS' => array(),\n        'SYMBOLS' => array()")
        with self.assertRaises(ValueError):
            audit.geshi_autoit_groups(php + b"\n    'KEYWORDS' => array(")
        early = (b"var autoItKeywords = 'and|abs|' + 'fn()|include-once|wrap'\n"
                 b"var atKeywords = 'macro'\nthis.$rules = {}")
        current = early.replace(b"'\n", b"';\n")
        mini = b'var a="and|abs|fn()|include-once|wrap",b="macro";'
        spec = {"group_counts": [1] * 6,
                "dictionary_lengths": [len("and|abs|fn()|include-once|wrap"), 5]}
        result = audit.check_geshi_autoit(spec, php, php, early, current,
                                        {"one": (current, mini)})
        self.assertEqual(result["dictionary_positions"], [5, 1])
        for bad in (php.replace(b"'abs'", b"call()"),
                    php.replace(b"4 =>", b"3 =>"),
                    php.replace(b"'@macro'", b"'macro'")):
            with self.assertRaises(ValueError):
                audit.check_geshi_autoit(spec, php, bad, early, current,
                                         {"one": (current, mini)})
        for bad in (mini.replace(b"and|abs", b"abs|and"), mini + mini):
            with self.assertRaises(ValueError):
                audit.check_geshi_autoit(spec, php, php, early, current,
                                         {"one": (current, bad)})
        with self.assertRaises(ValueError):
            audit.check_geshi_autoit(spec, php, php, early,
                                     current.replace(b"fn()", b"xx()"),
                                     {"one": (current, mini)})

    def test_alda_atom_ordered_literal_fields(self):
        cson = b"'name': 'Alda'\n'patterns': [\n  'match': 'a'\n  'name': 'x'\n]"
        raw = b'{"scopeName":"source.alda","patterns":[{"match":"a","name":"x"}]}'
        self.assertEqual(audit.alda_atom_fields(cson), audit.alda_json_fields(raw))
        self.assertNotEqual(audit.alda_atom_fields(cson.replace(b"'a'", b"'b'")),
                            audit.alda_json_fields(raw))
        self.assertNotEqual(audit.alda_atom_fields(cson),
                            audit.alda_json_fields(raw.replace(b'"match":"a","name":"x"',
                                                               b'"name":"x","match":"a"')))

    def test_alda_literal_delta_only_extended_whitespace(self):
        atom = b"'name': 'Alda'\n'patterns': [\n  'match': \"(?x) a\n    b\"\n  'name': 'x'\n]"
        raw = b'{"scopeName":"source.alda","patterns":[{"match":"(?x) a b","name":"x"}]}'
        self.assertEqual(audit.alda_literal_delta(atom, raw), (1, [0]))
        for bad in (raw.replace(b"a b", b"a c"), raw.replace(b'"name":"x"', b'"name":"y"')):
            with self.assertRaises(ValueError):
                audit.alda_literal_delta(atom, bad)
        body = b"this.$rules = {start: []};\nthis.normalizeRules();"
        self.assertEqual(audit.alda_rules_body(body), b"this.$rules = {start: []};\n")
        with self.assertRaises(ValueError):
            audit.alda_rules_body(body + body)

    def test_scite_literal_properties_no_expansion(self):
        raw = b"keywordclass.au3= and \\\n or\nkeywords2.$(file.patterns.au3)= abs\nkeywords3.$(file.patterns.au3)= @hour\n"
        groups = [["And", "Not"], ["@Hour"], ["Abs", "Ceil"], [], [], []]
        self.assertEqual(audit.scite_coverage(raw, groups),
                         [[2, 2, 2, 1], [1, 1, 2, 1], [1, 1, 1, 1]])
        for bad in (raw + b"keywordclass.au3=x\n",
                    raw.replace(b"and", b"$(other)")):
            with self.assertRaises(ValueError):
                audit.scite_coverage(bad, groups)

    def test_autoit_removal_candidate_preserves_patterns(self):
        plain = (b"var autoItKeywords = 'Abc|Def';\nvar atKeywords = 'Hour|Year';\n"
                 b'this.$rules = {start:[{keywordMap: {"constant.language": autoItKeywords}, regex: "\\\\w+\\\\b"},'
                 b'{keywordMap: {"variable.function": atKeywords}, regex: "@\\\\w+\\\\b"}]};')
        mini = (b'var a="Abc|Def",b="Hour|Year";this.$rules={start:['
                b'{keywordMap:{"constant.language":a},regex:"\\\\w+\\\\b"},'
                b'{keywordMap:{"variable.function":b},regex:"@\\\\w+\\\\b"}]};')
        npm_plain = plain.replace(b'keywordMap: {"', b'keywordMap: { "').replace(
            b'autoItKeywords}, regex', b'autoItKeywords }, regex').replace(
            b'atKeywords}, regex', b'atKeywords }, regex')
        for raw, minified in ((plain, False), (npm_plain, False), (mini, True)):
            report = audit.autoit_removal_candidate(raw, "Abc|Def", "Hour|Year", mini=minified)
            self.assertTrue(report["regex_order_preserved"])
            self.assertTrue(report["old_dictionary_strings_absent"])
            self.assertEqual(report["literal_regex_positions"], 2)
            self.assertGreater(report["removed_bytes"], 0)
            for bad in (raw + b"keywordMap:", raw + b"Abc|Def"):
                with self.assertRaises(ValueError):
                    audit.autoit_removal_candidate(bad, "Abc|Def", "Hour|Year", mini=minified)

    def test_pig_explicit_keyword_omissions(self):
        raw = (b'<plist><dict><key>patterns</key><array><dict>'
               b'<key>match</key><string>\\b(load|store|register|define|LOAD|STORE|REGISTER|DEFINE)\\b</string>'
               b'</dict><dict><key>match</key><string>\\b(int|long|float)\\b</string>'
               b'</dict></array></dict></plist>')
        # Use the same literal grammar prefixes as the scoped production gate.
        current = br'{regex:/\b(?:ASSERT|LOAD|STORE|OTHER)\b/},{regex:/\b(?:int|long|float|double)\b/}'
        spec = {"upstream_2009": "old", "upstream_2015": "new",
                "keyword_count": 4, "type_count": 3,
                "removed_keywords": ["REGISTER", "DEFINE"], "retained_keyword_count": 2}
        row = {"id": "pig", "grammar": None, "named_local_review": spec}
        report = audit.check_named_local_review(
            row, lambda pin: raw, current, current, {"one": (current, current)})
        self.assertEqual(report["retained_keyword_positions"], 2)
        for changed in (current.replace(b"LOAD|STORE", b"STORE|LOAD"),
                        current.replace(b"LOAD|STORE", b"LOAD|REGISTER|STORE")):
            with self.assertRaises(ValueError):
                audit.check_named_local_review(
                    row, lambda pin: raw, current, changed, {"one": (current, current)})

    def test_rdf_editable_exact_comment_only(self):
        raw = (b'{"uuid":"id","scopeName":"source.rdf","patterns":['
               b'{"match":"a"' + audit.RDF_SOURCE_COMMENT + b'}]}')
        self.assertEqual(audit.rdf_editable_patterns(raw), ("id", ["a"]))
        for bad in (raw.replace(audit.RDF_SOURCE_COMMENT, b""),
                    raw.replace(audit.RDF_SOURCE_COMMENT, b" /* arbitrary */"),
                    raw.replace(audit.RDF_SOURCE_COMMENT,
                                audit.RDF_SOURCE_COMMENT * 2),
                    raw.replace(b'"match":"a"', b'"match":"a","match":"b"')):
            with self.assertRaises(ValueError):
                audit.rdf_editable_patterns(bad)

    def test_vbscript_inherited_rejects_missing_legacy_witness(self):
        row = {"vbscript_inherited": {"php_2005": "php", "asp_2005": "asp",
                                      "legacy_markers": ['match = "a"', 'match = "b"']}}
        with self.assertRaisesRegex(ValueError, "original literal witness"):
            audit.check_vbscript_inherited(
                row, lambda pin: b'match = "a"', b"", {})

    def test_vbscript_legacy_variable_observed_conversion(self):
        old = r'match = "\\$[a-zA-Z_\x7f-\xff][a-zA-Z0-9_\x7f-\xff]*?\\>"'
        expected = r"(\$)[a-zA-Z_x7f-xff][a-zA-Z0-9_x7f-xff]*?\b"
        self.assertEqual(audit.vbscript_legacy_variable(old), expected)
        for bad in (old.replace(r"\\>", r"\\<"),
                    old.replace(r"\x7f", "x7f", 1),
                    old.replace(r"\\$", r"\\%")):
            with self.assertRaises(ValueError):
                audit.vbscript_legacy_variable(bad)

    def test_vbscript_scoped_mapper_literal_group(self):
        token = "support.constant.asp"
        self.assertEqual(audit.vbscript_mapper_group(
            b'{"support.constant.asp": "A|B" + "|C"}', token), "A|B|C")
        self.assertEqual(audit.vbscript_mapper_group(
            b'{"support.constant.asp":"A|B|C"}', token), "A|B|C")
        for bad in (b'{"support.constant.asp": "A" + getWords()}',
                    b'{"support.constant.asp":"A","support.constant.asp":"B"}',
                    b'{"support.constant.asp":"A B"}'):
            with self.assertRaises(ValueError):
                audit.vbscript_mapper_group(bad, token)

    def test_jade_historical_license_and_wrapper_scope(self):
        prefix = b"/* ***** BEGIN LICENSE BLOCK *****\n"
        end = audit.LICENSE_BLOCK_END
        first = prefix + b"old\n" + end + b"\n\ndefine(function() {});"
        second = prefix + b"new\n" + end + b"\n\ndefine(function() {});"
        self.assertNotEqual(audit.historical_ace_license_block(first),
                            audit.historical_ace_license_block(second))
        self.assertEqual(audit.historical_ace_wrapper_body(first),
                         audit.historical_ace_wrapper_body(second))
        for bad in (first.replace(end, b"missing"), first + end, b"junk" + first,
                    first.replace(b"define(function", b"other(function")):
            with self.assertRaises(ValueError):
                audit.historical_ace_wrapper_body(bad)

    def test_jade_historical_pattern_introduction_scope(self):
        def grammar(pattern):
            return (b'<plist version="1.0"><dict><key>patterns</key><array><dict>'
                    b'<key>match</key><string>' + pattern
                    + b'</string></dict></array></dict></plist>')
        before, after = {"revision": "before"}, {"revision": "after"}
        raws = {"before": grammar(b"old"), "after": grammar(b"new")}
        spec = [{"before": before, "after": after,
                 "author": "example", "patterns": ["new"]}]
        cached = lambda pin: raws[pin["revision"]]
        self.assertEqual(len(audit.check_pattern_introductions(spec, cached)), 1)
        raws["before"] = raws["after"]
        with self.assertRaises(ValueError):
            audit.check_pattern_introductions(spec, cached)

    def test_typescript_historical_mirror_and_sample_credit(self):
        original = b"original\r\n"
        mirrors = [original] * 3
        readme = b"Author: Microsoft Open Technologies, Inc.\nprovided as a sample"
        source = b"Microsoft's ST2 language file"
        others = [b"sublime-text-vi-emacs-typescript-enabled.aspx"] * 2
        audit.verify_typescript_mirrors(original, mirrors, readme, source, others)
        for bad_mirrors, bad_credit in (([original, original, b"original\n"], readme),
                                        (mirrors, b"unattributed"),
                                        (mirrors[:2], readme)):
            with self.assertRaises(ValueError):
                audit.verify_typescript_mirrors(original, bad_mirrors, bad_credit,
                                                source, others)

    def test_jade_distinct_history_and_comment_boundaries(self):
        import json
        from xml.sax.saxutils import escape

        patterns = [r"\)", r"\.[\w-]+", r"#[\w-]+", r"[#!]\{[^\}]+\}"]
        comments = ["$", r"^((?=(\1)([\w#\.]|$\n?))|^$\n?)", r"^(?!\1\s+)", r"^(\s*)(\:cdata)"]

        def grammar(values, label):
            return ("<plist><dict><key>patterns</key><array>" + "".join(
                "<dict><key>match</key><string>" + escape(v) + "</string></dict>" for v in values)
                + "</array><key>name</key><string>" + label + "</string></dict></plist>").encode()

        def js(values):
            return ("[" + ",".join("{regex:" + json.dumps(v) + "}" for v in values) + "]").encode()

        sequence = ["1000"] * 7 + ["0110"] + ["1110"] * 2 + ["1111"] * 11
        history = [grammar([p for p, bit in zip(patterns, mask) if bit == "1"], str(i))
                   for i, mask in enumerate(sequence)]
        origin = grammar(patterns + comments, "origin")
        delivered = js(patterns)
        current = delivered + b"/*" + js(comments) + b"*/" + b"/* empty */" * 6
        self.assertEqual(audit.jade_history_replay(history, origin, current, [delivered])[
            "retained_active_exact_count"], 4)
        for bad in (history[:-1], history[:1] * 21, [history[1], history[0]] + history[2:7]
                    + [grammar(patterns, "unexpected")] + history[8:]):
            with self.assertRaises(ValueError):
                audit.jade_history_replay(bad, origin, current, [delivered])
        with self.assertRaisesRegex(ValueError, "commented field relation"):
            audit.jade_history_replay(history, origin, current.replace(b"/*", b"//", 1), [delivered])
        with self.assertRaisesRegex(ValueError, "carrier relation"):
            audit.jade_history_replay(history, origin, current, [js(patterns[:-1])])

    def test_typescript_identifier_third_fragment_and_later_grant_boundary(self):
        import json
        from xml.sax.saxutils import escape

        fragment = r"[a-zA-Z0-9_?.$][\w?.$]*"
        class_pattern = r"(class|type)(\s+[a-zA-Z0-9_?.$][\w?.$]*)"

        def grammar(values, uuid="21e323af-f665-4161-96e7-5087d262557e"):
            return ("<plist><dict><key>uuid</key><string>" + uuid + "</string><key>patterns</key><array>"
                    + "".join("<dict><key>match</key><string>" + escape(v) + "</string></dict>" for v in values)
                    + "</array></dict></plist>").encode()

        def js(values):
            return ("[" + ",".join("{regex:" + json.dumps(v) + "}" for v in values) + "]").encode()

        early = [fragment, "a" + fragment + fragment]
        original, initial = grammar(early), js(early)
        history = [initial, js(early + ["b" + fragment + fragment]), js([class_pattern])]
        current = js([class_pattern])
        self.assertEqual(audit.typescript_identifier_replay(original, initial, history, current,
            [current], fragment, class_pattern)["layer_field_and_occurrence_counts"][-1], [1, 1])
        with self.assertRaisesRegex(ValueError, "fragment lineage drift"):
            audit.typescript_identifier_replay(original, initial, history, current,
                [js([fragment])], fragment, class_pattern)

        later = {name: grammar([f"p{i}" for i in range(unique)] + ["p0"] * (count - unique), uuid)
                 for name, count, unique, uuid in (
                     ("ms-st-2015", 64, 51, "6bca3b85-82b7-4828-9573-8b91192dffe6"),
                     ("ms-tm-2015", 99, 81, "ef98eb90-bf9b-11e4-bb52-0800200c9a66"),
                     ("ms-tm-2016", 286, 215, "ef98eb90-bf9b-11e4-bb52-0800200c9a66"))}
        licenses = [b"Apache License Version 2.0, January 2004"] * 2 + [b"MIT License Copyright (c) Microsoft Corporation"]
        readme = b"TypeScript-TmLanguage shared across multiple editors"
        result = audit.typescript_later_grammar_replay(original, current, later, licenses, readme, fragment)
        self.assertFalse(result["original_sample_grant_established"])
        with self.assertRaisesRegex(ValueError, "license or transfer witness"):
            audit.typescript_later_grammar_replay(original, current, later, licenses, b"unrelated", fragment)
        bad = dict(later)
        bad["ms-tm-2016"] = bad["ms-tm-2016"].replace(b">p1<", (">" + escape(fragment) + "<").encode())
        with self.assertRaisesRegex(ValueError, "pattern relation drift"):
            audit.typescript_later_grammar_replay(original, current, bad, licenses, readme, fragment)
