#!/usr/bin/env python3
"""Verify bounded original TextMate SVN-root license and theme-tree witnesses.

No checkout, theme execution, resource import, or legal disposition. Git object
preimages reconstruct independently from recorded API fields, binding complete
immediate tree listings to their immutable commit identities. Raw file bytes
are separately pinned/fetched; this is not a full SVN repository reconstruction.
"""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import quote
from urllib.request import urlopen

try:
    from .audit_external_themes import compare_ordered_theme_scope_rows, input_rights_indicators
    from .audit_supply_chain import git_blob_sha1
except ImportError:
    from audit_external_themes import compare_ordered_theme_scope_rows, input_rights_indicators
    from audit_supply_chain import git_blob_sha1

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/ace-textmate-svn-authority.json"
NOTICE = ROOT / "hass_configurator/third_party/licenses/embedded/ace-tmthemes-reference.txt"
MIRROR = "lilyball/textmate-bundles"
OFFICIAL = "textmate/themes.tmbundle"
UUID = "dfb7d73b-c2ec-0310-8fea-fb051d288c6d"
INTRO = "2ceedafcf0d4884a6da5ed82f9928f061ea064c7"
FIX = "4446030e4815a6abda7152a72dabc028ff7e042f"
PIN = re.compile(r"[0-9a-f]{40}")
EXPECTED = {
    "pre_pastels": (1050, "51780919a6058b3c3bdb0facf049ca509582c7f7", None, None),
    "pre_license": (1278, "9e83339f76d0a9522b15c25abfca33eef6a6d5a4", None, None),
    "license_intro": (1279, "24f9916c478ba2534032005c91e662130908d2f6", None, INTRO),
    "theme_conversion": (1358, "22d77eaf89b35a61f3e48e8c65ea816fcaf57e12", "54c6aca1206e6b02a07d3259eabc683b0fafe33e", INTRO),
    "pastels_edit": (1363, "a13caf41925ecdf76dbc2c2982128d02ee5db67b", "2d56b38ff0676f8bbeab79ad794b72fcaa5c412c", INTRO),
    "twilight_first": (1546, "24342edf89b595a5bd6280b63a119c1875b11f01", "0abc270ac68f7c87414e90298f9248424e860995", INTRO),
    "license_fix": (1608, "e80aa7021d1c2ecfe8b992a116ec99ef88df1bc2", None, FIX),
    "cobalt_first": (4000, "1ef1d721d6463b7eec217346f56b7483dd29bc77", "1460c67affd930b7ee5d75346719eca10f38e304", FIX),
    "dawn_first": (4563, "5d016cc2b259059c4b1ce0231b1dcecb6d41d859", "2051f9e0de00ba461cd6f64cac770bc6eb86f9ad", FIX),
    "official_2007": (7505, "2d50fd07b0d9db37cb1af01629f82f5fb2504653", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b", FIX),
    "dawn_import": (9020, "133abc58306b38c6b816b4ff0151a923f667bca0", "2746dd84db7e3ba0d6a40000c42278854cb73460", FIX),
    "cobalt_import": (11567, "26577b3519f37546c393adeab8c0bb3322c18b84", "0635502e6a3c8ca63c05cb80cdcb372a9c1340ce", FIX),
}
PREDECESSOR = "Settings/PastelsOnDark.tmScopeSettings"
# Exact list of observations; require both publications where official commit exists.
WITNESSES = {
    "license_intro": ("LICENSE",), "license_fix": ("LICENSE",),
    "pre_pastels": (PREDECESSOR,),
    "theme_conversion": ("Themes/Pastels on Dark.plist", "Themes/Mac Classic.plist"),
    "pastels_edit": ("Themes/Pastels on Dark.plist",),
    "twilight_first": ("Themes/Twilight.plist",),
    "cobalt_first": ("Themes/Cobalt.tmTheme",),
    "dawn_first": ("Themes/Dawn.tmTheme", "Themes/Twilight.tmTheme"),
    "official_2007": ("Themes/Pastels on Dark.tmTheme", "Themes/Twilight.tmTheme",
                      "Themes/Mac Classic.tmTheme"),
    "dawn_import": ("Themes/Dawn.tmTheme",),
    "cobalt_import": ("Themes/Cobalt.tmTheme",),
}
ACE_IMPORTS = {
    ("official_2007", "Themes/Pastels on Dark.tmTheme"): "cba64d86be96864665b26e109603f021e1141e67",
    ("official_2007", "Themes/Twilight.tmTheme"): "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
    ("official_2007", "Themes/Mac Classic.tmTheme"): "cba64d86be96864665b26e109603f021e1141e67",
    ("dawn_import", "Themes/Dawn.tmTheme"): "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
    ("cobalt_import", "Themes/Cobalt.tmTheme"): "cba64d86be96864665b26e109603f021e1141e67",
}
RIGHTS_FILE = re.compile(r"^(?:licen[cs]e|copying|copyright|notice|legal)(?:[._-].*)?$", re.I)


def git_oid(kind, raw):
    return hashlib.sha1(kind.encode("ascii") + b" " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def verify_tree(oid, entries):
    if not PIN.fullmatch(oid) or not isinstance(entries, list) or not entries or len(entries) > 500:
        raise ValueError("Invalid snapshot tree")
    by_name = {}
    for entry in entries:
        name, mode, kind, sha = (entry[k] for k in ("path", "mode", "type", "sha"))
        if (set(entry) != {"path", "mode", "type", "sha"} or name in by_name
                or name in ("", ".", "..") or "/" in name or "\0" in name
                or not PIN.fullmatch(sha)
                or (mode, kind) not in {("040000", "tree"), ("100644", "blob"), ("100755", "blob"),
                                         ("120000", "blob"), ("160000", "commit")}):
            raise ValueError("Invalid tree entry")
        by_name[name] = entry
    ordered = sorted(entries, key=lambda e: (e["path"] + ("/" if e["type"] == "tree" else "")).encode())
    raw = b"".join((e["mode"].lstrip("0") + " " + e["path"]).encode() + b"\0"
                   + bytes.fromhex(e["sha"]) for e in ordered)
    if git_oid("tree", raw) != oid:
        raise ValueError("Tree object digest mismatch")
    return by_name


def verify_commit(c):
    if not PIN.fullmatch(c["sha"]) or not PIN.fullmatch(c["tree"]) or any(
            not PIN.fullmatch(p) for p in c["parents"]):
        raise ValueError("Invalid commit object identifiers")
    def actor(which):
        a = c[which]
        offset = c[which + "_offset"]
        if (not re.fullmatch(r"[+-][0-9]{4}", offset) or any(
                ch in a["name"] + a["email"] for ch in "\n\r\0<>")):
            raise ValueError("Invalid commit actor")
        epoch = int(datetime.fromisoformat(a["date"].replace("Z", "+00:00")).timestamp())
        return f"{which} {a['name']} <{a['email']}> {epoch} {offset}"
    if c["trailing_lf"] != 1 or "\0" in c["message"]:
        raise ValueError("Unexpected commit message framing")
    raw = ("\n".join(["tree " + c["tree"]] + ["parent " + p for p in c["parents"]]
                     + [actor("author"), actor("committer")]) + "\n\n" + c["message"] + "\n").encode()
    if git_oid("commit", raw) != c["sha"]:
        raise ValueError("Commit object digest mismatch")


def svn_revision(c):
    m = re.search(r"(?m)^git-svn-id: (?:http://macromates.com/svn/Bundles/trunk|"
                  r"http://svn.textmate.org/trunk)(?:/Themes)?@(\d+) " + UUID + r"$", c["message"])
    if not m:
        raise ValueError("Missing SVN revision/UUID witness")
    return int(m[1])


def graph(proof):
    if (proof["schema"] != 1 or proof["repository"] != MIRROR
            or proof["official_repository"] != OFFICIAL
            or set(proof["commits"]) != set(EXPECTED)
            or set(proof["official_commits"]) != {k for k, v in EXPECTED.items() if v[2]}
            or len(proof["trees"]) != 32):
        raise ValueError("Unexpected SVN proof scope")
    trees = {oid: verify_tree(oid, entries) for oid, entries in proof["trees"].items()}
    roots, crossed = {}, {}
    for label, (revision, mirror_id, official_id, license_id) in EXPECTED.items():
        c = proof["commits"][label]
        verify_commit(c)
        root = roots[label] = trees[c["tree"]]
        if c["sha"] != mirror_id or svn_revision(c) != revision:
            raise ValueError("SVN mirror revision mismatch")
        if (root.get("LICENSE") or {}).get("sha") != license_id:
            raise ValueError("Historical root license mismatch")
        if license_id and root["LICENSE"]["mode"] != "100644":
            raise ValueError("Historical license is not an ordinary file")
        if sorted(n for n in root if RIGHTS_FILE.fullmatch(n)) != (["LICENSE"] if license_id else []):
            raise ValueError("Unexpected root rights-file candidate")
        if official_id:
            o = proof["official_commits"][label]
            verify_commit(o)
            other = trees[o["tree"]]
            if (o["sha"] != official_id or svn_revision(o) != revision
                    or c["author"]["date"] != o["author"]["date"]
                    or root["Themes"] != other["Themes"] or root["Themes"]["type"] != "tree"):
                raise ValueError("Complete official Themes tree mismatch")
            oid = root["Themes"]["sha"]
            crossed[label] = {"svn_revision": revision, "mirror": c["sha"], "official": o["sha"],
                              "author_alias": c["author"]["name"], "author": o["author"]["name"],
                              "author_date": o["author"]["date"], "themes_tree": oid,
                              "themes_entries": len(trees[oid]), "root_license": license_id}
    if (proof["commits"]["license_intro"]["parents"] != [EXPECTED["pre_license"][1]]
            or {k: v for k, v in roots["license_intro"].items() if k != "LICENSE"} != roots["pre_license"]):
        raise ValueError("Root LICENSE introduction is not the sole tree delta")
    return trees, roots, crossed


def fetch_body(repo, commit, path):
    with urlopen(f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(path, safe='/')}", timeout=35) as response:
        return response.read(2 * 1024 * 1024 + 1)


def pinned_body(fetch, repo, commit, path, oid):
    data = fetch(repo, commit, path)
    if not 0 < len(data) <= 2 * 1024 * 1024 or git_blob_sha1(data) != oid:
        raise ValueError("SVN witness body mismatch: " + path)
    return data


def license_relation(early, later, notice):
    # The only change in r1608 is the grammar correction in the first line.
    if (early.count(b"falls under") != 1
            or early.replace(b"falls under", b"fall under") != later
            or later.count(b"files in this repository (located at http://macromates.com/svn/Bundles/)") != 1
            or later.replace(b"files in this repository (located at http://macromates.com/svn/Bundles/)",
                             b"files in this directory").split() != notice.split()):
        raise ValueError("SVN license chronology/text mismatch")
    return "one-word-correction-then-scope-wording-and-whitespace-only"


def lookup(trees, root, path):
    directory, name = path.split("/", 1) if "/" in path else ("", path)
    listed = trees[root[directory]["sha"]] if directory else root
    entry = listed[name]
    if entry["mode"] != "100644" or entry["type"] != "blob":
        raise ValueError("Historical witness is not an ordinary file")
    return entry["sha"], listed


def analyze(proof, fetch, notice):
    trees, roots, crossed = graph(proof)
    files = proof["file_witnesses"]
    expected = {(label, path) for label, paths in WITNESSES.items() for path in paths}
    if len(files) != len(expected) or {(f["label"], f["path"]) for f in files} != expected:
        raise ValueError("Incomplete file witness scope")
    bodies, observations = {}, []
    for f in files:
        label, path, oid = f["label"], f["path"], f["sha"]
        current, listing = lookup(trees, roots[label], path)
        if oid != current or f["official"] != (label in crossed):
            raise ValueError("File witness tree/scope drift")
        raw = pinned_body(fetch, MIRROR, EXPECTED[label][1], path, oid)
        bodies[label, path] = raw
        if f["official"] and pinned_body(fetch, OFFICIAL, EXPECTED[label][2], path, oid) != raw:
            raise ValueError("Official file witness differs")
        ace_id = ACE_IMPORTS.get((label, path))
        if ace_id:
            ace_path = "tool/tmthemes/" + PurePosixPath(path).name
            if (f.get("ace") != {"revision": ace_id, "path": ace_path}
                    or pinned_body(fetch, "ajaxorg/ace", ace_id, ace_path, oid) != raw):
                raise ValueError("Ace initial import differs")
        elif "ace" in f:
            raise ValueError("Unexpected Ace import witness")
        obs = {"label": label, "path": path, "git_blob": oid, "sha256": hashlib.sha256(raw).hexdigest(),
               "bytes": len(raw), "official_exact": f["official"], "ace_import_exact": bool(ace_id)}
        if path != "LICENSE":
            name = PurePosixPath(path).name
            indicators = input_rights_indicators(raw, name, listing)
            direct_rights = sorted(n for n in listing if RIGHTS_FILE.fullmatch(n))
            markers = indicators["rights_marker_hits"]
            # Cobalt explicitly identifies inherited Slate input; it is not a grant.
            expected_marker = path.endswith("/Cobalt.tmTheme")
            if (indicators["companion_candidates"] or direct_rights or bool(markers) != expected_marker
                    or (expected_marker and (len(markers) != 1 or "Based on" not in markers[0]["text"]))):
                raise ValueError("Historical theme exception/lineage marker drift")
            obs.update({"companion_candidates": indicators["companion_candidates"],
                        "adjacent_rights_files": direct_rights, "inline_markers": len(markers)})
        observations.append(obs)
    if git_blob_sha1(notice) != "08f1380f3a9bce3135253bc69f5861dec3dcae17":
        raise ValueError("Existing Ace directory notice blob drift")
    relation = license_relation(bodies["license_intro", "LICENSE"],
                                bodies["license_fix", "LICENSE"], notice)
    predecessor = bodies["pre_pastels", PREDECESSOR]
    old = git_blob_sha1(predecessor)
    for label in ("pre_license", "license_intro"):
        if lookup(trees, roots[label], PREDECESSOR)[0] != old:
            raise ValueError("Pre-license Pastels file differs at license transition")
    converted = bodies["theme_conversion", "Themes/Pastels on Dark.plist"]
    scope = b"\t\t\t<key>scope</key>\n\t\t\t<string>text, source</string>\n"
    if (predecessor.count(scope) != 1 or predecessor.replace(scope, b"") != converted
            or lookup(trees, roots["theme_conversion"], PREDECESSOR)[0] != git_blob_sha1(converted)):
        raise ValueError("Pastels predecessor conversion drift")
    author_edit = bodies["pastels_edit", "Themes/Pastels on Dark.plist"]
    comp = compare_ordered_theme_scope_rows(converted, author_edit)
    if (comp["earlier_rows"], comp["later_rows"], len(comp["common_rows"]),
            len(comp["equal_settings"])) != (32, 58, 30, 13):
        raise ValueError("Pastels post-license author contribution drift")
    return {"status": "historical-root-grant-evidence-not-release-clearance",
            "commits_verified": len(proof["commits"]) + len(proof["official_commits"]),
            "trees_verified": len(trees), "cross_published_trees": crossed,
            "license_introduction_sole_root_delta": True, "license_relation": relation,
            "pastels_preexisting_file_same_at_grant": True, "pastels_conversion_only_scope_removal": True,
            "post_grant_author_edit": [32, 58, 30, 13],
            "files": observations, "ace_imports_exact": sum(x["ace_import_exact"] for x in observations),
            "limitations": ["Git-SVN mirror and official subtree imports, not original SVN server or signed commits.",
                            "Bounded inline/adjacent exception scan, not third-party source authority or legal signoff.",
                            "No inference of rights over independent Ace CSS, graphics, or other bundles."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    proof = json.loads(REGISTER.read_text("utf-8"))
    report = analyze(proof, fetch_body, NOTICE.read_bytes())
    report["source_checkout"] = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
