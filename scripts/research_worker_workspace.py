"""Replay bounded Ace workspace and CSS data lineage after exact worker rebuild."""
import argparse
import hashlib
import json
import os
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
REGISTER = ROOT / "docs" / "ace-worker-workspace-lineage.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def normalize(text):
    """Bounded lexical comparison for pinned selected bodies only."""
    text = re.sub(r"^[ \t]*//[^\n]*$", "", text, flags=re.M)
    text = re.sub(r"/\*[\s\S]*?\*/", "", text)
    return re.sub(r"[ \t\r\n]", "", text)


def method_body(text, name, prototype=False, helper=False):
    """Extract known declaration forms and their original-indent end."""
    if prototype:
        decl = r"this\." + re.escape(name) + r" = function"
    else:
        decl = ((r"function " if helper else r"(?:public |private |protected )?(?:get )?")
                + re.escape(name))
    pattern = re.compile(r"^([ \t]*)" + decl + r"\([^\n]*?\)[^{\n]*\{(.*)$")
    lines = text.splitlines()
    hits = [(i, m) for i, line in enumerate(lines) if (m := pattern.match(line))]
    require(len(hits) == 1, "Missing or duplicate method: " + name)
    start, match = hits[0]
    tail = match[2].strip()
    if tail:
        require(tail.endswith("}"), "Unexpected inline method: " + name)
        return normalize(tail[:-1])
    close = match[1] + ("};" if prototype else "}")
    end = next((i for i in range(start + 1, len(lines)) if lines[i] == close), None)
    require(end is not None, "Missing method end: " + name)
    return normalize("\n".join(lines[start + 1:end]))


def equal_methods(upstream, first, local, methods, prototype=False, helper=False):
    require(len(set(methods)) == len(methods), "Duplicate method in register")
    for name in methods:
        a = method_body(upstream, name, prototype=prototype, helper=helper)
        b = method_body(first, name, helper=helper)
        c = method_body(local, name, helper=helper)
        require(a == b == c, "Historical method drift: " + name)
    return len(methods)


def mirror_callback(text, upstream=False):
    start = "    var _self = this;" if upstream else "        var _self = this;"
    end = "\n};\n\n(function()" if upstream else "\n    }\n\n    setTimeout"
    require(text.count(start) == 1 and text.count(end) == 1, "Mirror callback boundary drift")
    return normalize(text.split(start, 1)[1].split(end, 1)[0])


def compare_mirror(upstream, first, local):
    candidate = mirror_callback(upstream, True)
    require(candidate.count("doc.$lines") == 2 and candidate.count("end:d.end}") == 1,
            "Mirror transform anchor drift")
    candidate = candidate.replace("doc.$lines", 'doc["$lines"]').replace("end:d.end}", "end:d.end,}")
    require(candidate == mirror_callback(first) == mirror_callback(local), "Mirror callback drift")


def css_data(text):
    match = re.search(r"export const cssData(?:\s*:\s*CSSDataV1)?\s*=\s*", text)
    require(match is not None, "Missing CSS export")
    data, end = json.JSONDecoder().raw_decode(text[match.end():])
    tail = text[match.end() + end:].strip()
    require(tail == ";" or tail.startswith(";\n//# sourceMappingURL="),
            "Unexpected CSS export tail")
    return data


def published_plain_data(text):
    marker = "// src/workers/css-diagnostics-data.generated.js\n"
    require(text.count(marker) == 1, "Missing or duplicate generated section")
    part = text.split(marker, 1)[1].split("\n  // ", 1)[0].strip()
    require(part.startswith("var cssData = ") and part.endswith(";"), "Generated section shape drift")
    return json.loads(part[len("var cssData = "):-1])


def published_minified_data(text, markers):
    start, end = markers
    require(text.count(start) == text.count(end) == 1, "Minified data boundary drift")
    left = text.index(start)
    right = text.index(end, left) + len(end)
    literal = text[left:right]
    # The pinned object has only these unquoted keys and JSON string values.
    quoted = re.sub(r"([{,])(version|properties|atDirectives|pseudoClasses|pseudoElements|name|status):",
                    r'\1"\2":', literal)
    return json.loads(quoted), len(literal.encode("ascii"))


def project_data(data):
    # Same locale-dependent ordering as the pinned Node generator, with
    # no evaluation of fetched text. Only JSON is passed to the fixed program.
    js = """const fs=require('fs');const d=JSON.parse(fs.readFileSync(0,'utf8'));
const sort=a=>a.slice().sort((x,y)=>x.name.localeCompare(y.name));
const p={version:d.version,properties:sort(d.properties.map(x=>x.status?
{name:x.name,status:x.status}:{name:x.name})),
atDirectives:sort(d.atDirectives.map(x=>({name:x.name}))),pseudoClasses:[],pseudoElements:[]};
process.stdout.write(JSON.stringify(p));"""
    result = subprocess.run(["node", "-e", js], input=json.dumps(data), text=True, check=True,
                            capture_output=True, timeout=30,
                            env={**os.environ, "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8"})
    return json.loads(result.stdout)


