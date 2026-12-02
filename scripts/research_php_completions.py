#!/usr/bin/env python3
"""Inert, bounded PHP completion provenance census; no PHP/JS/XML execution."""
import argparse
from collections import Counter, defaultdict
import hashlib
import html
from itertools import chain
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ACE_REFS = (
    ("original", "daaa34d3150f8160a6fde04ce94c32a621260c8c", "lib/ace/mode/php_completions.js", "cb6f82e0189c84fd1bb0e00e42f4dbf575d591f2", 2306),
    ("pre2022", "f2698895d6617f1c7ebeed14b7ecbb1c5d71bb51", "lib/ace/mode/php_completions.js", "195c6a488d0da973cbd9a96ae54e39909a68dea9", 2311),
    ("current", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/mode/php_completions.js", "675f0d079ca3a86f289442fbb2ec173bd4f1411f", 2564),
)
PHP_REFS = {"5.2.17":"dabfd7727f5496ebd913488f6a996117f8597686","5.3.29":"babeca356b657f2fe14a8be21d31eadadc5a971a","5.4.34":"68e556fc008f46d43716a53bce58d62d0f8b8f5a","5.5.18":"a856d8cc4f18ebd63c112a55f3de20602e7d12a3","5.6.2":"f94c1df85fb004bb35091da5cebe730589a409b8","7.3.20":"f1a84334be96b4b440fa9726ae8bb116e509455a"}
DOC_REFS = {"2014":"d7a244ba75f1e8c7a5be8ec229b02190c4c68f58","2020":"087a636933ab1797a0f3ef2955b5f01fc7afdaab","2022":"9fc8bcc0836f56a98cf432c8f933e0d96c8d680a"}
MAX_BLOB = 8 * 1024 * 1024
# Large generated fileinfo tables, checked in untruncated pinned Git trees.
# Permit only the exact path, Git blob and byte length; retain all other bounds.
LARGE_FILEINFO = {
    "fed2728e9f3c6619ca02c03e5598e2c059f18b37": 13820441,
    "15e0fa6a8aedbfd2bd979f9bbad264b7e8412138": 15801957,
    "5b24670a729f93451fb08ff6812c3fba6b256878": 16998743,
    "fb48cbdb35c02ffb031f6d692d68437558488b9d": 32171095,
}
MAX_EXCEPTION_BLOB = 32 * 1024 * 1024
MAX_TOTAL = 512 * 1024 * 1024
MAX_FILES = 40000
MAX_MATCHES = 250000
MAX_SIGNATURE_MATCHES = 150000
MAX_MANUAL_SIGNATURE_MATCHES = 150000

PROTO = re.compile(r"/\*\s*(?:\{\{\{\s*)?proto\s+(.*?)\*/", re.S)
NAME = re.compile(r"([A-Za-z_][A-Za-z0-9_:]*)\s*\(")
REFDIV = re.compile(r"<refnamediv(?:\s[^>]*)?>(.*?)</refnamediv>", re.S)
REFNAME = re.compile(r"<refname(?:\s[^>]*)?>(.*?)</refname>", re.S)
REFPURPOSE = re.compile(r"<refpurpose(?:\s[^>]*)?>(.*?)</refpurpose>", re.S)
CODE = re.compile(r"\b(?:ZEND_FUNCTION|PHP_FUNCTION|TSRMLS_CC|zend_parse_parameters|INTERNAL_FUNCTION_PARAM_PASSTHRU)\b")


def blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def norm(text):
    return " ".join(text.split())


def xml_text(text):
    # No XML parser, DTD, external entities or network entity resolution.
    # Preserve unknown DocBook entities; simple markup removal only.
    return norm(html.unescape(re.sub(r"<[^>]*>", "", text)))


def unique_pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate map key: {key}")
        result[key] = value
    return result


def parse_map(raw):
    text = raw.decode("utf-8")
    marker = "var functionMap = "
    if text.count(marker) != 1:
        raise ValueError("unexpected functionMap boundary")
    payload = text.split(marker, 1)[1]
    result, end = json.JSONDecoder(object_pairs_hook=unique_pairs).raw_decode(payload)
    if not payload[end:].startswith(";") or not isinstance(result, dict):
        raise ValueError("unexpected map terminator")
    for key, row in result.items():
        if (not key or not isinstance(row, list) or len(row) != 2
                or not isinstance(row[0], str) or not (row[1] is None or isinstance(row[1], str))):
            raise ValueError(f"unexpected completion entry: {key}")
    return result


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def require_ref(repo, ref):
    if git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip() != ref:
        raise ValueError("wrong source revision")


def validate_blob_size(path, expected, size, total):
    """Fail closed except for exact, bounded generated fileinfo witnesses."""
    exception = (path == "ext/fileinfo/data_file.c"
                 and LARGE_FILEINFO.get(expected) == size
                 and 0 <= size <= MAX_EXCEPTION_BLOB)
    if size < 0 or (size > MAX_BLOB and not exception) or total > MAX_TOTAL:
        raise ValueError(f"corpus byte bound exceeded: {path} blob={expected} "
                         f"size={size} total={total}")


def source_blobs(repo, ref, doc):
    """Read tracked regular blobs only via Git objects, never checkout/execute."""
    require_ref(repo, ref)
    tree = git(repo, "ls-tree", "-rz", "--full-tree", ref)
    rows = []
    for item in tree.split(b"\0"):
        if not item:
            continue
        meta, raw_path = item.split(b"\t", 1)
        mode, kind, expected = meta.decode().split()
        path = raw_path.decode("utf-8")
        selected = path.endswith(".xml") if doc else path.endswith((".c", ".h", ".cpp", ".cc", ".cxx", ".re"))
        if selected and mode in ("100644", "100755") and kind == "blob":
            rows.append((path, expected))
    if len(rows) > MAX_FILES:
        raise ValueError("corpus file count exceeds bound")
    total = 0
    with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        try:
            for path, expected in rows:
                proc.stdin.write(expected.encode() + b"\n")
                proc.stdin.flush()
                parts = proc.stdout.readline(256).decode().split()
                if len(parts) != 3 or parts[:2] != [expected, "blob"]:
                    raise ValueError("unexpected Git batch header")
                size = int(parts[2])
                total += size
                validate_blob_size(path, expected, size, total)
                raw = proc.stdout.read(size)
                if len(raw) != size or proc.stdout.read(1) != b"\n" or blob(raw) != expected:
                    raise ValueError("Git corpus blob mismatch")
                yield path, expected, raw
        finally:
            proc.stdin.close()
            # If consumer aborts, terminate a possibly blocked child.
            if proc.poll() is None:
                proc.terminate()
            proc.wait()


def header_hint(text):
    header = text[:4096].lower()
    hints = [label for marker, label in (
        ("version 3.01 of the php license", "PHP-3.01-header"),
        ("version 3.0 of the php license", "PHP-3.0-header"),
        ("version 2.00 of the zend license", "Zend-2.0-header"),
    ) if marker in header]
    if len(hints) == 1:
        return hints[0]
    return "other-or-unclassified-header"


def candidates(text, doc):
    if doc:
        for div in REFDIV.finditer(text):
            descriptions = REFPURPOSE.findall(div[1])
            if len(descriptions) != 1:
                continue
            desc = xml_text(descriptions[0])
            for name in REFNAME.findall(div[1]):
                if desc:
                    yield xml_text(name), None, desc, text.count("\n", 0, div.start()) + 1
        return
    for match in PROTO.finditer(text):
        lines = match[1].strip().splitlines()
        if len(lines) < 2:
            continue
        sig, desc = lines[0].strip(), norm(" ".join(lines[1:]))
        name = NAME.search(sig)
        if name and desc:
            yield name[1], sig, desc, text.count("\n", 0, match.start()) + 1


INLINE_CALL = re.compile(r"<(function|methodname)>([A-Za-z_][A-Za-z0-9_]*(?:::[A-Za-z_][A-Za-z0-9_]*)?)</\1>(?!\(\))")
ALIAS_DECL = re.compile(rb'(?m)^<!ENTITY Alias[ \t]+"Alias of"[ \t]*>')


def manual_rendered_candidates(text):
    """One explicitly bounded DocBook display transform, no entity processor."""
    for div in REFDIV.finditer(text):
        descriptions = REFPURPOSE.findall(div[1])
        if len(descriptions) != 1:
            continue
        raw = descriptions[0]
        rendered = INLINE_CALL.sub(lambda m: m[2] + "()", raw.replace("&Alias;", "Alias of"))
        desc = xml_text(rendered)
        if not desc or desc == xml_text(raw):
            continue
        for name in REFNAME.findall(div[1]):
            yield xml_text(name), None, desc, text.count("\n", 0, div.start()) + 1


def base_name(name):
    # Class qualification may be removed by original extraction; report it.
    return name.rsplit("::", 1)[-1].casefold()


def signature_kind(candidate, delivered):
    if candidate is None:
        return "not-compared-manual-refpurpose"
    if norm(candidate) == norm(delivered):
        return "normalized-exact"
    m = NAME.search(candidate)
    if m and "::" in m[1]:
        shortened = candidate[:m.start(1)] + m[1].rsplit("::", 1)[-1] + candidate[m.end(1):]
        if norm(shortened) == norm(delivered):
            return "class-prefix-removed"
    return "different-or-transformed"


def signature_candidates(text):
    """Independently collect C proto declarations, even without prose."""
    for match in PROTO.finditer(text):
        lines = match[1].strip().splitlines()
        if not lines:
            continue
        sig = lines[0].strip()
        name = NAME.search(sig)
        if name:
            yield name[1], sig, text.count("\n", 0, match.start()) + 1


def signature_index(entries):
    index = defaultdict(set)
    for key, (sig, _desc) in entries.items():
        index[(base_name(key), norm(sig))].add(key)
    return index


def signature_hits(index, name, sig):
    """Exact whitespace-normalized signature; optional explicit class prefix."""
    variants = [(norm(sig), "normalized-exact")]
    m = NAME.search(sig)
    if m and "::" in m[1]:
        shortened = sig[:m.start(1)] + m[1].rsplit("::", 1)[-1] + sig[m.end(1):]
        if norm(shortened) != norm(sig):
            variants.append((norm(shortened), "class-prefix-removed"))
    for value, relation in variants:
        for key in sorted(index.get((base_name(name), value), ())):
            yield key, relation


# Deliberately limited lexical DocBook subset. Do not resolve entities, parse
# DTDs, execute XML, or infer unsupported optional/overload syntax.
METHOD = re.compile(r"<methodsynopsis>(.*?)</methodsynopsis>", re.S)
NONCONTENT = re.compile(r"<!--.*?-->|<!\[CDATA\[.*?\]\]>", re.S)
SIMPLE_TYPE = r"[A-Za-z_][A-Za-z0-9_\\]*"
SIMPLE_NAME = r"[A-Za-z_][A-Za-z0-9_\\]*(?:::[A-Za-z_][A-Za-z0-9_]*)?"
TYPE_TAG = r"<type>\s*(" + SIMPLE_TYPE + r")\s*</type>"
UNION_TAG = r'<type class="union">\s*((?:' + TYPE_TAG.replace("(", "(?:", 1) + r"\s*){2,16})</type>"
TYPE_BLOCK = r"(?:" + TYPE_TAG.replace("(", "(?:", 1) + "|" + UNION_TAG.replace("(", "(?:", 1) + ")"
METHOD_HEAD = re.compile(r"\s*(?P<ret>" + TYPE_BLOCK +
                         r")\s*<methodname>\s*(?P<name>" + SIMPLE_NAME +
                         r")\s*</methodname>")
PARAM = re.compile(r'\s*<methodparam(?P<opt> choice="opt")?>\s*(?P<type>' +
                   TYPE_BLOCK + r')\s*<parameter>\s*(?P<name>[A-Za-z_][A-Za-z0-9_]*)'
                   r'\s*</parameter>\s*(?:<initializer>\s*(?P<default>[A-Za-z_][A-Za-z0-9_:\\]*|[-+]?[0-9]+|\?)'
                   r'\s*</initializer>\s*)?</methodparam>')


def render_type(raw):
    simple = re.fullmatch(TYPE_TAG, raw)
    if simple:
        return simple[1]
    union = re.fullmatch(UNION_TAG, raw)
    if union:
        return "|".join(re.findall(TYPE_TAG, union[1]))
    raise ValueError("unsupported type")


def manual_signature_candidates(text):
    """Emit only fully recognized method declarations; no fuzzy name match.

    Preserve line positions after masking comments/CDATA. Reject incomplete
    syntax, modifiers, unknown entities, unsupported references/defaults,
    nested tags other than simple type unions, and optional legacy forms.
    """
    text = NONCONTENT.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), text)
    for match in METHOD.finditer(text):
        body = match[1]
        if len(body) > 16384:
            continue
        head = METHOD_HEAD.match(body)
        if not head:
            continue
        name, result = head["name"], render_type(head["ret"])
        tail = body[head.end():]
        params = []
        if not re.fullmatch(r"\s*<void\s*/>\s*|\s*", tail):
            while tail.strip() and len(params) < 64:
                param = PARAM.match(tail)
                if not param or bool(param["opt"]) != (param["default"] is not None):
                    break
                params.append((render_type(param["type"]), param["name"], param["default"]))
                tail = tail[param.end():]
            if tail.strip():
                continue
        line = text.count("\n", 0, match.start()) + 1
        modern = ", ".join(t + " $" + p + (" = " + d if d is not None else "")
                           for t, p, d in params)
        yield name, name + "(" + modern + "): " + result, line, "modern-explicit-fields"
        if all(d is None for _, _, d in params):
            legacy = ", ".join(t + " " + p for t, p, _ in params)
            yield name, result + " " + name + "(" + legacy + ")", line, "legacy-required-fields"


