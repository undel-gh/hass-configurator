"""Inert replay of lock-pinned nested MDN CSS data; research, not clearance."""
import argparse
import base64
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile
from urllib.request import urlopen

try:
    from .research_worker_workspace import (
        ROOT, PACKAGE, REGISTER, fetch_pin, require, project_data,
        published_minified_data, git_blob_sha1,
    )
except ImportError:
    from research_worker_workspace import (
        ROOT, PACKAGE, REGISTER, fetch_pin, require, project_data,
        published_minified_data, git_blob_sha1,
    )

SCHEMA = {"repository": "microsoft/vscode-custom-data",
          "revision": "23b85b992e52a06bebee444bd788ccaa549ae5a1",
          "path": "web-data/css/css-schema.json",
          "git_blob": "7e113270702bf7712c89b5bef511aae2bc8aeef3"}
CC0 = "670154e3538863b2d9891fd5483160fbdfc89164"
EXCLUDED = ("--*", "block-overflow", "motion", "motion-offset",
            "motion-path", "motion-rotation")
SOURCES = {
    "mdn-data": ("2.27.1", "https://registry.npmjs.org/mdn-data/-/mdn-data-2.27.1.tgz",
                 "sha512-9Yubnt3e8A0OKwxYSXyhLymGW4sCufcLG6VdiDdUGVkPhpqLxlvP5vl1983gQjJl3tqbrM731mjaZaP68AgosQ=="),
    "@mdn/browser-compat-data": ("7.3.3", "https://registry.npmjs.org/@mdn/browser-compat-data/-/browser-compat-data-7.3.3.tgz",
                 "sha512-kjpAS3PlCvm0Ab59lXsGMaF6afnUiKwyNmRFOWFh3nXXhsKnTmPPrBg3LFngIZ38GVYxSBPzPlsnz+3cW3LKkA=="),
}
LIMIT = 64 * 1024 * 1024


def download(url):
    with urlopen(url, timeout=60) as response:
        raw = response.read(LIMIT + 1)
    require(len(raw) <= LIMIT, "Archive size limit")
    return raw


def sri(raw):
    return "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode("ascii")


def members(raw, integrity, paths):
    require(sri(raw) == integrity, "Archive integrity mismatch")
    wanted = {"package/" + name for name in paths}
    output = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
        for member in archive:
            if member.name not in wanted:
                continue
            require(member.isfile() and member.size <= LIMIT, "Unsafe requested archive member")
            require(member.name not in output, "Duplicate requested archive member")
            stream = archive.extractfile(member)
            require(stream is not None, "Missing archive stream")
            output[member.name] = stream.read(LIMIT + 1)
            require(len(output[member.name]) == member.size, "Archive member size mismatch")
    require(set(output) == wanted, "Missing requested archive member")
    return {name: output["package/" + name] for name in paths}


def pinned(pin, fetch=fetch_pin):
    raw = fetch(pin)
    require(git_blob_sha1(raw) == pin["git_blob"], "Historical blob drift: " + pin["path"])
    return raw


def status_of(mdn, compat):
    if mdn["status"] == "standard":
        return None
    status = mdn["status"]
    if compat:
        row = compat.get("__compat")
        if not row:
            row = next((v["__compat"] for v in compat.values()
                        if isinstance(v, dict) and "__compat" in v), None)
        flags = row.get("status") if row else None
        if flags:
            status = ("experimental" if flags["experimental"] else
                      "obsolete" if flags["deprecated"] else
                      "standard" if flags["standard_track"] else "nonstandard")
    return status if status in {"experimental", "obsolete", "nonstandard"} else None


