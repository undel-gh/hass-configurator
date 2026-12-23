#!/usr/bin/env python3
"""Verify the bounded R5.9 residual-rights planning register against its source pins."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-residual-rights-assessment.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git_blob(raw):
    return hashlib.sha1(("blob %d\0" % len(raw)).encode() + raw).hexdigest()


def read_sources(register, root=ROOT):
    sources = {}
    for key, pin in register["source_pins"].items():
        raw = (root / pin["path"]).read_bytes()
        require(git_blob(raw) == pin["git_blob"], "R5.9 source pin drift: " + key)
        sources[key] = json.loads(raw)
    return sources


def verify(register, source):
    require(register["schema"] == 1 and register["clearance"] == "not-granted"
            and register["merge"] == "hold" and register["outreach_authorized"] is False
            and register["runtime_change_authorized"] is False, "R5.9 authorization boundary drift")
    catalogs = register["catalogs"]
    expected = {
        "themes": {r["theme"] for r in source["themes"]["rows"]},
        "snippets": {r["snippet"] for r in source["snippets"]["rows"]},
        "grammars": {r["id"] for r in source["grammars"]["rows"]},
        "workers": {r["file"] for r in source["workers"]["workers"]} | set(source["workers"]["excluded_workers"]),
        "htmlhint": set(source["htmlhint"]["all_rules"]),
        "embedded": {r["id"] for r in source["embedded"]["components"]},
        "parents": {r["id"] for r in source["parents"]["components"]},
        "python": set(source["parents"]["python_licenses"]),
    }
    require(set(catalogs) == set(expected), "R5.9 catalog category drift")
    require(register["counts"] == {k: len(v) for k, v in expected.items()}, "R5.9 count drift")
    tasks = {t["id"]: t for t in register["tasks"]}
    require(len(tasks) == len(register["tasks"]) and all(
        t["decision"] == "pending-maintainer" and t["clearance"] == "not-granted"
        and t["outreach_authorized"] is False and t["runtime_change_authorized"] is False
        and t["priority"] in {"A", "B", "C"} and all(t[k] for k in (
            "route", "functional_value", "gap", "proposal", "acceptance", "source"))
        for t in tasks.values()), "R5.9 task authorization or completeness drift")
    require(register["task_counts"] == {p: sum(t["priority"] == p for t in tasks.values())
                                        for p in ("A", "B", "C")}, "R5.9 priority count drift")
    used = set()
    for name, rows in catalogs.items():
        ids = {r["id"] for r in rows}
        require(len(ids) == len(rows) and ids == expected[name], "R5.9 catalog coverage drift: " + name)
        for row in rows:
            refs = row.get("tasks", [row.get("task")]) + row.get("related_tasks", [])
            require(bool(refs) and set(refs) <= set(tasks), "R5.9 unknown task reference")
            used.update(refs)
            if row.get("distribution") == "excluded":
                require(row["task"] == "historical-exclusions", "R5.9 excluded component restoration")
    require(used == set(tasks), "R5.9 unreferenced task")
    for kind, field in (("themes", "theme"), ("snippets", "snippet")):
        current = {r[field]: r for r in source[kind]["rows"]}
        require(all(r["distribution"] == current[r["id"]]["distribution"] for r in catalogs[kind]),
                "R5.9 distribution drift: " + kind)
    require({r["theme"]: r["distribution"] for r in source["themes"]["rows"]} ==
            {r["theme"]: r["distribution"] for r in source["theme_dispositions"]["rows"]},
            "R5.9 theme source registers disagree")
    require({r["id"] for r in catalogs["workers"] if r["distribution"] == "excluded"} ==
            set(source["workers"]["excluded_workers"]), "R5.9 worker exclusion drift")
    require({r["id"] for r in catalogs["htmlhint"] if r["focused"]} ==
            set(source["htmlhint"]["reviewed_rules"]), "R5.9 HTMLHint focused scope drift")
    live = {r["id"]: (r["kind"], r["status"]) for r in source["embedded"]["components"]}
    require(all((r["kind"], r["status"]) == live[r["id"]] for r in catalogs["embedded"]),
            "R5.9 embedded identity/status drift")
    contacts = {r["id"]: r for r in source["themes"]["contacts"]}
    actual = register["theme_contact_register"]
    require(len(actual) == len(contacts) and {r["id"] for r in actual} == set(contacts),
            "R5.9 contact coverage drift")
    require(all(r["authorization"] == "not-authorized-by-R5.9"
                and r["source_status"] == contacts[r["id"]]["status"]
                and r["route"] == contacts[r["id"]]["route"]
                and r["question"] == contacts[r["id"]]["question"] for r in actual),
            "R5.9 historical contact or authorization drift")
    require(all(set(r["contact_ids"]) <= set(contacts) for r in catalogs["themes"]),
            "R5.9 unknown theme contact")
    return register["counts"]


def main():
    register = json.loads(REGISTER.read_text("utf-8"))
    counts = verify(register, read_sources(register))
    print("R5.9 bounded planning register verified:", counts)


if __name__ == "__main__":
    main()
