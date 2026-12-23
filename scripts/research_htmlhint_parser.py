"""Replay pinned HTMLHint parser source history and retained archive witnesses."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

try:
    from .research_htmlhint_rules import ROOT, PACKAGE, require, source, git_blob_sha1
except ImportError:
    from research_htmlhint_rules import ROOT, PACKAGE, require, source, git_blob_sha1

REGISTER = ROOT / "docs/ace-htmlhint-parser-disposition.json"
NAMES = ("regTag", "regAttr", "regLine")
PREFIX = "node_modules/htmlhint/dist/core/"
PARSER = PREFIX + "htmlparser.js"
DIGEST = "38bbeef47c73adde01e3ebb5bfbbf2b9e872d7d5eda7d42c31cb4681844c6bea"
CARRIER = "63e2c21f5fbe7987bae23da5abacb78bf9f4131b"


def expressions(text):
    result = {}
    for name in NAMES:
        hits = re.findall(r"\b" + name + r"\s*=\s*(?://[^\n]*\n\s*)?(/[^\n]+?/g)(?=\s*[,;\n])", text)
        require(len(hits) == 1, "Missing or duplicate parser expression: " + name)
        result[name] = hits[0]
    return result


def compare_history(snapshots, sources):
    require(len(snapshots) == len(sources) == 13, "Parser snapshot census drift")
    previous = None
    results = []
    for pin, text in zip(snapshots, sources):
        current = expressions(text)
        changed = [] if previous is None else [n for n in NAMES if previous[n] != current[n]]
        require(changed == pin["changed"], "Parser expression transition drift: " + pin["revision"])
        results.append({"revision": pin["revision"], "changed": changed})
        previous = current
    require(all(expressions(t) == previous for t in sources[7:]), "Retained parser expression continuity drift")
    require("MIT Licensed" in sources[0] and "Copyright (c) 2013" in sources[0],
            "Original parser notice drift")
    require(all("text/ng-template" not in t for t in sources[:11]) and
            all("text/ng-template" in t for t in sources[11:]), "Angular template introduction drift")
    return results, previous


def carrier_section(shipped):
    start = "../../node_modules/htmlhint/dist/core/htmlparser.js"
    end = "../../node_modules/htmlhint/dist/core/reporter.js"
    require(shipped.count(start) == shipped.count(end) == 1, "Parser carrier boundary drift")
    section = shipped.split(start, 1)[1]
    require(end in section, "Parser carrier order drift")
    return section.split(end, 1)[0]


def verify_carrier(shipped, regexes):
    section = carrier_section(shipped)
    require(all(section.count(regexes[n]) == 1 for n in NAMES), "Retained parser expression drift")
    require(section.count('text/ng-template') == 1 and 'indexOf("text/ng-template")' in section,
            "Retained Angular template witness drift")


def verify_census(register, archive):
    rules = register["all_rules"]
    deep = register["reviewed_rules"]
    other = register["other_rules"]
    require(len(rules) == len(set(rules)) == 44 and len(deep) == len(set(deep)) == 9
            and len(other) == len(set(other)) == 35 and set(deep).isdisjoint(other)
            and set(rules) == set(deep) | set(other), "HTMLHint rule disposition census drift")
    expected = {PREFIX + "rules/" + name + ".js" for name in rules}
    expected |= {PREFIX + "rules/index.js", PREFIX + "core.js", PARSER, PREFIX + "reporter.js"}
    require(set(archive) == expected and all(v["archive_member_verified"] is True for v in archive.values()),
            "HTMLHint archive member closure drift")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--rebuild", type=Path, required=True)
    parser.add_argument("--standards", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    register = json.loads(REGISTER.read_text("utf-8"))
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    rebuild = json.loads(args.rebuild.read_text("utf-8"))
    standards = json.loads(args.standards.read_text("utf-8"))
    require(rebuild["source_checkout"] == standards["source_checkout"] == checkout
            and rebuild["status"] == "exact-runtime-rebuild-match"
            and standards["status"] == "bounded-standards-vocabulary-replay"
            and standards["clearance"] == register["clearance"] == "not-granted"
            and standards["runtime_remediation"] == register["runtime_remediation"] == "not-authorized",
            "Wrong research baseline or authority")
    history = register["path_history"]
    require(set(history) == {"src/htmlparser.js", "src/core/htmlparser.ts"}
            and len(history["src/htmlparser.js"]) == 30 and len(history["src/core/htmlparser.ts"]) == 6
            and len({c["sha"] for rows in history.values() for c in rows}) == 35, "Path history census drift")
    row = next(w for w in rebuild["workers"] if w["worker"] == "worker-html.js")
    archive = {k: v for k, v in row["contributing_inputs"].items() if k.startswith("node_modules/htmlhint/")}
    verify_census(register, archive)
    raw = (args.source / PARSER).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == archive[PARSER]["sha256"] == DIGEST ==
            register["parser_archive_sha256"], "Parser archive digest drift")
    delivered = (PACKAGE / "vendor/ace/worker-html.js").read_bytes()
    require(git_blob_sha1(delivered) == CARRIER == register["retained_carrier_blob"]
            and row["minified"]["equal"] is True
            and hashlib.sha256(delivered).hexdigest() == row["minified"]["actual_sha256"],
            "Worker identity drift")
    snapshots = register["snapshots"]
    sources = [source("htmlhint/HTMLHint", p["revision"], p["path"], p["git_blob"]).decode("utf-8") for p in snapshots]
    changes, regexes = compare_history(snapshots, sources)
    require(expressions(raw.decode("utf-8")) == regexes, "TypeScript/archive expression drift")
    verify_carrier(delivered.decode("utf-8"), regexes)
    first = snapshots[0]
    grant = source("htmlhint/HTMLHint", first["revision"], "LICENSE.md",
                   "9dba9f386ac241949bc52d5b9436537ef1b9abdf")
    notices = PACKAGE / "third_party/licenses/embedded"
    require(grant == (notices / "htmlhint-2013-root-mit.txt").read_bytes()
            and b"Copyright (c) 2012 Yanis Wang" in grant, "Historical root MIT drift")
    header = (notices / "htmlhint-2013-parser-header.txt").read_bytes()
    require(header and sources[0].encode("utf-8").startswith(header)
            and b"Copyright (c) 2013" in header and b"MIT Licensed" in header,
            "Historical parser notice drift")
    output = {"source_checkout": checkout, "status": register["status"],
              "clearance": "not-granted", "runtime_remediation": "not-authorized",
              "path_history_unique_commits": 35, "snapshot_count": len(snapshots), "transitions": changes,
              "archive_member_sha256": DIGEST, "retained_carrier_blob": CARRIER,
              "current_expression_match": True, "angular_introduction_witness": True,
              "historical_notices": {"root": hashlib.sha256(grant).hexdigest(),
                                     "parser": hashlib.sha256(header).hexdigest()},
              "rule_count": 44, "focused_rule_count": 9, "other_rule_count": 35,
              "archive_members": 48, "dispositions": register["dispositions"],
              "limitations": register["limitations"]}
    args.output.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
