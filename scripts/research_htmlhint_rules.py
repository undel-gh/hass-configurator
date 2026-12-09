"""Replay bounded HTMLHint vocabulary relations; no runtime patch or clearance."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

try:
    from .research_worker_nested_data import SOURCES, CC0, download, members, pinned
    from .research_worker_workspace import ROOT, PACKAGE, require, git_blob_sha1
except ImportError:
    from research_worker_nested_data import SOURCES, CC0, download, members, pinned
    from research_worker_workspace import ROOT, PACKAGE, require, git_blob_sha1

HTML = "2f60ba4c2e5a93feab8880cbc22d915b46954271"
OLD_BCD = "21c1b2a10351d141abd4ac6b951a7cc8f716a111"
# TS blob, exact contributing npm member SHA-256, list variable, count, marker occurrences.
RULES = {
    "attr-lowercase": ("06ec8f91540cd2db040ae581edf7115e67356ec8", "2cc1617e18cd07071c5b207ce89469d01e25ca8eaa96b5a5dafffcfc99630bca", "svgIgnores", 71, 1),
    "tagname-lowercase": ("99af0a7364bd8b19e4b51cedcb8c4621ed3eea46", "3b2e995ee720629316e897f6c257821a31d099476093eef685489c99c18f896e", "svgTagNameIgnores", 32, 1),
    "tag-no-obsolete": ("a34bca3d219c2919141057d9fb1067a447704d5c", "1140fa15c4b217d2206edec49f40160c1847631eb7fc8e8f81ccab858fe866ec", "OBSOLETE_TAGS", 28, 1),
    "tag-pair": ("7b5b199b9ee6b77a4c8f4c9df51a6d64008ccb22", "379f569dcf04255109099bc84d8c8b4b877791eed097d3c9599c75c02528f308", None, 19, 1),
    "tag-self-close": ("e7f6b12c474fe796be9a9579f32aef649d13e841", "01ff991d10c96cff93236c1a54d0175dff92849b0f71d0dd8181460bd49b2ca8", None, 20, 2),
    "empty-tag-not-self-closed": ("56d47c88fd092594a6da5b3418b4a7478e38ef9e", "2dca2dd2eb20fb77882c13898009ad95254605cb682540963186818e8665c36f", None, 20, 2),
    "attr-sorted": ("b73b7b27d8ad9d89037acaf9bb9c28ebd6b9aecd", "a4ef41fd1d24084ad9dc68f1ed6d6d0f852c3a6a394f924696fa9dc408eb4f1c", "sortOrder", 12, 1),
    "attr-unsafe-chars": ("d228673efa902e03cadd1c341ba16858f6fc8bd3", "7e7fdb1ebe755051cbb8b0f56d0984cc235c7aa45a28de140944534d9f91169d", None, None, None),
    "html-lang-require": ("dfb20a9237418180fede7fe2360f9c18ac85962c", "9b6a1ceb38eff987ac7b87d675e0f6fde3ee234b9a23e4cfe355b45548e887cd", None, None, None),
}
OLD_SVG = {
    "svg": "c4cda3578ef76dab43ecc85b404aca71bfab4264",
    "filter": "a31596ee83995cf35dd9ed4ebecaad00f061b55c",
    "glyphRef": "845eef6b2429b7a7a7bb4d06566d9c3fa4a3e99e",
    "view": "b51e0846c46a27a7651d8d018a05c3be4f61b1ef",
}
MISSING = sorted("allowReorder autoReverse clipPath contentScriptType contentStyleType externalResourcesRequired filterRes glyphRef keySplines keyTimes onBlur onChange onClick onFocus onKeyUp onLoad pathLength repeatDur requiredFeatures tableValues viewTarget".split())


def source(repository, revision, path, blob):
    return pinned({"repository": repository, "revision": revision, "path": path, "git_blob": blob})


def camel(name):
    return bool(re.fullmatch(r"[a-z][A-Za-z]*", name) and re.search(r"[A-Z]", name))


def svg_keys(data):
    svg = data["svg"]
    elements = svg["elements"]
    attrs = {k for row in [*elements.values(), svg["global_attributes"]] for k in row if camel(k)}
    return sorted(k for k in elements if camel(k)), sorted(attrs)


def vocabulary(text, var):
    if var is None:
        hits = re.findall(r"\bmakeMap\(\s*['\"]([a-z,]+)['\"]\s*\)", text)
        require(len(hits) == 1, "Void list boundary drift")
        values = hits[0].split(",")
    else:
        hits = re.findall(r"\b" + re.escape(var) + r"\s*=\s*\[([^\]]*)\]", text)
        require(len(hits) == 1, "Array boundary drift")
        raw = hits[0]
        values = re.findall(r"""['"]([A-Za-z]+)['"]""", raw)
        require(not re.sub(r"""['"][A-Za-z]+['"]|[\s,]""", "", raw),
                "Nonliteral vocabulary")
    require(bool(values) and len(values) == len(set(values)), "Duplicate or empty vocabulary")
    return values


