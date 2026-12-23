#!/usr/bin/env python3
"""Pinned R5.6c.4 source and role witnesses, not a legal conclusion."""
import ast
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "author2008": ("mojombo/mojombo.github.io", "79eb90d386ce1b66f8ec54fa4ac5099bd4f545dd", "css/syntax.css", "2774b7649263d005cb3f20fe10433b2b4a38331c"),
    "gollumFirst": ("gollum/gollum", "3ceae59524d01b9673079c2fba54d170893a00fd", "lib/gollum/frontend/public/css/syntax.css", "2774b7649263d005cb3f20fe10433b2b4a38331c"),
    "gollumLicensed": ("gollum/gollum", "eff6ee1323f8df74ed3cc4136673984df3ad2bbd", "lib/gollum/frontend/public/css/syntax.css", "2774b7649263d005cb3f20fe10433b2b4a38331c"),
    "license2010": ("gollum/gollum", "eff6ee1323f8df74ed3cc4136673984df3ad2bbd", "LICENSE", "54f55516adc9099ad9699e2ad6b1fbbca5759a11"),
    "smeagolInitial": ("rubyunworks/smeagol", "028da939b1c5699f806ce8280dc40150440c5631", "lib/smeagol/public/smeagol/pygment.css", "e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034"),
    "smeagolLicensed": ("rubyunworks/smeagol", "b1f51f0ebd164faac32d40a89c96b2a963ce3125", "lib/smeagol/public/smeagol/pygment.css", "e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034"),
    "smeagolDeclaration": ("rubyunworks/smeagol", "b1f51f0ebd164faac32d40a89c96b2a963ce3125", "README.md", "0f0527c3240757d8c81d0ed5a8275db95ca01f9b"),
    "gollum2012": ("gollum/gollum", "d817a4fdb6de156c937c1a449be15af9ead1915d", "lib/gollum/frontend/public/gollum/css/template.css", "398546f2fa9699e132590991cf26fb9c3cdcb248"),
    "license2012": ("gollum/gollum", "d817a4fdb6de156c937c1a449be15af9ead1915d", "LICENSE", "54f55516adc9099ad9699e2ad6b1fbbca5759a11"),
    "aceInitial": ("ajaxorg/ace", "426de684c4c1a75d65acb1d2fc4567c7e60ce86b", "lib/ace/theme/github.css", "5f1ab474126109aca81bbe4df17dbb84061b50ea"),
    "aceCurrent": ("ajaxorg/ace", "68d7fd1c0f5ac50cdb610bf06b86074eab3be652", "src/theme/github-css.js", "ecc574d0f45d3c2ed2c9317726a567e61bb72ca7"),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def value(text):
    text = re.sub(r"\s+", " ", text.strip())
    if re.fullmatch(r"#[a-fA-F0-9]{3}(?:[a-fA-F0-9]{3})?", text):
        text = text.lower()
        text = re.sub(r"#([0-9a-f])\1([0-9a-f])\2([0-9a-f])\3$", r"#\1\2\3", text)
    return {"teal": "#008080", "black": "#000", "white": "#fff"}.get(text, text)


def blocks(css, prefix):
    """Bounded flat-rule comparator. Preserve exact selector suffixes and URL bytes."""
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    result = {}
    for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        for part in selector.split(","):
            part = re.sub(r"\s+", " ", part.strip())
            if not (part == prefix or part.startswith(prefix + " ") or part.startswith(prefix + ".")):
                continue
            suffix = part[len(prefix):]
            require(suffix not in result, "duplicate selector: " + suffix)
            props = {}
            for item in re.split(r";(?![^()]*\))", body):
                if not item.strip():
                    continue
                key, raw = item.split(":", 1)
                key = key.strip()
                require(key not in props, "duplicate property: " + key)
                props[key] = value(raw)
            result[suffix] = props
    return result


# Semantic correspondences where supportable, and explicit analogues where not.
# The list covers every current syntax selector plus the root background.
# Parentheses/operator, built-in variants, class/function differences are
# analogues, not exact token identity or evidence of particular copying.
ROLES = (
    ("", "background", "", "root"),
    (" .ace_keyword", "font-weight", " .k", "keyword"),
    (" .ace_string", "color", " .s", "string"),
    (" .ace_constant.ace_numeric", "color", " .m", "number"),
    (" .ace_comment", "color", " .c", "comment"),
    (" .ace_comment", "font-style", " .c", "comment"),
    (" .ace_variable.ace_language", "color", " .nb", "builtin analogue"),
    (" .ace_constant.ace_buildin", "color", " .nb", "builtin analogue"),
    (" .ace_support.ace_function", "color", " .nf", "function analogue"),
    (" .ace_boolean", "font-weight", " .kc", "constant analogue"),
    (" .ace_constant.ace_language", "font-weight", " .kc", "constant analogue"),
    (" .ace_string.ace_regexp", "color", " .sr", "regex"),
    (" .ace_string.ace_regexp", "font-weight", " .sr", "regex"),
    (" .ace_variable.ace_class", "color", " .nc", "class analogue"),
    (" .ace_variable.ace_instance", "color", " .vi", "instance"),
    (" .ace_paren", "font-weight", " .o", "operator analogue"),
)
UI = {
    " .ace_gutter", " .ace_cursor", ".ace_focus .ace_marker-layer .ace_active-line",
    " .ace_marker-layer .ace_active-line", " .ace_marker-layer .ace_selection",
    ".ace_multiselect .ace_selection.ace_start", ".ace_nobold .ace_line > span",
    " .ace_marker-layer .ace_step", " .ace_marker-layer .ace_stack",
    " .ace_marker-layer .ace_bracket", " .ace_gutter-active-line",
    " .ace_marker-layer .ace_selected-word", " .ace_invisible", " .ace_print-margin",
    " .ace_indent-guide", " .ace_indent-guide-active",
}


