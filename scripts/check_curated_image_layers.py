#!/usr/bin/env python3
"""Check disposable docker-save layers for excluded Ace files/identical bytes."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import tarfile

try:
    from .ace_worker_profile import LOCK, read_profile
    from .check_removed_icc import inspect_stream
except ImportError:
    from ace_worker_profile import LOCK, read_profile
    from check_removed_icc import inspect_stream


def inspect(path, excluded_hashes, archive_sha=None):
    hits = []
    count = 0
    profile_members = 0
    bounded_members = 0
    with tarfile.open(path, "r:") as outer:
        manifest = json.load(outer.extractfile("manifest.json"))
        if len(manifest) != 1:
            raise ValueError("Expected one disposable image")
        for index, name in enumerate(manifest[0]["Layers"]):
            with tarfile.open(fileobj=outer.extractfile(name), mode="r|*") as layer:
                for member in layer:
                    member_path = PurePosixPath(member.name)
                    if any(member_path.parts[-len(PurePosixPath(name).parts):] == PurePosixPath(name).parts
                           for name in excluded_hashes):
                        hits.append({"layer": index, "path": member.name, "reason": "excluded filename"})
                    if not member.isfile():
                        continue
                    profile_members += 1
                    # tar streaming members are read only once; hash the same
                    # stream while inspecting literal PNG/ICC payloads.
                    hasher = hashlib.sha256()
                    class HashingReader:
                        def read(self, size=-1):
                            data = raw.read(size)
                            hasher.update(data)
                            return data
                    raw = layer.extractfile(member)
                    reasons, bounded = inspect_stream(HashingReader(), member.size, archive_sha)
                    bounded_members += int(bounded)
                    for reason in reasons:
                        hits.append({"layer": index, "path": member.name, "reason": reason})
                    if member.name.endswith(".js"):
                        count += 1
                    if hasher.hexdigest() in excluded_hashes.values():
                        hits.append({"layer": index, "path": member.name, "reason": "excluded payload digest"})
    return {"layers": len(manifest[0]["Layers"]), "js_members_hashed": count,
            "regular_members_checked": profile_members,
            "large_members_bounded": bounded_members, "hits": hits,
            "limitations": ["Literal PNG data URIs, standalone PNG/ICC, exact old PHP rows/JS, AutoIt full strings/fragment fingerprints/JS exact Ambiance raw PNG/canonical contiguous base64 and original JS, and excluded theme carrier digests and bounded module/CSS markers, and exact upstream archive; not arbitrary nested archives or dynamic encodings.",
                            "Large members use bounded overlapping scans; oversized standalone PNGs are rejected."]}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image", type=Path)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    lock = json.loads(LOCK.read_text("utf-8"))
    profile = read_profile()
    excluded = {name: lock["files_sha256"][name]
                for name in profile["excluded"] + profile["excluded_themes"] + profile["excluded_snippets"]}
    report = inspect(args.image, excluded, lock["sha256"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if report["hits"]:
        raise ValueError("Excluded Ace or removed payload present in a distributable layer")
    print("Excluded Ace layer check passed:", report)


if __name__ == "__main__":
    main()
