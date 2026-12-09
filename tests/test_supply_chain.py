"""Supply-chain evidence must fail closed on drift and incomplete scans."""
import json
import base64
import hashlib
import io
import tarfile
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.audit_supply_chain import (
    PACKAGE, NOTICE, source_inventory, sbom, query_osv, scan_queries, verify_legacy_relation,
    read_file, EMBEDDED, immutable_raw_url, git_blob_sha1, embedded_upstream_evidence,
    check_npm_notice_pin, verify_npm_notice, embedded_source_relation,
    textmate_snippet_collection, textmate_collection_records, textmate_plist_entry,
    SQLSERVER_SHARED_BLOCKS, SQLSERVER_REFERENCE_PATHS, SQLSERVER_REFERENCE_REV,
    validate_vala_history, VALA_LICENSE_PATH, VALA_REDCAR, VALA_REDCAR_REV,
)


class SupplyChainTests(unittest.TestCase):
    def test_read_file_accepts_canonical_relative_regular_file(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "nested").mkdir()
            (root / "nested" / "data.txt").write_bytes(b"expected")
            self.assertEqual(read_file(root, "nested/data.txt"), b"expected")

    def test_read_file_rejects_noncanonical_or_escaping_paths(self):
        with tempfile.TemporaryDirectory() as folder:
            parent = Path(folder)
            root = parent / "package"
            root.mkdir()
            (root / "nested").mkdir()
            (root / "nested" / "data.txt").write_bytes(b"inside")
            outside = parent / "outside.txt"
            outside.write_bytes(b"outside")
            for name in (
                "../outside.txt", "nested/../../outside.txt",
                outside.as_posix(), "/absolute.txt",
                "nested/../nested/data.txt", "nested/./data.txt",
                "./nested/data.txt", "nested//data.txt", "nested/data.txt/",
                r"nested\data.txt", r"..\outside.txt", "", ".",
                "C:/outside.txt", "C:outside.txt", "nested/data.txt:stream",
            ):
                with self.subTest(name=name):
                    with self.assertRaisesRegex(ValueError, "Invalid inventory path"):
                        read_file(root, name)

    def test_read_file_rejects_missing_files_and_directories(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "directory").mkdir()
            for name in ("missing.txt", "directory"):
                with self.subTest(name=name):
                    with self.assertRaisesRegex(ValueError, "Missing or unsafe inventory file"):
                        read_file(root, name)

    def test_read_file_rejects_file_and_parent_symlinks(self):
        with tempfile.TemporaryDirectory() as folder:
            parent = Path(folder)
            root = parent / "package"
            root.mkdir()
            inside = root / "inside"
            outside = parent / "outside"
            for directory in (inside, outside):
                directory.mkdir()
                (directory / "data.txt").write_bytes(b"existing")
            try:
                (root / "file-link").symlink_to(outside / "data.txt")
                (root / "dir-link").symlink_to(outside, target_is_directory=True)
                (root / "inner-link").symlink_to(inside, target_is_directory=True)
            except (OSError, NotImplementedError) as exc:
                self.skipTest("Symlink creation not supported: " + str(exc))
            for name in ("file-link", "dir-link/data.txt", "inner-link/data.txt"):
                with self.subTest(name=name):
                    with self.assertRaisesRegex(ValueError, "Missing or unsafe inventory file"):
                        read_file(root, name)

    def test_nord_and_one_dark_attribution(self):
        inv, vendor = source_inventory()
        for name, theme in (("nord", "nord_dark"), ("one-dark", "one_dark")):
            record = next(c for c in inv["embedded"]["components"]
                          if c["id"] == "ace-theme-" + name)
            self.assertEqual(record["status"], "partial")
            self.assertEqual(record["license"], "MIT")
            self.assertIsNone(record["version"])
            self.assertIsNone(record["ecosystem"])
            self.assertEqual([x["file"] for x in record["locations"]],
                             ["vendor/ace/theme-" + theme + ".js"])
            self.assertEqual(len(record["evidence"]), 5)
            self.assertEqual(len(record["notices"]), 1)
            self.assertEqual(inv["embedded"]["notices"][record["notices"][0]]["kind"],
                             "whole-file")

    def test_original_gruvbox_license_declaration_inventory(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-theme-gruvbox-original")
        self.assertEqual(record["status"], "partial")
        self.assertEqual(record["license"], "MIT")
        self.assertIsNone(record["version"])
        self.assertIsNone(record["ecosystem"])
        self.assertEqual({x["file"] for x in record["locations"]}, {
            "vendor/ace/theme-gruvbox.js",
            "vendor/ace/theme-gruvbox_dark_hard.js",
            "vendor/ace/theme-gruvbox_light_hard.js",
        })
        self.assertEqual(len(record["evidence"]), 7)
        declaration, template = record["notices"]
        self.assertEqual(inv["embedded"]["notices"][declaration]["kind"], "source-excerpt")
        self.assertEqual(inv["embedded"]["notices"][template]["kind"], "whole-file")
        self.assertIn(b"[MIT/X11][]", read_file(PACKAGE, declaration))
        self.assertIn(b"<year> <copyright holders>", read_file(PACKAGE, template))
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:ace-theme-gruvbox-original")
        self.assertNotIn("purl", component)
        self.assertNotIn("version", component)

    def test_zorba_jsoniq_scoped_attribution(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-zorba-jsoniq-grammar-material")
        self.assertEqual(record["status"], "partial")
        self.assertEqual(record["license"], "Apache-2.0")
        self.assertIsNone(record["version"])
        self.assertIsNone(record["ecosystem"])
        self.assertEqual([x["file"] for x in record["locations"]],
                         ["vendor/ace/mode-jsoniq.js"])
        self.assertEqual(len(record["notices"]), 3)
        license_path, header, master = record["notices"]
        for path, kind in ((license_path, "whole-file"),
                           (header, "source-excerpt"), (master, "source-excerpt")):
            with self.subTest(path=path):
                self.assertEqual(inv["embedded"]["notices"][path]["kind"], kind)
        self.assertIn(b"Copyright 2006-2008 The FLWOR Foundation.",
                      read_file(PACKAGE, header))
        self.assertIn(b"Copyright 2006-2011 The FLWOR Foundation",
                      read_file(PACKAGE, master))
        self.assertIn(b"Group of the ETH Zurich, Switzerland.",
                      read_file(PACKAGE, master))
        self.assertEqual([inv["embedded"]["notices"][path]["source_blob"]
                          for path in (license_path, header, master)], [
            "d645695673349e3947e8e5ae42332d0ac3164cd7",
            "82d0d96d6b8d55d593d1a4048b670a424664805e",
            "50cb1e898b46ac3dde498945bfdeb8fe3b27c669"])
        self.assertFalse(any(q["package"]["name"] == record["name"]
                             for q in scan_queries(inv, [])))
        shipped_notice = read_file(PACKAGE, "third_party/NOTICE.md")
        self.assertIn(b"JSONPredefinedCharRef and QuotString were adapted", shipped_notice)
        self.assertIn(b"unrelated FlexLexer.h notice entry", shipped_notice)
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:ace-zorba-jsoniq-grammar-material")
        self.assertNotIn("version", component)
        self.assertNotIn("purl", component)


    def test_w3c_document_specific_attribution(self):
        inv, vendor = source_inventory()
        cid = "ace-w3c-grammar-lineage-review"
        record = next(c for c in inv["embedded"]["components"] if c["id"] == cid)
        self.assertEqual((record["parent"], record["kind"], record["status"],
                          record["license"], record["version"], record["ecosystem"]),
                         ("ace", "review", "partial", None, None, None))
        self.assertEqual(record["notices"], [])
        self.assertEqual(record["locations"], [
            {"file": "vendor/ace/mode-xquery.js",
             "marker": "/node_modules/xqlint/lib/lexers/XQueryTokenizer.js"},
            {"file": "vendor/ace/mode-jsoniq.js",
             "marker": "/node_modules/xqlint/lib/lexers/JSONiqTokenizer.js"}])
        self.assertEqual(len(record["evidence"]), 5)
        self.assertNotIn("embedded:" + cid,
                         {c["bom-ref"] for c in sbom(inv, vendor)["components"]})
        self.assertFalse(any(q["package"]["name"] == record["name"]
                             for q in scan_queries(inv, [])))
        notice = read_file(PACKAGE, "third_party/NOTICE.md").decode("utf-8")
        block = notice.split("W3C document-specific attribution (R5.7b; review-open):", 1)[1]
        block = block.split("R5.6d.1:", 1)[0]
        self.assertIn("https://www.w3.org/copyright/document-license-2015/", block)
        self.assertIn("https://www.w3.org/news/2015/w3c-updates-general-document-license/", block)
        self.assertIn("https://www.w3.org/copyright/document-license-2023/", block)
        self.assertIn("exact historical source editions are not established", block)
        rows = (
            ("XQuery 3.0: An XML Query Language", "W3C Working Draft", "2011-12-13",
             "https://www.w3.org/TR/2011/WD-xquery-30-20111213/", "2011"),
            ("XQuery Update Facility 1.0", "W3C Recommendation", "2011-03-17",
             "https://www.w3.org/TR/2011/REC-xquery-update-10-20110317/", "2011"),
            ("XQuery Update Facility 3.0", "W3C First Public Working Draft", "2011-12-13",
             "https://www.w3.org/TR/2011/WD-xquery-update-30-20111213/", "2011"),
            ("XQuery and XPath Full Text 1.0", "W3C Recommendation", "2011-03-17",
             "https://www.w3.org/TR/2011/REC-xpath-full-text-10-20110317/", "2011"),
            ("XQuery Scripting Extension 1.0", "W3C Working Draft", "2010-04-08",
             "https://www.w3.org/TR/2010/WD-xquery-sx-10-20100408/", "2010"),
        )
        self.assertEqual(block.count("Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang)."), len(rows))
        for title, status, date, uri, year in rows:
            with self.subTest(document=uri):
                expected = (
                    f"- **{title}** — {status}, {date}.\n"
                    f"  {uri}\n"
                    f"  Original copyright: Copyright © {year} W3C® "
                    "(MIT, ERCIM, Keio), All Rights Reserved. "
                    "W3C liability, trademark and document use rules apply.\n"
                    "  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). "
                    "This software or document includes material copied from or derived from "
                    f"{title} ({uri}).")
                self.assertEqual(block.count(expected), 1)

    def test_indent_finder_scoped_reference(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-indent-finder-lineage-review")
        self.assertEqual((record["kind"], record["status"], record["license"],
                          record["version"], record["ecosystem"]),
                         ("review", "partial", None, None, None))
        self.assertEqual(record["locations"],
                         [{"file": "vendor/ace/ext-whitespace.js", "marker": "$detectIndentation"}])
        self.assertEqual(len(record["evidence"]), 11)
        self.assertEqual(record["notices"],
                         ["third_party/licenses/embedded/indent-finder-bsd-reference.txt"])
        raw = read_file(PACKAGE, record["notices"][0])
        self.assertEqual(git_blob_sha1(raw), "0343095b2492f59091f2d645c0f02a98b242be61")
        self.assertIn(b"Copyright 2002 Philippe Fremy", raw)
        self.assertIn(b"FREEBSD\nPROJECT OR CONTRIBUTORS", raw)
        self.assertIn(b"POSSIBILITY OF SUCH DAMAGE.", raw)
        self.assertEqual(git_blob_sha1(read_file(PACKAGE, "vendor/ace/ext-whitespace.js")),
                         "c68c6f9d99254df85418501a53380a239775e585")
        self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))
        bom = sbom(inv, vendor)
        self.assertFalse(any(c["name"] == record["name"] for c in bom["components"]))
        self.assertIn(b"Philippe Fremy", read_file(PACKAGE, "third_party/NOTICE.md"))

    def test_rstudio_scoped_bsd_attribution(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        record = records["ace-rstudio-mode-contributions"]
        self.assertEqual((record["license"], record["status"], record["version"], record["ecosystem"]),
                         ("BSD-3-Clause", "partial", None, None))
        self.assertEqual(record["notices"], ["vendor/licenses/ace.txt"])
        self.assertEqual(len(record["locations"]), 4)
        self.assertEqual(len(record["evidence"]), 37)
        self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))
        root = read_file(PACKAGE, record["notices"][0])
        self.assertEqual(git_blob_sha1(root), "4760be2a6220cf545129b233e20574f2a7bb630e")
        self.assertIn(b"Copyright (C) 2009-11 by RStudio, Inc.",
                      read_file(PACKAGE, "third_party/NOTICE.md"))
        relations = [r for r in inv["embedded"]["source_relationships"]
                     if r["relation"] == "ace-rstudio-bsd-truncated-header"]
        self.assertEqual(len(relations), 8)
        self.assertEqual(len({r["container"]["url"] for r in relations}), 8)
        built = {p["url"].rsplit("/", 1)[-1]: p["git_blob"] for p in record["evidence"]
                 if "/src-min-noconflict/" in p["url"]}
        self.assertEqual(set(built), {"mode-r.js", "mode-rdoc.js", "mode-rhtml.js", "mode-tex.js"})
        for name, blob in built.items():
            self.assertEqual(git_blob_sha1(read_file(PACKAGE, "vendor/ace/" + name)), blob)

    def test_rstudio_bsd_header_relation_is_bounded(self):
        root = read_file(PACKAGE, "vendor/licenses/ace.txt")
        suffix = b"THIS\nSOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.\n"
        self.assertTrue(root.endswith(suffix))
        prefix = root[:-len(suffix)].rstrip()
        # The root wraps the final word THIS differently from the source header.
        header = (b"/*\n * Copyright (C) 2009-11 by RStudio, Inc.\n"
                  b" * Distributed under the BSD license:\n *\n"
                  + b"\n".join(b" * " + line for line in prefix.splitlines())
                  + b"\n */\nvar unrelated = 1;\n")
        relation = "ace-rstudio-bsd-truncated-header"
        self.assertTrue(embedded_source_relation(root, header, relation))
        for bad in (header.replace(b"2009-11", b"2009-12"),
                    header.replace(b"without", b"with", 1),
                    header.replace(b"USE OF", b"USE"),
                    b"var unrelated = 0;\n" + header,
                    header.replace(b" */", b" * THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.\n */")):
            with self.subTest(bad=bad[:100]):
                self.assertFalse(embedded_source_relation(root, bad, relation))
        self.assertFalse(embedded_source_relation(root.replace(b"SUCH DAMAGE", b"DAMAGE"), header, relation))

    def test_residual_scoped_attribution(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        bom = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        for cid, filename, blob, notice, copyright_marker in (
            ("ace-codemirror-vim", "keybinding-vim.js",
             "c7be3e30bf8ecbd0fac7ad74216d760d73fc775d",
             "codemirror-vim-mit-reference.txt", b"Copyright (C) 2017 by Marijn Haverbeke"),
            ("ace-vscode-diff-bundle", "ext-diff.js",
             "5f80e4a9b4251a8dbe322e2d85e211fa81df4ac2",
             "vscode-diff-mit.txt", b"Copyright (c) 2015 - present Microsoft Corporation"),
            ("ace-emmet-sublime-lineage-review", "ext-emmet.js",
             "794aa6e6c87f42a81c152cb51461450aeaea452e",
             "emmet-sublime-mit-reference.txt", b"Copyright (c) 2012 Sergey Chikuyonok"),
        ):
            with self.subTest(component=cid):
                record = records[cid]
                self.assertEqual((record["status"], record["version"], record["ecosystem"]),
                                 ("partial", None, None))
                self.assertEqual([x["file"] for x in record["locations"]],
                                 ["vendor/ace/" + filename])
                self.assertEqual(git_blob_sha1(read_file(PACKAGE, "vendor/ace/" + filename)), blob)
                expected = ["third_party/licenses/embedded/" + notice]
                if cid == "ace-codemirror-vim":
                    expected += ["third_party/licenses/embedded/codemirror-vim-2014-mit.txt",
                                 "third_party/licenses/embedded/codemirror-vim-replit-mit.txt"]
                self.assertEqual(record["notices"], expected)
                # Cross-check the minified evidence pin against delivered bytes.
                built = [pin for pin in record["evidence"]
                         if pin["url"].endswith("/src-min-noconflict/" + filename)]
                self.assertEqual(len(built), 1)
                self.assertEqual(built[0]["git_blob"],
                                 git_blob_sha1(read_file(PACKAGE, "vendor/ace/" + filename)))
                self.assertIn(copyright_marker, read_file(PACKAGE, record["notices"][0]))
                self.assertFalse(any(q["package"]["name"] == record["name"]
                                     for q in scan_queries(inv, [])))
                if cid.endswith("-review"):
                    self.assertEqual((record["kind"], record["license"]), ("review", None))
                    self.assertNotIn("embedded:" + cid, bom)
                else:
                    self.assertEqual(record["license"], "MIT")
                    c = bom["embedded:" + cid]
                    self.assertEqual(c["licenses"], [{"expression": "MIT"}])
                    self.assertNotIn("version", c)
                    self.assertNotIn("purl", c)
        rows = [r for r in inv["embedded"]["source_relationships"]
                if r["relation"] == "ace-vscode-diff-generated-prefix"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["upstream"]["git_blob"],
                         "ffea1f36e2fad3c537145341732d95b24c5264be")
        self.assertEqual(rows[0]["container"]["git_blob"],
                         "a133bfc925cb7feeb3ba578b23021eea15d7eeb5")

    def test_vim_historical_and_successor_attribution(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-codemirror-vim")
        prefix = "third_party/licenses/embedded/"
        for filename, blob, marker in (
            ("codemirror-vim-2014-mit.txt", "d21bbea5a6338dde8895b5293d8bc125ac2fb6c4",
             b"Copyright (C) 2014 by Marijn Haverbeke"),
            ("codemirror-vim-replit-mit.txt", "3af12e62d9b6de4259803e6afabae22ccd35ad7c",
             b"Copyright (C) 2018-2021 by Marijn Haverbeke"),
        ):
            path = prefix + filename
            self.assertIn(path, record["notices"])
            raw = read_file(PACKAGE, path)
            self.assertIn(marker, raw)
            self.assertEqual(git_blob_sha1(raw), blob)
            self.assertEqual(inv["embedded"]["notices"][path]["source_blob"], blob)
        raw = read_file(PACKAGE, "vendor/ace/keybinding-vim.js")
        self.assertIn(b"langmap", raw)
        self.assertIn(b"remapCtrl", raw)
        rows = [r for r in inv["embedded"]["source_relationships"]
                if r["relation"] == "ace-vim-parse-langmap-three-lines"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["upstream"]["git_blob"],
                         "9d243cc702e198ff40046960a43b00c98606fc83")
        self.assertEqual(rows[0]["container"]["git_blob"],
                         "b0c829fd3164ebdfb075333b7b53793ee6ac47f2")
        c = next(c for c in sbom(inv, vendor)["components"]
                 if c["bom-ref"] == "embedded:ace-codemirror-vim")
        self.assertEqual(c["licenses"], [{"expression": "MIT"}])
        self.assertNotIn("version", c)
        self.assertNotIn("purl", c)

    def test_vim_parse_langmap_relation_is_bounded(self):
        relation = "ace-vim-parse-langmap-three-lines"
        left = [b"line %d" % i for i in range(31)]
        left[0] = b"function parseLangmap(langmapString, remapCtrl) {"
        left[11] = b"if (langmapString == '') return { keymap: keymap, string: '', remapCtrl: remapCtrl };"
        left[29] = b"return { keymap: keymap, string: langmapString, remapCtrl: remapCtrl };"
        left[30] = b"}"
        right = left.copy()
        right[0] = b"function parseLangmap(langmapString) {"
        right[11] = b"if (!langmapString) return { keymap: keymap, string: '' };"
        right[29] = b"return { keymap: keymap, string: langmapString };"
        def encode(lines):
            return b"\n".join(b"    " + x if i in (0, 30) else b"      " + x
                              for i, x in enumerate(lines)) + b"\n"
        a, b = encode(left), encode(right)
        self.assertTrue(embedded_source_relation(a, b, relation))
        for bad in (b.replace(b"line 12\n", b"changed\n", 1),
                    b + b, b.replace(right[11], b"changed", 1),
                    b.replace(b"      line 15\n", b"", 1)):
            self.assertFalse(embedded_source_relation(a, bad, relation))

    def test_vscode_diff_generated_prefix_is_bounded(self):
        relation = "ace-vscode-diff-generated-prefix"
        stamp = b"// autogenerated from vscode-diff-bundle@1.1.1 with command build"
        end = b"// end autogenerated"
        wrapper = b'var AceRange = require("../../../range").Range;'
        lines = [stamp] + [("line %d" % i).encode() for i in range(2360)] + [end]
        left = b"\n".join(lines) + b"\n"
        right = b"\r\n".join(b"  " + line for line in lines) + b"\r\n\r\n" + wrapper + b"\n"
        self.assertTrue(embedded_source_relation(left, right, relation))
        for bad in (right.replace(b"line 42\r\n", b"line X\r\n", 1),
                    b"prefix\n" + right, right.replace(end, b"// different end"),
                    right + stamp + b"\n", right.replace(wrapper, b"other wrapper")):
            self.assertFalse(embedded_source_relation(left, bad, relation))
        self.assertFalse(embedded_source_relation(b"short\n", right, relation))

    def test_source_inventory_and_bom(self):
        inv, vendor = source_inventory()
        self.assertEqual(len(inv["components"]), 7)
        self.assertEqual(len(vendor["resources"]), 492)
        bom = sbom(inv, vendor)
        self.assertEqual(bom["bomFormat"], "CycloneDX")
        self.assertEqual(next(c for c in bom["components"] if c["bom-ref"] == "asset:ace")["version"], "1.45.2")
        self.assertEqual(next(c for c in bom["components"] if c["bom-ref"] == "asset:js-yaml")["version"], "4.3.2")
        embedded = [c for c in bom["components"] if c["bom-ref"].startswith("embedded:")]
        self.assertNotIn("embedded:ace-jshint", {c["bom-ref"] for c in embedded})
        self.assertNotIn("embedded:ace-iplastic-embedded-icc-review", {c["bom-ref"] for c in embedded})
        self.assertIn("embedded:ace-legacy-linters", next(d for d in bom["dependencies"]
                      if d["ref"] == "asset:ace")["dependsOn"])
        yaml = next(c for c in embedded if c["bom-ref"] == "embedded:ace-yaml-parser")
        self.assertEqual(yaml["name"], "yaml")
        self.assertEqual(yaml["version"], "2.8.3")
        self.assertEqual(yaml["purl"], "pkg:npm/yaml@2.8.3")
        self.assertEqual(inv["legacy_archive_locks"]["js-yaml.min.js"]["relation"], "exact")
        self.assertEqual(len(inv["embedded"]["worker_review"]), 6)
        for theme, count in (("tomorrow", 9), ("solarized", 2), ("gruvbox-hard", 2)):
            record = next(c for c in inv["embedded"]["components"] if c["id"] == "ace-theme-" + theme)
            self.assertEqual(record["status"], "partial")
            self.assertEqual(len(record["locations"]), count)
            self.assertIsNone(record["ecosystem"])
            self.assertEqual(record["license"], "MIT")
            self.assertEqual(len(record["notices"]), 1)
            self.assertEqual(inv["embedded"]["notices"][record["notices"][0]]["kind"], "whole-file")
        tomorrow = next(c for c in inv["embedded"]["components"] if c["id"] == "ace-theme-tomorrow")
        self.assertIn({"file": "vendor/ace/theme-github_dark.js", "marker": "ace/theme/github_dark"}, tomorrow["locations"])
        for name in ("cloud9_night", "cloud9_night_low_color", "terminal"):
            self.assertIn({"file": "vendor/ace/theme-" + name + ".js",
                           "marker": "ace/theme/" + name}, tomorrow["locations"])
        self.assertNotIn({"file": "vendor/ace/theme-cloud_editor_dark.js",
                          "marker": "ace/theme/cloud_editor_dark"}, tomorrow["locations"])
        self.assertEqual(tomorrow["notices"], ["third_party/licenses/embedded/tomorrow-theme-mit.txt"])
        historical = json.loads((PACKAGE.parent / "docs/history/ace-1.9.6-embedded.json").read_text("utf-8"))
        self.assertIn("ace-jshint", {c["id"] for c in historical["components"]})
        for retired in ("ace-coffee", "ace-luaparse", "ace-xml-lodash", "ace-xml-chevrotain"):
            self.assertNotIn("embedded:" + retired, {c["bom-ref"] for c in embedded})
        self.assertIn("embedded:ace-xqlint", {c["bom-ref"] for c in embedded})
        esrecurse = next(c for c in embedded if c["bom-ref"] == "embedded:ace-esrecurse")
        self.assertEqual(esrecurse["version"], "4.3.0")
        self.assertEqual(esrecurse["purl"], "pkg:npm/esrecurse@4.3.0")
        l10n = next(c for c in embedded if c["bom-ref"] == "embedded:ace-vscode-l10n")
        self.assertEqual(l10n["version"], "0.0.18")
        self.assertEqual(l10n["purl"], "pkg:npm/%40vscode/l10n@0.0.18")
        expected_candidates = {
          "ace-babel-parser": [
                    "@babel/parser",
                    "7.29.2"
          ],
          "ace-code": [
                    "ace-code",
                    "1.43.6"
          ],
          "ace-eslint-scope": [
                    "eslint-scope",
                    "9.1.2"
          ],
          "ace-esrecurse": [
                    "esrecurse",
                    "4.3.0"
          ],
          "ace-estraverse": [
                    "estraverse",
                    "5.3.0"
          ],
          "ace-globals": [
                    "globals",
                    "14.0.0"
          ],
          "ace-yaml-parser": [
                    "yaml",
                    "2.8.3"
          ],
          "ace-htmlhint": [
                    "htmlhint",
                    "1.9.2"
          ],
          "ace-jsonc-parser": [
                    "jsonc-parser",
                    "3.3.1"
          ],
          "ace-vscode-css-languageservice": [
                    "vscode-css-languageservice",
                    "6.3.10"
          ],
          "ace-vscode-json-languageservice": [
                    "vscode-json-languageservice",
                    "5.7.2"
          ],
          "ace-vscode-languageserver-textdocument": [
                    "vscode-languageserver-textdocument",
                    "1.0.12"
          ],
          "ace-vscode-languageserver-types": [
                    "vscode-languageserver-types",
                    "3.17.5"
          ],
          "ace-vscode-uri": [
                    "vscode-uri",
                    "3.1.0"
          ],
          "ace-vscode-l10n": [
                    "@vscode/l10n",
                    "0.0.18"
          ]
}
        for cid, (name, version) in expected_candidates.items():
            record = next(c for c in embedded if c["bom-ref"] == "embedded:" + cid)
            self.assertEqual((record["name"], record["version"]), (name, version))
            self.assertEqual(record["purl"], "pkg:npm/" + name.replace("@", "%40") + "@" + version)
            self.assertTrue(record["licenses"])
        self.assertEqual(sum(n["kind"] == "npm-archive-member" for n in inv["embedded"]["notices"].values()), 15)
        refs = [c["bom-ref"] for c in bom["components"]]
        self.assertEqual(len(refs), len(set(refs)))
        self.assertEqual("2.136", next(c for c in bom["components"]
                                        if c["bom-ref"] == "asset:roboto")["version"])
        self.assertEqual(bom, sbom(inv, vendor))

    def mutate(self, action, message):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "package"
            shutil.copytree(PACKAGE, target)
            action(target)
            with self.assertRaisesRegex(ValueError, message):
                source_inventory(target)

    def mutate_embedded(self, edit, message):
        def action(root):
            path = root / EMBEDDED
            data = json.loads(path.read_text("utf-8"))
            edit(data)
            path.write_text(json.dumps(data), encoding="utf-8")
        self.mutate(action, message)

    def test_embedded_missing_notice_and_marker_rejected(self):
        def no_notice(doc):
            next(c for c in doc["components"] if c["id"] == "mat-hammer")["notices"] = []
        self.mutate_embedded(no_notice, "Missing embedded license notice")
        def wrong_marker(doc):
            doc["components"][0]["locations"][0]["marker"] = "never-present-marker-58ef5"
        self.mutate_embedded(wrong_marker, "Embedded marker missing")

    def test_embedded_parent_and_worker_coverage(self):
        def wrong_parent(doc):
            doc["components"][0]["parent"] = "jquery"
        self.mutate_embedded(wrong_parent, "Embedded container does not belong to parent")
        def missing_worker(doc):
            del doc["worker_review"]["vendor/ace/worker-yaml.js"]
        self.mutate_embedded(missing_worker, "Incomplete Ace worker review")
        def wrong_relationship(doc):
            doc["source_relationships"].append({"relation": "loosely-normalized"})
        self.mutate_embedded(wrong_relationship, "Unknown embedded source relationship")

    def test_embedded_notice_bytes_are_pinned(self):
        self.mutate(lambda root: (root / "third_party/licenses/embedded/ace-legacy-linters.txt")
                    .write_bytes(b"changed"), "SHA256 mismatch")

    def test_upstream_pin_is_immutable_and_mismatch_fails(self):
        url = "https://github.com/owner/repo/blob/" + "a" * 40 + "/LICENSE"
        self.assertEqual(immutable_raw_url(url),
                         "https://raw.githubusercontent.com/owner/repo/" + "a" * 40 + "/LICENSE")
        for invalid in (url.replace("a" * 40, "master"), url + "?raw=1",
                        url.replace("/LICENSE", "/../LICENSE"), "https://example.invalid/a"):
            with self.subTest(url=invalid), self.assertRaises(ValueError):
                immutable_raw_url(invalid)
        inv, _ = source_inventory()
        bad = b"not the pinned source"
        with self.assertRaisesRegex(ValueError, "Embedded upstream Git blob mismatch") as ctx:
            embedded_upstream_evidence(inv, fetch=lambda url: bad)
        message = str(ctx.exception)
        first = inv["embedded"]["components"][0]["evidence"][0]
        self.assertIn("expected " + first["git_blob"], message)
        self.assertIn("actual " + git_blob_sha1(bad), message)
        self.assertIn("bytes " + str(len(bad)), message)
        self.assertIn("sha256 " + hashlib.sha256(bad).hexdigest(), message)
        self.assertEqual(git_blob_sha1(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")

    def test_npm_notice_exact_archive_and_member(self):
        local = b"original notice\r\n"

        def fixture(duplicate=False, link=False, wrong_identity=False):
            buffer = io.BytesIO()
            with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
                items = [("package/package.json", json.dumps({
                    "name": "wrong" if wrong_identity else "@scope/pkg",
                    "version": "1.2.3"}).encode()), ("package/LICENSE", local)]
                if duplicate:
                    items.append(items[-1])
                for name, payload in items:
                    info = tarfile.TarInfo(name)
                    if link and name.endswith("LICENSE"):
                        info.type = tarfile.SYMTYPE
                        info.linkname = "package/package.json"
                        archive.addfile(info)
                    else:
                        info.size = len(payload)
                        archive.addfile(info, io.BytesIO(payload))
            raw = buffer.getvalue()
            pin = {"name": "@scope/pkg", "version": "1.2.3", "member": "package/LICENSE",
                   "tarball": "https://registry.npmjs.org/@scope/pkg/-/pkg-1.2.3.tgz",
                   "archive_sha256": hashlib.sha256(raw).hexdigest(),
                   "npm_integrity": "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode(),
                   "sha256": hashlib.sha256(local).hexdigest()}
            return pin, raw

        pin, raw = fixture()
        self.assertEqual(verify_npm_notice(pin, raw, local)["relation"], "exact-archive-reference-member")
        for change in ({"tarball": "https://example.invalid/a"}, {"member": "package/../LICENSE"},
                       {"npm_integrity": "invalid"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_npm_notice_pin({**pin, **change})
        with self.assertRaisesRegex(ValueError, "archive mismatch"):
            verify_npm_notice(pin, raw + b"x", local)
        with self.assertRaisesRegex(ValueError, "bytes mismatch"):
            verify_npm_notice(pin, raw, local.replace(b"\r\n", b"\n"))
        for options, message in (({"duplicate": True}, "duplicate"),
                                 ({"link": True}, "duplicate"),
                                 ({"wrong_identity": True}, "identity mismatch")):
            altered, payload = fixture(**options)
            with self.subTest(options=options), self.assertRaisesRegex(ValueError, message):
                verify_npm_notice(altered, payload, local)

    def test_legacy_bytes_and_notice_hashes(self):
        for name in ("js-yaml.min.js", "third_party/licenses/roboto.txt"):
            with self.subTest(name=name):
                self.mutate(lambda root: (root / name).write_bytes(b"changed"),
                            "SHA256 mismatch")

    def test_vendor_metadata_drift(self):
        self.mutate(lambda root: (root / "vendor/manifest.json").write_text("{}"),
                    "SHA256 mismatch")

    def test_unowned_component(self):
        def action(root):
            path = root / NOTICE
            data = json.loads(path.read_text())
            data["components"] = [c for c in data["components"] if c["id"] != "roboto"]
            path.write_text(json.dumps(data))
        self.mutate(action, "Incomplete third-party ownership")

    def test_xqlint_and_rex_scoped_author_grants(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        x = records["ace-xqlint"]
        rex = records["ace-rex-generated-tokenizers"]
        prefix = "third_party/licenses/embedded/"
        self.assertEqual(x["notices"], [prefix + "xqlint-reference.txt"])
        self.assertEqual(rex["notices"], [
            prefix + "rex-2014-xquery-generator-notice.txt",
            prefix + "rex-2014-jsoniq-generator-notice.txt",
            prefix + "rex-current-license-reference.txt"])
        self.assertIn("https://github.com/wcandillon/xqlint/issues/131#issuecomment-7277922671", x["note"])
        self.assertIn("https://github.com/GuntherRademacher/rex-parser-generator/issues/80#issuecomment-7224280132", rex["note"])
        bom = sbom(inv, vendor)
        dependencies = next(d["dependsOn"] for d in bom["dependencies"]
                            if d["ref"] == "asset:ace")
        for record in (x, rex):
            self.assertEqual((record["parent"], record["kind"], record["status"],
                              record["license"], record["version"], record["ecosystem"]),
                             ("ace", "library", "partial", "Apache-2.0", None, None))
            self.assertEqual([loc["file"] for loc in record["locations"]],
                             ["vendor/ace/mode-xquery.js", "vendor/ace/mode-jsoniq.js"])
            ref = "embedded:" + record["id"]
            self.assertIn(ref, dependencies)
            component = next(c for c in bom["components"] if c["bom-ref"] == ref)
            self.assertEqual(component["licenses"], [{"expression": "Apache-2.0"}])
            self.assertNotIn("version", component)
            self.assertNotIn("purl", component)
            self.assertFalse(any(q["package"]["name"] == record["name"]
                                 for q in scan_queries(inv, [])))
        for lang, tokenizer, blob in (
                ("xquery", "XQueryTokenizer", "4d2b8f6870eab5e565d059a78c3758b97124f5c2"),
                ("jsoniq", "JSONiqTokenizer", "afb8381588080c01ba4566cbaf7427075447bed8")):
            path = "vendor/ace/mode-" + lang + ".js"
            raw = read_file(PACKAGE, path)
            module = "/node_modules/xqlint/lib/lexers/"
            self.assertEqual(git_blob_sha1(raw), blob)
            self.assertIn({"file": path, "marker": module + "lexer.js"}, x["locations"])
            self.assertIn({"file": path, "marker": module + tokenizer + ".js"}, rex["locations"])
            self.assertIn((module + lang + "_lexer.js").encode(), raw)
            self.assertIn((module + tokenizer + ".js").encode(), raw)
            header = read_file(PACKAGE, prefix + "rex-2014-" + lang + "-generator-notice.txt")
            self.assertIn(b"REx v5.30", header)
            self.assertIn(b"Gunther Rademacher", header)
            self.assertIn((tokenizer + ".ebnf").encode(), header)
        self.assertEqual(records["ace-browser-pack-prelude"]["license"], "MIT")
        self.assertEqual(records["ace-zorba-jsoniq-grammar-material"]["status"], "partial")
        exide = records["ace-exide-mode-lineage-review"]
        self.assertEqual((exide["kind"], exide["status"], exide["license"]),
                         ("review", "partial", None))
        self.assertNotIn("embedded:ace-exide-mode-lineage-review",
                         {c["bom-ref"] for c in bom["components"]})
        notice = read_file(PACKAGE, "third_party/NOTICE.md")
        self.assertIn(b"William Candillon, author of XQLint", notice)
        self.assertIn(b"Apache-2.0 elected for these REx-generated portions", notice)
        self.assertIn(b"no blanket Apache-2.0 assignment", notice)

    def test_bounded_xqlint_and_browser_pack_relations(self):
        original = b"var A = require('./a');\nvar B = require('./b');"
        renamed = original.replace(b"require(", b"_dereq_(")
        self.assertTrue(embedded_source_relation(original, b"head\n" + renamed + b"\ntail",
                                                  "xqlint-two-require-renames"))
        self.assertFalse(embedded_source_relation(original, renamed.replace(b"./b", b"./c"),
                                                   "xqlint-two-require-renames"))
        with self.assertRaisesRegex(ValueError, "require count"):
            embedded_source_relation(original + b"\nrequire('c');", renamed, "xqlint-two-require-renames")
        prelude = b"// comment\n(function outer () {\n\n    return newRequire;\n})\n"
        adapted = b"(function outer () {\n    return newRequire(entry[0]);\n})"
        prefix = b"define(function(require, exports, module) {\nmodule.exports = "
        container = prefix + adapted + b"\n({})\n});"
        self.assertTrue(embedded_source_relation(prelude, container, "browser-pack-standalone-prelude"))
        for wrong in (b"prefix" + container, container.replace(b"entry[0]", b"entry[1]")):
            self.assertFalse(embedded_source_relation(prelude, wrong, "browser-pack-standalone-prelude"))
        with self.assertRaisesRegex(ValueError, "return count"):
            embedded_source_relation(prelude + b"return newRequire;", container,
                                     "browser-pack-standalone-prelude")

    def test_historical_theme_wrapper_relation(self):
        original = (b"/* ***** BEGIN LICENSE BLOCK *****\n"
                    b"Copyright 2011 Irakli Gozalishvili.\n"
                    b"***** END LICENSE BLOCK ***** */\n\n"
                    b"define(function(require, exports, module) {\n\n"
                    b'exports.isDark = true;\nexports.cssClass = "ace-gruvbox";\n'
                    b'exports.cssText = require("../requirejs/text!./gruvbox.css");\n\n'
                    b'var dom = require("../lib/dom");\n'
                    b"dom.importCssString(exports.cssText, exports.cssClass);\n\n});\n")
        current = (b'exports.isDark = true;\nexports.cssClass = "ace-gruvbox";\n'
                   b'exports.cssText = require("./gruvbox-css");\n\n'
                   b'var dom = require("../lib/dom");\n'
                   b"dom.importCssString(exports.cssText, exports.cssClass, false);\n")
        relation = "ace-theme-wrapper-amd-to-commonjs"
        self.assertTrue(embedded_source_relation(original, current, relation))
        for changed in (current + b"evil();", current.replace(b"true", b"false"),
                        current.replace(b"gruvbox-css", b"chaos-css")):
            self.assertFalse(embedded_source_relation(original, changed, relation))
        self.assertFalse(embedded_source_relation(original + b"evil();", current, relation))

    def test_historical_gruvbox_css_relation(self):
        old = b".ace-gruvbox { color: red; }"
        suffix = "\n\n.ace-gruvbox .ace_indent-guide-active {\n  background: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAACCAYAAACZgbYnAAAAEklEQVQIW2PQ1dX9zzBz5sz/ABCcBFFentLlAAAAAElFTkSuQmCC) right repeat-y;\n}\n`;\n"
        current = b"module.exports = `" + old + suffix.encode("ascii")
        relation = "ace-gruvbox-css-indent-guide"
        self.assertTrue(embedded_source_relation(old, current, relation))
        self.assertFalse(embedded_source_relation(old, current + b"extra", relation))
        self.assertFalse(embedded_source_relation(old.replace(b"red", b"blue"), current, relation))

    def test_legacy_relationship_is_exact(self):
        verify_legacy_relation(b"a\n", b"a", "missing-final-lf")
        verify_legacy_relation(b"a\xc2\xa0b\n", b"a b", "one-nbsp-to-space-and-missing-final-lf")
        verify_legacy_relation(b"npm", b"git", "exact-git-release-file-not-npm-member", b"git")
        for upstream, local, relation, git_raw in (
            (b"a\n", b"b", "missing-final-lf", None),
            (b"a\xc2\xa0b\xc2\xa0c\n", b"a b c", "one-nbsp-to-space-and-missing-final-lf", None),
            (b"npm", b"local", "exact-git-release-file-not-npm-member", b"other"),
        ):
            with self.subTest(relation=relation):
                with self.assertRaisesRegex(ValueError, "Unexpected legacy JS relationship"):
                    verify_legacy_relation(upstream, local, relation, git_raw)

    def test_scan_is_version_bound_and_deduplicated(self):
        inv, _ = source_inventory()
        report = {"distributions": [{"name": "gitpython", "version": "3.2.1"}],
                  "debian_packages": [{"source": "openssl", "source_version": "3.0.0"}]}
        queries = scan_queries(inv, [report, report])
        self.assertIn({"package": {"ecosystem": "npm", "name": "js-yaml"},
                       "version": "4.3.2"}, queries)
        self.assertIn({"package": {"ecosystem": "npm", "name": "ace-builds"},
                       "version": "1.45.2"}, queries)
        self.assertNotIn({"package": {"ecosystem": "npm", "name": "jshint"},
                          "version": "2.11.0"}, queries)
        self.assertIn({"package": {"ecosystem": "npm", "name": "esrecurse"},
                       "version": "4.3.0"}, queries)
        for name, version in [["@babel/parser","7.29.2"],["ace-code","1.43.6"],["eslint-scope","9.1.2"],["esrecurse","4.3.0"],["estraverse","5.3.0"],["globals","14.0.0"],["yaml","2.8.3"],["htmlhint","1.9.2"],["jsonc-parser","3.3.1"],["vscode-css-languageservice","6.3.10"],["vscode-json-languageservice","5.7.2"],["vscode-languageserver-textdocument","1.0.12"],["vscode-languageserver-types","3.17.5"],["vscode-uri","3.1.0"],["@vscode/l10n","0.0.18"]]:
            self.assertIn({"package": {"ecosystem": "npm", "name": name},
                           "version": version}, queries)
        self.assertIn({"package": {"ecosystem": "npm", "name": "hammerjs"},
                       "version": "2.0.4"}, queries)
        self.assertFalse(any(q["package"]["name"] in {"Velocity.js", "js-yaml (Ace embedded parser)"}
                             for q in queries))
        self.assertIn({"package": {"ecosystem": "Debian:12", "name": "openssl"},
                       "version": "3.0.0"}, queries)
        self.assertEqual(len(queries), len({json.dumps(q, sort_keys=True) for q in queries}))

    def test_scan_result_correlation_and_pagination(self):
        query = {"package": {"ecosystem": "npm", "name": "x"}, "version": "1"}
        replies = iter([{"results": [{"vulns": [{"id": "A"}], "next_page_token": "n"}, {}]},
                        {"results": [{"vulns": [{"id": "B"}]}]}])
        result = query_osv([query, query], lambda batch: next(replies))
        self.assertEqual([v["id"] for v in result[0]["advisories"]], ["A", "B"])
        self.assertEqual(result[1]["advisories"], [])

    def test_incomplete_scan_is_not_clean(self):
        for response in ({}, {"results": []}, {"results": [{"error": "bad"}]}):
            with self.subTest(response=response):
                with self.assertRaises(ValueError):
                    query_osv([{}], lambda batch: response)

    def test_github_light_default_primer_attribution(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-theme-github-light-default")
        self.assertEqual(record["status"], "partial")
        self.assertEqual(record["license"], "MIT")
        self.assertIsNone(record["version"])
        self.assertIsNone(record["ecosystem"])
        self.assertEqual([loc["file"] for loc in record["locations"]],
                         ["vendor/ace/theme-github_light_default.js"])
        self.assertEqual(len(record["notices"]), 1)
        path = record["notices"][0]
        self.assertEqual(inv["embedded"]["notices"][path]["kind"], "whole-file")
        self.assertIn(b"Copyright (c) 2020 Primer", read_file(PACKAGE, path))
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:ace-theme-github-light-default")
        self.assertNotIn("purl", component)
        self.assertNotIn("version", component)

    def test_consolidated_grammar_assessment_matches_live_inventory(self):
        inv, vendor = source_inventory()
        docs = PACKAGE.parent / "docs"
        matrix = json.loads((docs / "ace-grammar-consolidated-assessment.json").read_text("utf-8"))
        register = json.loads((docs / "ace-imported-grammar-families.json").read_text("utf-8"))
        families = {r["id"]: r for r in register["rows"]}
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        scoped = {cid for cid in records if cid.startswith("ace-grammar-")}
        reviews = ("ace-imported-grammar-unresolved-review",
                   "ace-generated-grammar-local-input-review")
        components = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        self.assertEqual(matrix["status"], "consolidated-review-open")
        self.assertEqual(len(matrix["rows"]), len(families))
        self.assertEqual({r["id"] for r in matrix["rows"]}, set(families))
        seen = []
        residual_count = 0
        residual_scoped = 0
        for row in matrix["rows"]:
            source = families[row["id"]]
            self.assertEqual(row["disposition"], source["disposition"])
            self.assertEqual(row["carriers"], source["carriers"])
            self.assertEqual(row["source_grammar_recovered"], source["grammar"] is not None)
            self.assertEqual(row["historical_pin_occurrences"], sum(
                p is not None for p in (source["grammar"], source["ace_history"], *source["other"])))
            self.assertEqual(row["clearance"], "not-granted")
            self.assertIs(row["exclusion_authorized"], False)
            self.assertTrue(row["remaining_scope"] and row["proposed_contact"] and row["remediation_candidate"])
            expected_review = [cid for cid in reviews if any(
                l["marker"] == "ace/mode/" + row["id"] + "_highlight_rules"
                for l in records[cid]["locations"])]
            self.assertEqual(row["residual_review_records"], expected_review)
            residual_count += bool(expected_review)
            residual_scoped += bool(expected_review and row["scoped_records"])
            self.assertEqual(bool(row["scoped_records"]),
                             source["disposition"] == "scoped-attribution-integrated-review-open")
            if not row["scoped_records"]:
                self.assertTrue(expected_review)
            for item in row["scoped_records"]:
                cid = item["id"]
                seen.append(cid)
                record = records[cid]
                self.assertEqual((record["status"], record["license"], record["notices"]),
                                 ("partial", item["license"], item["notices"]))
                self.assertEqual({l["file"] for l in record["locations"]},
                                 {"vendor/ace/" + f for f in row["carriers"]})
                self.assertTrue(all(n in inv["embedded"]["notices"] for n in item["notices"]))
                comp = components["embedded:" + cid]
                self.assertEqual(comp["licenses"], [{"expression": item["license"]}])
                self.assertNotIn("version", comp)
                self.assertNotIn("purl", comp)
                self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(set(seen), scoped)
        for cid in reviews:
            self.assertIsNone(records[cid]["license"])
            self.assertNotIn("embedded:" + cid, components)
        rows = matrix["rows"]
        self.assertEqual(matrix["counts"], {
            "families": len(rows),
            "source_grammar_recovered": sum(r["source_grammar_recovered"] for r in rows),
            "carriers": len({f for r in rows for f in r["carriers"]}),
            "module_carrier_occurrences": sum(len(r["carriers"]) for r in rows),
            "historical_pin_occurrences": sum(r["historical_pin_occurrences"] for r in rows),
            "scoped_families": sum(bool(r["scoped_records"]) for r in rows),
            "scoped_records": len(scoped),
            "without_scoped": sum(not r["scoped_records"] for r in rows),
            "explicit_residual_families": residual_count,
            "explicit_residual_with_scoped": residual_scoped,
            "embedded_records": len(records),
            "embedded_notices": len(inv["embedded"]["notices"]),
            "baseline_sbom_components": len(components),
        })

    def test_imported_grammar_scoped_records_and_review_boundaries(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        matrix = json.loads((PACKAGE.parent / "docs/ace-imported-grammar-families.json")
                            .read_text(encoding="utf-8"))
        self.assertEqual(len(matrix["rows"]), 37)
        rows = {r["id"]: r for r in matrix["rows"]}
        self.assertEqual(len(rows), 37)
        self.assertEqual(len({n for r in rows.values() for n in r["carriers"]}), 40)
        scoped = {
            "apache_conf": ("ace-grammar-apache-conf", "BSD-2-Clause-Views"),
            "elixir": ("ace-grammar-elixir-tmbundle", "Apache-2.0"),
            "julia": ("ace-grammar-julia-textmate", "MIT"),
            "nasal": ("ace-grammar-nasal-tmbundle", "MIT"),
            "smithy": ("ace-grammar-smithy-vscode", "Apache-2.0"),
            "actionscript": ("ace-grammar-textmate-actionscript", "LicenseRef-TextMate-Bundle"),
            "erlang": ("ace-grammar-textmate-erlang", "LicenseRef-TextMate-Bundle"),
            "haskell": ("ace-grammar-textmate-haskell", "LicenseRef-TextMate-Bundle"),
            "ini": ("ace-grammar-textmate-ini", "LicenseRef-TextMate-Bundle"),
            "io": ("ace-grammar-textmate-io", "LicenseRef-TextMate-Bundle"),
            "assembly_x86": ("ace-grammar-assembly-x86", "BSD-3-Clause"),
            "clue": ("ace-grammar-clue-vscode", "MIT"),
            "hjson": ("ace-grammar-hjson", "MIT"),
            "jssm": ("ace-grammar-jssm", "MIT"),
            "prisma": ("ace-grammar-prisma-vscode", "Apache-2.0"),
            "dart": ("ace-grammar-dart-tmbundle", "BSD-3-Clause"),
            "vbscript": ("ace-grammar-vbscript-textmate-asp", "LicenseRef-TextMate-Bundle"),
            "mel": ("ace-grammar-mel-textmate", "LicenseRef-TextMate-Bundle"),
            "pig": ("ace-grammar-pig-textmate", "MIT"),
            "alda": ("ace-grammar-alda-atom", "MIT"),
            "forth": ("ace-grammar-forth-textmate", "LicenseRef-TextMate-Bundle"),
            "smarty": ("ace-grammar-smarty-textmate", "LicenseRef-TextMate-Bundle"),
            "rust": ("ace-grammar-rust-vim", "MIT"),
            "vala": ("ace-grammar-vala-java-textmate", "LicenseRef-TextMate-Bundle"),
        }
        components = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        for name, (cid, license_id) in scoped.items():
            with self.subTest(grammar=name):
                record = records[cid]
                self.assertEqual((record["parent"], record["kind"], record["status"],
                                  record["license"], record["version"], record["ecosystem"]),
                                 ("ace", "library", "partial", license_id, None, None))
                self.assertEqual({l["file"] for l in record["locations"]},
                                 {"vendor/ace/" + n for n in rows[name]["carriers"]})
                for l in record["locations"]:
                    self.assertIn(l["marker"].encode(), read_file(PACKAGE, l["file"]))
                self.assertTrue(record["notices"])
                if license_id == "LicenseRef-TextMate-Bundle":
                    self.assertEqual(record["notices"],
                                     ["third_party/licenses/embedded/textmate-io-bundle-license.txt"])
                    if name == "vbscript":
                        self.assertEqual(rows[name]["vbscript_asp_scope"]["record_id"], cid)
                        self.assertEqual(len(rows[name]["vbscript_asp_scope"]["groups"]), 4)
                        self.assertIn("PHP-derived numeric expression",
                                      rows[name]["vbscript_asp_scope"]["excluded"])
                    elif name == "mel":
                        self.assertEqual(rows[name]["named_local_review"]["scoped_record_id"], cid)
                        self.assertEqual(rows[name]["named_local_review"]["long_lengths"], [13865, 5703])
                    elif name == "vala":
                        scope = rows[name]["direct_descendant_review"]["vala_inherited_rights"]
                        self.assertEqual(scope["scoped_record_ids"],
                                         [cid, "ace-grammar-vala-butcher"])
                        self.assertEqual(len(scope["java_witnesses"]), 3)
                    elif name in {"forth", "smarty"}:
                        scope = rows[name]["direct_descendant_review"]["scoped_textmate"]
                        self.assertEqual(scope["record_id"], cid)
                        self.assertEqual(scope["tree_review"], "checked-no-exception-candidate")
                        self.assertEqual(len(scope["git_tree"]), 40)
                        self.assertEqual([len(g["members"].split("|")) for g in scope["groups"]],
                                         [9, 14] if name == "forth" else [21, 6, 17])
                        self.assertEqual([a for g in scope["groups"] for a in g["additions"]],
                                         [] if name == "forth" else ["switch", "case", "break", "default", "constant", "block"])
                    else:
                        self.assertEqual(rows[name]["bundle"]["tree_review"],
                                         "checked-no-exception-candidate")
                        self.assertEqual(len(rows[name]["bundle"]["git_tree"]), 40)
                    self.assertTrue(any(e["url"].endswith("/README.mdown")
                                        and e["marker"] == "Permission to copy, use, modify, sell and distribute"
                                        for e in record["evidence"]))
                if name == "alda":
                    self.assertEqual(rows[name]["named_local_review"]["scoped_record_id"], cid)
                    self.assertEqual(set(record["notices"]), {"third_party/licenses/embedded/alda-atom-mit.txt", "third_party/licenses/embedded/alda-atom-readme-credit.txt"})
                    self.assertIn(b"Copyright (c) 2015 <Your name here>", read_file(PACKAGE, "third_party/licenses/embedded/alda-atom-mit.txt"))
                    self.assertIn(b"Jake Russo", read_file(PACKAGE, "third_party/licenses/embedded/alda-atom-readme-credit.txt"))
                if name == "pig":
                    self.assertEqual(rows[name]["named_local_review"]["scoped_record_id"], cid)
                    self.assertEqual(rows[name]["named_local_review"]["retained_keyword_count"], 26)
                    self.assertEqual(rows[name]["named_local_review"]["removed_keywords"], ["REGISTER", "DEFINE"])
                component = components["embedded:" + cid]
                self.assertEqual(component["licenses"], [{"expression": license_id}])
                self.assertNotIn("version", component)
                self.assertNotIn("purl", component)
                self.assertFalse(any(q["package"]["name"] == record["name"]
                                     for q in scan_queries(inv, [])))
        for cid, names in (
                ("ace-imported-grammar-unresolved-review",
                 {"abc", "forth", "prolog", "rust", "smarty", "vala"}),
                ("ace-generated-grammar-local-input-review",
                 {n for n, r in rows.items() if r["lead_kind"] == "local"
                  and (n not in scoped or n in {"vbscript", "mel", "pig", "alda"})})):
            record = records[cid]
            self.assertEqual((record["kind"], record["status"], record["license"],
                              record["version"], record["ecosystem"]),
                             ("review", "partial", None, None, None))
            self.assertEqual({(l["file"], l["marker"]) for l in record["locations"]},
                             {("vendor/ace/" + f, "ace/mode/" + n + "_highlight_rules")
                              for n in names for f in rows[n]["carriers"]})
            self.assertNotIn("embedded:" + cid, components)
        self.assertEqual(set(scoped), {r["id"] for r in rows.values()
                         if r["disposition"] == "scoped-attribution-integrated-review-open"})
        for filename, pin in (
                ("apache-conf-grammar-license.txt", "6be6dcf42ae600521f6b1e0c29671ec5b77f41f89574cad6e884737bca64ecb5"),
                ("elixir-tmbundle-license-reference.txt", "947f6a274b6003b0576c70351333705fbb2415e3cb6fe14dd1107712f594bc4e"),
                ("julia-textmate-mit-reference.txt", "43a7508f30e97ef1c0b4478879987ec4c634a4312205c8f92c8dd3d0283c99fe"),
                ("nasal-tmbundle-mit.txt", "5811825d4b24dee2f3db06e4f02e74b232d0440b910ec41a71cc7b4a5a6428ff"),
                ("smithy-vscode-apache-2.0.txt", "09e8a9bcec8067104652c168685ab0931e7868f9c8284b66f5ae6edae5f1130b"),
                ("smithy-vscode-notice.txt", "71665c7032b8c9335ce2789f975a905c0d9d5be010d4f7f33523dc9701014bd1"),
                ("assembly-x86-bsd-readme.txt", "05fe21fe617ee04ea23cf7f6b8ea536389f0180cba583c7ec95c94226968b4e6"),
                ("clue-vscode-mit.txt", "fa37906b210b6b2592cfa744402cc641904c0d5cb28d91e0a56746dcba0b137d"),
                ("hjson-sublime-mit.txt", "2164c7b23ede004282e53a7cda37ce11de5d74dbd807199a411b34420645bd91"),
                ("jssm-sublime-mit.txt", "caadb5579d76ac4d78aa39cae09b93d0c4f1c1429bccc0a52069a13b69dc1859"),
                ("prisma-vscode-apache-2.0.txt", "c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4"),
                ("dart-tmbundle-bsd-3-clause.txt", "a303cb8375fdd328934376a26b7795bd4d71c0deafac2fdab52c361b5cebfb0c"),
                ("pig-textmate-mit.txt", "36c0d51b2cb10243b2517305f2f80ca54b6247b588e5b9166cb673a7f66f90b8")):
            path = "third_party/licenses/embedded/" + filename
            self.assertEqual(hashlib.sha256(read_file(PACKAGE, path)).hexdigest(), pin)
            self.assertEqual(inv["embedded"]["notices"][path]["sha256"], pin)

    def test_four_grammar_residual_dispositions_stay_review_only(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        matrix = json.loads((PACKAGE.parent / "docs/ace-imported-grammar-families.json")
                            .read_text(encoding="utf-8"))
        rows = {r["id"]: r for r in matrix["rows"]}
        bom = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        expected = {
            "abc": ("ace-imported-grammar-unresolved-review", "retained-lineage-review-open",
                    "original-grant-and-ace-contribution-clarification"),
            "prolog": ("ace-imported-grammar-unresolved-review", "source-acquisition-review-open",
                       "recover-named-source-and-swi-authority"),
            "soy_template": ("ace-generated-grammar-local-input-review", "retained-lineage-review-open",
                             "original-and-rewrite-authority"),
            "logiql": ("ace-generated-grammar-local-input-review", "descendant-lineage-review-open",
                       "recover-tmbundle-and-original-authority"),
        }
        for family, (cid, disposition, route) in expected.items():
            row, record = rows[family], records[cid]
            spec = row["direct_descendant_review"]["residual_disposition"]
            self.assertEqual(row["disposition"], disposition)
            self.assertEqual((spec["family"], spec["route"], spec["status"],
                              spec["license_assignment"], spec["exclusion_authorized"]),
                             (family, route, "review-open", None, False))
            self.assertEqual((record["kind"], record["status"], record["license"]),
                             ("review", "partial", None))
            self.assertNotIn("embedded:" + cid, bom)
            for carrier in row["carriers"]:
                marker = {"file": "vendor/ace/" + carrier,
                          "marker": "ace/mode/" + family + "_highlight_rules"}
                self.assertIn(marker, record["locations"])
                self.assertFalse(any(c["kind"] == "library" and marker in c["locations"]
                                     for c in records.values()))
                self.assertIn(marker["marker"].encode(), read_file(PACKAGE, marker["file"]))

    def test_vala_scoped_attribution_and_residual_boundary(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        matrix = json.loads((PACKAGE.parent / "docs/ace-imported-grammar-families.json")
                            .read_text(encoding="utf-8"))
        row = next(r for r in matrix["rows"] if r["id"] == "vala")
        spec = row["direct_descendant_review"]["vala_inherited_rights"]
        ids = ["ace-grammar-vala-java-textmate", "ace-grammar-vala-butcher"]
        self.assertEqual(spec["scoped_record_ids"], ids)
        bom = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        notices = ("third_party/licenses/embedded/textmate-io-bundle-license.txt",
                   "third_party/licenses/embedded/vala-tmbundle-mit.txt")
        patterns = (spec["java_witnesses"],
                    [w["converted"] for w in spec["butcher_witnesses"]])
        for cid, license_id, notice, witnesses in zip(
                ids, ("LicenseRef-TextMate-Bundle", "MIT"), notices, patterns):
            record = records[cid]
            self.assertEqual((record["parent"], record["kind"], record["status"],
                              record["license"], record["version"], record["ecosystem"]),
                             ("ace", "library", "partial", license_id, None, None))
            self.assertEqual(len(witnesses), 3)
            self.assertEqual(record["locations"], [
                {"file": "vendor/ace/mode-vala.js", "marker": json.dumps(p)[1:-1]}
                for p in witnesses])
            for loc in record["locations"]:
                self.assertIn(loc["marker"].encode(), read_file(PACKAGE, loc["file"]))
            self.assertEqual(record["notices"], [notice])
            self.assertEqual(bom["embedded:" + cid]["licenses"], [{"expression": license_id}])
            self.assertNotIn("version", bom["embedded:" + cid])
            self.assertNotIn("purl", bom["embedded:" + cid])
            self.assertFalse(any(q["package"]["name"] == record["name"]
                                 for q in scan_queries(inv, [])))
        for path, digest in zip(notices, (
                "192c2900d6b509c3f962c377e0c46b0bb39e8615c2b97170bb6607904c2f1ff5",
                "bd8d484dff2f6915f512e4bd089ac89b5f9787c0946b36a70065075588f71c38")):
            self.assertEqual(hashlib.sha256(read_file(PACKAGE, path)).hexdigest(), digest)
            self.assertEqual(inv["embedded"]["notices"][path]["sha256"], digest)
        snippets = records["ace-textmate-vala-snippets"]
        self.assertEqual(snippets["license"], "LicenseRef-TextMate-Bundle AND MIT")
        self.assertEqual(snippets["locations"], [
            {"file": "vendor/ace/snippets/vala.js", "marker": "ace/snippets/vala"}])
        self.assertIn(notices[1], snippets["notices"])
        review = records["ace-imported-grammar-unresolved-review"]
        self.assertIn({"file": "vendor/ace/mode-vala.js",
                       "marker": "ace/mode/vala_highlight_rules"}, review["locations"])
        self.assertIsNone(review["license"])
        self.assertNotIn("embedded:" + review["id"], bom)

    def test_rust_scoped_attribution_and_residual_boundary(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        matrix = json.loads((PACKAGE.parent / "docs/ace-imported-grammar-families.json")
                            .read_text(encoding="utf-8"))
        row = next(r for r in matrix["rows"] if r["id"] == "rust")
        spec = row["direct_descendant_review"]["rust_inherited_rights"]
        ids = ["ace-grammar-rust-vim", "ace-grammar-rust-patterson"]
        self.assertEqual(spec["scoped_record_ids"], ids)
        self.assertEqual([g["positions"] for g in spec["groups"]], [30, 42])
        vim, patterson = [records[cid] for cid in ids]
        self.assertEqual([len(l["marker"].split("|")) for l in vim["locations"]], [30, 42])
        self.assertEqual(len(patterson["locations"]), 1)
        components = {c["bom-ref"]: c for c in sbom(inv, vendor)["components"]}
        for record in (vim, patterson):
            self.assertEqual((record["parent"], record["kind"], record["status"],
                              record["license"], record["version"], record["ecosystem"]),
                             ("ace", "library", "partial", "MIT", None, None))
            self.assertEqual({l["file"] for l in record["locations"]}, {"vendor/ace/mode-rust.js"})
            for loc in record["locations"]:
                self.assertIn(loc["marker"].encode(), read_file(PACKAGE, loc["file"]))
            component = components["embedded:" + record["id"]]
            self.assertEqual(component["licenses"], [{"expression": "MIT"}])
            self.assertNotIn("version", component)
            self.assertNotIn("purl", component)
            self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))
        expected = {
                "third_party/licenses/embedded/rust-vim-2012-mit.txt": "b97208f93c4fcb108c68fe6d8331beb341669a737b04d7d13df22990e37f3aa7",
                "third_party/licenses/embedded/rust-patterson-mit.txt": "c181eed254a608399a1059ddf5cb72cb1f1a5841a083aaa30f3e6713853ddf9f",
                "third_party/licenses/embedded/rust-patterson-readme-credit.txt": "eca9bc074e3770d9897711fb88b66827f1e5a3d9c80f1cae0fb918938cc5d0c7",
        }
        self.assertEqual(set(vim["notices"] + patterson["notices"]), set(expected))
        for path, digest in expected.items():
            self.assertEqual(hashlib.sha256(read_file(PACKAGE, path)).hexdigest(), digest)
            self.assertEqual(inv["embedded"]["notices"][path]["sha256"], digest)
        review = records["ace-imported-grammar-unresolved-review"]
        self.assertIn({"file": "vendor/ace/mode-rust.js",
                       "marker": "ace/mode/rust_highlight_rules"}, review["locations"])
        self.assertIsNone(review["license"])
        self.assertNotIn("embedded:" + review["id"], components)

    def test_dart_attribution_and_vbscript_assessment_boundary(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        dart = records["ace-grammar-dart-tmbundle"]
        self.assertEqual(dart["notices"], ["third_party/licenses/embedded/dart-tmbundle-bsd-3-clause.txt"])
        self.assertEqual(inv["embedded"]["notices"][dart["notices"][0]]["source_blob"],
                         "81764fd4e9a6456569ec5f618a562b9881e95e4c")
        self.assertIn(b"Copyright 2012, the Dart project authors.",
                      read_file(PACKAGE, dart["notices"][0]))
        review = records["ace-generated-grammar-local-input-review"]
        self.assertIn({"file": "vendor/ace/mode-vbscript.js",
                       "marker": "ace/mode/vbscript_highlight_rules"}, review["locations"])
        self.assertNotIn("ace-grammar-vbscript", records)
        self.assertNotIn("ace-grammar-vbscript-textmate", records)
        asp = records["ace-grammar-vbscript-textmate-asp"]
        self.assertEqual(asp["license"], "LicenseRef-TextMate-Bundle")
        self.assertEqual(asp["notices"], ["third_party/licenses/embedded/textmate-io-bundle-license.txt"])
        self.assertEqual(len(asp["locations"]), 4)
        self.assertTrue(all(l["marker"].startswith('"support.') for l in asp["locations"]))
        self.assertFalse(any("php.tmbundle" in e["url"] for e in asp["evidence"]))
        self.assertTrue(any("php.tmbundle" in e["url"] for e in review["evidence"]))
        self.assertNotIn("embedded:" + review["id"],
                         {c["bom-ref"] for c in sbom(inv, vendor)["components"]})

    def test_named_grammar_encoded_path_is_exact(self):
        url = ("https://github.com/Nessphoro/sublimeassembly/blob/"
               "b65bde9a7ea9456ca4181cb1b2845672214d32e6/Assembly%20x86.tmLanguage")
        self.assertEqual(immutable_raw_url(url),
                         url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
        for bad in (url.replace("b65bde9a", "00000000"),
                    url.replace("Assembly%20x86", "Other%20x86"),
                    url.replace("%20", "%2520")):
            with self.assertRaises(ValueError):
                immutable_raw_url(bad)

    def test_vbscript_encoded_grammar_paths_are_exact(self):
        for revision in ("b38897ab76f881a31c2c3e1cd4b7ad55a6a8a783",
                         "037cb3e850b3023cbd5be90ecba121eddb865a76"):
            url = ("https://github.com/textmate/asp.vb.net.tmbundle/blob/" + revision
                   + "/Syntaxes/ASP%20VB.net.plist")
            self.assertEqual(immutable_raw_url(url),
                             url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
            for bad in (url.replace(revision, "0"*40),
                        url.replace("ASP%20VB.net", "Other%20VB.net"),
                        url.replace("%20", "%2520")):
                with self.assertRaises(ValueError):
                    immutable_raw_url(bad)

    def test_jade_typescript_authority_remains_review_only(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        matrix = json.loads((PACKAGE.parent / "docs/ace-imported-grammar-families.json")
                            .read_text(encoding="utf-8"))
        rows = {r["id"]: r for r in matrix["rows"]}
        review = records["ace-generated-grammar-local-input-review"]
        self.assertIsNone(review["license"])
        for name in ("jade", "typescript"):
            self.assertEqual(rows[name]["disposition"], "historical-input-candidate-review-open")
            for filename in rows[name]["carriers"]:
                self.assertIn({"file": "vendor/ace/" + filename,
                               "marker": "ace/mode/" + name + "_highlight_rules"},
                              review["locations"])
            self.assertFalse(any(c["id"].startswith("ace-grammar-" + name)
                                 for c in records.values()))
        self.assertEqual(len(rows["typescript"]["typescript_authority"]["mirrors"]), 3)
        self.assertTrue(any(e["marker"] == "Author: Microsoft Open Technologies, Inc."
                            for e in review["evidence"]))
        self.assertTrue(any("theme_mode.tmpl.js" in e["url"] for e in review["evidence"]))
        self.assertNotIn("embedded:" + review["id"],
                         {c["bom-ref"] for c in sbom(inv, vendor)["components"]})

    def test_slate_scoped_mit_attribution(self):
        inv, vendor = source_inventory()
        cid = "ace-theme-slate-original"
        notice = "third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt"
        path = "vendor/ace/theme-cobalt.js"
        record = next(c for c in inv["embedded"]["components"] if c["id"] == cid)
        self.assertEqual((record["parent"], record["kind"], record["status"],
                          record["license"], record["version"], record["ecosystem"]),
                         ("ace", "library", "partial", "MIT", None, None))
        self.assertEqual(record["notices"], [notice])
        self.assertEqual(record["locations"], [
            {"file": path, "marker": ".ace-cobalt .ace_support.ace_constant {\\n  color: #EB939A"},
            {"file": path, "marker": ".ace-cobalt .ace_meta.ace_tag {\\n  color: #9EFFFF"}])
        raw = read_file(PACKAGE, path)
        self.assertEqual(git_blob_sha1(raw), "e700e60aa7b0b08828e66d5cabcd4f40285d0df4")
        for location in record["locations"]:
            self.assertIn(location["marker"].encode(), raw)
        self.assertEqual(hashlib.sha256(read_file(PACKAGE, notice)).hexdigest(),
                         "b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5")
        self.assertEqual(inv["embedded"]["notices"][notice]["kind"], "whole-file")
        shipped_notice = read_file(PACKAGE, "third_party/NOTICE.md")
        self.assertIn(b"Slate theme by Wilson Miner. Copyright (c) Wilson Miner", shipped_notice)
        self.assertIn(b"shared, unmodified SPDX MIT template", shipped_notice)
        self.assertIn(b"not the full Cobalt theme", shipped_notice)
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:" + cid)
        self.assertEqual(component["licenses"], [{"expression": "MIT"}])
        self.assertNotIn("version", component)
        self.assertNotIn("purl", component)
        self.assertFalse(any(q["package"]["name"] == record["name"]
                             for q in scan_queries(inv, [])))

    def test_vibrant_ink_scoped_mit_attribution(self):
        inv, vendor = source_inventory()
        cid = "ace-theme-vibrant-ink-original"
        notice = "third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt"
        path = "vendor/ace/theme-vibrant_ink.js"
        record = next(c for c in inv["embedded"]["components"] if c["id"] == cid)
        self.assertEqual((record["parent"], record["kind"], record["status"],
                          record["license"], record["version"], record["ecosystem"]),
                         ("ace", "library", "partial", "MIT", None, None))
        self.assertEqual(record["notices"], [notice])
        expected = [
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_keyword,\\n.ace-vibrant-ink .ace_meta {\\n  color: #FF6600"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_constant,\\n.ace-vibrant-ink .ace_constant.ace_character,\\n.ace-vibrant-ink .ace_constant.ace_character.ace_escape,\\n.ace-vibrant-ink .ace_constant.ace_other {\\n  color: #339999"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_string {\\n  color: #66FF00"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_string.ace_regexp {\\n  color: #44B4CC"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_comment {\\n  color: #9933CC"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_entity.ace_other.ace_attribute-name {\\n  font-style: italic;\\n  color: #99CC99"},
            {"file":"vendor/ace/theme-vibrant_ink.js", "marker":".ace-vibrant-ink .ace_entity.ace_name.ace_function,\\n.ace-vibrant-ink .ace_support.ace_function,\\n.ace-vibrant-ink .ace_variable {\\n  color: #FFCC00"},
        ]
        self.assertEqual(record["locations"], expected)
        raw = read_file(PACKAGE, path)
        self.assertEqual(git_blob_sha1(raw), "0930e2718f1e2f7025b7d70bf4907582058e68df")
        for location in expected:
            self.assertIn(location["marker"].encode(), raw)
        self.assertEqual(hashlib.sha256(read_file(PACKAGE, notice)).hexdigest(),
                         "b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5")
        self.assertEqual(inv["embedded"]["notices"][notice]["kind"], "whole-file")
        shipped_notice = read_file(PACKAGE, "third_party/NOTICE.md")
        self.assertIn(b"Copyright (c) Justin Palmer (original Vibrant Ink material)", shipped_notice)
        self.assertIn(b"not the entire Ace theme, Schwartz's port/relicensing", shipped_notice)
        self.assertIn(b"does not cover the separate Prototype/Script.aculo.us syntax resources", shipped_notice)
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:" + cid)
        self.assertEqual(component["licenses"], [{"expression": "MIT"}])
        self.assertNotIn("version", component)
        self.assertNotIn("purl", component)
        self.assertFalse(any(q["package"]["name"] == record["name"]
                             for q in scan_queries(inv, [])))

    def test_legacy_github_scoped_attribution(self):
        inv, vendor = source_inventory()
        records = {c["id"]: c for c in inv["embedded"]["components"]}
        for cid, license_id, expected in (
                ("ace-theme-github-gollum", "MIT", ["third_party/licenses/embedded/gollum-theme-mit.txt"]),
                ("ace-theme-github-smeagol", "BSD-2-Clause", ["third_party/licenses/embedded/smeagol-theme-license-reference.txt", "third_party/licenses/embedded/smeagol-theme-bsd-2-clause-standard-reference.txt"])):
            record = records[cid]
            self.assertEqual(record["status"], "partial")
            self.assertEqual(record["license"], license_id)
            self.assertIsNone(record["version"])
            self.assertIsNone(record["ecosystem"])
            self.assertEqual(record["locations"], [{"file": "vendor/ace/theme-github.js", "marker": "ace/theme/github"}])
            self.assertEqual(record["notices"], expected)
            component = next(c for c in sbom(inv, vendor)["components"]
                             if c["bom-ref"] == "embedded:" + cid)
            self.assertNotIn("version", component)
            self.assertNotIn("purl", component)
        gollum = records["ace-theme-github-gollum"]
        smeagol = records["ace-theme-github-smeagol"]
        self.assertIn("Primary scoped source-family MIT", gollum["note"])
        self.assertIn("not a proven separate grant", smeagol["note"])
        self.assertIn("sole .gu difference not found", smeagol["note"])
        self.assertIn({"git_blob": "54f55516adc9099ad9699e2ad6b1fbbca5759a11",
                       "marker": "Tom Preston-Werner, Rick Olson",
                       "url": "https://github.com/gollum/gollum/blob/eff6ee1323f8df74ed3cc4136673984df3ad2bbd/LICENSE"},
                      gollum["evidence"])
        self.assertIn(b"Tom Preston-Werner, Rick Olson", read_file(PACKAGE, "third_party/licenses/embedded/gollum-theme-mit.txt"))
        self.assertIn(b"Copyright 2009 Ben Johnson, Rubyworks", read_file(PACKAGE, "third_party/licenses/embedded/smeagol-theme-license-reference.txt"))
        self.assertIn(b"BSD-2-Clause", read_file(PACKAGE, "third_party/licenses/embedded/smeagol-theme-license-reference.txt"))
        self.assertIn(b"<year> <owner>", read_file(PACKAGE, "third_party/licenses/embedded/smeagol-theme-bsd-2-clause-standard-reference.txt"))
        self.assertEqual(inv["embedded"]["notices"]["third_party/licenses/embedded/smeagol-theme-license-reference.txt"]["kind"], "source-excerpt")
        self.assertEqual(inv["embedded"]["notices"]["third_party/licenses/embedded/smeagol-theme-bsd-2-clause-standard-reference.txt"]["kind"], "whole-file")
        self.assertEqual(inv["embedded"]["notices"]["third_party/licenses/embedded/gollum-theme-mit.txt"]["kind"], "whole-file")

    def test_snipmate_template_literal_exact_and_fail_closed(self):
        relation = "ace-snippet-template-literal"
        raw = b"snippet test\n\t\x24{1}\n"
        wrapped = b"module.exports = \x60snippet test\n\t\\\x24{1}\n\x60;\n"
        self.assertTrue(embedded_source_relation(raw, wrapped, relation))
        self.assertTrue(embedded_source_relation(
            b"require", b"module.exports = \x60requir\\x65\x60;\n", relation))
        self.assertTrue(embedded_source_relation(
            b"\x60\\", b"module.exports = \x60\\\x60\\\\\x60;\n", relation))
        for changed in (
            wrapped.replace(b"\\\x24{1}", b"\x24{1}"),
            wrapped.replace(b"test", b"other"),
            wrapped.replace(b"\\\x24{1}", b"\\u0024{1}"),
            wrapped.replace(b"\n", b"\r\n"),
            wrapped + b"run();",
            b"other();\n" + wrapped,
            wrapped.replace(b"\\\x24{1}", b"\\xZZ"),
        ):
            with self.subTest(changed=changed):
                self.assertFalse(embedded_source_relation(raw, changed, relation))
        self.assertFalse(embedded_source_relation(b"unrelated", wrapped, relation))

    def test_snipmate_derived_relations_fail_closed(self):
        old = b"## Access Modifiers\nsnippet po\n\tprotected\nsnippet pu\n\tpublic\nsnippet pr\n\tprivate\n"
        new = b"## Access Modifiers\nsnippet u\n\tUN\nsnippet un\n\tUNB\nsnippet pr\n\tprivate\n"
        relation = "ace-edifact-java-two-triggers"
        self.assertTrue(embedded_source_relation(old, new, relation))
        for changed in (new + b"x", new.replace(b"private", b"public"), new.replace(b"UNB", b"UN")):
            self.assertFalse(embedded_source_relation(old, changed, relation))
        self.assertFalse(embedded_source_relation(old + old, new + new, relation))
        self.assertFalse(embedded_source_relation(b"x" + old, b"x" + new, relation))
        html = b"# Some useful Unicode entities\nsnippet nbs\n\t&nbsp;\n"
        prefix = b"\n# liquid specific snippets\nsnippet ife\n\t{% if ${1:condition} %}\n\n\t{% else %}\n\n\t{% endif %}\nsnippet if\n\t{% if ${1:condition} %}\n\t\t\n\t{% endif %}\nsnippet for\n\t{% for in ${1:iterator} %}\n\n\t{% endfor %}\nsnippet capture\n\t{% capture ${1} %}\n\n\t{% endcapture %}\nsnippet comment\n\t{% comment %}\n\t  ${1:comment}\n\t{% endcomment %}\n\n# Include html.snippets\n"
        relation = "ace-liquid-html-prefix"
        self.assertTrue(embedded_source_relation(html, prefix + html, relation))
        for changed in (b"x" + prefix + html, prefix + html + b"x",
                        prefix.replace(b"snippet ife", b"snippet if") + html, prefix + html[:-1]):
            self.assertFalse(embedded_source_relation(html, changed, relation))
        self.assertFalse(embedded_source_relation(b"x" + html, prefix + b"x" + html, relation))

    def test_wollok_java_shared_material_is_bounded_and_ordered(self):
        # Synthetic distinct gaps: only the named retained fragments are compared.
        blocks = (
            b"##\n## Basic Java packages and import\nsnippet im\n\timport\n",
            b"snippet cl\n\tclass ${1:`Filename(\"\", \"untitled\")`} ${2}\n",
            b"##\n## Comments\nsnippet /*\n\t/*\n\t * ${1}\n\t */\n",
            b"##\n## Control Statements\n",
            b"snippet el\n\telse\n",
            b"snippet if\n\tif (${1}) ${2}\n",
            b"##\n## Create a Method\nsnippet m\n",
            b"snippet as\n",
            b"snippet ca\n",
            b"snippet thr\n\tthrow\n",
            b"snippet try\n\ttry {\n\t\t${3}\n",
            b"##\n## Javadocs\nsnippet /**\n\t/**\n\t * ${1}\n\t */\n",
            b"##\n## Print Methods\nsnippet print\n",
            b"##\n## Setter and Getter Methods\nsnippet set\n",
            b"snippet get\n",
            b"##\n## Terminate Methods or Loops\nsnippet re\n\treturn",
        )
        upstream = b"java-only\n".join(blocks) + b"\nmore Java\n"
        container = b"wollok-only\n".join(blocks)
        relation = "ace-wollok-java-retained-blocks"
        self.assertTrue(embedded_source_relation(upstream, container, relation))
        for changed in (container.replace(b"Basic Java packages", b"Other packages"),
                        container.replace(b"untitled", b"changed"),
                        b"wollok-only\n".join(blocks[:2][::-1] + blocks[2:]),
                        blocks[0] + container, container + b"\n",
                        container.replace(b"snippet get\n", b"snippet different\n")):
            self.assertFalse(embedded_source_relation(upstream, changed, relation))
        self.assertFalse(embedded_source_relation(upstream.replace(b"snippet thr\n", b"snippet other\n"),
                                                  container, relation))



    def test_sqlserver_microsoft_reference_scope_and_tamper(self):
        from urllib.parse import quote
        root = "https://github.com/microsoft/sql-server-samples/blob/" + SQLSERVER_REFERENCE_REV + "/"
        for path in SQLSERVER_REFERENCE_PATHS:
            url = root + quote(path, safe="/")
            self.assertEqual(immutable_raw_url(url), url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
            for bad in (url.replace("%20", "%2520", 1), url.replace("%28", "%28%2F", 1),
                        url.replace("%20", "%20%00", 1), url.replace("New%20Menu", "Other%20Menu"),
                        url.replace(SQLSERVER_REFERENCE_REV, "a" * 40), url + "#x",
                        url.replace("microsoft/", "other/"), url.replace("%28", "%28%2E%2E", 1)):
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    immutable_raw_url(bad)
        proc = "ace-sqlserver-ms-procedure-shared"
        func = "ace-sqlserver-ms-function-shared"
        blocks = SQLSERVER_SHARED_BLOCKS
        source = lambda kind: b"upstream-only\n".join(a for a, _ in blocks[kind])
        section = lambda kind: b"ace-only\n".join(b for _, b in blocks[kind])
        raw = (b"# unrelated\nsnippet unrelated\n\tx\n# Create Procedure\nsnippet createproc\n"
               + section(proc) + b"# Create Scalar Function\nsnippet createfn\n" + section(func))
        for kind in (proc, func):
            self.assertTrue(embedded_source_relation(source(kind), raw, kind))
            self.assertFalse(embedded_source_relation(source(kind).replace(blocks[kind][0][0], b"changed"),
                                                      raw, kind))
            self.assertFalse(embedded_source_relation(source(kind), raw.replace(blocks[kind][0][1], b"changed", 1)
                                                      if kind == proc else raw.replace(blocks[kind][0][1], b"changed"), kind))
            self.assertFalse(embedded_source_relation(blocks[kind][0][0] + source(kind), raw, kind))
        self.assertFalse(embedded_source_relation(source(proc), raw.replace(b"snippet createproc", b"snippet other"), proc))
        self.assertFalse(embedded_source_relation(source(func), raw + b"\n", func))
        self.assertTrue(embedded_source_relation(source(proc), raw.replace(b"\tx\n", b"\ty\n"), proc))
        # Whole payload pins independently protect unshared material; partial comparator must not claim otherwise.

    def test_sqlserver_microsoft_partial_inventory(self):
        inv, vendor = source_inventory()
        embedded = inv["embedded"]
        record = next(c for c in embedded["components"] if c["id"] == "ace-sqlserver-microsoft-template-material")
        self.assertEqual((record["status"], record["license"], record["version"], record["ecosystem"]),
                         ("partial", "MIT", None, None))
        self.assertEqual(record["notices"], ["third_party/licenses/embedded/microsoft-ssms-templates-mit.txt"])
        self.assertEqual(git_blob_sha1(read_file(PACKAGE, record["notices"][0])),
                         "9d333bb098c152c0983042ca77f16ac0c8999441")
        for kind in SQLSERVER_SHARED_BLOCKS:
            rows = [r for r in embedded["source_relationships"] if r["relation"] == kind]
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["container"]["git_blob"], "403bd6bc551a0fcb224e84fd5c996a0ca6c26984")
        component = next(c for c in sbom(inv, vendor)["components"] if c["bom-ref"] == "embedded:" + record["id"])
        self.assertNotIn("purl", component)
        self.assertNotIn("version", component)
        self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))

    def test_lsl_historical_source_review_is_exact_not_a_library(self):
        inv, vendor = source_inventory()
        archive = json.loads((PACKAGE.parent / "docs/history/ace-snippet-exclusions.json").read_text("utf-8"))
        self.assertNotIn("vendor/ace/snippets/lsl.js", vendor["resources"])
        self.assertFalse(any(c["id"] == "ace-lsl-snippet-source-review" for c in inv["embedded"]["components"]))
        record = next(c for c in archive["components"] if c["id"] == "ace-lsl-snippet-source-review")
        self.assertEqual(record["kind"], "review")
        self.assertEqual(record["status"], "partial")
        self.assertIsNone(record["license"])
        self.assertIsNone(record["version"])
        self.assertIsNone(record["ecosystem"])
        self.assertEqual(record["notices"], [])
        self.assertEqual(record["locations"], [{"file": "vendor/ace/snippets/lsl.js",
                                               "marker": "ace/snippets/lsl"}])
        rels = archive["source_relationships"]
        matches = [r for r in rels if r["relation"] == "ace-lsl-identical-raw"]
        self.assertEqual(len(matches), 2)
        self.assertEqual({r["upstream"]["git_blob"] for r in matches}, {
            "bc0d2eb9d0286050bbb56efa09cc02aaec500dba", "352d26e7b4ed7389ddefb8365b4e2d985e63d037"})
        for row in matches:
            self.assertEqual(row["upstream"]["git_blob"], row["container"]["git_blob"])
        current = [r for r in rels if r["relation"] == "ace-snippet-template-literal"
                   and r["container"]["url"].endswith("/lsl.snippets.js")]
        self.assertEqual(len(current), 1)
        self.assertEqual(current[0]["upstream"]["git_blob"], "352d26e7b4ed7389ddefb8365b4e2d985e63d037")
        self.assertEqual(current[0]["container"]["git_blob"], "7e33bdc2855b5f7e3ff0cb5d4f5f546dc809ccf5")
        self.assertNotIn("embedded:ace-lsl-snippet-source-review",
                         {c["bom-ref"] for c in sbom(inv, vendor)["components"]})
        sample = b"snippet CAMERA_ACTIVE\n\tvalue\n"
        self.assertTrue(embedded_source_relation(sample, sample, "ace-lsl-identical-raw"))
        self.assertFalse(embedded_source_relation(sample, sample + b"\n", "ace-lsl-identical-raw"))
        self.assertFalse(embedded_source_relation(b"other", b"other", "ace-lsl-identical-raw"))

    def test_snipmate_exact_and_modified_payload_attribution(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-snipmate-snippets")
        self.assertEqual(record["status"], "partial")
        self.assertEqual(record["license"], "MIT")
        self.assertIsNone(record["version"])
        self.assertIsNone(record["ecosystem"])
        names = {"actionscript", "c_cpp", "clojure", "coffee", "css", "diff", "django", "erlang", "haml", "haskell", "java", "jsp", "lua", "makefile", "perl", "rst", "ruby", "snippets", "sql", "tcl", "tex", "textile"}
        exact_names = names.copy()
        modified = {"dart", "html", "javascript", "markdown", "php", "python", "r", "sh"}
        self.assertTrue(exact_names.isdisjoint(modified))
        derived = {"liquid"}
        self.assertTrue(derived.isdisjoint(exact_names | modified))
        names |= modified | derived
        self.assertEqual({loc["file"] for loc in record["locations"]},
                         {"vendor/ace/snippets/" + n + ".js" for n in names})
        self.assertEqual(len(record["locations"]), len(names))
        self.assertEqual(record["notices"], [
            "third_party/licenses/embedded/snipmate-snippets-mit.txt",
            "third_party/licenses/embedded/snipmate-snippets-authors.txt",
        ])
        for path, blob in zip(record["notices"], [
                "495ced27810b679dad1c75375e48db9ae9c9c9aa",
                "1261dc82ddfea218e2a61077fb4ed0d64b42c2bb"]):
            with self.subTest(path=path):
                self.assertEqual(inv["embedded"]["notices"][path]["kind"], "whole-file")
                self.assertEqual(git_blob_sha1(read_file(PACKAGE, path)), blob)
        relations = [r for r in inv["embedded"]["source_relationships"]
                     if r["relation"] == "ace-snippet-template-literal"
                     and r["container"]["url"].rsplit("/", 1)[1] in {n + ".snippets.js" for n in names}]
        self.assertEqual(len(relations), len(names))
        self.assertEqual({r["container"]["url"].rsplit("/", 1)[1] for r in relations},
                         {n + ".snippets.js" for n in names})
        # Distinguish original unchanged inputs from modified historical endpoints.
        by_name = {r["container"]["url"].rsplit("/", 1)[1].removesuffix(".snippets.js"): r
                   for r in relations}
        evidence = {item["url"]: item["git_blob"] for item in record["evidence"]}
        for n in exact_names:
            self.assertIn("https://github.com/honza/vim-snippets/blob/", by_name[n]["upstream"]["url"])
        modified_pins = {
            "dart": ("6f0b8ac5e5ba87851513a3f9dd2b808e2e70ad81",
                "93673bbe8b0a1e90a773aa3dd94fe8fa112f7af5", "14a1c3e5939d691de25aa390ff7f17c4e5b42a70",
                "fa6a8452fcd7faec4f7aa1a70d0a93fc47059f55"),
            "html": ("0f75efd08a2c7917bc9b880a7952de97479fb3ec",
                "96850288dca9b632aaa79b4f9bdf1305ae5d9694", "5f0e46b476083398e70a53e7d9630383bfb4fe99",
                "8fd5affd801799b79f14f645c7ddd3c95dc1a1da"),
            "javascript": ("fc845fa02198562dda841591126d2eb107fd2ae8",
                "2d0b980c65966e45260ba341e176b9cde0c57399", "83b15aab6f41fdf08692dd8e9167a5b95fc266c5",
                "6e4d29a4dbab301680f762d7bd0838059ebe0d55"),
            "markdown": ("e4efd3c2d014fe8a9b6ba92fd08e1483aea5d1c3",
                "3c6cd4d16f89de0531d7e8f06c5e791839ab9eb6", "a5110fc9a3d79f0aa98796237773393e4a836e97",
                "26ad61345a037c5197d28ef1798a252f585ae149"),
            "php": ("e861a5be96827edc8a2182d76d864b5b4a8a6b60",
                "f36ade1647e90d20480d93ac6da6169fc55e65e5", "12b6c358d6927bd245ac3a8e1f9a5fe47f8f4b2a",
                "987e34d04474aa6cb5ffa64a7bb31731f60d0f8d"),
            "python": ("dd2e8123dcc8db911c92a260a771f2116146ff57",
                "eac48f519040e8e2d17dd1a5b76c2818ecf58cd1", "347bbdebfd9d13e17cdd0131523eef30db186a26",
                "5d556cf6f7d6f54eb41d815b1b9862e9e80397e7"),
            "r": ("71186e35b47f2aa8d46071d89ab9ffcfc727a888",
                "f17c67cd01316d4fdbbd5625594d81e28c894083", "948542f5bbacc0de657e65d95dc2d54c52c0f13e",
                "dbac55301a26b64aedf8342d4b883a81ee44a4c9"),
            "sh": ("9a48eb514c5306d2fa7223a0e45703381d7b69bd",
                "b6463844b04758745f99b1553416f4cf4b8ad013", "305fb661ed25a75093d8e168f46deb012f662c07",
                "8c5e7f6c288d2078e4d4dfe9bc481ab536b3a7fe"),
        }
        self.assertEqual(set(modified_pins), modified)
        for n, (original, revision, endpoint, current) in modified_pins.items():
            with self.subTest(modified=n):
                relation = by_name[n]
                imported = "https://github.com/ajaxorg/ace/blob/d16daddc5ea91e578fafde6c9c17b41cdb036579/lib/ace/snippets/" + n + ".snippets"
                source = "https://github.com/honza/vim-snippets/blob/02593f7d57b4944bd857e0aeacfcd5410c0e81f2/snippets/" + n + ".snippets"
                historical = "https://github.com/ajaxorg/ace/blob/" + revision + "/lib/ace/snippets/" + n + ".snippets"
                self.assertEqual(evidence[imported], original)
                self.assertEqual(evidence[source], original)
                self.assertEqual(evidence[historical], endpoint)
                self.assertEqual(relation["upstream"]["url"], historical)
                self.assertEqual(relation["upstream"]["git_blob"], endpoint)
                self.assertEqual(relation["container"]["git_blob"], current)
                self.assertNotEqual(original, endpoint)
        derived_pins = {
            "liquid": ("ace-liquid-html-prefix",
                "https://github.com/ajaxorg/ace/blob/d9b38ac378d0dea6e1ca820c0e8294f04c46010a/lib/ace/snippets/html.snippets", "20a73d72e339c352216ce4803e6c5b842f7d7212",
                "58fcde32061df7d7f6ef38a6bfcf306b0f800f92", "b3e3c982cfa70d04544b74652bbe85e702f5ebf2", "7c72fe03a9fce8c65f6b486d83fbc88f618a97b5"),
        }
        self.assertEqual(set(derived_pins), derived)
        for n, (kind, original_url, original_blob, revision, endpoint, current) in derived_pins.items():
            with self.subTest(derived=n):
                historical = "https://github.com/ajaxorg/ace/blob/" + revision + "/lib/ace/snippets/" + n + ".snippets"
                self.assertEqual(evidence[original_url], original_blob)
                self.assertEqual(evidence[historical], endpoint)
                self.assertEqual(by_name[n]["upstream"]["url"], historical)
                self.assertEqual(by_name[n]["upstream"]["git_blob"], endpoint)
                self.assertEqual(by_name[n]["container"]["git_blob"], current)
                matches = [r for r in inv["embedded"]["source_relationships"] if r["relation"] == kind]
                self.assertEqual(len(matches), 1)
                self.assertEqual(matches[0]["upstream"]["url"], original_url)
                self.assertEqual(matches[0]["upstream"]["git_blob"], original_blob)
                self.assertEqual(matches[0]["container"]["url"], historical)
                self.assertEqual(matches[0]["container"]["git_blob"], endpoint)
        archive = json.loads((PACKAGE.parent / "docs/history/ace-snippet-exclusions.json").read_text("utf-8"))
        self.assertNotIn("vendor/ace/snippets/edifact.js", vendor["resources"])
        self.assertEqual(archive["former_snipmate_location"]["file"], "vendor/ace/snippets/edifact.js")
        edifact = [r for r in archive["source_relationships"] if r["relation"] == "ace-edifact-java-two-triggers"]
        self.assertEqual(len(edifact), 1)
        self.assertEqual(edifact[0]["upstream"]["git_blob"], "854f14ac22f148309d4f9ec450fda38244ede6ec")
        self.assertEqual(edifact[0]["container"]["git_blob"], "624b87ad3d9e135050ba3415237fff3e38241bbc")
        self.assertNotIn("vendor/ace/snippets/wollok.js", vendor["resources"])
        self.assertEqual(archive["former_wollok_snipmate_location"], {"file": "vendor/ace/snippets/wollok.js", "marker": "ace/snippets/wollok"})
        historical_wollok = {e["url"]: e["git_blob"] for e in archive["former_wollok_snipmate_evidence"]}
        self.assertEqual(historical_wollok, {"https://github.com/ajaxorg/ace/blob/4f9cd17910cfe36dc504b456ea5ef62c15189f2d/lib/ace/snippets/java.snippets":"854f14ac22f148309d4f9ec450fda38244ede6ec","https://github.com/ajaxorg/ace/blob/1693305c8974a5dd4f350bb0b9d48b134fca113c/lib/ace/snippets/wollok.snippets":"f98f8587908fefe10bc9dc3a9fa02443a60bb1aa"})
        self.assertFalse(set(historical_wollok) & set(evidence))
        wollok = [r for r in archive["source_relationships"] if r["relation"] == "ace-wollok-java-retained-blocks"]
        self.assertEqual(len(wollok), 1)
        self.assertEqual(wollok[0]["upstream"]["git_blob"], "854f14ac22f148309d4f9ec450fda38244ede6ec")
        self.assertEqual(wollok[0]["container"]["git_blob"], "f98f8587908fefe10bc9dc3a9fa02443a60bb1aa")
        mapped_wollok = [r for r in archive["source_relationships"] if r["container"]["url"].endswith("/wollok.snippets.js")]
        self.assertEqual(len(mapped_wollok), 1)
        self.assertEqual(mapped_wollok[0]["upstream"]["git_blob"], "f98f8587908fefe10bc9dc3a9fa02443a60bb1aa")
        self.assertEqual(mapped_wollok[0]["container"]["git_blob"], "04d3c58efa7c958cb98aa84e76bcbdcc0bb6dd8b")
        component = next(c for c in sbom(inv, vendor)["components"]
                         if c["bom-ref"] == "embedded:ace-snipmate-snippets")
        self.assertNotIn("version", component)
        self.assertNotIn("purl", component)
        self.assertFalse(any(q["package"]["name"] == record["name"]
                             for q in scan_queries(inv, [])))



    def test_merbivore_railscasts_review_reference_is_not_a_library(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-merbivore-railscasts-lineage-review")
        path = "third_party/licenses/embedded/railscasts-mit-reference.txt"
        self.assertEqual((record["kind"], record["status"], record["license"],
                          record["version"], record["ecosystem"]),
                         ("review", "partial", None, None, None))
        self.assertEqual(record["notices"], [path])
        self.assertEqual(record["locations"], [
            {"file": "vendor/ace/theme-merbivore.js", "marker": "ace/theme/merbivore"},
            {"file": "vendor/ace/theme-merbivore_soft.js", "marker": "ace/theme/merbivore_soft"}])
        raw = read_file(PACKAGE, path)
        self.assertEqual(git_blob_sha1(raw), "6b518349cf25dad2dc9d4dc11df80988d6547d08")
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "88ace283fc2c29172e5d2b49b35a91e2194588cb0a0f7a6c985a9640896004bc")
        self.assertEqual(inv["embedded"]["notices"][path]["kind"], "whole-file")
        self.assertFalse(any(c["bom-ref"] == "embedded:" + record["id"]
                             for c in sbom(inv, vendor)["components"]))

    def test_ambiance_codemirror_review_reference_is_not_a_library(self):
        inv, vendor = source_inventory()
        record = next(c for c in inv["embedded"]["components"]
                      if c["id"] == "ace-ambiance-codemirror-lineage-review")
        path = "third_party/licenses/embedded/codemirror-ambiance-mit-reference.txt"
        self.assertEqual((record["kind"], record["status"], record["license"],
                          record["version"], record["ecosystem"]),
                         ("review", "partial", None, None, None))
        self.assertEqual(record["notices"], [path])
        self.assertEqual(record["locations"], [
            {"file": "vendor/ace/theme-ambiance.js", "marker": "ace/theme/ambiance"}])
        raw = read_file(PACKAGE, path)
        self.assertEqual(git_blob_sha1(raw), "3916e96b2dd2b96c863f9cd8e9709109f67512ed")
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "ac8c2d7724613151f5874fb48365c6a29ad43e8f8efa12413499625955b6c8c5")
        self.assertFalse(any(c["bom-ref"] == "embedded:" + record["id"]
                             for c in sbom(inv, vendor)["components"]))

    def test_historical_textmate_family_review_only_locations(self):
        embedded = json.loads(read_file(PACKAGE, EMBEDDED))
        record = next(c for c in embedded["components"]
                      if c["id"] == "ace-theme-snippet-attribution")
        self.assertEqual(record["kind"], "review")
        self.assertEqual(record["status"], "partial")
        self.assertIsNone(record["license"])
        self.assertEqual(record["notices"], ["third_party/licenses/embedded/ace-tmthemes-reference.txt"])
        for name in ("clouds", "clouds_midnight", "dawn", "idle_fingers", "iplastic", "katzenmilch", "merbivore", "merbivore_soft", "mono_industrial", "pastel_on_dark", "twilight", "vibrant_ink"):
            with self.subTest(theme=name):
                self.assertIn({"file": "vendor/ace/theme-" + name + ".js",
                               "marker": "ace/theme/" + name}, record["locations"])
                libraries = sorted(c["id"] for c in embedded["components"]
                                   if c["kind"] == "library" and any(
                                       loc["file"] == "vendor/ace/theme-" + name + ".js"
                                       for loc in c["locations"]))
                self.assertEqual(libraries, ["ace-theme-vibrant-ink-original"]
                                 if name == "vibrant_ink" else [])

    def test_r56a_theme_encoded_paths_are_exact_and_canonical(self):
        # Independent literal expectations; do not generate from validator allowlist.
        expected = {
            "https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/9898a1f309e2790a2bdfaf7fa8b3402868f5fbbd/Kuroir%20Theme.tmTheme",
            "https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/c7726c12992ae0b02eae7e8259b7a5821780df0f/Kuroir%20Theme.tmTheme",
            "https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/beedeed405a6893ded94cfcd348faf5cdaef5fbf/Kuroir%20Theme.tmTheme",
            "https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/142d089b8c09948cbb5bfb1e5ae23490816c471f/Kuroir%20Theme.tmTheme",
            "https://github.com/crmne/xcode-default.tmtheme/blob/88df84daf46d6d5e57742f5c9e82ac0a408cbd67/Xcode%20default.tmTheme",
        }
        embedded = json.loads(read_file(PACKAGE, EMBEDDED))
        record = next(c for c in embedded["components"]
                      if c["id"] == "ace-theme-snippet-attribution")
        encoded = {x["url"] for x in record["evidence"] if "%" in x["url"]}
        self.assertEqual(encoded, expected)
        for url in sorted(expected):
            with self.subTest(url=url):
                self.assertEqual(immutable_raw_url(url),
                                 url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
            prefix, filename = url.rsplit("/", 1)
            owner, repo, _, rev, _ = url.removeprefix("https://github.com/").split("/")
            other = "a" * 40
            invalid = (
                url.replace(rev, other), url.replace(rev, "master"),
                url.replace("/" + owner + "/", "/other/", 1),
                url.replace("/" + repo + "/", "/other-repo/", 1),
                prefix + "/Other%20Theme.tmTheme",
                prefix + "/dir/" + filename,
                url.replace("%20", " "), url.replace("%20", "%2520"),
                url.replace("%20", "%2F"), url.replace("%20", "%5C"),
                url.replace("%20", "%00"), url.replace("%20", "%0A"),
                url.replace("%20", "%2E%2E%2F"),
                url.replace("%20", "%3F"), url.replace("%20", "%23"),
                prefix + "/%" + format(ord(filename[0]), "02X") + filename[1:],
                url + "?raw=1", url + "#x",
                prefix + "/../" + filename,
            )
            for bad in invalid:
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    immutable_raw_url(bad)

    def test_vibrant_ink_encoded_paths_are_exact_and_canonical(self):
        # Independent literal pins, not generated from the validator allowlist.
        expected = {
            "https://github.com/ajaxorg/ace/blob/2eea795ed9d70a8126c6527621b00040d32d32f4/lib/ace/theme/textmate/Vibrant%20Ink.tmTheme":
                "67d774a6bf8369d6810a2fcdd7543568e5a5f0f1",
            "https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/tool/tmthemes/Vibrant%20Ink.tmTheme":
                "a1e5cf288b8fb82ef8a6d2182feef521d886aa4b",
        }
        embedded = json.loads(read_file(PACKAGE, EMBEDDED))
        record = next(c for c in embedded["components"]
                      if c["id"] == "ace-theme-vibrant-ink-original")
        self.assertEqual({e["url"]: e["git_blob"] for e in record["evidence"]
                          if "%" in e["url"]}, expected)
        for url in expected:
            self.assertEqual(immutable_raw_url(url),
                             url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
            owner, repo, _, rev, *parts = url.removeprefix("https://github.com/").split("/")
            parent, filename = url.rsplit("/", 1)
            other_revision = next(x.split("/blob/")[1].split("/")[0]
                                  for x in expected if x != url)
            bad = [
                url.replace(rev, other_revision), url.replace(rev, "a" * 40),
                url.replace(rev, "master"), url.replace("/ajaxorg/", "/other/"),
                url.replace("/ace/blob/", "/other/blob/"),
                parent + "/Other%20Theme.tmTheme", parent + "/dir/" + filename,
                parent + "/../" + filename,
                url.replace("Vibrant", "%56ibrant"), url + "?raw=1", url + "#x",
            ]
            bad.extend(url.replace("%20", alias) for alias in
                       (" ", "%2520", "%2F", "%5C", "%00", "%0A",
                        "%2E%2E%2F", "%3F", "%23"))
            for candidate in bad:
                with self.subTest(candidate=candidate), self.assertRaises(ValueError):
                    immutable_raw_url(candidate)

    def test_textmate_encoded_paths_are_scoped_and_canonical(self):
        base = "https://github.com/textmate/io.tmbundle/blob/e8f7b3773544cfc14a7ede7344ed94683f7ed602/Snippets/"
        vala = "https://github.com/technosophos/Vala-TMBundle/blob/2fd9373f90bf74eef0b15f43c7240c28d55bebaa/Snippets/"
        for url in (base + "Indented%20return.plist",
                    vala + "try%3Acatch.tmSnippet",
                    vala + "Verbatim%20string%20%28%22%22%22%29.tmSnippet"):
            self.assertEqual(immutable_raw_url(url), url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/"))
        for url in (base + "Indented return.plist", base + "Indented%2520return.plist",
                    base + "%2E%2E%2FLICENSE.plist", base + "a%2Fb.plist",
                    base + "a%5Cb.plist", base + "a%00b.plist", base + "a%0Ab.plist",
                    base + "a%3Fb.plist", base + "a%23b.plist", base + "%61.plist",
                    base + "a%20b.plist?raw=1", vala + "try%3acatch.tmSnippet",
                    base.replace("textmate/io.tmbundle", "other/repo") + "a%20b.plist",
                    base.replace("e8f7b3773544cfc14a7ede7344ed94683f7ed602", "a" * 40) + "a%20b.plist"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                immutable_raw_url(url)

    def test_textmate_collection_exact_and_tamper(self):
        def source(i):
            return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
                    '<!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN" '
                    '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
                    '<plist version="1.0"><dict>'
                    f'<key>name</key><string>n{i}</string>'
                    '<key>content</key><string>&lt;x&gt;\n\t</string>'
                    '<key>scope</key><string>source.io</string>'
                    '<key>uuid</key><string>12345678-1234-1234-1234-123456789abc</string>'
                    '</dict></plist>\n').encode()
        sources = [source(i) for i in range(10)]
        rows = [{"name": f"n{i}", "content": "<x>\n\t", "scope": "io"} for i in range(10)]
        def module(entries):
            return ('"use strict";\n\nexports.snippets = ' + json.dumps(entries)
                    + ';\nexports.scope = "io";\n').encode()
        good = module(rows)
        self.assertTrue(textmate_snippet_collection(sources, good, "io"))
        self.assertTrue(textmate_snippet_collection(sources, module(rows[::-1]), "io"))
        for inputs, output in (
            (sources[:-1], good), (sources + sources[:1], good),
            (sources[:-1] + sources[:1], good), (sources, module(rows[:-1])),
            (sources, module(rows[:-1] + rows[:1])), (sources, module(rows + rows[:1])),
            (sources, good.replace(b'"scope": "io"', b'"scope": "other"', 1)),
            (sources, good.replace(b'"name": "n0"', b'"name": "n0", "name": "n0"', 1)),
            (sources, good + b"run();"),
            ([sources[0].replace(b"<key>name</key>", b"<key>scope</key>")] + sources[1:], good),
            ([sources[0].replace(b"<dict>", b"<dict><!--ignored-->")] + sources[1:], good),
            ([sources[0].replace(b"<string>n0", b"<string><x/>n0")] + sources[1:], good),
            ([sources[0].replace(b"<dict>", b"<dict><key>other</key><string>x</string>")] + sources[1:], good),
            ([sources[0].replace(b"<!DOCTYPE plist PUBLIC", b"<!DOCTYPE evil PUBLIC")] + sources[1:], good),
        ):
            self.assertFalse(textmate_snippet_collection(inputs, output, "io"))
        self.assertFalse(textmate_snippet_collection(sources, good, "vala"))


    def test_textmate_io_historical_return_key_exact_cr(self):
        # Exact original XML bytes; this is the only observed literal CR.
        raw = ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<!DOCTYPE plist PUBLIC \"-//Apple Computer//DTD PLIST 1.0//EN\" \"http://www.apple.com/DTDs/PropertyList-1.0.dtd\">\n<plist version=\"1.0\">\n<dict>\n\t<key>content</key>\n\t<string>\n\t$0\n</string>\n\t<key>keyEquivalent</key>\n\t<string>\r</string>\n\t<key>name</key>\n\t<string>Special: Return Inside Empty Parenthesis</string>\n\t<key>scope</key>\n\t<string>source.io meta.empty-parenthesis.io, source.io meta.comma-parenthesis.io</string>\n\t<key>uuid</key>\n\t<string>0F687653-BF6D-4C2C-A75E-C9193E870BBC</string>\n</dict>\n</plist>\n").encode("utf-8")
        self.assertEqual(git_blob_sha1(raw), "97bfd34c245f79c304f9e3f6c2810477b1037958")
        parsed = textmate_plist_entry(raw)
        self.assertEqual(parsed["name"], "Special: Return Inside Empty Parenthesis")
        self.assertEqual(parsed["keyEquivalent"], "\r")
        self.assertEqual(parsed["content"], "\n\t$0\n")
        self.assertEqual(parsed["scope"], "io meta.empty-parenthesis.io, io meta.comma-parenthesis.io")
        self.assertEqual(textmate_plist_entry(raw.replace(b"\r", b"\n"))["keyEquivalent"], "\n")
        for changed in (raw + b"\n", raw.replace(b"\r", b"\r\r"),
                        raw.replace(b"<string>\r</string>", b"<string>\n</string>").replace(b"$0", b"$0\r")):
            with self.assertRaisesRegex(ValueError, "Unexpected literal CR"):
                textmate_plist_entry(changed)
        sources = [raw] + [
            (f'<plist version="1.0"><dict><key>name</key><string>n{i}</string>'
             '<key>content</key><string>x</string><key>scope</key><string>source.io</string>'
             '<key>uuid</key><string>12345678-1234-1234-1234-123456789abc</string>'
             '</dict></plist>').encode() for i in range(9)]
        rows = [parsed] + [{"name": f"n{i}", "content": "x", "scope": "io"} for i in range(9)]
        def module(entries):
            return ('"use strict";\n\nexports.snippets = ' + json.dumps(entries)
                    + ';\nexports.scope = "io";\n').encode()
        self.assertTrue(textmate_snippet_collection(sources, module(rows), "io"))
        rows[0] = {**parsed, "keyEquivalent": "\n"}
        self.assertFalse(textmate_snippet_collection(sources, module(rows), "io"))

    def test_textmate_collection_inventory_and_bom(self):
        inv, vendor = source_inventory()
        embedded = inv["embedded"]
        self.assertEqual([(n, len(p)) for n, p, _ in textmate_collection_records(embedded)],
                         [("io", 10), ("vala", 31)])
        for n, license_id, notice in (
                ("io", "LicenseRef-TextMate-Bundle", "textmate-io-bundle-license.txt"),
                ("vala", "LicenseRef-TextMate-Bundle AND MIT", "vala-tmbundle-mit.txt")):
            cid = "ace-textmate-" + n + "-snippets"
            record = next(c for c in embedded["components"] if c["id"] == cid)
            self.assertEqual(record["license"], license_id)
            expected = ["third_party/licenses/embedded/" + notice]
            if n == "vala":
                expected.append(VALA_LICENSE_PATH)
            self.assertEqual(record["notices"], expected)
            component = next(c for c in sbom(inv, vendor)["components"] if c["bom-ref"] == "embedded:" + cid)
            self.assertNotIn("version", component)
            self.assertNotIn("purl", component)
            self.assertFalse(any(q["package"]["name"] == record["name"] for q in scan_queries(inv, [])))
        def missing_source(doc):
            record = next(c for c in doc["components"] if c["id"] == "ace-textmate-io-snippets")
            record["evidence"] = [p for p in record["evidence"] if not p["url"].endswith("/Method.plist")]
        self.mutate_embedded(missing_source, "Incomplete TextMate collection pins")

    def test_vala_historical_provenance(self):
        inv, _ = source_inventory()
        result = validate_vala_history(inv["embedded"])
        self.assertEqual((result["inherited"], result["additions"], result["final"]), (14, 17, 31))
        self.assertEqual(result["historical_pins"], 94)
        url = VALA_REDCAR + VALA_REDCAR_REV + "/Bundles/Vala.tmbundle/Snippets/do%20while.plist"
        self.assertTrue(immutable_raw_url(url).endswith("/do%20while.plist"))
        for invalid in (url.replace("do%20while", "other%20file"),
                        url.replace("%20", "%2520"), url.replace("%20", "%2F"),
                        url.replace(VALA_REDCAR_REV, "0" * 40)):
            with self.assertRaises(ValueError):
                immutable_raw_url(invalid)
        def record(doc):
            return next(c for c in doc["components"] if c["id"] == "ace-textmate-vala-snippets")
        def missing(doc):
            record(doc)["evidence"] = [p for p in record(doc)["evidence"] if p["url"] != url]
        def changed(doc):
            next(p for p in record(doc)["evidence"] if p["url"] == url)["git_blob"] = "0" * 40
        def duplicate(doc):
            record(doc)["evidence"].append(next(p for p in record(doc)["evidence"] if p["url"] == url))
        def wrong_license(doc):
            record(doc)["license"] = "MIT"
        for edit in (missing, changed, duplicate, wrong_license):
            with self.subTest(edit=edit.__name__):
                self.mutate_embedded(edit, "Incomplete Vala historical provenance")

    def test_xqlint_grammar_body_exact(self):
        relation = "xqlint-ebnf-body-exact"
        signature = (b"var XQueryTokenizer = exports.XQueryTokenizer = function "
                     b"XQueryTokenizer(string, parsingEventHandler)\n{\n"
                     b"  init(string, parsingEventHandler);\n?>\n")
        body = signature + b"\nRule ::= 'a'\n"
        old = (b"<?xqlint\n/* ***** BEGIN LICENSE BLOCK *****\n"
               b" * Copyright (c) 2010, Ajax.org B.V.\n"
               b" * ***** END LICENSE BLOCK ***** */\n\n"
               b"define(function(require, exports, module){\n"
               + body + b"\n<?ENCORE?>\n\n<?xqlint\n});\n?>\n")
        new = b"<?xqlint\n" + body + b"\n<?ENCORE?>\n\n<?xqlint\n?>\n"
        self.assertTrue(embedded_source_relation(old, new, relation))
        self.assertFalse(embedded_source_relation(old, new.replace(b"'a'", b"'b'"), relation))
        self.assertFalse(embedded_source_relation(old, new.replace(b"Rule ::=", b"Rule  ::="), relation))
        self.assertFalse(embedded_source_relation(old, new + b"\n", relation))

    def test_xqlint_jsoniq_string_delta(self):
        relation = "xqlint-jsoniq-string-delta"
        old_rule = b"         ::= PredefinedEntityRef | CharRef | EscapeQuot | QuotChar | '\"' | EOF"
        new_rule = b"         ::= JSONPredefinedCharRef | JSONCharRef | JSONChar | '\"' | EOF"
        anchor = b"<?TOKENS?>\n\n"
        insertion = b"JSONChar ::= [^\"\\]\n\nJSONCharRef\n         ::= '\\' 'u' [0-9a-fA-F] [0-9a-fA-F] [0-9a-fA-F] [0-9a-fA-F]\n         \nJSONPredefinedCharRef\n         ::= '\\' ( '\\' | '/' | '\"' | \"'\" | 'b' | 'f' | 'n' | 'r' | 't' )\n         \n"
        old = b"QuotString\n" + old_rule + b"\n" + anchor + b"ModuleDecl\n"
        new = b"QuotString\n" + new_rule + b"\n" + anchor + insertion + b"ModuleDecl\n"
        self.assertTrue(embedded_source_relation(old, new, relation))
        self.assertFalse(embedded_source_relation(old, new + b"\n", relation))
        self.assertFalse(embedded_source_relation(old + anchor, new + anchor, relation))
        self.assertFalse(embedded_source_relation(old, new.replace(b"JSONCharRef", b"Other", 1), relation))


if __name__ == "__main__":
    unittest.main()
