#!/usr/bin/env python3
"""Validate that wheel/sdist contain the exact committed offline assets."""
import hashlib
from email.parser import BytesParser
import json
from pathlib import Path
import sys
import tarfile
import zipfile

from hass_configurator.http_routing import PACKAGE_ASSETS
from hass_configurator._version import VERSION

try:
    from .check_removed_icc import inspect_stream
except ImportError:
    from check_removed_icc import inspect_stream

try:
    from .dark_theme_overlay import EXCLUDED
except ImportError:
    from dark_theme_overlay import EXCLUDED

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "hass_configurator/vendor/manifest.json").read_text("utf8"))
PACKAGE = ROOT / "hass_configurator"
ACE_ARCHIVE_SHA = MANIFEST["provenance"]["ace"]["sha256"]
NOTICE_FILES = {p.relative_to(PACKAGE).as_posix() for p in
                (PACKAGE / "third_party").rglob("*") if p.is_file()}


def verify_removed_icc(stream, size, name, label):
    # The sdist includes the unchanged historical comparator unit-test fixture,
    # whose synthetic malformed/duplicate CSS selectors are not a shipped theme.
    # Exempt only its exact bytes and path from the selector-marker finding.
    # Exact carrier and all other payload gates remain active.
    if label == "sdist" and name.split("/", 1)[-1] == "tests/test_dracula_monokai_lineage.py":
        import io
        raw = stream.read()
        if len(raw) != size:
            raise ValueError("Truncated historical unit-test witness")
        hits, _ = inspect_stream(io.BytesIO(raw), size, ACE_ARCHIVE_SHA)
        if hashlib.sha256(raw).hexdigest() == "ffc5da57d6d3147c53744c02f98e73a32f568cbda80b85b53d7e1904ee35fe84":
            hits = [hit for hit in hits if hit != "excluded theme definition: dracula"]
    else:
        hits, _ = inspect_stream(stream, size, ACE_ARCHIVE_SHA)
    if Path(name).name in EXCLUDED:
        hits.append("excluded theme filename")
    if hits:
        raise RuntimeError("%s contains removed payload evidence: %s (%s)" %
                           (label, name, ", ".join(hits)))


def verify(files, label):
    required = dict(MANIFEST["resources"])
    # Bundle integrity is not complete if the six application-owned static
    # resources are missing, even when the third-party vendor tree is intact.
    # dev.html is the primary first-party UI entrypoint. It is not a
    # fingerprinted /assets/ route, but MUST be byte-exact in both archives.
    first_party = set(PACKAGE_ASSETS) | {"dev.html"}
    for name in first_party | NOTICE_FILES:
        required[name] = hashlib.sha256(
            (ROOT / "hass_configurator" / name).read_bytes()).hexdigest()
    missing = []
    different = []
    for name, expected in required.items():
        archive_path = "hass_configurator/" + name
        if archive_path not in files:
            missing.append(archive_path)
        elif hashlib.sha256(files[archive_path]).hexdigest() != expected:
            different.append(archive_path)
    if missing or different:
        raise RuntimeError("%s incomplete/corrupted packaged resources: missing=%s changed=%s" %
                           (label, missing[:5], different[:5]))
    vendor_paths = {name for name in files if name.startswith("hass_configurator/vendor/")}
    expected_vendor = {"hass_configurator/" + name for name in MANIFEST["resources"]} | {
        "hass_configurator/vendor/manifest.json"}
    if vendor_paths != expected_vendor:
        raise RuntimeError("%s unexpected packaged vendor inventory" % label)
    version_file = "hass_configurator/_version.py"
    if files.get(version_file) != (ROOT / version_file).read_bytes():
        raise RuntimeError("%s missing or stale shared runtime version file" % label)
    extra_manifest = files.get("hass_configurator/vendor/manifest.json")
    if extra_manifest is None:
        raise RuntimeError("%s missing the vendor integrity manifest" % label)
    if extra_manifest != (PACKAGE / "vendor/manifest.json").read_bytes():
        raise RuntimeError("%s embedded manifest differs from source" % label)
    if {name for name in files if name.startswith("hass_configurator/third_party/")} != {
            "hass_configurator/" + name for name in NOTICE_FILES}:
        raise RuntimeError("%s unexpected third-party notice inventory" % label)
    print("%s: %d vendor resources, %d first-party resources (including dev.html) and manifest validated" %
          (label, len(MANIFEST["resources"]), len(first_party)))