def compare_vocab(ts, js, shipped, var, count, occurrences):
    values = vocabulary(ts, var)
    require(values == vocabulary(js, var) and len(values) == count, "Source/archive vocabulary drift")
    marker = ",".join(values) if var is None else json.dumps(values, separators=(",", ":"))
    require(shipped.count(marker) == occurrences, "Delivered vocabulary drift")
    return values


def unsafe_class(text, name):
    hits = re.findall(r"\b" + name + r"\s*=\s*(?://[^\n]*\n\s*)?/\s*(\[[^\n/]+\])/", text)
    require(len(hits) == 1, "Unsafe class boundary drift")
    return hits[0]


def class_members(pattern):
    # Only the three pinned, explicit BMP character classes are accepted here.
    require(pattern.startswith("[") and pattern.endswith("]"), "Not a character class")
    require(not re.sub(r"\\(?:u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|\\|\")|-", "", pattern[1:-1]),
            "Unsupported class syntax")
    matcher = re.compile(pattern)
    return {i for i in range(65536) if matcher.fullmatch(chr(i))}


def expand_lang(text):
    start = text.index("const regular =")
    end = text.index("export default", start) if "export default" in text[start:] else text.index("exports.default", start)
    # Compiled output may add semicolons; only literal/template concatenation is permitted.
    section = text[start:end]
    rows = re.split(r"(?m)^\s*const ", section)
    values = {}
    for row in rows:
        if not row.strip():
            continue
        name, sep, expr = row.partition("=")
        name = name.strip()
        require(sep and re.fullmatch(r"\w+", name) and name not in values, "Language declaration drift")
        parts = re.findall(r"'([^']*)'|"+chr(96)+"([^"+chr(96)+"]*)"+chr(96), expr)
        remainder = re.sub(r"'[^']*'|"+chr(96)+"[^"+chr(96)+"]*"+chr(96), "", expr)
        require(parts and not re.sub(r"[\s+;]", "", remainder), "Nonliteral language expression")
        values[name] = "".join(re.sub(r"\$\{(\w+)\}", lambda m: values[m[1]], a or b) for a, b in parts)
    require(len(values) == 14 and len(values["languageTag"]) == 590, "Language expression census drift")
    return values["languageTag"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--rebuild", type=Path, required=True)
    parser.add_argument("--nested-css", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    rebuild = json.loads(args.rebuild.read_text("utf-8"))
    css = json.loads(args.nested_css.read_text("utf-8"))
    require(rebuild["source_checkout"] == css["source_checkout"] == checkout
            and rebuild["status"] == "exact-runtime-rebuild-match"
            and css["status"] == "exact-archive-field-replay" and css["clearance"] == "not-granted",
            "Wrong research baseline")
    row = next(w for w in rebuild["workers"] if w["worker"] == "worker-html.js")
    delivered = (PACKAGE / "vendor/ace/worker-html.js").read_bytes()
    require(row["minified"]["equal"] is True and hashlib.sha256(delivered).hexdigest() ==
            row["minified"]["actual_sha256"] and git_blob_sha1(delivered) ==
            "63e2c21f5fbe7987bae23da5abacb78bf9f4131b", "Worker identity drift")
    shipped = delivered.decode()
    archive_inputs = {k: v for k, v in row["contributing_inputs"].items() if k.startswith("node_modules/htmlhint/")}
    require(len(archive_inputs) == 48 and all(v["archive_member_verified"] for v in archive_inputs.values()),
            "HTMLHint archive scope drift")
    ts, js, vocab = {}, {}, {}
    for name, (blob, digest, var, count, occurrences) in RULES.items():
        ts[name] = source("htmlhint/HTMLHint", HTML, "src/core/rules/" + name + ".ts", blob).decode()
        path = "node_modules/htmlhint/dist/core/rules/" + name + ".js"
        raw = (args.source / path).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == digest == archive_inputs[path]["sha256"], "Rule archive drift: " + name)
        js[name] = raw.decode()
        if count is not None:
            vocab[name] = compare_vocab(ts[name], js[name], shipped, var, count, occurrences)
    require(vocab["tag-self-close"] == vocab["empty-tag-not-self-closed"]
            and set(vocab["tag-self-close"]) - set(vocab["tag-pair"]) == {"bgsound"}, "Void policy drift")
    version, url, integrity = SOURCES["@mdn/browser-compat-data"]
    raw = download(url)
    files = members(raw, integrity, ["LICENSE", "data.json", "package.json"])
    require(hashlib.sha256(raw).hexdigest() == css["archives"]["@mdn/browser-compat-data"]["archive_sha256"]
            and hashlib.sha256(files["data.json"]).hexdigest() == css["archives"]["@mdn/browser-compat-data"]["members"]["data.json"]
            and git_blob_sha1(files["LICENSE"]) == CC0, "BCD exact archive drift")
    manifest = json.loads(files["package.json"])
    require((manifest["name"], manifest["version"], manifest["license"]) ==
            ("@mdn/browser-compat-data", version, "CC0-1.0"), "BCD manifest drift")
    elements, attrs = svg_keys(json.loads(files["data.json"]))
    require(elements == vocab["tagname-lowercase"], "SVG element projection drift")
    require(len(attrs) == 50 and sorted(set(vocab["attr-lowercase"]) - set(attrs)) == MISSING
            and set(attrs) <= set(vocab["attr-lowercase"]), "SVG attribute projection drift")
    old_license = source("mdn/browser-compat-data", OLD_BCD, "LICENSE", CC0)
    require(old_license == files["LICENSE"], "Historical BCD grant drift")
    old_keys = {}
    for name, blob in OLD_SVG.items():
        path = "svg/elements/" + name + ".json"
        data = json.loads(source("mdn/browser-compat-data", OLD_BCD, path, blob))
        old_keys[name] = sorted(k for k in data["svg"]["elements"][name] if k in MISSING)
    recovered = sorted({k for keys in old_keys.values() for k in keys})
    require(recovered == ["contentScriptType", "contentStyleType", "filterRes", "glyphRef", "viewTarget"],
            "Historical BCD witness drift")
    old = source("htmlhint/HTMLHint", "f55b21dc924a033c337fd9fcf5377534e1cf1dfb",
                 "src/rules/attr-unsafe-chars.js", "cb7ede68f0e118cfb4f714c6ccda390c044aca69").decode()
    crock = source("douglascrockford/JSON-js", "2468916ef05a9324d8e544ff04dd5200728e90a0",
                   "json2.js", "deb88ec9a77f424aa060b2284d41e279829e86ac").decode()
    modern = unsafe_class(ts["attr-unsafe-chars"], "regUnsafe")
    require(modern == unsafe_class(js["attr-unsafe-chars"], "regUnsafe") and shipped.count(modern) == 1,
            "Unsafe class archive/delivery drift")
    a, b, d = (class_members(s) for s in (unsafe_class(crock, "escapable"), unsafe_class(old, "regUnsafe"), modern))
    require((len(a), len(b), len(d)) == (121, 119, 116) and a-b == {34, 92} and b-d == {9, 10, 13}
            and d <= b <= a and "Public Domain." in crock and "MIT Licensed" in old, "Unsafe class relation drift")
    lang = expand_lang(ts["html-lang-require"])
    require(lang == expand_lang(js["html-lang-require"]), "Language expression archive drift")
    readium = source("readium/webpub-manifest", "a15549b645bf88f90b88d1e1e5235b581547fe23",
                     "schema/metadata.schema.json", "5a87c3f07986a51f7aa05f5e17221d30d837a4f7").decode()
    patterns = re.findall(r'"(\^\(\(\?<grandfathered>[^"]+\$)"', readium)
    require(len(patterns) == 4 and all(p == "^" + lang.replace("(?<privateUse2>", "(?<privateUse>") + "$" for p in patterns),
            "Readium expression relation drift")
    require(all(shipped.count(m) == 1 for m in ("art-lojban|cel-gaulish|no-bok|no-nyn",
            "(?<privateUse2>x(-[A-Za-z0-9]{1,8})+)", "[0-9A-WY-Za-wy-z]")), "Delivered language witness drift")
    result = {"source_checkout": checkout, "status": "bounded-rule-vocabulary-replay",
              "clearance": "not-granted", "runtime_remediation": "not-authorized",
              "archive_members": 48, "rules": list(RULES), "vocabulary": vocab,
              "bcd": {"version": version, "archive_sha256": hashlib.sha256(raw).hexdigest(),
                      "elements": elements, "attributes": attrs, "missing": MISSING,
                      "historical_revision": OLD_BCD, "historical_keys": old_keys,
                      "recovered": recovered, "remaining": sorted(set(MISSING)-set(recovered))},
              "unsafe_class": {"counts": [121, 119, 116], "removed": [[34, 92], [9, 10, 13]]},
              "language": {"length": 590, "readium_matches": 4, "authority": "review-open"}}
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