def verify_projection(original, intermediate, archive, generated, plain, mini):
    require(original == intermediate == archive, "Full CSS source object drift")
    projected = project_data(original)
    require(projected == generated == plain == mini, "Ordered CSS projection drift")
    require(set(projected) == {"version", "properties", "atDirectives", "pseudoClasses", "pseudoElements"},
            "Unexpected retained CSS fields")
    properties = projected["properties"]
    require(all(set(x) in ({"name"}, {"name", "status"}) for x in properties)
            and all(set(x) == {"name"} for x in projected["atDirectives"])
            and len({x["name"] for x in properties}) == len(properties)
            and not projected["pseudoClasses"] and not projected["pseudoElements"],
            "CSS retained field boundary drift")
    counts = {k: len(original[k]) for k in ("properties", "atDirectives", "pseudoClasses", "pseudoElements")}
    counts.update({"version": original["version"], "retained_pseudoClasses": 0, "retained_pseudoElements": 0})
    for status in ("absent", "nonstandard", "obsolete", "experimental"):
        counts[status] = sum(x.get("status", "absent") == status for x in properties)
    require(sum(counts[s] for s in ("absent", "nonstandard", "obsolete", "experimental")) == len(properties),
            "Unknown CSS property status")
    return counts


def fetch_pin(pin):
    url = "https://github.com/{repository}/blob/{revision}/{path}".format(**pin)
    with urlopen(immutable_raw_url(url), timeout=30) as response:
        raw = response.read(2 * 1024 * 1024 + 1)
    require(len(raw) <= 2 * 1024 * 1024, "Source size limit")
    return raw


