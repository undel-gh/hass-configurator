#!/usr/bin/env python3
"""R5.9a historical probes and exact live D1 overlay check; no new authorization."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess

try:
    from .ambiance_texture_overlay import historical_ambiance, verify_delivered, transform_ambiance, removed_hits
except ImportError:
    from ambiance_texture_overlay import historical_ambiance, verify_delivered, transform_ambiance, removed_hits

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "hass_configurator"
REGISTER = ROOT / "docs/ace-priority-remediation.json"
TEXTURE = "4ed23eedcffab565677aac0e6a13aa69b5a86b9bbb154a2be0018f2d23a308df"
PNG_LITERAL = re.compile(rb"data:image/png;base64,([A-Za-z0-9+/=]+)")
METHODS = (b"getNextLineIndent", b"checkOutdent", b"autoOutdent", b"toggleCommentLines")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(raw):
    return hashlib.sha1(("blob %d\0" % len(raw)).encode() + raw).hexdigest()


def read_pinned(register, root=ROOT):
    data = {}
    for path, digest in register["source_pins"].items():
        raw = subprocess.check_output(["git", "show", "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c:" + path], cwd=root)
        require(blob(raw) == digest, "Priority remediation source pin drift: " + path)
        # D5 changed these product files or the parent planning projection.
        historical_d5 = {"hass_configurator/vendor/ace/theme-monokai.js",
                         "hass_configurator/vendor/ace/theme-dracula.js",
                         "hass_configurator/vendor/ace/ext-themelist.js",
                         "hass_configurator/ace-bootstrap.js", "hass_configurator/dev.html",
                         "docs/ace-residual-rights-assessment.json"}
        if path not in historical_d5:
            require((root / path).read_bytes() == raw, "Live non-D5 source pin drift: " + path)
        data[path] = raw
    return data


def pngs(raw):
    return [(m, base64.b64decode(m[1], validate=True)) for m in PNG_LITERAL.finditer(raw)]


def texture_candidate(raw, digest=TEXTURE):
    images = pngs(raw)
    require(len(images) == 3, "Ambiance image census drift")
    hits = [(m, image) for m, image in images if sha(image) == digest]
    require(len(hits) == 1 and hits[0][0] is images[0][0], "Ambiance texture identity drift")
    match, image = hits[0]
    prefix = b'background-image: url(\\"'
    suffix = b'\\");'
    start, end = match.start() - len(prefix), match.end() + len(suffix)
    require(raw[start:match.start()] == prefix and raw[match.end():end] == suffix,
            "Ambiance CSS declaration boundary drift")
    candidate = raw[:start] + b"background-image: none;" + raw[end:]
    require([img for _, img in pngs(candidate)] == [img for _, img in images[1:]]
            and image not in candidate and match[1] not in candidate,
            "Ambiance remaining image closure drift")
    return candidate, {"original_sha256": sha(raw), "candidate_sha256": sha(candidate),
                       "original_bytes": len(raw), "candidate_bytes": len(candidate),
                       "removed_net_bytes": len(raw) - len(candidate),
                       "texture_sha256": sha(image), "texture_bytes": len(image),
                       "other_png_sha256": [sha(img) for _, img in images[1:]]}


def exide_candidate(raw, length=738):
    start_marker = b"this.getNextLineIndent=function("
    end_marker = b"this.createWorker=function("
    require(raw.count(start_marker) == raw.count(end_marker) == 1,
            "eXide span marker census drift")
    start = raw.index(start_marker)
    end = raw.index(end_marker)
    require(end > start and end - start == length and raw[start - 1:start] == b","
            and raw[end - 1:end] == b",", "eXide span boundary drift")
    span = raw[start:end]
    for name in METHODS:
        marker = b"this." + name + b"=function("
        require(raw.count(marker) == span.count(marker) == 1, "eXide assignment census drift")
    candidate = raw[:start] + raw[end:]
    require(span not in candidate and all(b"this." + name + b"=function(" not in candidate
                                          for name in METHODS)
            and candidate.count(end_marker) == 1, "eXide candidate closure drift")
    return candidate, span


def syntax_only(raw):
    # Parse candidate without writing or executing it. No browser behavior claim.
    result = subprocess.run(["node", "--check", "-"], input=raw,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    require(result.returncode == 0, "Candidate JavaScript syntax check failed")
    return "node-check-pass"


def check_decisions(register):
    require(register["status"] == "research-and-decision-proposal-only"
            and register["clearance"] == "not-granted" and register["merge"] == "hold"
            and register["runtime_change_authorized"] is False
            and register["outreach_authorized"] is False,
            "R5.9a authorization drift")
    rows = register["decisions"]
    require(len(rows) == 5 and {r["id"] for r in rows} ==
            {"ambiance-texture", "xquery-exide", "bcp47", "svg", "monokai"},
            "R5.9a decision coverage drift")
    require(all(r["maintainer_decision"] is None and r["implementation"] == "not-authorized"
                and r["clearance"] == "not-granted" and r["recommended"] in r["options"]
                for r in rows), "R5.9a decision authorization drift")


def dark_candidates(data, dev):
    # The retained Ace family is larger than the first-party theme selector.
    # Record both facts independently, and fail closed on unexpected drift.
    expected_selector = {"dracula": False, "one_dark": False,
                         "nord_dark": False, "tomorrow_night": True}
    alternatives = []
    for name, selectable in expected_selector.items():
        raw = data["hass_configurator/vendor/ace/theme-" + name + ".js"]
        module = ('"ace/theme/' + name + '"').encode()
        present = ('value="ace/theme/' + name + '"').encode() in dev
        require(b"isDark=!0" in raw and module in raw,
                "Dark fallback module drift: " + name)
        require(present == selectable, "Dark fallback selector drift: " + name)
        alternatives.append({"id": name, "sha256": sha(raw), "retained": True,
                             "selector_present": present, "clearance": "not-granted"})
    return alternatives


def research(register, data, original_ambiance):
    check_decisions(register)
    parent = json.loads(data["docs/ace-residual-rights-assessment.json"])
    require({r["id"] for r in parent["tasks"] if r["priority"] == "A"} ==
            {r["id"] for r in register["decisions"]} | set(register["remaining_A_tasks"]),
            "R5.9a parent priority coverage drift")
    ace = "hass_configurator/vendor/ace/"
    require(blob(original_ambiance) == register["live_pin_reconciliation"]["prior_source_pins"][ace + "theme-ambiance.js"],
            "Ambiance historical proposal blob drift")
    delivered_ambiance = data[ace + "theme-ambiance.js"]
    verify_delivered(delivered_ambiance)
    require(transform_ambiance(original_ambiance) == delivered_ambiance, "Ambiance live overlay drift")
    candidate, texture = texture_candidate(original_ambiance)
    texture["syntax"] = syntax_only(candidate)
    require(texture["texture_bytes"] == 17742, "Ambiance texture size drift")
    modes, spans = [], []
    for name in ("mode-xquery.js", "mode-jsoniq.js"):
        raw = data[ace + name]
        candidate, span = exide_candidate(raw)
        spans.append(span)
        modes.append({"file": name, "original_sha256": sha(raw),
                      "candidate_sha256": sha(candidate), "original_bytes": len(raw),
                      "candidate_bytes": len(candidate), "removed_bytes": len(span),
                      "span_sha256": sha(span), "syntax": syntax_only(candidate)})
    require(spans[0] == spans[1], "eXide shared span drift")
    worker = data[ace + "worker-html.js"]
    start = worker.index(b"defaultValidationOptions={")
    end = worker.index(b"},", start)
    defaults = re.findall(rb'"([^"]+)":!0', worker[start:end])
    rules = [b"html-lang-require", b"attr-lowercase", b"tagname-lowercase"]
    require(len(defaults) == 15 and not set(rules) & set(defaults)
            and all(worker.count(rule) >= 2 for rule in rules),
            "HTML worker registration/default scope drift")
    dev, boot = data["hass_configurator/dev.html"], data["hass_configurator/ace-bootstrap.js"]
    require(dev.count(b"ace/theme/monokai") == 2 and boot.count(b"ace/theme/monokai") == 1
            and b"ace/theme/chrome" in boot and b"hcAceResolveTheme" in dev,
            "Monokai application reference drift")
    alternatives = dark_candidates(data, dev)
    require(b"Monokai" in data[ace + "ext-themelist.js"], "Theme metadata witness drift")
    # Read actual application scope (same exclusions as R5.8c); record all
    # marker occurrences, do not infer renamed/encoded semantic absence.
    try:
        from .research_lodash_runtime import scan_package
    except ImportError:
        from research_lodash_runtime import scan_package
    files = scan_package(PACKAGE)
    span_hits, texture_hits, monokai_refs = [], [], []
    for row in files:
        name = row["file"]
        raw = (PACKAGE / name).read_bytes()
        if spans[0] in raw:
            span_hits.append({"file": name, "count": raw.count(spans[0])})
        if removed_hits(raw):
            texture_hits.append(name)
        markers = {x.decode(): raw.count(x) for x in
                   (b"ace/theme/monokai", b"ace-monokai", b"Monokai") if x in raw}
        if markers:
            monokai_refs.append({"file": name, "markers": markers})
    require(span_hits == [{"file": "vendor/ace/mode-jsoniq.js", "count": 1},
                          {"file": "vendor/ace/mode-xquery.js", "count": 1}],
            "eXide additional exact span carrier requires review")
    require(texture_hits == [],
            "Ambiance additional texture carrier requires review")
    return {"status": "historical-candidate-probes-and-delivered-D1-verification", "clearance": "not-granted",
            "runtime_change_authorized": False, "authorization_scope": "Historical R5.9a proposal snapshot from reviewed tree; D1 and D5 implemented separately under R5.9a.2 and R5.9a.5.4.",
            "application_files": len(files),
            "ambiance_historical_removal_candidate": texture,
            "ambiance_delivered_sha256": sha(delivered_ambiance), "exide": modes, "exide_exact_span_hits": span_hits,
            "ambiance_texture_hits": texture_hits, "html_worker_default_options":
            [x.decode() for x in defaults], "html_rule_marker_counts":
            {x.decode(): worker.count(x) for x in rules}, "monokai_references": monokai_refs,
            "historical_source_tree": "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c",
            "dark_candidates": alternatives, "dark_candidate_scope": "Historical pre-D5 reviewed tree; Monokai and Dracula now excluded.",
            "limitations": [
                "Historical removal candidates remain in memory; D1 delivered overlay independently checked. No behavior or license acceptance.",
                "Exact spans, image bytes, and literal references only; no arbitrary encoded/semantic proof.",
                "HTML worker inspected; no new BCP47 parser or SVG generator implemented.",
                "Other standard themes, candidate rights and four remaining A tasks still open."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--ace", type=Path, required=True)
    args = parser.parse_args()
    register = json.loads(REGISTER.read_text("utf-8"))
    report = research(register, read_pinned(register), historical_ambiance(args.ace))
    report["source_checkout"] = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("R5.9a bounded in-memory candidate probes:", report["status"])


if __name__ == "__main__":
    main()
