"""Replay historical WHATWG/BCD vocabulary witnesses, not a runtime patch."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen

try:
    from .research_htmlhint_rules import (
        ROOT, PACKAGE, OLD_BCD, MISSING, require, source, vocabulary, git_blob_sha1,
    )
except ImportError:
    from research_htmlhint_rules import (
        ROOT, PACKAGE, OLD_BCD, MISSING, require, source, vocabulary, git_blob_sha1,
    )

WHATWG = {
    "2021": ("c51fdd0eb76a60c2b9706a7017b4307b47b7bab6", "76f5806c1cd438982f59b215c944eb29b6bcc004"),
    "2025": ("41a3b796e70c116f69a12ef948c8b8be2f7c2ddd", "2a9abc4157c04c82fbdf39a77952c0c0fc8be448"),
}
WHATWG_LICENSE = "f2dcda46deccefd245749202a88a7837e35c6daa"
SOURCE_LIMIT = 8 * 1024 * 1024
CONDITIONAL = "d5bbcb33b327305fa1a0aafe6c950df481cba26a"
CC0_BLOB = "670154e3538863b2d9891fd5483160fbdfc89164"
EXTRA_BCD = {"externalResourcesRequired", "requiredFeatures"}
EXTRA_WHATWG = {"keySplines", "keyTimes", "pathLength", "repeatDur", "tableValues"}
SMIL = {"allowReorder", "autoReverse"}
NONCANONICAL = {"clipPath", "onBlur", "onChange", "onClick", "onFocus", "onKeyUp", "onLoad"}
# Transcriptions of document-specific historical tables, not fetched Git pins.
HTML4_EMPTY = set("area base basefont br col frame hr img input isindex link meta param".split())
HTML_2011_VOID = set("area base br col command embed hr img input keygen link meta param source track wbr".split())


def bounded_section(text, start, end):
    require(text.count(start) == 1, "Missing or duplicate section anchor")
    pos = text.index(start)
    stop = text.find(end, pos + len(start))
    require(stop != -1, "Missing section terminator")
    return text[pos:stop]


def unique(values, name):
    require(bool(values) and len(values) == len(set(values)), "Empty or duplicate " + name)
    return values


def obsolete_names(text):
    section = bounded_section(text, "Elements in the following list are entirely obsolete", "</dl>")
    rows = re.findall(r"<dt[^>]*>(?:<dfn[^>]*>)?<code>([a-z]+)</code>(?:</dfn>)?</dt>", section)
    require(len(rows) == len(re.findall(r"<dt(?:\s|>)", section)), "Obsolete row boundary drift")
    return unique(rows, "obsolete names")


def void_names(text):
    section = bounded_section(text, "<dt><dfn>Void elements</dfn></dt>", "</dd>")
    return unique(re.findall(r"<code>([a-z]+)</code>", section), "void names")


def svg_case_names(text):
    section = bounded_section(text, "<dfn>adjust SVG attributes</dfn>", "</table>")
    pairs = re.findall(r'<tr>\s*<td>\s*<code data-x="">([a-z]+)</code>\s*'
                       r'<td>\s*<code data-x="">([A-Za-z]+)</code>', section)
    require(len(pairs) + 1 == len(re.findall(r"<tr(?:\s|>)", section)), "SVG table row boundary drift")
    require(all(a == b.lower() and a != b for a, b in pairs), "SVG case mapping drift")
    unique([a for a, _ in pairs], "SVG lowercase keys")
    return unique([b for _, b in pairs], "SVG case names")


def large_source(revision, blob):
    # The two verified Git source blobs exceed the workspace helper's 2 MiB limit.
    # No arbitrary URL input or HTML evaluation; verify bytes before decoding.
    require((revision, blob) in WHATWG.values(), "Unregistered large source")
    url = "https://raw.githubusercontent.com/whatwg/html/" + revision + "/source"
    with urlopen(url, timeout=60) as response:
        raw = response.read(SOURCE_LIMIT + 1)
    require(len(raw) <= SOURCE_LIMIT and git_blob_sha1(raw) == blob, "WHATWG source blob drift")
    return raw


def compare_obsolete(old, new, retained):
    require(len(old) == len(retained) == 28 and old == retained, "Historical obsolete order drift")
    require(len(new) == 29 and new.count("param") == 1
            and [n for n in new if n != "param"] == retained, "Later obsolete order drift")


def partition_svg(retained, bcd_current, bcd_old, conditional, whatwg):
    names = set(unique(retained, "retained SVG names"))
    bcd = set(bcd_current) | set(bcd_old) | set(conditional)
    table = set(whatwg)
    require(len(names) == 71 and len(set(bcd_current)) == 50 and len(set(bcd_old)) == 5
            and set(conditional) == EXTRA_BCD and len(bcd) == 57 and bcd <= names,
            "BCD vocabulary coverage drift")
    require(len(table) == 58 and table <= names and table - bcd == EXTRA_WHATWG,
            "WHATWG SVG vocabulary coverage drift")
    require(len(bcd | table) == 62 and names - (bcd | table) == SMIL | NONCANONICAL,
            "Residual SVG partition drift")
    return {"bcd_names": sorted(bcd), "whatwg_case_names": whatwg,
            "whatwg_additional": sorted(table - bcd), "combined": sorted(bcd | table),
            "smil_only_candidates": sorted(SMIL), "noncanonical_markup_exceptions": sorted(NONCANONICAL),
            "classification": "source-candidates-and-policy-exceptions-not-license-clearance"}


def compare_void(older, newer, pair, selfclose, no_selfclose):
    require(len(older) == 14 and len(newer) == 13 and set(older) - set(newer) == {"param"}
            and set(newer) <= set(older), "WHATWG void transition drift")
    require(len(HTML4_EMPTY) == 13 and len(HTML_2011_VOID) == 16 and len(pair) == 19
            and set(pair) == HTML4_EMPTY | HTML_2011_VOID, "Historical EMPTY/void union drift")
    require(len(selfclose) == 20 and selfclose == no_selfclose and set(selfclose) == set(pair) | {"bgsound"},
            "Self-closing policy drift")
    return {"html4_empty_transcription": sorted(HTML4_EMPTY),
            "html_2011_void_transcription": sorted(HTML_2011_VOID),
            "whatwg_2021_void": older, "whatwg_2025_void": newer,
            "pair_extra_vs_2025": sorted(set(pair) - set(newer)),
            "selfclose_extra_vs_2025": sorted(set(selfclose) - set(newer)),
            "behavior_change_authorized": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lineage", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    checkout = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    prior = json.loads(args.lineage.read_text("utf-8"))
    require(prior["source_checkout"] == checkout and prior["status"] == "bounded-rule-vocabulary-replay"
            and prior["clearance"] == "not-granted" and prior["runtime_remediation"] == "not-authorized",
            "Wrong HTMLHint lineage checkpoint")
    vocab = prior["vocabulary"]
    shipped = (PACKAGE / "vendor/ace/worker-html.js").read_bytes()
    require(git_blob_sha1(shipped) == "63e2c21f5fbe7987bae23da5abacb78bf9f4131b",
            "Retained carrier drift")
    text = shipped.decode("utf-8")
    for name in ("tag-no-obsolete", "attr-lowercase"):
        require(text.count(json.dumps(vocab[name], separators=(",", ":"))) == 1,
                "Delivered ordered vocabulary drift: " + name)
    pins = {}
    snapshots = {}
    for year, (revision, blob) in WHATWG.items():
        raw = large_source(revision, blob)
        license_raw = source("whatwg/html", revision, "LICENSE", WHATWG_LICENSE)
        require(b"such portions in the source code are licensed under the BSD 3-Clause License instead." in license_raw
                and b"Copyright" in license_raw, "WHATWG scoped grant drift")
        pins[year] = {"revision": revision, "source_blob": blob, "source_sha256": hashlib.sha256(raw).hexdigest(),
                      "license_blob": WHATWG_LICENSE, "license_sha256": hashlib.sha256(license_raw).hexdigest()}
        snapshots[year] = raw.decode("utf-8")
    old, new = snapshots["2021"], snapshots["2025"]
    obsolete_old, obsolete_new = obsolete_names(old), obsolete_names(new)
    compare_obsolete(obsolete_old, obsolete_new, vocab["tag-no-obsolete"])
    conditional = json.loads(source("mdn/browser-compat-data", OLD_BCD,
        "svg/attributes/conditional_processing.json", CONDITIONAL))["svg"]["attributes"]["conditional_processing"]
    require(all("__compat" in conditional[k] for k in EXTRA_BCD), "BCD feature scope drift")
    grant = source("mdn/browser-compat-data", OLD_BCD, "LICENSE", CC0_BLOB)
    require(grant == (PACKAGE / "third_party/licenses/embedded/mdn-data-bcd-cc0.txt").read_bytes(),
            "Historical BCD grant drift")
    bcd = prior["bcd"]
    require(bcd["historical_revision"] == OLD_BCD and sorted(bcd["missing"]) == sorted(MISSING),
            "Prior BCD residual drift")
    svg = partition_svg(vocab["attr-lowercase"], bcd["attributes"], bcd["recovered"],
                        EXTRA_BCD, svg_case_names(old))
    require(set(bcd["remaining"]) == EXTRA_BCD | EXTRA_WHATWG | SMIL | NONCANONICAL,
            "Historical residual census drift")
    historical_pair = source("htmlhint/HTMLHint", "591f103a065336a2a5d561562c6965cf16f97bcb",
                             "src/rules/tag-pair.js", "060e941b94c30bf432cbed1faff8d95678b55bb2").decode("utf-8")
    require(vocabulary(historical_pair, None) == vocab["tag-pair"], "Historical tag-pair order drift")
    void = compare_void(void_names(old), void_names(new), vocab["tag-pair"],
                        vocab["tag-self-close"], vocab["empty-tag-not-self-closed"])
    output = {"source_checkout": checkout, "status": "bounded-standards-vocabulary-replay",
              "clearance": "not-granted", "runtime_remediation": "not-authorized",
              "whatwg_pins": pins, "obsolete": {"2021": obsolete_old, "2025": obsolete_new,
              "2025_only": ["param"], "candidate_license": "BSD-3-Clause", "assignment": "review-open"},
              "svg": svg, "void": void,
              "limitations": ["W3C table transcriptions are documented research inputs, not exact archive replay",
                              "No direct HTMLHint import path or general upstream rights clearance",
                              "No independent generator or runtime patch authorized"]}
    args.output.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
