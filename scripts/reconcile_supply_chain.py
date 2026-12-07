#!/usr/bin/env python3
"""Build-time NOTICE/inventory/SBOM reconciliation; no new license conclusions."""
import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import quote

BEGIN = "<!-- BEGIN GENERATED SUPPLY CHAIN INDEX -->"
END = "<!-- END GENERATED SUPPLY CHAIN INDEX -->"
ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "hass_configurator"
NOTICE_PATH = "third_party/NOTICE.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def atom(value):
    if value is None:
        return "—"
    require(isinstance(value, str) and value and not any(c in value for c in "|\r\n" + chr(96)),
            "Unsafe generated NOTICE index field")
    return chr(96) + value + chr(96)


def render_notice_index(inv, embedded):
    """Only project structured fields; historical prose and evidence stay separate."""
    lines = [
        BEGIN, "", "## Current inventory-to-SBOM attribution index", "",
        "Generated from " + atom("inventory.json") + " and " + atom("embedded.json")
        + "; regenerate with " + atom("python scripts/reconcile_supply_chain.py --refresh-notice-index")
        + " after an approved inventory change. This index is the current mapping; preceding dated research notes are historical checkpoints, not current package identities.",
        "",
        atom("review") + " records are not SBOM components; " + atom("partial")
        + " is not clearance. An indicated license is the inventory's bounded attribution, not an opinion on all original rights. A version without an ecosystem does not establish a package identity. Notice paths are relative to the installed "
        + atom("hass_configurator/") + " package. An em dash means no assigned value or separate notice; review evidence and parent notices remain in the inventory.",
        "", "| Inventory record | Parent | Kind / status | Scoped license | Version | Ecosystem | SBOM ref | Notice paths |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    def row(item, parent, kind, ref):
        cells = [atom(item["id"]), atom(parent), kind, atom(item["license"]),
                 atom(item["version"]), atom(item["ecosystem"]), atom(ref),
                 ", ".join(atom(n) for n in item["notices"]) or "—"]
        return "| " + " | ".join(cells) + " |"

    for item in sorted(inv["components"], key=lambda c: c["id"]):
        lines.append(row(item, None, "asset", "asset:" + item["id"]))
    for item in sorted(embedded["components"], key=lambda c: c["id"]):
        require(item["kind"] in {"library", "review"} and
                item["status"] in {"identified", "partial", "restricted"},
                "Invalid NOTICE index disposition")
        lines.append(row(item, item["parent"], item["kind"] + " / " + item["status"],
                         "embedded:" + item["id"] if item["kind"] == "library" else None))
    lines.extend(["", "Locked Python runtime: declared license identifiers below; actual wheel/installed distribution notices are inspected separately.",
                  "", "| Distribution | Declared license | SBOM ref |", "| --- | --- | --- |"])
    for name, license_id in sorted(inv["python_licenses"].items()):
        lines.append("| " + " | ".join((atom(name), atom(license_id), atom("python:" + name))) + " |")
    return "\n".join([*lines, "", END, ""])


def notice_prefix(text):
    """Reject ambiguous boundaries; index must be the final section."""
    require(text.count(BEGIN) == text.count(END) == 1, "NOTICE index boundary drift")
    prefix, block = text.split(BEGIN, 1)
    require(prefix.endswith("\n\n") and block.endswith(END + "\n"),
            "NOTICE index placement drift")
    return prefix


def verify_notice_index(text, inv, embedded):
    prefix = notice_prefix(text)
    require(text == prefix + render_notice_index(inv, embedded),
            "Generated NOTICE index drift; regenerate from approved inventory")


def unique_properties(properties):
    """Stable first occurrence by exact pair; distinct same-name values survive."""
    seen, result = set(), []
    for prop in properties:
        key = (prop["name"], prop["value"])
        if key not in seen:
            seen.add(key)
            result.append(prop)
    return result


def pairs(component):
    values = [(p["name"], p["value"]) for p in component.get("properties", [])]
    require(len(values) == len(set(values)), "Duplicate SBOM property pair: " + component["bom-ref"])
    return set(values)


def verify_metadata(inv, vendor, bom, queries, lock):
    """Compare independent projections, not just counts; graph stays explicitly partial."""
    require(bom["bomFormat"] == "CycloneDX" and bom["specVersion"] == "1.5",
            "Source SBOM format drift")
    embedded = inv["embedded"]
    assets = {"asset:" + c["id"]: c for c in inv["components"]}
    libraries = {"embedded:" + c["id"]: c for c in embedded["components"] if c["kind"] == "library"}
    reviews = [c["id"] for c in embedded["components"] if c["kind"] == "review"]
    expected = set(assets) | set(libraries) | {"python:" + name for name in lock}
    components = {c["bom-ref"]: c for c in bom["components"]}
    require(len(components) == len(bom["components"]) and set(components) == expected,
            "SBOM component identity drift")
    app = bom["metadata"]["component"]
    require(app["bom-ref"] == "app" and "app" not in components, "SBOM root identity drift")
    app_props = pairs(app)
    require(("hc:embedded:review-records", json.dumps(reviews, sort_keys=True)) in app_props,
            "SBOM review record projection drift")
    require("partial" in dict(app_props).get("hc:completeness", ""), "SBOM completeness overclaim")
    resource_hashes = {**vendor["resources"], **inv["legacy_assets"]}
    expected_queries = set()
    duplicates = Counter()
    duplicate_components = 0

    for ref, row in {**assets, **libraries}.items():
        component = components[ref]
        props = pairs(component)
        require(component["name"] == row["name"] and component.get("version") == row["version"]
                and component.get("licenses", []) == ([{"expression": row["license"]}] if row["license"] else []),
                "SBOM component metadata drift: " + ref)
        purl = None
        if row["ecosystem"] == "npm":
            require(bool(row["version"]), "Missing npm version: " + ref)
            purl = "pkg:npm/" + quote(row["name"], safe="/") + "@" + row["version"]
            expected_queries.add(("npm", row["name"], row["version"]))
        require(component.get("purl") == purl, "SBOM package identity drift: " + ref)
        require({v for k, v in props if k == "hc:notice"} == set(row["notices"]),
                "SBOM notice projection drift: " + ref)
        if ref in assets:
            files = set(row["files"]) | {n for n in vendor["resources"]
                    if any(n.startswith(p) for p in row["vendor_prefixes"])}
            require({(k, v) for k, v in props if k.startswith("hc:file:sha256:")} ==
                    {("hc:file:sha256:" + n, resource_hashes[n]) for n in files},
                    "SBOM asset file projection drift: " + ref)
            continue
        required = {("hc:embedded:parent", "asset:" + row["parent"]),
                    ("hc:attribution-status", row["status"]), ("hc:attribution-note", row["note"])}
        raw_container = [("hc:container:sha256:" + loc["file"], resource_hashes[loc["file"]])
                         for loc in row["locations"]]
        raw_source = [("hc:source:git-blob:" + e["url"], e["git_blob"]) for e in row["evidence"]]
        expected_props = required | set(raw_container) | set(raw_source) | {("hc:notice", n) for n in row["notices"]}
        require(props == expected_props, "SBOM embedded property projection drift: " + ref)
        require(component["externalReferences"] ==
                [{"type": "vcs", "url": u} for u in sorted({e["url"] for e in row["evidence"]})],
                "SBOM upstream reference projection drift: " + ref)
        a = len(raw_container) - len(set(raw_container))
        b = len(raw_source) - len(set(raw_source))
        if a or b:
            duplicate_components += 1
        duplicates["container"] += a
        duplicates["source"] += b

    for name, (version, digest) in lock.items():
        ref = "python:" + name
        c = components[ref]
        require(c["name"] == name and c["version"] == version
                and c["purl"] == "pkg:pypi/" + name + "@" + version
                and c["licenses"] == [{"expression": inv["python_licenses"][name]}]
                and ("hc:locked-wheel:sha256", digest) in pairs(c),
                "SBOM locked Python projection drift: " + ref)
        expected_queries.add(("PyPI", name, version))

    actual_queries = {(q["package"]["ecosystem"], q["package"]["name"], q["version"]) for q in queries}
    require(len(actual_queries) == len(queries) and actual_queries == expected_queries,
            "Source OSV query identity drift")
    deps = {d["ref"]: d["dependsOn"] for d in bom["dependencies"]}
    expected_deps = {"app": set(assets) | {"python:gitpython", "python:pyotp", "python:legacy-cgi"},
                     "python:gitpython": {"python:gitdb"}, "python:gitdb": {"python:smmap"}}
    for ref, row in libraries.items():
        expected_deps.setdefault("asset:" + row["parent"], set()).add(ref)
    require(len(deps) == len(bom["dependencies"]) and set(deps) == set(expected_deps)
            and all(len(children) == len(set(children)) and set(children) == expected_deps[ref]
                    and set(children) <= expected for ref, children in deps.items()),
            "SBOM known dependency/containment projection drift")
    notice_paths = {n for n in vendor["resources"] if n.startswith("vendor/licenses/")} | set(inv["license_notices"])
    linked = {n for row in [*assets.values(), *embedded["components"]] for n in row["notices"]}
    bom_linked = {v for c in components.values() for k, v in pairs(c) if k == "hc:notice"}
    require(linked == notice_paths and bom_linked <= notice_paths,
            "Inventory/NOTICE notice coverage drift")
    require(notice_paths - bom_linked ==
            {n for row in embedded["components"] if row["kind"] == "review" for n in row["notices"]} - bom_linked,
            "Unexplained notice absent from SBOM components")
    return {
        "status": "metadata-reconciled-review-open",
        "clearance": "not-granted",
        "embedded_records": len(embedded["components"]),
        "embedded_library_records": len(libraries),
        "embedded_review_records": len(reviews),
        "embedded_notices": len(embedded["notices"]),
        "notice_paths": len(notice_paths),
        "review_only_notice_paths": sorted(notice_paths - bom_linked),
        "components": len(components),
        "source_osv_query_count": len(queries),
        "dependency_entries": len(deps),
        "components_without_dependency_entry": len(expected - set(deps)),
        "component_properties": sum(len(c.get("properties", [])) for c in components.values()),
        "duplicate_property_pairs": 0,
        "components_with_redundant_input_pairs": duplicate_components,
        "redundant_input_pairs": dict(duplicates),
        "limitations": [
            "Metadata agreement is not license clearance or completeness of nested provenance.",
            "Known parent/embedded and locked-runtime edges only; absent dependency entries are unknown, not proven leaf nodes.",
            "Notice index includes review-only and historical references; they are not active software packages.",
            "Source OSV query identity check only; no live vulnerability query or full image BOM.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-notice-index", action="store_true", required=True)
    parser.parse_args()
    inv = json.loads((PACKAGE / "third_party/inventory.json").read_text("utf-8"))
    embedded = json.loads((PACKAGE / "third_party/embedded.json").read_text("utf-8"))
    path = PACKAGE / NOTICE_PATH
    text = path.read_text("utf-8")
    prefix = notice_prefix(text)
    path.write_text(prefix + render_notice_index(inv, embedded), encoding="utf-8")


if __name__ == "__main__":
    main()