def assert_metadata(payload, label):
    metadata = BytesParser().parsebytes(payload)
    # A same-named public PyPI package must not masquerade as this fork.
    homepage = metadata.get("Home-page", "")
    if homepage != "https://github.com/undel-gh/hass-configurator":
        raise RuntimeError("%s distribution metadata points outside the fork: %s" %
                           (label, homepage))
    if metadata.get("Version") != VERSION or metadata.get("Name", "").lower().replace("_", "-") != "hass-configurator":
        raise RuntimeError("%s wrong distribution metadata: %s/%s; expected hass-configurator/%s" %
                           (label, metadata.get("Name"), metadata.get("Version"), VERSION))



def main(wheel_dir, sdist_dir):
    wheels = list(wheel_dir.glob("*.whl"))
    sdists = list(sdist_dir.glob("*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise RuntimeError("Expected exactly one wheel and one sdist")
    with zipfile.ZipFile(wheels[0]) as archive:
        dist_info = [n for n in archive.namelist() if n.endswith(".dist-info/METADATA")]
        if len(dist_info) != 1:
            raise RuntimeError("wheel missing unique distribution METADATA")
        assert_metadata(archive.read(dist_info[0]), "wheel")
        names = [item.filename for item in archive.infolist() if not item.is_dir()]
        if len(names) != len(set(names)):
            raise RuntimeError("Duplicate wheel member")
        for item in archive.infolist():
            if item.filename.startswith("hass_configurator/vendor/") and (item.external_attr >> 16) & 0o170000 == 0o120000:
                raise RuntimeError("Unsafe vendor wheel symlink")
            if not item.is_dir():
                with archive.open(item) as stream:
                    verify_removed_icc(stream, item.file_size, item.filename, "wheel")
        verify({n: archive.read(n) for n in names if
                n.startswith(("hass_configurator/vendor/", "hass_configurator/third_party/")) or
                n == "hass_configurator/_version.py" or
                n in {"hass_configurator/" + filename for filename in (set(PACKAGE_ASSETS) | {"dev.html"})}},
               "wheel")
    with tarfile.open(sdists[0], "r:gz") as archive:
        files = {}
        top_metadata = [
            member for member in archive.getmembers()
            if member.isfile() and member.name.count("/") == 1
            and member.name.endswith("/PKG-INFO")
        ]
        if len(top_metadata) != 1:
            raise RuntimeError("sdist missing unique root PKG-INFO")
        assert_metadata(archive.extractfile(top_metadata[0]).read(), "sdist")
        for member in archive.getmembers():
            if member.isfile():
                with archive.extractfile(member) as stream:
                    verify_removed_icc(stream, member.size, member.name, "sdist")
            if "hass_configurator/" not in member.name:
                continue
            path = member.name[member.name.index("hass_configurator/"):]
            if path.startswith("hass_configurator/vendor/") and not member.isfile() and not member.isdir():
                raise RuntimeError("Unsafe vendor sdist member")
            if not member.isfile():
                continue
            if path in files:
                raise RuntimeError("Duplicate sdist member")
            if path.startswith(("hass_configurator/vendor/", "hass_configurator/third_party/")) or path == "hass_configurator/_version.py" or path in {
                    "hass_configurator/" + name for name in (set(PACKAGE_ASSETS) | {"dev.html"})}:
                files[path] = archive.extractfile(member).read()
        verify(files, "sdist")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_offline_artifacts.py WHEEL_DIR SDIST_DIR")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
