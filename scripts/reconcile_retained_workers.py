"""Fail-closed cross-check of the bounded retained-worker reconciliation.

No external requests, build or license inference. Report checks are in the
research jobs; source inventory/SBOM checks are in the normal test suite.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "hass_configurator"
REGISTER = ROOT / "docs" / "ace-retained-workers-reconciliation.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text("utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_inventory(matrix, embedded, vendor, package=PACKAGE):
    require(matrix["schema"] == 1 and matrix["status"] == "reconciled-mapping-review-open",
            "Worker reconciliation identity drift")
    workers = {r["file"]: r for r in matrix["workers"]}
    actual = {p for p in vendor["resources"] if p.startswith("vendor/ace/worker-")}
    require(len(workers) == len(matrix["workers"]) == 6 and set(workers) == actual
            and set(embedded["worker_review"]) == actual, "Retained worker census drift")
    excluded = {"vendor/ace/worker-" + n + ".js" for n in ("coffee", "lua", "php", "xml", "xquery")}
    require(set(matrix["excluded_workers"]) == excluded
            and all(p not in actual and not (package / p).exists() for p in excluded),
            "Excluded worker returned")
    records = {c["id"]: c for c in embedded["components"]
               if any(l["file"].startswith("vendor/ace/worker-") for l in c["locations"])}
    require(len(records) == len(matrix["records"]) == 18
            and {c["id"] for c in matrix["records"]} == set(records), "Worker record census drift")
    for row in matrix["records"]:
        require(row == {k: records[row["id"]][k] for k in row}, "Worker record identity drift")
    for path, row in workers.items():
        expected = sorted(cid for cid, c in records.items() if any(l["file"] == path for l in c["locations"]))
        require(row["record_ids"] == expected and row["clearance"] == "not-granted"
                and embedded["worker_review"][path]["status"] == "component-mapping"
                and row["sha256"] == vendor["resources"][path] == digest(package / path),
                "Worker file/record/clearance drift: " + path)
        if row["minified_size"] is not None:
            require((package / path).stat().st_size == row["minified_size"], "Worker size drift")
        for cid in expected:
            for loc in records[cid]["locations"]:
                if loc["file"] == path:
                    require(loc["marker"].encode() in (package / path).read_bytes(),
                            "Worker marker missing")
    wanted_notices = {n for c in records.values() for n in c["notices"]}
    require(len(wanted_notices) == 22 and set(matrix["notice_sha256"]) == wanted_notices,
            "Worker notice census drift")
    for path, sha in matrix["notice_sha256"].items():
        require(sha == embedded["notices"][path]["sha256"] == digest(package / path),
                "Worker notice bytes drift: " + path)
    require(all(r["status"] == "review-open" and r["license_assignment"] is None
                for r in matrix["residual_leads"]), "Residual lead clearance drift")


def verify_rebuild(matrix, report, checkout):
    require(report["source_checkout"] == checkout and report["status"] == "exact-runtime-rebuild-match"
            and report["upstream_source_commit"] == matrix["linter_source_commit"],
            "Rebuild checkout/status drift")
    paths = matrix["archives"]
    archives = {a["lock_path"]: a for a in report["package_archives"]}
    require(len(archives) == len(report["package_archives"]) == 31
            and set(archives) == set(paths) | set(matrix["build_only_paths"])
            and set(report["contributing_candidate_paths"]) == set(paths)
            and not report["missing_candidate_paths"] and not report["unexpected_contributing_paths"],
            "Rebuild archive path closure drift")
    records = {r["id"]: r for r in matrix["records"]}
    for path, pin in paths.items():
        actual, record = archives[path], records[pin["record_id"]]
        require((actual["name"], actual["version"], actual["archive_sha256"]) ==
                (record["name"], record["version"], pin["sha256"]), "Rebuild archive identity drift: " + path)
    rows = {Path(r["file"]).name: r for r in matrix["workers"] if r["contributing_lock_paths"]}
    actual = {r["worker"]: r for r in report["workers"]}
    require(len(actual) == len(report["workers"]) == 5 and set(actual) == set(rows),
            "Replacement worker report census drift")
    for name, expected in rows.items():
        w = actual[name]
        mini, plain = w["minified"], w["unminified"]
        require(mini["equal"] is True and mini["actual_sha256"] == mini["published_sha256"] == expected["sha256"]
                and mini["actual_size"] == mini["published_size"] == expected["minified_size"],
                "Rebuilt worker bytes drift: " + name)
        require(plain["equal"] is False and plain["relation"] == "crlf-to-lf-exact"
                and plain["published_crlf_count"] == expected["published_crlf_count"] == 216
                and plain["published_sha256"] == expected["published_unminified_sha256"]
                and plain["actual_sha256"] == plain["normalized_published_sha256"] ==
                expected["normalized_unminified_sha256"], "Unminified worker relation drift: " + name)
        inputs = w["contributing_inputs"]
        require(w["contributing_lock_paths"] == expected["contributing_lock_paths"]
                and not w["unmapped_dependency_inputs"] and not w["unverified_dependency_inputs"]
                and len(inputs) == expected["input_occurrences"]
                and sum(i["archive_member_verified"] for i in inputs.values()) ==
                expected["archive_verified_input_occurrences"], "Worker input census drift: " + name)
        for file, inp in inputs.items():
            require(inp["bytes_in_output"] > 0, "Noncontributing input in report")
            if "/node_modules/" in "/" + file:
                require(inp["archive_member_verified"] is True, "Unverified archive input")
    for lead in matrix["residual_leads"]:
        for file in lead["source_files"]:
            carriers = [w for w in actual.values() if file["path"] in w["contributing_inputs"]]
            require(carriers and all(w["contributing_inputs"][file["path"]]["sha256"] == file["sha256"]
                                    for w in carriers), "Residual workspace witness drift")
            if lead["id"] == "eslint-rule-adaptations" or file["path"].endswith("vscode-text-document-min.ts"):
                require(sorted(w["worker"] for w in carriers) == sorted(lead["workers"]),
                        "Residual workspace carrier drift")


def verify_native(matrix, report, checkout):
    require(report["source_checkout"] == checkout
            and report["status"] == "native-source-mapped-payload-review-open"
            and report["ace_source_commit"] == matrix["ace_source_commit"], "Native checkout/status drift")
    native = report["native"]
    require(native["bootstrap_exact_prefix"] is True and native["all_source_relations_match"] is True
            and native["exact_module_closure"] is True
            and native["bootstrap_sha256"] == matrix["native_bootstrap_sha256"]
            and native["top_level_modules"] == matrix["native_modules"]
            and len(native["modules"]) == 9 and all(m["ast_equal"] for m in native["modules"]),
            "Native base source closure drift")
    row = next(r for r in matrix["workers"] if r["file"].endswith("/worker-base.js"))
    assets = [a for a in report["assets"] if a["file"] == "worker-base.js"]
    require(len(assets) == 1, "Native base asset missing")
    asset = assets[0]
    require(asset["distribution"] == "retained" and asset["distribution_relation"] == "exact"
            and asset["shipped_minified_sha256"] == asset["upstream_minified_sha256"] == row["sha256"]
            and asset["published_unminified_sha256"] == row["published_unminified_sha256"],
            "Native base payload drift")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--rebuild", type=Path)
    group.add_argument("--native", type=Path)
    args = parser.parse_args()
    matrix = load(REGISTER)
    verify_inventory(matrix, load(PACKAGE / "third_party/embedded.json"),
                     load(PACKAGE / "vendor/manifest.json"))
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if args.rebuild:
        verify_rebuild(matrix, load(args.rebuild), checkout)
    else:
        verify_native(matrix, load(args.native), checkout)
    print("Retained worker reconciliation: scoped evidence matches; clearance not granted")


if __name__ == "__main__":
    main()