def research(register, source, rebuild, fetch=fetch_pin):
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(rebuild["source_checkout"] == checkout and rebuild["status"] == "exact-runtime-rebuild-match"
            and register["clearance"] == "not-granted" and register["status"] == "scoped-attribution-review-open",
            "Wrong rebuild checkpoint or clearance")
    pins, raw = register["pins"], {}
    for key, pin in pins.items():
        local = pin["repository"] == "mkslanc/ace-linters" and pin["revision"] == rebuild["upstream_source_commit"]
        raw[key] = (source / pin["path"]).read_bytes() if local else fetch(pin)
        require(git_blob_sha1(raw[key]) == pin["git_blob"], "Source blob drift: " + key)
    for k in ("ace", "text", "css", "data", "html"):
        require(raw[k + "_license"] == (PACKAGE / register["notices"][k]).read_bytes(),
                "Historical notice drift: " + k)
    texts = {k: v.decode("utf-8").replace("\r\n", "\n") for k, v in raw.items()}
    document_count = equal_methods(texts["ace_document"], texts["local_document_initial"],
                                   texts["local_document"], register["doc_methods"])
    mirror_count = equal_methods(texts["ace_mirror"], texts["local_mirror_initial"],
                                 texts["local_mirror"], register["mirror_methods"], prototype=True)
    compare_mirror(texts["ace_mirror"], texts["local_mirror_initial"], texts["local_mirror"])
    require(raw["ace_bootstrap"] == raw["ace_current_bootstrap"] == raw["local_bootstrap_initial"]
            == raw["local_bootstrap"], "Bootstrap identity drift")
    text_count = equal_methods(texts["text_upstream"], texts["local_text_initial"], texts["local_text"],
                               register["text_methods"])
    helper_count = equal_methods(texts["text_upstream"], texts["local_text_initial"], texts["local_text"],
                                 register["text_helpers"], helper=True)
    css_count = equal_methods(texts["css_manager"], texts["local_css_manager_initial"], texts["local_css_manager"],
                              register["css_methods"] + register["css_inline_getters"])
    require((document_count, mirror_count, text_count, helper_count, css_count) == (35, 4, 10, 2, 12),
            "Scoped method census drift")
    css_lock = json.loads(raw["css_lock"])["packages"]
    require(css_lock["node_modules/@vscode/web-custom-data"]["version"] == "0.6.3",
            "CSS data lock drift")
    data_lock = json.loads(raw["data_lock"])["packages"]
    for path, version in (("mdn-data", "2.27.1"), ("@mdn/browser-compat-data", "7.3.3")):
        row = data_lock["node_modules/" + path]
        require((row["version"], row["license"]) == (version, "CC0-1.0"), "Nested data lead drift")
    require(b"CC BY-SA 2.5" in raw["data_readme"] and b"CC Attribution 2.5" in raw["data_readme"],
            "Data exception scope drift")
    require(b"browsers.css-data.json" in raw["css_generator"] and b"webCustomData.js" in raw["local_generator"],
            "Generator source relation drift")
    worker_report = {w["worker"]: w for w in rebuild["workers"]}
    prefix = register["source_prefix"]
    pkg = source / prefix.rstrip("/").rsplit("/", 1)[0]
    require(len(worker_report) == 5 and set(worker_report) ==
            {"worker-" + n + ".js" for n in register["workers"]}, "Worker census drift")
    for name, (plain_blob, mini_blob) in register["workers"].items():
        filename = "worker-" + name + ".js"
        row = worker_report[filename]
        plain_raw = (pkg / "build/src-noconflict" / filename).read_bytes()
        mini_raw = (pkg / "build/src-min-noconflict" / filename).read_bytes()
        delivered = (PACKAGE / "vendor/ace" / filename).read_bytes()
        require(mini_raw == delivered and git_blob_sha1(delivered) == mini_blob
                and row["minified"]["equal"] is True
                and sha(delivered) == row["minified"]["actual_sha256"],
                "Exact minified delivery drift: " + name)
        # Reconstitute only the already verified 216 CRLF occurrences in
        # the bootstrap, not arbitrary line endings. The existing rebuild
        # verifier establishes the published unminified relation separately.
        require(row["unminified"]["actual_sha256"] == sha(plain_raw)
                and row["unminified"]["relation"] == "crlf-to-lf-exact",
                "Unminified relation drift")
        plain = plain_raw.decode("utf-8")
        bootstrap = texts["local_bootstrap"].rstrip()
        require(plain.startswith(bootstrap + "\n\n"), "Bootstrap prefix drift: " + name)
        published = (bootstrap.replace("\n", "\r\n").encode("utf-8")
                     + plain_raw[len(bootstrap.encode("utf-8")):])
        require(published.count(b"\r\n") == 216
                and git_blob_sha1(published) == plain_blob
                and sha(published) == row["unminified"]["published_sha256"],
                "Published unminified blob reconstruction drift: " + name)
        require(row["additional_inputs"][prefix + "worker.js"] == sha(raw["local_bootstrap"]),
                "Bootstrap report drift")
        for key, file in (("local_document", "min-document.ts"), ("local_mirror", "mirror.ts")):
            item = row["contributing_inputs"][prefix + file]
            require(item["sha256"] == sha(raw[key]) and item["bytes_in_output"] > 0,
                    "Workspace input drift: " + name + "/" + file)
        require("// src/min-document.ts" in plain and "// src/mirror.ts" in plain,
                "Published workspace section drift")
        if name in {"css", "json"}:
            item = row["contributing_inputs"][prefix + "vscode-text-document-min.ts"]
            require(item["sha256"] == sha(raw["local_text"]) and item["bytes_in_output"] > 0
                    and "// src/vscode-text-document-min.ts" in plain, "MinTextDocument carrier drift")
        for record in register["records"]:
            if name in record["carriers"]:
                markers = record["markers"]
                markers = [markers[name]] if isinstance(markers, dict) else markers
                require(all(m.encode() in delivered for m in markers), "Delivered marker drift")
        if name == "css":
            inp = "node_modules/vscode-css-languageservice/lib/esm/data/webCustomData.js"
            archive = (source / inp).read_bytes()
            generated_path = prefix + "workers/css-diagnostics-data.generated.js"
            generated = (source / generated_path).read_bytes()
            require(row["additional_inputs"][inp] == sha(archive)
                    and row["contributing_inputs"][generated_path]["sha256"] == sha(generated)
                    and row["contributing_inputs"][prefix + "workers/css-diagnostics-service.ts"]["sha256"]
                    == sha(raw["local_css_manager"]), "CSS exact contributing data/manager drift")
            mini, size = published_minified_data(delivered.decode("utf-8"), register["records"][-1]["markers"])
            counts = verify_projection(json.loads(raw["data_json"]), css_data(texts["css_data"]),
                                       css_data(archive.decode()), css_data(generated.decode()),
                                       published_plain_data(plain), mini)
            counts["minified_object_bytes"] = size
            require(counts == register["data_counts"], "CSS dataset census drift")
        if name == "html":
            html = {k: v for k, v in row["contributing_inputs"].items() if k.startswith("node_modules/htmlhint/")}
            require(len(html) == register["htmlhint_contributing_members"] == 48
                    and all(v["archive_member_verified"] for v in html.values()),
                    "HTMLHint archive scope drift")
    return {"source_checkout": checkout, "status": "scoped-attribution-review-open",
            "clearance": "not-granted", "document_methods": document_count, "mirror_methods": mirror_count,
            "mirror_callback": "bounded-exact", "bootstrap_prefixes": 5, "text_methods": text_count,
            "text_helpers": helper_count, "css_manager_methods": css_count,
            "data_counts": counts, "htmlhint_contributing_members": 48, "pins": pins}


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
