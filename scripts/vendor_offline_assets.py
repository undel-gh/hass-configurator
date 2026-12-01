#!/usr/bin/env python3
"""Vendor immutable npm archives for offline HASS Configurator assets.

This is a BUILD-TIME command (network is external to this script). Runtime
must never download assets. Usage:
  python scripts/vendor_offline_assets.py --ace /tmp/ace-builds-1.45.2.tgz \
      --materialize /tmp/materialize-css-0.100.2.tgz \
      --mdi /tmp/mdi-font-3.4.93.tgz
The source artifacts must be downloaded only by an authenticated package manager
and must match the checked-in integrity metadata after the first generation.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import tarfile
from urllib.parse import urlsplit

try:
    from .ace_worker_profile import read_profile, selected_family, delivered_family, verify_vendor_tree
    from .ace_asset_overlay import apply_overlay
except ImportError:
    from ace_worker_profile import read_profile, selected_family, delivered_family, verify_vendor_tree
    from ace_asset_overlay import apply_overlay

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "hass_configurator" / "vendor"
ACE_LOCK = json.loads((ROOT / "docs/ace-builds-1.45.2-lock.json").read_text("utf8"))
SOURCES = {
    "ace": ("ace-builds", "1.45.2", "package/src-min-noconflict/"),
    "materialize": ("materialize-css", "0.100.2", "package/dist/css/"),
    "mdi": ("@mdi/font", "3.4.93", "package/css/"),
}
CSS_NAMES = {
    "materialize": "materialize.min.css",
    "mdi": "materialdesignicons.min.css",
}
URL_PATTERN = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def member_bytes(archive, path):
    try:
        member = archive.getmember(path)
    except KeyError as exc:
        raise RuntimeError("Missing upstream resource: " + path) from exc
    if not member.isfile() or member.issym() or member.islnk():
        raise RuntimeError("Unexpected symlink/nonfile in npm archive: " + path)
    return archive.extractfile(member).read()


def safe_path(name):
    parts = PurePosixPath(name).parts
    if not parts or any(x in ("", ".", "..") for x in parts):
        raise RuntimeError("Unsafe vendored relative resource path: " + name)
    return name


def referenced_css_paths(css, archive_name):
    """Return paths used by CSS relative to its original directory."""
    result = []
    for _, raw in URL_PATTERN.findall(css):
        url = raw.strip()
        if url.startswith(("data:", "#")):
            continue
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or url.startswith("//"):
            raise RuntimeError("Automatic external CSS fetch in %s: %s" %
                               (archive_name, url))
        if not parsed.path:
            continue
        base = PurePosixPath(archive_name).parent
        parts = []
        for part in (base / parsed.path).parts:
            if part in ("", "."):
                continue
            if part == "..":
                if not parts:
                    raise RuntimeError("CSS escapes package root: " + url)
                parts.pop()
            else:
                parts.append(part)
        resolved = "/".join(parts)
        safe_path(resolved)
        result.append(resolved)
    return sorted(set(result))


def archive_index(archive):
    return {m.name for m in archive.getmembers() if m.isfile()}


def add_file(output_map, relative_path, data):
    safe_path(relative_path)
    if relative_path in output_map and output_map[relative_path] != data:
        raise RuntimeError("Duplicate resource with different bytes: " + relative_path)
    output_map[relative_path] = data


def package_license(archive, name, output_map):
    choices = [
        "package/LICENSE", "package/LICENSE.md", "package/LICENSE.txt",
        "package/license", "package/license.md", "package/license.txt",
        "package/License", "package/License.md",
    ]
    found = next((x for x in choices if x in archive_index(archive)), None)
    if found is None:
        raise RuntimeError("Missing license in upstream package " + name)
    add_file(output_map, "licenses/" + name + ".txt", member_bytes(archive, found))
    return found


def build(archives, integrity_values, verify_only=False):
    resources = {}
    provenance = {}
    profile = read_profile()
    selected = selected_family(profile, ACE_LOCK)
    delivered = delivered_family(profile, ACE_LOCK)
    for alias, (package, version, archive_prefix) in SOURCES.items():
        filename = archives[alias]
        tarbytes = filename.read_bytes()
        sri = "sha512-" + base64.b64encode(hashlib.sha512(tarbytes).digest()).decode()
        if integrity_values.get(alias) and integrity_values[alias] != sri:
            raise RuntimeError("%s npm SRI mismatch" % package)
        if alias == "ace":
            if sri != ACE_LOCK["npm_integrity"] or digest(tarbytes) != ACE_LOCK["sha256"]:
                raise RuntimeError("Ace archive doesn't match pinned artifact")
        with tarfile.open(filename, "r:gz") as archive:
            index = archive_index(archive)
            if alias == "ace":
                for rel, expected in ACE_LOCK["files_sha256"].items():
                    raw = member_bytes(archive, archive_prefix + rel)
                    if digest(raw) != expected:
                        raise RuntimeError("Ace file hash mismatch: " + rel)
                    if rel in selected:
                        output = apply_overlay(rel, raw)
                        if digest(output) != delivered[rel]:
                            raise RuntimeError("Ace delivered file hash mismatch: " + rel)
                        add_file(resources, "ace/" + rel, output)
                if any(x.startswith(archive_prefix) and x[len(archive_prefix):]
                       not in ACE_LOCK["files_sha256"] for x in index):
                    raise RuntimeError("Untracked Ace file in upstream archive")
            else:
                css_path = archive_prefix + CSS_NAMES[alias]
                css = member_bytes(archive, css_path)
                # Reuse package-relative paths so CSS url(../fonts/...) still works.
                css_rel = "css/" + CSS_NAMES[alias]
                add_file(resources, alias + "/" + css_rel, css)
                for dep in referenced_css_paths(css.decode("utf8"), css_rel):
                    tarpath = "package/" + dep
                    if alias == "materialize" and archive_prefix.startswith("package/dist/"):
                        tarpath = "package/dist/" + dep
                    if tarpath not in index:
                        raise RuntimeError("%s CSS reference unavailable: %s" %
                                           (package, tarpath))
                    add_file(resources, alias + "/" + dep, member_bytes(archive, tarpath))
            license_file = package_license(archive, alias, resources)
            if alias == "ace" and digest(resources["licenses/ace.txt"]) != ACE_LOCK["license_sha256"]:
                raise RuntimeError("Ace license differs from pinned artifact")
        provenance[alias] = {
            "package": package, "version": version,
            "tarball": "https://registry.npmjs.org/" +
                       (package.replace("@", "%40").replace("/", "%2F")) +
                       "/-/" + package.split("/")[-1] + "-" + version + ".tgz",
            "sha256": digest(tarbytes),
            "npm_integrity": sri,
            "license_path_in_archive": license_file,
        }
    # All URLs are deliberately relative to the package root.
    # Fail on external or absolute CSS imports and unlisted transitive assets.
    keys = sorted(resources)
    manifest = {
        "schema": 1,
        "provenance": provenance,
        "resources": {"vendor/" + k: digest(resources[k]) for k in keys},
    }
    existing_path = OUTPUT / "manifest.json"
    if existing_path.exists():
        existing = json.loads(existing_path.read_text(encoding="utf8"))
        # The archive metadata is pinned. Updating a dependency must be an
        # explicit source/manifest review, never an accidental npm refresh.
        if existing["provenance"] != manifest["provenance"]:
            raise RuntimeError("Pinned upstream npm provenance has changed; "
                               "review and update the lock explicitly")
    if verify_only:
        if not existing_path.exists() or existing != manifest:
            raise RuntimeError("Committed vendor manifest does not match exact npm archives")
        for name, data in resources.items():
            target = OUTPUT / name
            if not target.is_file() or target.read_bytes() != data:
                raise RuntimeError("Committed vendor resource differs from verified delivered bytes: " + name)
        verify_vendor_tree(OUTPUT.parent, manifest["resources"])
        print("Verified all %d vendored files against pinned upstream archives and approved overlay." %
              len(resources))
        return manifest
    # Reject stale extras instead of silently leaving or deleting arbitrary files.
    if existing_path.exists():
        verify_vendor_tree(OUTPUT.parent, manifest["resources"])
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, data in resources.items():
        dest = OUTPUT / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    existing_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf8")
    print("Vendored %s resources: Ace=%d; other=%d" %
          (len(resources), len(selected),
           len(resources) - len(selected)))
    print("Provenance:", json.dumps(provenance, indent=2))
    return manifest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ace", type=Path, required=True)
    ap.add_argument("--materialize", type=Path, required=True)
    ap.add_argument("--mdi", type=Path, required=True)
    ap.add_argument("--sri-file", type=Path,
                    help="JSON mapping aliases to immutable npm integrity values")
    ap.add_argument("--verify-only", action="store_true",
                    help="Do not modify tree; compare every source archive byte to committed assets")
    opts = ap.parse_args()
    sri = {}
    if opts.sri_file:
        sri = json.loads(opts.sri_file.read_text("utf8"))
    build({k: getattr(opts, k) for k in SOURCES}, sri,
          verify_only=opts.verify_only)


if __name__ == "__main__":
    main()
