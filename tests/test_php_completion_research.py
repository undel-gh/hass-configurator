import tempfile
from pathlib import Path
import subprocess
import unittest

from scripts import research_php_completions as audit


class PhpCompletionResearchTests(unittest.TestCase):
    def test_strict_map_and_null(self):
        raw = b'var functionMap = {"f":["f()",null],"g":["g()","text"]};'
        self.assertEqual(audit.parse_map(raw)["f"], ["f()", None])
        for bad in (b'var functionMap = {"f":["a","b"],"f":["c","d"]};',
                    b'var functionMap = {"f":["a",123]};',
                    b'var functionMap = {"f":["a","b"]} + sideEffect();',
                    b'var functionMap = call();'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                audit.parse_map(bad)

    def test_proto_scope_and_class_prefix(self):
        raw = "/* {{{ proto bool ZipArchive::addGlob(string pattern)\n   Add files. */\nint x;"
        result = list(audit.candidates(raw, False))
        self.assertEqual(result, [("ZipArchive::addGlob", "bool ZipArchive::addGlob(string pattern)", "Add files.", 1)])
        self.assertEqual(audit.signature_kind(result[0][1], "bool addGlob(string pattern)"), "class-prefix-removed")
        self.assertEqual(audit.signature_kind(result[0][1], "int addGlob(string pattern)"), "different-or-transformed")
        self.assertEqual(list(audit.candidates("/* unrelated comment */", False)), [])

    def test_manual_markup_without_entity_execution(self):
        raw = '<refnamediv><refname>f</refname><refpurpose>Use <function>g</function> &amp; &unknown;</refpurpose></refnamediv>'
        self.assertEqual(list(audit.candidates(raw, True)), [("f", None, "Use g & &unknown;", 1)])
        self.assertEqual(list(audit.candidates('<refnamediv><refname>f</refname></refnamediv>', True)), [])

    def test_name_bound_match_and_header_hints(self):
        index = audit.build_index({"current": {"f": ["f()", "A &amp; B"], "g": ["g()", "A & B"]}})
        self.assertEqual(index[("f", "A & B")], {("current", "f", "html-entity")})
        self.assertNotIn(("h", "A & B"), index)
        self.assertEqual(audit.header_hint("version 3.01 of the PHP license"), "PHP-3.01-header")
        self.assertEqual(audit.header_hint("version 2.00 of the Zend license"), "Zend-2.0-header")
        self.assertEqual(audit.header_hint("unknown"), "other-or-unclassified-header")

    def test_git_regular_blob_reader(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", directory], check=True)
            (root / "x.c").write_bytes(b"/* proto int f()\nexample */")
            (root / "other.txt").write_text("not selected")
            subprocess.run(["git", "-C", directory, "add", "."], check=True)
            subprocess.run(["git", "-C", directory, "-c", "user.name=Test", "-c",
                            "user.email=test@example.invalid", "commit", "-qm", "test"], check=True)
            ref = audit.git(root, "rev-parse", "HEAD").decode().strip()
            rows = list(audit.source_blobs(root, ref, False))
            self.assertEqual(rows, [("x.c", audit.blob((root / "x.c").read_bytes()), (root / "x.c").read_bytes())])

    def test_large_fileinfo_exception_is_exact_and_bounded(self):
        for expected, size in audit.LARGE_FILEINFO.items():
            path = "ext/fileinfo/data_file.c"
            audit.validate_blob_size(path, expected, size, size)
            for args in ((path, expected, size + 1, size + 1),
                         ("other.c", expected, size, size),
                         (path, "0" * 40, size, size),
                         (path, expected, size, audit.MAX_TOTAL + 1)):
                with self.subTest(args=args), self.assertRaises(ValueError):
                    audit.validate_blob_size(*args)
        audit.validate_blob_size("ordinary.c", "0" * 40, audit.MAX_BLOB, audit.MAX_BLOB)
        with self.assertRaisesRegex(ValueError, "ordinary.c.*size="):
            audit.validate_blob_size("ordinary.c", "0" * 40, audit.MAX_BLOB + 1, audit.MAX_BLOB + 1)
        with self.assertRaises(ValueError):
            audit.validate_blob_size("ordinary.c", "0" * 40, -1, 0)

    def test_php_30_and_conflicting_headers(self):
        self.assertEqual(audit.header_hint("version 3.0 of the PHP license"), "PHP-3.0-header")
        self.assertEqual(audit.header_hint("version 3.01 of the PHP license"), "PHP-3.01-header")
        self.assertEqual(audit.header_hint("version 3.0 of the PHP license; version 2.00 of the Zend license"),
                         "other-or-unclassified-header")

    def test_bounded_manual_display_variant(self):
        raw = '<refnamediv><refname>chop</refname><refpurpose>&Alias; <function>rtrim</function></refpurpose></refnamediv>'
        self.assertEqual(list(audit.candidates(raw, True)),
                         [("chop", None, "&Alias; rtrim", 1)])
        self.assertEqual(list(audit.manual_rendered_candidates(raw)),
                         [("chop", None, "Alias of rtrim()", 1)])
        raw = '<refnamediv><refname>date_create_immutable</refname><refpurpose>&Alias; <methodname>DateTimeImmutable::__construct</methodname></refpurpose></refnamediv>'
        self.assertEqual(list(audit.manual_rendered_candidates(raw)),
                         [("date_create_immutable", None, "Alias of DateTimeImmutable::__construct()", 1)])
        self.assertEqual(list(audit.manual_rendered_candidates(raw.replace("&Alias;", "&unknown;"))),
                         [("date_create_immutable", None, "&unknown; DateTimeImmutable::__construct()", 1)])
        self.assertEqual(list(audit.manual_rendered_candidates('<refnamediv><refname>x</refname><refpurpose><function>x</function>()</refpurpose></refnamediv>')), [])
        self.assertEqual(list(audit.manual_rendered_candidates('<refnamediv><refname>x</refname><refpurpose>plain text</refpurpose></refnamediv>')), [])

    def test_independent_signature_matching_even_without_description(self):
        text = "/* proto int f() */\n/* proto bool Thing::g(string arg)\nprose */"
        candidates = list(audit.signature_candidates(text))
        self.assertEqual(candidates, [("f", "int f()", 1),
                                     ("Thing::g", "bool Thing::g(string arg)", 2)])
        entries = {"f": ["int f()", None], "g": ["bool g(string arg)", ""],
                   "unrelated": ["int f()", None]}
        index = audit.signature_index(entries)
        self.assertEqual(list(audit.signature_hits(index, "f", "int   f()")),
                         [("f", "normalized-exact")])
        self.assertEqual(list(audit.signature_hits(index, "Thing::g", "bool Thing::g(string arg)")),
                         [("g", "class-prefix-removed")])
        self.assertEqual(list(audit.signature_hits(index, "f", "bool f()")), [])

    def test_manual_signature_rendering_is_bounded_and_name_scoped(self):
        raw = ('<methodsynopsis><type class="union"><type>GdImage</type>'
               '<type>false</type></type><methodname>imagecreatefrombmp</methodname>'
               '<methodparam><type>string</type><parameter>filename</parameter>'
               '</methodparam></methodsynopsis>')
        rows = list(audit.manual_signature_candidates(raw))
        self.assertEqual(rows[0], ("imagecreatefrombmp",
                                   "imagecreatefrombmp(string $filename): GdImage|false",
                                   1, "modern-explicit-fields"))
        idx = audit.manual_signature_index({
            "imagecreatefrombmp": [rows[0][1], None],
            "unrelated": [rows[0][1], ""]})
        self.assertEqual(list(audit.manual_signature_hits(idx, *rows[0][:2])),
                         [("imagecreatefrombmp", "qualified-key")])
        for bad in (raw.replace("<type>string</type>", "<type>&external;</type>"),
                    "<!--" + raw + "-->", "<![CDATA[" + raw + "]]>",
                    raw.replace("<methodparam>", '<methodparam choice="opt">'),
                    raw.replace("<parameter>filename</parameter>",
                                "<parameter>filename</parameter><modifier>unknown</modifier>")):
            self.assertEqual(list(audit.manual_signature_candidates(bad)), [])

    def test_manual_namespace_and_explicit_optional_default(self):
        raw = ('<methodsynopsis><type>mysql_xdevapi\\Session</type>'
               '<methodname>mysql_xdevapi\\getSession</methodname>'
               '<methodparam><type>string</type><parameter>uri</parameter>'
               '</methodparam></methodsynopsis>')
        name, sig, _, _ = next(audit.manual_signature_candidates(raw))
        self.assertEqual(sig, r"mysql_xdevapi\getSession(string $uri): mysql_xdevapi\Session")
        idx = audit.manual_signature_index({"mysql_xdevapi_getsession": [sig, None]})
        self.assertEqual(list(audit.manual_signature_hits(idx, name, sig)),
                         [("mysql_xdevapi_getsession", "qualified-key")])
        opt = ('<methodsynopsis><type>int</type><methodname>f</methodname>'
               '<methodparam choice="opt"><type>int</type><parameter>n</parameter>'
               '<initializer>0</initializer></methodparam></methodsynopsis>')
        self.assertEqual(list(audit.manual_signature_candidates(opt)),
                         [("f", "f(int $n = 0): int", 1, "modern-explicit-fields")])