def assess(raw, carrier, notice, excerpt):
    require(raw["author2008"] == raw["gollumFirst"] == raw["gollumLicensed"],
            "early CSS exact identity drift")
    require(raw["license2010"] == raw["license2012"] == notice,
            "early MIT notice identity drift")
    require(raw["smeagolInitial"] == raw["smeagolLicensed"], "Smeagol CSS identity drift")
    require(excerpt in raw["smeagolDeclaration"], "Smeagol declaration excerpt drift")
    base = blocks(raw["gollumLicensed"].decode(), ".highlight")
    smeagol = blocks(raw["smeagolInitial"].decode(), ".highlight")
    later = blocks(raw["gollum2012"].decode(), "#template .highlight")
    require(len(base) == len(smeagol) == 60 and base.keys() == smeagol.keys(),
            "historical selector coverage drift")
    diff = sorted(k for k in base if base[k] != smeagol[k])
    require(diff == [" .gu"] and base[" .gu"] == {"color": "#aaa"}
            and smeagol[" .gu"] == {"color": "#800080", "font-weight": "bold"},
            "historical distinct .gu drift")
    require(len(later) == 61 and all(later.get(k) == v for k, v in smeagol.items()),
            "2012 Gollum inherited rules drift")
    initial_css = raw["aceInitial"].decode()
    match = re.fullmatch(r"module\.exports = " + chr(96) + r"([\s\S]*)" + chr(96) + r";\s*",
                         raw["aceCurrent"].decode())
    require(match is not None, "Ace source wrapper drift")
    css = match.group(1)
    literal = re.search(r"n\.exports=('(?:\\.|[^'\\])*')\}\),ace\.define", carrier.decode())
    require(literal is not None and ast.literal_eval(literal.group(1)) == css,
            "delivered CSS identity drift")
    initial = blocks(initial_css, ".ace-github")
    current = blocks(css, ".ace-github")
    require(len(initial) == 18 and len(current) == 30, "Ace selector census drift")
    require(set(current) == {s for s, _, _, _ in ROLES} | UI
            and not ({s for s, _, _, _ in ROLES} & UI), "unclassified current selector")
    rows = []
    for selector, prop, source, role in ROLES:
        actual = current[selector][prop]
        earlier = base[source].get(prop)
        svalue = smeagol[source].get(prop)
        require(earlier == svalue, "Smeagol-specific mapped role")
        rows.append({"aceSelector": selector, "property": prop, "pygmentsSelector": source,
                     "role": role, "current": actual, "earlyMIT": earlier,
                     "smeagol": svalue, "match": actual == earlier})
    require(sum(row["match"] for row in rows) == 13, "role comparison drift")
    # Check exact distinct value within parsed declarations; no claim about
    # arbitrary equivalent colors or other historical source copies.
    for scope in (initial, current):
        require(not any(p in {"#808", "#800080", "purple", "rgb(128, 0, 128)"}
                        for props in scope.values() for p in props.values()),
                "Smeagol distinct color witness in Ace")
        require(not any("ace_heading" in k for k in scope), "heading witness requires review")
    return {"historical": {"originalRules": 60, "smeagolRules": 60, "equal": 59,
                           "difference": {"selector": ".highlight .gu", "earlyMIT": base[" .gu"],
                                          "smeagol": smeagol[" .gu"]},
                           "gollum2012Rules": 61, "smeagolRulesPresent": 60},
            "ace": {"initialSelectors": 18, "currentSelectors": 30, "mappedRoleOccurrences": 16,
                    "equalRoleOccurrences": 13, "roleRows": rows, "rootUnmappedProperty": "color",
                    "uiSelectors": sorted(UI), "distinctSmeagolRuleFound": False,
                    "deliveredGitBlob": blob(carrier)}}


def main():
    raw, evidence = {}, []
    for key, (repo, commit, file, pin) in PINS.items():
        url = f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(file)}"
        data = subprocess.check_output(["curl", "--fail", "--silent", "--show-error",
                                        "--location", "--retry", "2", "--max-time", "60", url])
        require(blob(data) == pin, "source pin drift: " + key)
        raw[key] = data
        evidence.append({"id": key, "url": url, "gitBlob": pin,
                         "sha256": hashlib.sha256(data).hexdigest()})
    carrier = (ROOT / "hass_configurator/vendor/ace/theme-github.js").read_bytes()
    notice = (ROOT / "hass_configurator/third_party/licenses/embedded/gollum-theme-mit.txt").read_bytes()
    excerpt = (ROOT / "hass_configurator/third_party/licenses/embedded/smeagol-theme-license-reference.txt").read_bytes()
    require(blob(carrier) == "b76a63993fd1f370f6f3db280623cc387e7db01a", "delivered pin drift")
    report = assess(raw, carrier, notice, excerpt)
    report.update({"sourceCheckout": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
                   "status": "research-only", "clearance": "not-granted", "witnesses": evidence,
                   "reply": "https://github.com/rubyunworks/smeagol/issues/55#issuecomment-7545196565",
                   "limitations": ["Bounded flat declarations and role analogues, not exact direct input or complete copyright mapping.",
                                   "No new grant, no license conclusion over entire Ace theme, no runtime or distribution change."]})
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