def replay(properties, directives, bcd, schema, output):
    flat = {name: (entry, None) for name, entry in properties.items()}
    collisions = []
    descriptors = 0
    for rule, entry in directives.items():
        for name, descriptor in entry.get("descriptors", {}).items():
            descriptors += 1
            if name in flat:
                collisions.append([rule, name])
            flat[name] = (descriptor, rule)
    for name in EXCLUDED:
        flat.pop(name, None)
    def schema_names(section):
        return {r["$"]["name"] for r in schema["css"][section]["entry"]
                if r["$"].get("browsers") != "none"}
    schema_props = schema_names("properties")
    schema_rules = schema_names("atDirectives")
    actual = {r["name"]: r.get("status") for r in output["properties"]}
    require(len(actual) == len(output["properties"]), "Duplicate output property")
    require(set(actual) == set(flat) | schema_props, "Property name drift")
    at = [r["name"] for r in output["atDirectives"]]
    require(len(at) == len(set(at)) and set(at) == set(directives) | schema_rules,
            "At-rule name drift")
    witnesses = []
    counts = Counter()
    for name, expected in actual.items():
        if name not in flat:
            require(expected is None, "Schema-only status drift: " + name)
            continue
        entry, rule = flat[name]
        # Preserve Microsoft's literal @-prefixed lookup, including its mismatch
        # with BCD's unprefixed at-rule keys. Do not repair upstream behavior.
        compat = (bcd["css"]["at-rules"].get(rule, {}).get(name) if rule
                  else bcd["css"]["properties"].get(name))
        predicted = status_of(entry, compat)
        require(predicted == expected, "Property status drift: " + name)
        original = status_of(entry, None)
        counts["standard" if entry["status"] == "standard" else "nonstandard_input"] += 1
        if original != predicted:
            witnesses.append({"name": name, "mdn": original, "retained": predicted})
    return {"properties": len(actual), "at_rules": len(at),
            "mdn_properties": len(properties), "descriptors": descriptors,
            "collisions": collisions, "flattened": len(flat),
            "mdn_only": len(set(flat) - schema_props),
            "shared": len(set(flat) & schema_props),
            "schema_only": len(schema_props - set(flat)),
            "at_mdn_only": len(set(directives) - schema_rules),
            "at_shared": len(set(directives) & schema_rules),
            "at_schema_only": len(schema_rules - set(directives)),
            "standard": counts["standard"], "nonstandard_input": counts["nonstandard_input"],
            "overrides": sorted(witnesses, key=lambda x: x["name"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    register = json.loads(REGISTER.read_text("utf-8"))
    report = json.loads(args.workspace.read_text("utf-8"))
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(report["source_checkout"] == checkout
            and report["status"] == "scoped-attribution-review-open"
            and report["clearance"] == "not-granted"
            and report["data_counts"] == register["data_counts"], "Workspace evidence drift")
    lock = json.loads(pinned(register["pins"]["data_lock"]))["packages"]
    output = json.loads(pinned(register["pins"]["data_json"]))
    schema = json.loads(pinned(SCHEMA))
    extracted = {}
    evidence = {}
    for name, (version, url, integrity) in SOURCES.items():
        row = lock["node_modules/" + name]
        require((row["version"], row["resolved"], row["integrity"], row["license"], row["dev"])
                == (version, url, integrity, "CC0-1.0", True), "Historical lock drift")
        paths = (["LICENSE", "package.json", "css/properties.json", "css/at-rules.json"]
                 if name == "mdn-data" else ["LICENSE", "package.json", "data.json"])
        raw = download(url)
        files = members(raw, integrity, paths)
        require(git_blob_sha1(files["LICENSE"]) == CC0, "Historical CC0 license drift")
        manifest = json.loads(files["package.json"])
        require((manifest["name"], manifest["version"], manifest["license"])
                == (name, version, "CC0-1.0"), "Archive manifest drift")
        extracted[name] = files
        evidence[name] = {"version": version, "integrity": integrity,
                          "archive_sha256": hashlib.sha256(raw).hexdigest(),
                          "members": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()}}
    mdn = extracted["mdn-data"]
    require(git_blob_sha1(mdn["css/properties.json"]) == "8c4f7ae90200bf5955261f4f6cad926c0e88b40b"
            and git_blob_sha1(mdn["css/at-rules.json"]) == "6e2bd5016c304f10b004ab87efa48b0de79b8706",
            "MDN data source/archive drift")
    require(mdn["LICENSE"] == extracted["@mdn/browser-compat-data"]["LICENSE"]
            == (PACKAGE / "third_party/licenses/embedded/mdn-data-bcd-cc0.txt").read_bytes(),
            "CC0 notice mismatch")
    result = replay(json.loads(mdn["css/properties.json"]), json.loads(mdn["css/at-rules.json"]),
                    json.loads(extracted["@mdn/browser-compat-data"]["data.json"]), schema, output)
    expected = {"properties": 888, "at_rules": 25, "mdn_properties": 651,
                "descriptors": 35, "flattened": 677, "mdn_only": 292, "shared": 385,
                "schema_only": 211, "at_mdn_only": 7, "at_shared": 12,
                "at_schema_only": 6, "standard": 517, "nonstandard_input": 160}
    require(all(result[k] == v for k, v in expected.items()) and len(result["collisions"]) == 8,
            "Nested CSS census drift")
    require(Counter((w["mdn"], w["retained"]) for w in result["overrides"])
            == {("nonstandard", "obsolete"): 12, ("experimental", None): 22},
            "BCD override census drift")
    delivered = (PACKAGE / "vendor/ace/worker-css.js").read_text("utf-8")
    mini, size = published_minified_data(delivered, register["records"][-1]["markers"])
    require(project_data(output) == mini and size == 26927, "Delivered projection drift")
    args.output.write_text(json.dumps({"source_checkout": checkout,
        "status": "exact-archive-field-replay", "clearance": "not-granted",
        "archives": evidence, "result": result}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
