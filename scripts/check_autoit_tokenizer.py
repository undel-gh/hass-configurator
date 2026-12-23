#!/usr/bin/env python3
"""Run the pinned upstream/delivered tokenizer differential in disposable scratch."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tarfile
import tempfile
import base64

try:
    from .ace_asset_overlay import AUTOIT_MODE, transform_autoit
    from .ace_worker_profile import ROOT, LOCK
except ImportError:
    from ace_asset_overlay import AUTOIT_MODE, transform_autoit
    from ace_worker_profile import ROOT, LOCK


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ace", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    lock = json.loads(LOCK.read_text("utf-8"))
    data = args.ace.read_bytes()
    if (sha(data) != lock["sha256"]
            or "sha512-" + base64.b64encode(hashlib.sha512(data).digest()).decode() != lock["npm_integrity"]):
        raise ValueError("Wrong pinned Ace archive")
    vendor = ROOT / "hass_configurator/vendor/ace"
    with tarfile.open(args.ace, "r:gz") as tar:
        name = "package/src-min-noconflict/" + AUTOIT_MODE
        matches = [m for m in tar.getmembers() if m.name == name]
        if len(matches) != 1 or not matches[0].isfile() or matches[0].size != 63994:
            raise ValueError("Unexpected AutoIt archive member")
        original = tar.extractfile(matches[0]).read()
    delivered = vendor / AUTOIT_MODE
    if transform_autoit(original) != delivered.read_bytes():
        raise ValueError("Delivered AutoIt overlay drift")
    ace = vendor / "ace.js"
    if sha(ace.read_bytes()) != lock["files_sha256"]["ace.js"]:
        raise ValueError("Unpinned Ace tokenizer")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="hc-autoit-tokenizer-") as directory:
        path = Path(directory) / "original.js"
        path.write_bytes(original)
        subprocess.run(["node", str(ROOT / "scripts/test_autoit_tokenizer.cjs"),
                        str(ace), str(path), str(delivered), str(args.output)],
                       check=True, timeout=60)


if __name__ == "__main__":
    main()
