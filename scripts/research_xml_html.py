#!/usr/bin/env python3
"""Inert XML/HTML standards evidence comparison; no JS, DTD or XML execution."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
from urllib.request import urlopen

try:
    from .audit_ace_residual import MODULE, archive_members, digest
    from .ace_worker_profile import ROOT, LOCK, read_profile, delivered_family
except ImportError:
    from audit_ace_residual import MODULE, archive_members, digest
    from ace_worker_profile import ROOT, LOCK, read_profile, delivered_family

PACKAGE = ROOT / "hass_configurator"
ACE = "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"
VALIDATOR = "724a15b0dd40841b03a7a8bc4abde8bdb16c0385"
VALIDATOR_IMPORT = "b16964a98f53785ef9d19800f42f627aa0b1e303"
DTD_DIR = "htdocs/sgml-lib/REC-html401-19991224/"
PINS = {
    "xml": ("ajaxorg/ace", ACE, "src/mode/xml_highlight_rules.js", "c8d733b4c2488050d9e8b31dbb7affc298190291"),
    "html": ("ajaxorg/ace", ACE, "src/mode/html.js", "3dce105650e15424d964b6e2e14421109cfa3ac8"),
    "nunjucks": ("ajaxorg/ace", ACE, "src/mode/nunjucks.js", "d2b4531232377b29680f6f967e63906976c5e4bd"),
    "completions": ("ajaxorg/ace", ACE, "src/mode/html_completions.js", "a8d47e2039851539abae4c7d68098a159a5b963b"),
    "completions2013": ("ajaxorg/ace", "e1c86f453fd82fa84f3ef49eb2719c8a779e82e9", "lib/ace/mode/html.js", "0eaf0c1cf36fbb734e415e08b0c542855c4dfccd"),
    "values2014": ("ajaxorg/ace", "4cb699c9d0de54161fab7aa37a229c18b0acf4f0", "lib/ace/mode/html_completions.js", "77c3a98a360578941c19c3b3b014e9f522f448e3"),
    "entities2014": ("ajaxorg/ace", "f972ecf85b34d676c8e8136bd24dcad827296b25", "lib/ace/mode/html_completions.js", "8bddf57a1f24e8fe4b73abd2f5dc706ba298524c"),
    "entities2015": ("ajaxorg/ace", "dae68f0d395cbde42d823fd6dc0d47c8e040c2b8", "lib/ace/mode/html_completions.js", "df5d4fda1979f1989a80d6694f1c70dd9944b7f8"),
    "void2011": ("ajaxorg/ace", "285afeb4f2969596d0ebae7f50ce8b6731a50583", "lib/ace/edit_session/folding.js", "170a82e45c2bb05f2dc79ca17d9847f60ae6ee46"),
    "void2014": ("ajaxorg/ace", "121835bed8f09571c1ab8364fc9cd5225c4e0849", "lib/ace/mode/html.js", "a74ee3ded0fd1188f62356efd1d45e5e2cc04caa"),
    "latin1": ("w3c/markup-validator", VALIDATOR, DTD_DIR + "HTMLlat1.ent", "c6444860477c043b037294ac40566c753124e4d5"),
    "symbol": ("w3c/markup-validator", VALIDATOR, DTD_DIR + "HTMLsymbol.ent", "524bfe11bc4ff64229939c4f2ed7ee003848f2d1"),
    "special": ("w3c/markup-validator", VALIDATOR, DTD_DIR + "HTMLspecial.ent", "5ce5c6ad01f0e8c861559e619491d39b8feb677d"),
    "latin1_2000": ("w3c/markup-validator", VALIDATOR_IMPORT, DTD_DIR + "HTMLlat1.ent", "c6444860477c043b037294ac40566c753124e4d5"),
    "symbol_2000": ("w3c/markup-validator", VALIDATOR_IMPORT, DTD_DIR + "HTMLsymbol.ent", "524bfe11bc4ff64229939c4f2ed7ee003848f2d1"),
    "special_2000": ("w3c/markup-validator", VALIDATOR_IMPORT, DTD_DIR + "HTMLspecial.ent", "5ce5c6ad01f0e8c861559e619491d39b8feb677d"),
}
XML_MODULE = "ace/mode/xml_highlight_rules"
HTML_MODULE = "ace/mode/html"
COMP_MODULE = "ace/mode/html_completions"
NJ_MODULE = "ace/mode/nunjucks"
TARGETS = (XML_MODULE, HTML_MODULE, COMP_MODULE, NJ_MODULE)
ISO_NOTICE = "third_party/licenses/embedded/html4-iso-entity-notice-reference.txt"
MAX_SOURCE = 256 * 1024
MAX_CONTAINER = 8 * 1024 * 1024
STRING = r'''"(?:[^"\\\r\n]|\\.)*"|'(?:[^'\\\r\n]|\\.)*' '''
STRING = "(?:" + STRING.rstrip() + ")"
ARRAY = r"\[\s*" + STRING + r"(?:\s*,\s*" + STRING + r")*\s*\]"
# Factual observations from the dated W3C documents, not byte-pinned web pages.
VOID_2011 = "area base br col command embed hr img input keygen link meta param source track wbr".split()
VOID_2014_51 = "area base br col embed hr img input keygen link menuitem meta param source track wbr".split()
OPTIONAL_2011 = "html head body li dt dd p rt rp optgroup option colgroup thead tbody tfoot tr td th".split()
XML_BMP_RANGES = ((0xc0, 0xd6), (0xd8, 0xf6), (0xf8, 0x2ff),
                  (0x370, 0x37d), (0x37f, 0x1fff), (0x200c, 0x200d),
                  (0x2070, 0x218f), (0x2c00, 0x2fef), (0x3001, 0xd7ff),
                  (0xf900, 0xfdcf), (0xfdf0, 0xfffd))


def git_blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def pinned(label, fetch=None):
    repo, rev, path, expected = PINS[label]
    url = f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"
    if fetch is None:
        with urlopen(url, timeout=25) as response:
            raw = response.read(MAX_SOURCE + 1)
    else:
        raw = fetch(url)
    if not 0 < len(raw) <= MAX_SOURCE or git_blob(raw) != expected:
        raise ValueError("XML/HTML source pin mismatch: " + label)
    return raw


def unique_pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("Duplicate literal key: " + key)
        result[key] = value
    return result


def static_object(text, start):
    """Parse only bounded JSON-like objects, bare identifier keys and ints.

    This is not a general JS parser. No calls, computed keys, getters,
    shorthand, expressions, comments, spread, or evaluation are accepted.
    """
    token = re.compile(r'\s*("(?:[^"\\\r\n]|\\.)*"|[A-Za-z_$][A-Za-z0-9_$]*|[0-9]+|[{}:,])')
    position = start
    count = 0

    def take():
        nonlocal position, count
        match = token.match(text, position)
        if not match or position - start > 100000 or count >= 20000:
            raise ValueError("Unsupported or oversized static object")
        position = match.end()
        count += 1
        return match[1]

    def obj(first, depth=0):
        if first != "{" or depth > 3:
            raise ValueError("Unexpected static object nesting")
        items = []
        key = take()
        if key == "}":
            return {}
        while True:
            if key.startswith('"'):
                key = json.loads(key)
            elif not re.fullmatch(r"[A-Za-z_$][A-Za-z0-9_$]*|[0-9]+", key):
                raise ValueError("Invalid literal key")
            if take() != ":":
                raise ValueError("Missing static colon")
            value = take()
            if value == "{":
                value = obj(value, depth + 1)
            elif value.isdecimal():
                value = int(value)
            else:
                raise ValueError("Unsupported static value")
            items.append((key, value))
            separator = take()
            if separator == "}":
                return unique_pairs(items)
            if separator != ",":
                raise ValueError("Unexpected static separator")
            key = take()

    return obj(take())


def attribute_map(text):
    # The first element is a; the first attribute is href in the 2014/current map.
    anchors = list(re.finditer(r'=\s*(?=\{\s*(?:"a"|a)\s*:\s*\{\s*(?:"href"|href)\s*:)', text))
    if len(anchors) != 1:
        raise ValueError("Unexpected HTML attributeMap framing")
    return static_object(text, anchors[0].end())


def historical_map(text):
    match = re.search(r"var attributeMap\s*=\s*(\{.*?\n\});", text, re.S)
    if not match:
        raise ValueError("Historical HTML attributeMap missing")
    return json.loads(match[1], object_pairs_hook=unique_pairs)


def pairs(table):
    return {(element, name) for element, values in table.items() for name in values}


def string_array(text, first):
    # Anchor on the first literal, then consume only a static array.
    prefix = r"\[\s*(?:\"" + re.escape(first) + r"\"|'" + re.escape(first) + r"')"
    matches = list(re.finditer(r"(?=" + prefix + ")" + ARRAY, text))
    if len(matches) != 1:
        raise ValueError("Unexpected static string array: " + first)
    return [ast.literal_eval(m.group()) for m in re.finditer(STRING, matches[0].group())]


def entity_names(text):
    old = "'&Aacute;'" in text
    values = string_array(text, "&Aacute;" if old else "Aacute;")
    if not all(re.fullmatch(r"&?[A-Za-z][A-Za-z0-9]*;", value) for value in values):
        raise ValueError("Invalid entity name")
    names = [value.lstrip("&")[:-1] for value in values]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate HTML entity name")
    return names


def dtd_names(raw):
    # Lexical declaration names only; never expand a DTD or SGML entity.
    names = re.findall(rb'^<!ENTITY[ \t]+([A-Za-z][A-Za-z0-9]*)[ \t]+CDATA[ \t]+"', raw, re.M)
    return [n.decode("ascii") for n in names]


def xml_regex(text):
    pattern = r'(?=["\']\[_:a-zA-Z)' + STRING
    matches = list(re.finditer(pattern, text))
    if len(matches) != 1:
        raise ValueError("Unexpected XML tagRegex")
    return ast.literal_eval(matches[0].group())


def xml_comparison(pattern):
    match = re.fullmatch(r"(\[[^\]]+\])(\[[^\]]+\])\*", pattern)
    if not match:
        raise ValueError("Unexpected XML regex shape")
    start = set(map(ord, ":_ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"))
    start.update(x for lo, hi in XML_BMP_RANGES for x in range(lo, hi + 1))
    char = start | set(map(ord, "-.0123456789")) | {0xb7, 0x203f, 0x2040} | set(range(0x300, 0x370))
    result = {}
    for key, regex, expected in (("NameStartChar", match[1], start), ("NameChar", match[2], char)):
        compiled = re.compile(regex)
        actual = {cp for cp in range(65536) if compiled.fullmatch(chr(cp))}
        result[key] = {"w3c_bmp_count": len(expected), "ace_bmp_count": len(actual),
                       "ace_only": len(actual - expected), "w3c_only": len(expected - actual),
                       "w3c_only_points": [f"U+{cp:04X}" for cp in sorted(expected - actual)]}
    return result


def modules(raw):
    if len(raw) > MAX_CONTAINER:
        raise ValueError("Oversized module carrier")
    matches = list(MODULE.finditer(raw))
    result = {}
    for i, match in enumerate(matches):
        name = match[1].decode("utf-8")
        if name in TARGETS:
            if name in result:
                raise ValueError("Duplicate target module: " + name)
            end = matches[i + 1].start() if i + 1 < len(matches) else len(raw)
            result[name] = raw[match.start():end].decode("utf-8")
    return result


def run(archive, residual_path, output):
    head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    report = {"schema": 1, "source_checkout": head, "status": "incomplete"}
    try:
        sources = {key: pinned(key) for key in PINS}
        report["source_pins"] = {key: {"repo": PINS[key][0], "revision": PINS[key][1],
                                       "path": PINS[key][2], "git_blob": git_blob(raw),
                                       "sha256": digest(raw)}
                                 for key, raw in sources.items()}
        decoded = {k: v.decode("utf-8") for k, v in sources.items()}
        current = decoded["completions"]
        common, events = (string_array(current, name) for name in ("accesskey", "onabort"))
        table = attribute_map(current)
        first, later = (historical_map(decoded[k]) for k in ("completions2013", "values2014"))
        names = entity_names(current)
        if names != entity_names(decoded["entities2014"]) or names != entity_names(decoded["entities2015"]):
            raise ValueError("HTML entity name order drift")
        for key in ("latin1", "symbol", "special"):
            if sources[key] != sources[key + "_2000"]:
                raise ValueError("Historical DTD import byte mismatch: " + key)
        dtd_groups = {k: dtd_names(sources[k]) for k in ("latin1", "symbol", "special")}
        flat = [name for group in dtd_groups.values() for name in group]
        if len(flat) != len(set(flat)) or set(flat) != set(names):
            raise ValueError("HTML4 entity name set mismatch")
        if (PACKAGE / ISO_NOTICE).read_bytes() not in sources["latin1"]:
            raise ValueError("ISO historical notice reference mismatch")
        voids = string_array(decoded["html"], "area")
        optional = string_array(decoded["html"], "li")
        for k in ("nunjucks", "void2014"):
            if string_array(decoded[k], "area") != voids or string_array(decoded[k], "li") != optional:
                raise ValueError("HTML/Nunjucks historical array drift")
        first_void = re.search(r"voidElements:\s*\{(.*?)\}", decoded["void2011"], re.S)
        if not first_void or re.findall(r'"([a-z]+)"\s*:', first_void[1]) != VOID_2011:
            raise ValueError("2011 historical void element witness mismatch")
        if set(voids) != set(VOID_2014_51) or not set(optional) <= set(OPTIONAL_2011):
            raise ValueError("HTML dated witness mismatch")
        regex = xml_regex(decoded["xml"])
        if "http://www.w3.org/TR/REC-xml/#NT-NameChar" not in decoded["xml"]:
            raise ValueError("Missing XML specification reference")
        lock = json.loads(LOCK.read_text("utf-8"))
        expected = delivered_family(read_profile(), lock)
        residual = json.loads(residual_path.read_text("utf-8"))
        if (residual["source_checkout"] != head or residual["ace_source_commit"] != ACE
                or residual["ace_archive_sha256"] != lock["sha256"]
                or residual["status"] != "provenance-leads-review-required"):
            raise ValueError("Residual report provenance mismatch")
        if archive.stat().st_size > 64 * 1024 * 1024 or digest(archive.read_bytes()) != lock["sha256"]:
            raise ValueError("Archive pin mismatch")
        assets = [a for a in residual["assets"] if a["file"].startswith("mode-")]
        if {a["file"] for a in assets} != {name for name in expected if name.startswith("mode-")}:
            raise ValueError("Incomplete mode inventory")
        selected = {}
        for asset in assets:
            name = asset["file"]
            raw = (PACKAGE / "vendor/ace" / name).read_bytes()
            if digest(raw) != expected[name] or digest(raw) != asset["delivered"]["sha256"]:
                raise ValueError("Delivered mode pin mismatch: " + name)
            found = modules(raw)
            if set(found) != set(asset["delivered"]["modules"]) & set(TARGETS):
                raise ValueError("Target module census mismatch: " + name)
            if found:
                selected[name] = found
        prefix = "package/src-noconflict/"
        with tarfile.open(archive, "r:gz") as tar:
            plain = archive_members(tar, {prefix + name for name in selected})
        carriers = {key: [] for key in TARGETS}
        for name, shipped in selected.items():
            raw = plain[prefix + name]
            upstream = modules(raw)
            if set(upstream) != set(shipped):
                raise ValueError("Plain/delivered module mismatch: " + name)
            for key, text in shipped.items():
                for variant in (text, upstream[key]):
                    if key == XML_MODULE:
                        if xml_regex(variant) != regex or "NameStartChar" in variant or "#NT-NameChar" in variant:
                            raise ValueError("XML retained expression drift: " + name)
                    elif key == COMP_MODULE:
                        if (attribute_map(variant) != table or entity_names(variant) != names
                                or string_array(variant, "accesskey") != common
                                or string_array(variant, "onabort") != events):
                            raise ValueError("HTML completion payload drift: " + name)
                    else:
                        if string_array(variant, "area") != voids or string_array(variant, "li") != optional:
                            raise ValueError("HTML folding payload drift: " + name)
                carriers[key].append(name)
        records = json.loads((PACKAGE / "third_party/embedded.json").read_text("utf-8"))["components"]
        for cid, keys in (("ace-xml-specification-lineage-review", (XML_MODULE,)),
                          ("ace-html-specification-lineage-review", (COMP_MODULE, NJ_MODULE))):
            record = next(r for r in records if r["id"] == cid)
            expected_locations = {("vendor/ace/" + name, key) for key in keys for name in carriers[key]}
            if {(r["file"], r["marker"]) for r in record["locations"]} != expected_locations:
                raise ValueError("Embedded specification locations drift: " + cid)
        values = [v for attrs in table.values() for v in attrs.values() if isinstance(v, dict)]
        report.update({"carriers": carriers, "xml_bmp_comparison": xml_comparison(regex),
                       "xml_source_comments_absent_in_target_builds": True,
                       "html_void_elements": voids, "html_optional_end_tags": optional,
                       "html_void_set_equals_2014_51": True, "html_void_order_equals_2014_51": voids == VOID_2014_51,
                       "html_entity_group_counts": {k: len(v) for k, v in dtd_groups.items()},
                       "html_entity_count": len(names), "html_entity_same_set_as_dtd": True,
                       "validator_dtd_import_2000_byte_equal_to_2025": True,
                       "html_entity_order_unchanged_since_2014": True,
                       "html_entity_same_order_as_dtd": names == flat,
                       "common_attributes": len(common), "event_attributes": len(events),
                       "element_counts": [len(first), len(later), len(table)],
                       "pair_counts": [len(pairs(first)), len(pairs(later)), len(pairs(table))],
                       "initial_pairs_retained": len(pairs(first) & pairs(table)),
                       "enumerations": len(values), "enumerated_values": sum(map(len, values)),
                       "limitations": [
                           "Dated W3C page facts manually observed, not immutable Git or full web document byte pins.",
                           "DTD Git witnesses are exact 2000 import and 2025 validator copies of HTML4 sets; exact original Ace acquisition route not established.",
                           "Identifier/set equality does not prove copied DTD expression, third-party license applicability or clearance.",
                           "XML regex comparison is BMP only, not a conforming XML validator test.",
                           "No complete source reconstruction, legal clearance, package identity or worker nested audit."
                       ]})
        report["status"] = "specification-payloads-compared-review-open"
    except Exception as exc:
        report["error"] = {"type": type(exc).__name__, "message": str(exc)}
        raise
    finally:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ace", type=Path, required=True)
    ap.add_argument("--residual", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    run(args.ace, args.residual, args.output)
