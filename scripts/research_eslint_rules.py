"""Read-only pinned historical ESLint research; no new package identity."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen

try:
    from .audit_supply_chain import git_blob_sha1, immutable_raw_url
except ImportError:
    from audit_supply_chain import git_blob_sha1, immutable_raw_url

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "hass_configurator"
REGISTER = ROOT / "docs" / "ace-eslint-rule-lineage.json"
PREFIX = "packages/ace-legacy-linters/src/workers/eslint-rules/"
EXPECTED = {
    "utils": {"isFunction", "isLoop", "isInLoop", "getUpperFunction", "isLogicalAssignmentOperator"},
    "unused": {"isForInOfRef", "isReadRef", "isSelfReference", "isUnusedExpression",
               "isStorableFunction", "isExported", "getFunctionDefinitions", "getRhsNode",
               "isInside", "isInsideOfStorableFunction"},
}
TRANSFORMS = {
    "getFunctionDefinitions": ("arrow-parameter-parentheses", [
        ("variable.defs.forEach(def=>", "variable.defs.forEach((def)=>")]),
    "getRhsNode": ("namespace-removal", [("astUtils.isInLoop(id)", "isInLoop(id)")]),
    "isInside": ("return-parentheses-removal", [
        ("return(inner.range[0]>=outer.range[0]&&inner.range[1]<=outer.range[1]);",
         "returninner.range[0]>=outer.range[0]&&inner.range[1]<=outer.range[1];")]),
    "isInsideOfStorableFunction": ("namespace-and-return-parentheses-removal", [
        ("astUtils.getUpperFunction(id)", "getUpperFunction(id)"),
        ("return(funcNode&&isInside(funcNode,rhsNode)&&isStorableFunction(funcNode,rhsNode));",
         "returnfuncNode&&isInside(funcNode,rhsNode)&&isStorableFunction(funcNode,rhsNode);")]),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def extract_function(text, name):
    """Pinned named declarations with closing brace at original indent only."""
    lines = text.splitlines()
    pattern = re.compile(r"^([ \t]*)(?:export )?function " + re.escape(name) + r"\(")
    hits = [(i, pattern.match(line)) for i, line in enumerate(lines) if pattern.match(line)]
    require(len(hits) == 1, "Missing or duplicate function: " + name)
    start, match = hits[0]
    end = next((i for i in range(start + 1, len(lines)) if lines[i] == match[1] + "}"), None)
    require(end is not None, "Missing function end: " + name)
    return "\n".join(lines[start:end + 1]).strip()


def normalize(text):
    """Bounded lexical layout comparison, not a JS parser or semantic proof.

    Selected pinned functions have no comment delimiters in string literals.
    Raw pin checks separately reject byte drift.
    """
    text = re.sub(r"^export ", "", text)
    text = re.sub(r"^[ \t]*//[^\n]*$", "", text, flags=re.M)
    text = re.sub(r"/\*[\s\S]*?\*/", "", text)
    return re.sub(r"[ \t\r\n]", "", text)


def compare_function(name, relation, upstream, late, initial, local, plain):
    bodies = [normalize(extract_function(x, name)) for x in (upstream, late, initial, local, plain)]
    require(len(set(bodies[:4])) == 1, "Historical function relation drift: " + name)
    expected_relation, transforms = TRANSFORMS.get(name, ("exact", []))
    require(relation == expected_relation, "Unexpected transformation: " + name)
    candidate = bodies[3]
    for old, new in transforms:
        require(candidate.count(old) == 1, "Transformation anchor drift: " + name)
        candidate = candidate.replace(old, new, 1)
    require(candidate == bodies[4], "Published function relation drift: " + name)
    return {"name": name, "relation": relation,
            "normalized_source_sha256": sha(bodies[3].encode()),
            "normalized_published_sha256": sha(bodies[4].encode())}


def section(plain, name):
    marker = "// src/workers/eslint-rules/" + name + "\n"
    require(plain.count(marker) == 1, "Published source section drift")
    rest = plain.split(marker, 1)[1]
    end = rest.find("// src/workers/eslint-rules/")
    require(end > 0, "Published source section end drift")
    return rest[:end]


def fetch_pin(pin):
    url = "https://github.com/{repository}/blob/{revision}/{path}".format(**pin)
    with urlopen(immutable_raw_url(url), timeout=30) as response:
        raw = response.read(2 * 1024 * 1024 + 1)
    require(len(raw) <= 2 * 1024 * 1024, "Source size limit")
    require(git_blob_sha1(raw) == pin["git_blob"], "Historical blob drift: " + url)
    return raw


def research(register, source, rebuild, fetch=fetch_pin):
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(rebuild["source_checkout"] == checkout and rebuild["status"] == "exact-runtime-rebuild-match",
            "Wrong rebuild evidence checkpoint")
    require(register["status"] == "scoped-attribution-review-open"
            and register["clearance"] == "not-granted", "Unexpected clearance")
    pins = register["pins"]
    raw = {k: fetch(p) for k, p in pins.items()}
    for key, pin in pins.items():
        require(git_blob_sha1(raw[key]) == pin["git_blob"], "Source blob drift: " + key)
    require(raw["license"] == raw["late_unused_license"] == raw["late_utils_license"]
            == (PACKAGE / register["notice"]).read_bytes()
            and sha(raw["license"]) == register["notice_sha256"], "Historical MIT notice drift")
    require(b"@author Ilya Volodin" in raw["unused"]
            and b"@author Gyandeep Singh" in raw["utils"], "Original author credit drift")
    workers = [w for w in rebuild["workers"] if w["worker"] == "worker-javascript.js"]
    require(len(workers) == 1, "JavaScript rebuild missing")
    worker = workers[0]
    require(worker["minified"]["equal"] is True
            and worker["minified"]["actual_sha256"] == worker["minified"]["published_sha256"]
            == register["minified_sha256"] == sha(raw["mini"])
            and raw["mini"] == (PACKAGE / register["carrier"]).read_bytes()
            and worker["unminified"]["published_sha256"] == register["unminified_sha256"]
            == sha(raw["plain"]), "Published/rebuilt/delivered identity drift")
    for key, name in (("local_unused", "no-unused-vars.js"), ("local_utils", "ast-utils.js"),
                      ("local_undef", "no-undef.js")):
        path = PREFIX + name
        require((source / path).read_bytes() == raw[key]
                and sha(raw[key]) == register["source_file_sha256"][path]
                == worker["contributing_inputs"][path]["sha256"]
                and worker["contributing_inputs"][path]["bytes_in_output"] > 0,
                "Contributing workspace source drift: " + path)
    plain = raw["plain"].decode("utf-8").replace("\r\n", "\n")
    groups = {"utils": section(plain, "ast-utils.js"), "unused": section(plain, "no-unused-vars.js")}
    results = []
    for family, names in EXPECTED.items():
        rows = [r for r in register["mapping"] if r["family"] == family]
        require(len(rows) == len(names) and {r["name"] for r in rows} == names,
                "Mapped function census drift")
        for r in rows:
            result = compare_function(r["name"], r["relation"],
                raw[family].decode(), raw[family + "_late"].decode(),
                raw["local_" + family + "_initial"].decode(),
                raw["local_" + family].decode(), groups[family])
            require(raw["mini"].count(r["minified_marker"].encode()) == 1,
                    "Minified witness drift: " + r["name"])
            results.append(result)
    require(len(results) == len(register["mapping"]) == 15
            and sum(r["relation"] == "exact" for r in results) == 11, "Function relation count drift")
    for name in ("anyFunctionPattern", "anyLoopPattern", "LOGICAL_ASSIGNMENT_OPERATORS"):
        values = []
        for body in (raw["utils"].decode(), raw["utils_late"].decode(),
                     raw["local_utils_initial"].decode(), raw["local_utils"].decode(), groups["utils"]):
            hits = re.findall(r"(?m)^[ \t]*(?:const|var) " + name + r"\s*=\s*([^;]+);", body)
            require(len(hits) == 1, "Constant witness drift")
            values.append(normalize(hits[0]))
        require(len(set(values)) == 1, "Constant expression drift: " + name)
    require(raw["mini"].count(register["constant_marker"].encode()) == 1,
            "Minified constant witness drift")
    require(raw["local_undef"] == raw["local_undef_initial"]
            and b"'{{name}}' is not defined." in raw["undef"]
            and b"'{{name}}' is not defined." in raw["local_undef"]
            and b"'{{name}}' is not defined." in raw["mini"],
            "Review-only no-undef witness drift")
    return {"source_checkout": checkout, "status": "scoped-attribution-review-open",
            "record_id": register["record_id"], "functions": results,
            "constant_count": 3, "minified_marker_count": 15,
            "no_undef": "comparison-only-no-separate-assignment",
            "pins": pins, "clearance": "not-granted"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--rebuild", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    register = json.loads(REGISTER.read_text("utf-8"))
    report = research(register, args.source, json.loads(args.rebuild.read_text("utf-8")))
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