def manual_signature_index(entries):
    index = defaultdict(set)
    for key, (sig, _desc) in entries.items():
        index[norm(sig)].add(key)
    return index


def manual_signature_hits(index, name, sig):
    """Exact rendered signature, with explicit name/key correspondence."""
    qualified = name.replace("\\", "_").replace("::", "_").casefold()
    unqualified = name.rsplit("::", 1)[-1].rsplit("\\", 1)[-1].casefold()
    for key in sorted(index.get(norm(sig), ())):
        if key.casefold() == qualified:
            yield key, "qualified-key"
        elif key.casefold() == unqualified:
            yield key, "unqualified-key"


def build_index(maps):
    index = defaultdict(set)
    for cohort, entries in maps.items():
        for key, (sig, desc) in entries.items():
            if desc:
                index[(base_name(key), norm(desc))].add((cohort, key, "whitespace"))
                if html.unescape(desc) != desc:
                    index[(base_name(key), norm(html.unescape(desc)))].add((cohort, key, "html-entity"))
    return index


def run(ace, php, docs, output):
    report = {"schema": 2, "source_checkout": git(ROOT, "rev-parse", "HEAD").decode().strip(),
              "status": "incomplete", "corpus": [], "method": "same basename (casefold/class suffix) and exact normalized description; manual markup stripped; 2022 only pinned Alias and simple inline call display transform; no general entity resolution; source headers are hints only; independent C proto signature candidates compared even for empty/unmatched prose; independent Manual methodsynopsis restricted lexical rendering (simple required params, explicit optional defaults and union return types); no generic entity expansion; no absence or legal clearance"}
    try:
        maps = {}
        for label, ref, path, expected, count in ACE_REFS:
            require_ref(ace, ref)
            raw = git(ace, "show", ref + ":" + path)
            if blob(raw) != expected:
                raise ValueError("Ace map pin mismatch")
            maps[label] = parse_map(raw)
            if len(maps[label]) != count:
                raise ValueError("Ace map cardinality drift")
        current = maps["current"]
        index = build_index(maps)
        matches = defaultdict(list)
        sig_index = signature_index(current)
        sig_matches = defaultdict(list)
        manual_index = manual_signature_index(current)
        manual_matches = defaultdict(list)
        count = sig_count = manual_count = 0
        for repo, refs, doc in ((php, PHP_REFS, False), (docs, DOC_REFS, True)):
            for label, ref in refs.items():
                files = total = candidate_count = matched_count = invalid_utf8 = 0
                signature_count = manual_signature_count = 0
                alias_evidence = None
                if doc and label == "2022":
                    entities = git(repo, "show", ref + ":language-defs.ent")
                    if blob(entities) != "2dc065058f83b8a97792a47b2a7609798d36f553" or len(ALIAS_DECL.findall(entities)) != 1:
                        raise ValueError("pinned Alias entity witness mismatch")
                    alias_evidence = {"path": "language-defs.ent", "git_blob": blob(entities),
                                      "transform": "Alias of and simple inline function/methodname calls"}
                for path, expected, raw in source_blobs(repo, ref, doc):
                    files += 1
                    total += len(raw)
                    try:
                        text = raw.decode("utf-8")
                    except UnicodeDecodeError:
                        invalid_utf8 += 1
                        text = raw.decode("utf-8", errors="replace")
                    hint = "manual-refpurpose" if doc else header_hint(text)
                    if not doc:
                        for name, sig, line in signature_candidates(text):
                            for key, relation in signature_hits(sig_index, name, sig):
                                sig_matches[key].append({
                                    "snapshot": label, "revision": ref, "path": path,
                                    "git_blob": expected, "line": line, "source_name": name,
                                    "header_hint": hint, "signature_relation": relation})
                                sig_count += 1
                                signature_count += 1
                                if sig_count > MAX_SIGNATURE_MATCHES:
                                    raise ValueError("too many signature matches")
                    if doc:
                        for name, sig, line, form in manual_signature_candidates(text):
                            for key, relation in manual_signature_hits(manual_index, name, sig):
                                manual_matches[key].append({
                                    "snapshot": label, "revision": ref, "path": path,
                                    "git_blob": expected, "line": line, "source_name": name,
                                    "rendering": form, "key_relation": relation})
                                manual_count += 1
                                manual_signature_count += 1
                                if manual_count > MAX_MANUAL_SIGNATURE_MATCHES:
                                    raise ValueError("too many Manual signature matches")
                    raw_candidates = ((name, sig, desc, line, "literal-normalized")
                                      for name, sig, desc, line in candidates(text, doc))
                    rendered_candidates = ((name, sig, desc, line, "docbook-inline-call")
                                           for name, sig, desc, line in manual_rendered_candidates(text)) if alias_evidence else ()
                    for name, sig, desc, line, display_relation in chain(raw_candidates, rendered_candidates):
                        candidate_count += 1
                        for cohort, key, transform in sorted(index.get((base_name(name), desc), ())):
                            # HTML entity comparison is limited to doc markup, not C prose.
                            if transform == "html-entity" and not doc:
                                continue
                            matches[(cohort, key)].append({
                                "family": "doc-en" if doc else "php-src", "snapshot": label,
                                "revision": ref, "path": path, "git_blob": expected, "line": line,
                                "source_name": name, "header_hint": hint, "description_relation": transform,
                                "display_relation": display_relation,
                                "signature_relation": signature_kind(sig, maps[cohort][key][0])})
                            matched_count += 1
                            count += 1
                            if count > MAX_MATCHES:
                                raise ValueError("too many corpus matches")
                if not files or not candidate_count:
                    raise ValueError("empty corpus snapshot")
                report["corpus"].append({"family": "doc-en" if doc else "php-src", "snapshot": label,
                                         "revision": ref, "files": files, "bytes": total, "candidates": candidate_count,
                                         "matches": matched_count, "independent_signature_matches": signature_count,
                                         "independent_manual_signature_matches": manual_signature_count,
                                         "invalid_utf8_files": invalid_utf8,
                                         "alias_entity_evidence": alias_evidence})
        rows = []
        for key, (sig, desc) in current.items():
            cohort = "2014" if key in maps["original"] else ("2018-2020" if key in maps["pre2022"] else "2022")
            historical = {label: matches.get((label, key), []) for label in maps if key in maps[label]}
            hits = historical["current"]
            rows.append({"key": key, "cohort": cohort, "signature_sha256": sha(sig.encode()),
                         "description_sha256": None if desc is None else sha(desc.encode()),
                         "description_length": len(desc or ""), "description_null": desc is None,
                         "code_marker": bool(CODE.search(desc or "")),
                         "url_marker": bool(re.search(r"https?://", desc or "")),
                         "changed_from_original": key in maps["original"] and current[key] != maps["original"][key],
                         "current_header_hints": sorted({x["header_hint"] for x in hits}),
                         "independent_c_signature_witnesses": sig_matches.get(key, []),
                         "independent_manual_signature_witnesses": manual_matches.get(key, []),
                         "witnesses_by_map": historical})
        report["rows"] = rows
        report["summary"] = {
            "map_counts": {k: len(v) for k, v in maps.items()},
            "nonempty": {k: sum(bool(x[1]) for x in v.values()) for k, v in maps.items()},
            "cohorts": dict(Counter(r["cohort"] for r in rows)),
            "current_matched_nonempty": sum(bool(r["description_length"] and r["current_header_hints"]) for r in rows),
            "current_unmatched_nonempty": sum(bool(r["description_length"] and not r["current_header_hints"]) for r in rows),
            "header_hint_combinations": dict(Counter("+".join(r["current_header_hints"]) or "none" for r in rows)),
            "independent_c_signature_matched": sum(bool(r["independent_c_signature_witnesses"]) for r in rows),
            "independent_c_signature_matched_empty_description": sum(bool(not r["description_length"] and r["independent_c_signature_witnesses"]) for r in rows),
            "independent_c_signature_matched_unmatched_description": sum(bool(r["description_length"] and not r["current_header_hints"] and r["independent_c_signature_witnesses"]) for r in rows),
            "independent_c_signature_match_relations": sig_count,
            "independent_manual_signature_match_relations": manual_count,
            "independent_manual_signature_matched": sum(bool(r["independent_manual_signature_witnesses"]) for r in rows),
            "independent_manual_signature_only": sum(bool(r["independent_manual_signature_witnesses"] and not r["independent_c_signature_witnesses"]) for r in rows),
            "independent_combined_signature_matched": sum(bool(r["independent_manual_signature_witnesses"] or r["independent_c_signature_witnesses"]) for r in rows),
            "code_marker_keys": [r["key"] for r in rows if r["code_marker"]],
            "url_marker_keys": [r["key"] for r in rows if r["url_marker"]],
        }
        report["status"] = "corpus-matches-generated-review-open"
    except Exception as error:
        report["error"] = {"type": type(error).__name__, "message": str(error)}
        raise
    finally:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ace", type=Path, required=True)
    parser.add_argument("--php", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    run(args.ace, args.php, args.docs, args.output)
