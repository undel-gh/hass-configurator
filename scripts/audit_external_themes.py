"""Pinned external theme references, not a license-clearance decision."""
import plistlib
import re
from urllib.parse import quote

try:
    from .audit_supply_chain import git_blob_sha1, sha
except ImportError:
    from audit_supply_chain import git_blob_sha1, sha


TOMORROW = ("chriskempson/tomorrow-theme", "ccf6666d888198d341b26b3a99d0bc96500ad503")
SOLARIZED = ("altercation/solarized", "62f656a02f93c5190a8753159e34b385588d5ff3")
LICENSES = {
    "tomorrow": (*TOMORROW, "LICENSE.md", "0e689d0a004eb37155ef430fe615a6e27209d30f"),
    "solarized": (*SOLARIZED, "LICENSE", "ee08d7e44f15108ef5359550399dad55955b56ca"),
}
# name, family, external plist path/blob, Ace plist path/blob, external JS path/blob
THEMES = (
    ("tomorrow", "tomorrow", "textmate/Tomorrow.tmTheme", "2b26f3cd0a78f18e45a38c370f2fc54ca4f3f2aa",
     "Tomorrow.tmTheme", "8c98c22657b272436fd55d6ce4ab3b99a1382877",
     "Ace/tomorrow.js", "4a6195df1efe24d07c494a9c744e0d98a768fac7"),
    ("tomorrow_night", "tomorrow", "textmate/Tomorrow-Night.tmTheme", "e0c504341b4760b872e1ad8d07d14e56dadfb0ea",
     "Tomorrow-Night.tmTheme", "bb1efaf06ae1687ff138243935dbeed4f3dbc8c9",
     "Ace/tomorrow-night.js", "288c26cff7a3ceadcde9de4de941467372545ac4"),
    ("tomorrow_night_blue", "tomorrow", "textmate/Tomorrow-Night-Blue.tmTheme", "b6a672eaf67c166bb720dca580a3cbd511d661cd",
     "Tomorrow-Night-Blue.tmTheme", "b1669a27dcab9a916323f544f8bf81a2083cf615",
     "Ace/tomorrow-night-blue.js", "71bb8fa6a499bde509d50a80f28b233e4437e3f9"),
    ("tomorrow_night_bright", "tomorrow", "textmate/Tomorrow-Night-Bright.tmTheme", "bf76fd7e12e791608cb8384ee1b9c1a3b358516c",
     "Tomorrow-Night-Bright.tmTheme", "15d401066ce80589fccf0f63ae0f5615076e7cb1",
     "Ace/tomorrow-night-bright.js", "dac24ad01d941aeebc2f0b742f0bb79268f9c4a6"),
    ("tomorrow_night_eighties", "tomorrow", "textmate/Tomorrow-Night-Eighties.tmTheme", "4c6b8eeb69c052b92254fe5be52b91820b589f2f",
     "Tomorrow-Night-Eighties.tmTheme", "33dabddf5e03966e995bb81a71149ca0969dd0e7",
     "Ace/tomorrow-night-eighties.js", "fe2028a7124394f1ee618a40656cae1d80638abb"),
    ("solarized_dark", "solarized", "textmate-colors-solarized/Solarized (dark).tmTheme", "a2436e4e952ed106c29c13041afb1420c45a4ea7",
     "Solarized-dark.tmTheme", "4efdabdbd5ca5e588d0357c2b3d8aa7b255f7813", None, None),
    ("solarized_light", "solarized", "textmate-colors-solarized/Solarized (light).tmTheme", "caf566c45f3410c214e1b8eab53f8ac4eefdfa0d",
     "Solarized-light.tmTheme", "9db72b86d208eec6b7611416b0376f7acc1d1927", None, None),
)


def verify_blob(raw, expected):
    if git_blob_sha1(raw) != expected:
        raise ValueError("External theme evidence blob mismatch")
    return {"git_blob": expected, "sha256": sha(raw)}


def reference(repo, commit, path, blob, fetch):
    url = "https://raw.githubusercontent.com/" + repo + "/" + commit + "/" + quote(path, safe="/")
    raw = fetch(url)
    return raw, {"repository": repo, "commit": commit, "path": path,
                 **verify_blob(raw, blob)}


def compare_plist(left, right):
    # Preserve order of settings (scope precedence can matter), all keys,
    # and value types. No palette/color normalization or ignored UUIDs.
    a, b = plistlib.loads(left), plistlib.loads(right)
    if not isinstance(a, dict) or not isinstance(b, dict):
        raise ValueError("Expected theme plist dictionaries")
    if not isinstance(a.get("settings"), list) or not isinstance(b.get("settings"), list):
        raise ValueError("Expected theme settings lists")

    def equal(x, y):
        if type(x) is not type(y):
            return False
        if isinstance(x, dict):
            return x.keys() == y.keys() and all(equal(x[k], y[k]) for k in x)
        if isinstance(x, list):
            return len(x) == len(y) and all(equal(i, j) for i, j in zip(x, y))
        return x == y

    keys = sorted(a.keys() | b.keys())
    changed = [k for k in keys if k not in a or k not in b or not equal(a[k], b[k])]
    return {"raw_equal": left == right, "parsed_equal": not changed,
            "settings_equal": equal(a["settings"], b["settings"]),
            "differing_top_level_keys": changed,
            "external_settings_count": len(a["settings"]),
            "ace_settings_count": len(b["settings"])}



# Historical TextMate snapshots, initial Ace imports and current Ace inputs.
# External and initial import blobs must be byte-identical; later changes
# are reported rather than normalized away.
TEXTMATE = "textmate/themes.tmbundle"
TEXTMATE_LICENSE = (TEXTMATE, "9af146748ca3f0d3935985b6c731ccc7781831d9",
                    "README.mdown", "32d8f85a4c5f41b1fd636664c7a4ca776f511b9f")
TEXTMATE_INPUTS = (
    ("cobalt", "Cobalt.tmTheme", "0635502e6a3c8ca63c05cb80cdcb372a9c1340ce",
     "cba64d86be96864665b26e109603f021e1141e67", "3c685f253c723122c55800f7ce7ee7374963c428",
     "3c685f253c723122c55800f7ce7ee7374963c428"),
    ("dawn", "Dawn.tmTheme", "2746dd84db7e3ba0d6a40000c42278854cb73460",
     "242cfb76eb3eb68d3ad8806c98b1e79428eac336", "12cff9b6e2e9d6e1255678e7af2a685116c5ac32",
     "12cff9b6e2e9d6e1255678e7af2a685116c5ac32"),
    ("pastel_on_dark", "Pastels on Dark.tmTheme", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b",
     "cba64d86be96864665b26e109603f021e1141e67", "e3928606e60f437527a03eb5f96fda92cde95bf4",
     "47b836318087d53ac60db65b83c29ca07afa327f"),
    ("twilight", "Twilight.tmTheme", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b",
     "242cfb76eb3eb68d3ad8806c98b1e79428eac336", "a83f7ecbbe46792e321a1c823fb56d159bade152",
     "a5984e82e22654f4df93363c23f882645e6df3b4"),
)
ADDITIONAL_ACE_INPUTS = (
    ("kuroir", "Kuroir Theme.tmTheme", "ab6aa3be5c59b2202a737f90b78c488b419a241d",
     "36acd588d1f636c411071c0d48fefc8c6d1f14d4"),
    ("xcode", "Xcode_default.tmTheme", "ecfdc5fbc4691b7d3933416b65da340768111f04",
     "c7b5072cd31169ec9582bab8de3e007adfaede01"),
    ("kr_theme", "krTheme.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "65c5c9b6aac1d42dc65c1ee537093404fe207b64"),
)


def verify_historical_import(external, imported):
    if external != imported:
        raise ValueError("Historical theme import bytes differ")
    return compare_plist(external, imported)


def textmate_license_relation(readme, ace_license):
    # The source uses repository-wide scope; Ace uses directory scope.
    # Compare only this observed wording change and whitespace.
    marker = b"# License\n\n"
    if readme.count(marker) != 1:
        raise ValueError("Missing unique TextMate license section")
    original = readme.split(marker, 1)[1]
    if original.count(b"files in this repository") != 1:
        raise ValueError("Unexpected TextMate license scope")
    expected = original.replace(b"files in this repository", b"files in this directory", 1)
    if expected.split() != ace_license.split():
        raise ValueError("TextMate license reference terms differ")
    return "scope-wording-and-whitespace-only"



# Exact copies are evidence of file identity, not necessarily the direction
# of copying. Keep author archive and collection references separate.
EXTERNAL_PORT_REFERENCES = (
    ("kuroir", "Kuroir Theme.tmTheme", "36acd588d1f636c411071c0d48fefc8c6d1f14d4",
     ("MarioRicalde/TextMate-Kuroir-Theme", "085bd4d4e1a9a691a47b6e1b477e6b7c0aa348b0",
      "Kuroir Theme.tmTheme", "36acd588d1f636c411071c0d48fefc8c6d1f14d4"),
     ("MarioRicalde/TextMate-Kuroir-Theme", "085bd4d4e1a9a691a47b6e1b477e6b7c0aa348b0",
      "README.markdown", "605b342597b1cdeca94363625333570b2f1ac0c7"),
     True, "exact-external-port", "explicit-license-not-established"),
    ("xcode", "Xcode_default.tmTheme", "c7b5072cd31169ec9582bab8de3e007adfaede01",
     ("crmne/xcode-default.tmtheme", "88df84daf46d6d5e57742f5c9e82ac0a408cbd67",
      "Xcode default.tmTheme", "c7b5072cd31169ec9582bab8de3e007adfaede01"),
     ("crmne/xcode-default.tmtheme", "88df84daf46d6d5e57742f5c9e82ac0a408cbd67",
      "README.markdown", "1d7b8dc487917a7715187b12d414cc0587f80301"),
     True, "exact-author-source", "explicit-license-not-established"),
    ("kr_theme", "krTheme.tmTheme", "65c5c9b6aac1d42dc65c1ee537093404fe207b64",
     ("kennethreitz-archive/krTheme.tmTheme", "ec21b6d65a3d38d699b47b76026b2746f38d1681",
      "krTheme.tmTheme", "6b4da423a8e7a9f005ed0cd20436a74bd2d1def4"),
     ("kennethreitz-archive/krTheme.tmTheme", "ec21b6d65a3d38d699b47b76026b2746f38d1681",
      "Readme.md", "b9618416c8e135efd9e84520495b551415eb1bd4"),
     False, "author-archive-different-input", "all-rights-reserved-no-permission-established"),
    ("kr_theme", "krTheme.tmTheme", "65c5c9b6aac1d42dc65c1ee537093404fe207b64",
     ("filmgirl/TextMate-Themes", "87743ad74d04cd59099bfda39a0552e673edbc54",
      "krTheme.tmTheme", "65c5c9b6aac1d42dc65c1ee537093404fe207b64"),
     ("filmgirl/TextMate-Themes", "87743ad74d04cd59099bfda39a0552e673edbc54",
      "README.md", "822ed07e40de94be2fd73725942a57f89d85d598"),
     True, "exact-third-party-collection-copy", "collection-not-original-grant"),
)


def verify_expected_comparison(external, current, expected_equal):
    comparison = compare_plist(external, current)
    if comparison["raw_equal"] != expected_equal:
        raise ValueError("Unexpected external port byte relation")
    return comparison


def external_port_references(source, fetch, source_file):
    rows = []
    for name, filename, ace_blob, theme_pin, readme_pin, expected_equal, relation, status in EXTERNAL_PORT_REFERENCES:
        original, external = reference(*theme_pin, fetch)
        readme, readme_ref = reference(*readme_pin, fetch)
        if status == "all-rights-reserved-no-permission-established":
            if b"Copyright 2010 Kenneth Reitz. All Rights Reserved." not in readme:
                raise ValueError("Missing historical krTheme copyright statement")
        path = "tool/tmthemes/" + filename
        current, actual = source_file(source, path)
        if actual != ace_blob:
            raise ValueError("External port Ace pin mismatch: " + name)
        rows.append({"theme": name, "external": external, "readme": readme_ref,
                     "current_ace": {"path": path, **verify_blob(current, ace_blob)},
                     "comparison": verify_expected_comparison(original, current, expected_equal),
                     "source_relation": relation, "license_status": status})
    return rows


def historical_textmate(source, fetch, source_file):
    readme, license_pin = reference(*TEXTMATE_LICENSE, fetch)
    ace_license, blob = source_file(source, "tool/tmthemes/LICENSE")
    if blob != "08f1380f3a9bce3135253bc69f5861dec3dcae17":
        raise ValueError("Ace TextMate license pin mismatch")
    license_relation = textmate_license_relation(readme, ace_license)
    rows = []
    for name, filename, external_rev, import_rev, old_blob, current_blob in TEXTMATE_INPUTS:
        original, external_pin = reference(TEXTMATE, external_rev, "Themes/" + filename, old_blob, fetch)
        path = "tool/tmthemes/" + filename
        imported, import_pin = reference("ajaxorg/ace", import_rev, path, old_blob, fetch)
        historical_comparison = verify_historical_import(original, imported)
        current, actual = source_file(source, path)
        if actual != current_blob:
            raise ValueError("Current TextMate input pin mismatch: " + name)
        rows.append({"theme": name, "external": external_pin, "initial_ace": import_pin,
                     "current_ace": {"path": path, **verify_blob(current, current_blob)},
                     "historical_import": historical_comparison,
                     "current_comparison": compare_plist(original, current),
                     "license_status": "review-open"})
    additional = []
    for name, filename, import_rev, blob in ADDITIONAL_ACE_INPUTS:
        path = "tool/tmthemes/" + filename
        imported, pin = reference("ajaxorg/ace", import_rev, path, blob, fetch)
        current, actual = source_file(source, path)
        if actual != blob:
            raise ValueError("Additional theme input pin mismatch: " + name)
        comparison = verify_historical_import(imported, current)
        meta = plistlib.loads(current)
        additional.append({"theme": name, "initial_ace": pin,
                           "current_ace": {"path": path, **verify_blob(current, blob)},
                           "comparison": comparison,
                           "author": meta.get("author"), "comment": meta.get("comment"),
                           "license_status": "external-lineage-open"})
    return {"textmate_license": license_pin,
            "ace_license": {"path": "tool/tmthemes/LICENSE", **verify_blob(ace_license, "08f1380f3a9bce3135253bc69f5861dec3dcae17")},
            "license_relation": license_relation, "themes": rows, "additional_ace_inputs": additional,
            "external_port_references": external_port_references(source, fetch, source_file),
            "limitations": ["2011 original README license postdates the 2010 Ace import; Ace directory license dates to 2010.",
                            "File-specific exceptions and upstream author/derivative rights remain open.",
                            "Input identity is not generated CSS equivalence or license clearance."]}



# R5.2e: historical Ace snapshots for remaining converter inputs, plus
# two historical inputs with exact TextMate counterparts. These are
# evidence of input identity, not proof of generated CSS or permission.
GROUPED_TEXTMATE_INPUTS = (
    ("clouds", "Clouds.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "Clouds.tmTheme", "821476be783ba004772b44d5de72b66ae0b62efc", "821476be783ba004772b44d5de72b66ae0b62efc", None, "active"),
    ("clouds_midnight", "Clouds Midnight.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "Clouds Midnight.tmTheme", "1859deba9fb48277dd2527d32db121591cc33a72", "1859deba9fb48277dd2527d32db121591cc33a72", None, "active"),
    ("idle_fingers", "idleFingers.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "idleFingers.tmTheme", "51666df3fc100fd15ed9156ee4224bcff5c31958", "d86a0edd29a73726bb317cc86b57120133642067", None, "active"),
    ("merbivore", "Merbivore.tmTheme", "abd7a158583ae06fa95d14716977f119d8b89d15",
     "Merbivore.tmTheme", "ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96", "41afeb81f5d65e901ce3bfab8819e6e2649daa12", None, "active"),
    ("merbivore_soft", "Merbivore Soft.tmTheme", "abd7a158583ae06fa95d14716977f119d8b89d15",
     "Merbivore Soft.tmTheme", "0a4c97cea018e77e834e22c4e749cb9126274038", "60c4cc94d138e03dbdd26fe4efc78ef5da00e287", None, "active"),
    ("mono_industrial", "monoindustrial.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "monoindustrial.tmTheme", "81f8eb701c1989e4e7257c3717a3deb05e5b6171", "81f8eb701c1989e4e7257c3717a3deb05e5b6171", None, "active"),
    ("monokai", "Monokai.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "Monokai.tmTheme", "fb01ff36d194c6d24a9d68ba6c32ea06e01c109e", "c179cbe2f97509d5f1d96132641e50707c7b223f", None, "active"),
    ("katzenmilch", "Katzenmilch.tmTheme", "ab6aa3be5c59b2202a737f90b78c488b419a241d",
     "Katzenmilch.tmTheme", "3878ffe9c3b7911bc27d6cca60e24661bc496b03", "3878ffe9c3b7911bc27d6cca60e24661bc496b03", None, "active"),
    ("vibrant_ink", "Vibrant Ink.tmTheme", "abd7a158583ae06fa95d14716977f119d8b89d15",
     "Vibrant Ink.tmTheme", "67d774a6bf8369d6810a2fcdd7543568e5a5f0f1", "a1e5cf288b8fb82ef8a6d2182feef521d886aa4b", None, "active"),
    ("iplastic", "iPlastic.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "iPlastic.tmTheme", "7253df6a7516986b50acb280acb6d8d2959d8b7b", "7253df6a7516986b50acb280acb6d8d2959d8b7b", "iPlastic.tmTheme", "unmapped"),
    ("textmate", "Textmate (Mac Classic).tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
     "Mac Classic.tmTheme", "4b789dfea34e1328a9b4a6fa4c7172aeb023310f", "4b789dfea34e1328a9b4a6fa4c7172aeb023310f", "Mac Classic.tmTheme", "commented"),
)
GROUP_TEXTMATE_REV = "c2fcd871773e33529fecd77fd484f8aa9b66fe8b"


def input_rights_indicators(raw, filename, directory_names):
    """Record candidates for manual review; absence is not permission."""
    parsed = plistlib.loads(raw)
    if not isinstance(parsed, dict) or not isinstance(parsed.get("settings"), list):
        raise ValueError("Expected theme settings lists")
    markers = re.compile(rb"copyright|licen[cs]e|all\s+rights\s+reserved|permission|redistribut|based\s+on|inspired\s+by", re.I)
    hits = [{"line": i, "text": line.decode("utf-8", errors="replace")}
            for i, line in enumerate(raw.splitlines(), 1) if markers.search(line)]
    stem = filename.rsplit(".", 1)[0].casefold() + "-license"
    companions = sorted(name for name in directory_names
                        if name.casefold() == stem or name.casefold().startswith(stem + "."))
    return {"metadata": {key: value for key, value in parsed.items()
                         if isinstance(value, str) and key != "uuid"},
            "rights_marker_hits": hits, "companion_candidates": companions,
            "license_status": "review-open"}


def converter_input_status(converter, name, filename):
    block = converter.split("var themes = {", 1)[1].split("\n};", 1)[0]
    expression = (r'^\s*(//\s*)?"' + re.escape(name) + r'":\s*"([^"]+)"\s*,?\s*$')
    matches = re.findall(expression, block, re.M)
    if not matches:
        return "unmapped"
    if len(matches) != 1 or matches[0][1] + ".tmTheme" != filename:
        raise ValueError("Unexpected converter mapping: " + name)
    return "commented" if matches[0][0] else "active"


def grouped_textmate(source, fetch, source_file):
    converter, blob = source_file(source, "tool/tmtheme.js")
    verify_blob(converter, "eff23f2b777b3a1fea6d3c32ae048c4bda08b075")
    names = [p.name for p in (source / "tool/tmthemes").iterdir() if p.is_file()]
    rows = []
    for name, filename, revision, historical_name, old_blob, new_blob, tm_name, mapping in GROUPED_TEXTMATE_INPUTS:
        historic, historical_pin = reference("ajaxorg/ace", revision,
                                            "tool/tmthemes/" + historical_name, old_blob, fetch)
        path = "tool/tmthemes/" + filename
        current, actual = source_file(source, path)
        if actual != new_blob:
            raise ValueError("Grouped theme input pin mismatch: " + name)
        observed_mapping = converter_input_status(converter.decode("utf-8"), name, filename)
        if observed_mapping != mapping:
            raise ValueError("Grouped converter status drift: " + name)
        row = {"theme": name, "historical_ace": historical_pin,
               "current_ace": {"path": path, **verify_blob(current, new_blob)},
               "comparison": verify_expected_comparison(historic, current, old_blob == new_blob),
               "converter_status": observed_mapping,
               "historical_indicators": input_rights_indicators(historic, historical_name, []),
               "current_indicators": input_rights_indicators(current, filename, names),
               "external_source_status": "not-established-in-group-review",
               "license_status": "review-open"}
        # Historical companion inventories are not obtained by this function.
        row["historical_indicators"]["companion_candidates"] = None
        if tm_name is not None:
            original, external_pin = reference(TEXTMATE, GROUP_TEXTMATE_REV,
                                               "Themes/" + tm_name, old_blob, fetch)
            row["textmate"] = external_pin
            row["external_comparison"] = verify_historical_import(original, historic)
            row["external_source_status"] = "exact-historical-textmate-input"
        rows.append(row)
    return {"themes": rows,
            "limitations": ["Historical snapshots are not necessarily first imports.",
                            "Current mapping is not proof of conversion into shipped CSS.",
                            "Current companion filenames and literal rights markers are leads, not exhaustive permission checks.",
                            "Historical companion directories and upstream ports require individual review."]}



# Historical license declarations on complete Ace theme implementations.
# Keep the original misspelling in the 2010 paths.
HEADER_PARENT = "b32d86fd609be6e625ce6fad4e759f55e600e23d"
HEADER_COMMIT = "bb6854aeeb62efd0a5bf084175c170b100bcaa3c"
SPLIT_PARENT = "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf"
SPLIT_COMMIT = "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576"
BSD_COMMIT = "16b2f1c9cff5cc01385fcde4ad9eaac0e77e670c"
# name, pre-header JS, licensed JS, pre-split JS, split CSS, split JS, BSD JS
HISTORIC_THEME_LICENSES = (
    ("clouds", "f0f266319c1ed5c2649afe6db09397c1cd0e370a", "5af60b1c6f488c54f200ae80596d81479d3482e0", "2b31c1b268f21e964de5defd784a5f633a9671de", "e666fa8b4446bbd9b3cae0381698dcf612919043", "cc8bafce375a07f4c0964eca598b9ddd79aaf980", "05e8e7199ae96e89c8f7d339c39994c20f6c5519"),
    ("clouds_midnight", "4b51d3f0fde20953b60aff740b600af9af60eefe", "130af6f44a7df0edd9073694ba8a7d28a89e06be", "6d5899db8a15ad9b6ad622c625f9a42ec8a3ec96", "0a9f338214df03799f93776725ffa540bbe5c310", "5ce5dbf0a59591c87ac89ec7b5922d20613e1127", "df4340434ae7279d095ebdb2a27acf13bead2340"),
    ("cobalt", "3e16fbbb03b6540b238a914a970daec2d261a5f1", "13e95a90e2aaf848e26663d1e21559a997ab6a23", "80b92df8c67d4fbf2312f107dbaedb7f5298e40f", "fc4c8118fb7d087aa452c144e2ea04db7417e92f", "f88f10dff9a803c6d8cee36970e2c4942dfd100d", "de0bfff7c0adc3f46824aa39e307cc635fc1eb70"),
    ("dawn", "72b57968d42777dcb7b04155bb4936aea95735c6", "638ad9c4845e0afe7074e05985256aa237fbe17f", "ff5d4c6bb875b1ac76d401f28313618d496615a3", "86fe47dd20cbef142fc2d6a7603e9935c837d963", "f8f3b181468a6d5505cdcab7fa9d51c57fce993c", "4e85d1e93774c6faa9316bba6856c7c9ec34e7c5"),
    ("eclipse", "c25a60124153196ccb8851086b2ad6c4f8b4c13f", "9a03f9e900de5ff4e3b88d3e1cf68b98bc67d097", "dd30655c27c175477bb0901256748f037c3b6578", "c39a8470aed38b147838717337b9f3e85b4fb33c", "25eaf27b3279636978ad1449e36283f61e1e73b2", "aabeeab23d814b5add173762742ba35db8a77f67"),
    ("idle_fingers", "0c02b12f530156b0d41ba5d2fe8d7d1f7d054280", "a236413bf672929f742ac440af892b31164199ad", "11afc31ab8a2042b02dd9ec20d3039985f07ee26", "a7737f6de359db744a9323fd178a26fea5f82a86", "e8606835db54a2653d1556ceaf2c9e5a4f0f890a", "251d6e631c4a50369eef718cbdb6046b078dbca6"),
    ("kr_theme", "2aa26bdee6ac9213d328dd119dd4694d5f114683", "07ddfb0c8a71d93d4c63cb01c9ef4a07f8f10476", "a12b6ab935a46a217c53484ae42b0badca90467a", "57ad4be1b888bf6702f94e85415f217f51fa7006", "2c3d667211ada8d76004df62616a3b2b9b188e68", "da7dd1d3925723b7a3c67d789f551736eefe4060"),
    ("mono_industrial", "c58fc1c29c5d7f2e96578f252ae31c56f2015c16", "d9ac5845baf8b2e5a6715dcf79fb1c8e13980b1e", "3e1e5510f798817e3b89243285813151e208eac3", "3eaf1cae368bb0a6a02f2eaeef0ba09f7a556dd3", "d967b2e46430f2eed8b24b49ff8cf01e76810f5b", "d17f39f2bf4f118d7b4d20fbced2eb45f194a041"),
    ("monokai", "e410b51c2b6d747bc6682617a2a2209df25bd206", "5bb1f5f5e43983e1dcc7679c41258fab9d219d43", "346554c48c73169c52f611b34cdb786e9de33ce7", "36b0a23c06d433eb3a4b9f36a3b0e26f3d42c1c7", "4b9062484be170deffec995b3f9a9fe404dc0265", "b41141b005bd44394b082b51d6771353f2fe5abd"),
    ("textmate", "5ffd3523d803e052e7b2afad2db028c70af27c94", "30689c8397d9a88a82da47a29da2bc1eb041cf04", "a7d028c967830813754c4ce390358bc394a1a925", "dafb9fa1e93eb577e071460f6804ba7f125628ac", "cd83f116c08d3ec5a51ef540c5042477f1f0a01a", "47bbae0b57a75e31a0dc22773e519e56e79b7afc"),
    ("twilight", "1455257a32a27cb2b4b957ae9e3bb39f61e445a1", "74e3ff90b6f54eb4e4c8180bb7b80caca6aa8ce4", "e6b09b540b76a11c423508e8934606374f4769a3", "a9637b09fc2aa8218e667dd9ddff743def863f11", "b497826fe5d0c3a9150045a400de6139a0a1d0c7", "766ba9b33846b248fbff79dba37e3e25c91dfbf6"),
)


# R5.6e.2a: reproduce the exact historical input relationships, not just
# common colors. These comparisons establish provenance, not permissions.
def idlefingers_input_relation(initial, july, imported, current):
    scope = b"<string>constant</string>"
    doctype = b"-//Apple Computer//DTD"
    if (initial.count(scope) != 1
            or initial.replace(scope, b"<string>constant, support.constant</string>", 1) != july):
        raise ValueError("Unexpected idleFingers July 2008 scope change")
    if (july.count(doctype) != 1
            or july.replace(doctype, b"-//Apple//DTD", 1) != imported):
        raise ValueError("Unexpected idleFingers DOCTYPE-only import relation")
    comparison = compare_plist(july, imported)
    if comparison["raw_equal"] or not comparison["parsed_equal"]:
        raise ValueError("idleFingers import plist relation differs")
    before = plistlib.loads(imported)
    if len(before["settings"]) != 31:
        raise ValueError("Unexpected idleFingers historical settings count")
    before["settings"].append({"name": "User1", "scope": "collab.user1",
                               "settings": {"background": "#FFF980", "foreground": "#323232"}})
    if not compare_plist(plistlib.dumps(before), current)["parsed_equal"]:
        raise ValueError("Unexpected idleFingers later input change")
    return {"july_change": "constant-scope-only",
            "initial_ace_import": "doctype-only",
            "july_import_comparison": comparison,
            "current_change": "append-collab-user1-only",
            "license_status": "review-open"}


def clouds_idlefingers_research(source, fetch, source_file):
    author_rev = "5483d693b4501a8ea637ed3076d758905ba13ecb"
    collection_rev = "5f55dce00d448310305538795424ad352258ef47"
    ace_rev = "cba64d86be96864665b26e109603f021e1141e67"
    clouds = []
    for name, filename, blob in (
            ("clouds", "Clouds.tmTheme", "821476be783ba004772b44d5de72b66ae0b62efc"),
            ("clouds_midnight", "Clouds Midnight.tmTheme", "1859deba9fb48277dd2527d32db121591cc33a72")):
        author, a = reference("fredleblanc/clouds", author_rev, "Themes/" + filename, blob, fetch)
        collection, c = reference("filmgirl/TextMate-Themes", collection_rev, filename, blob, fetch)
        initial, i = reference("ajaxorg/ace", ace_rev, "tool/tmthemes/" + filename, blob, fetch)
        current, actual = source_file(source, "tool/tmthemes/" + filename)
        if actual != blob or not (author == collection == initial == current):
            raise ValueError("Clouds source/input identity mismatch: " + name)
        clouds.append({"theme": name, "author": a, "collection": c, "initial_ace": i,
                       "current_ace": verify_blob(current, blob),
                       "raw_equal": True, "license_status": "review-open"})
    original_repo = "idlefingers/idlefingers_textmate_theme"
    filename = "idleFingers.tmTheme"
    original, a = reference(original_repo, "094d026fccf9639991ee3f04084da0710852c2f9",
                            filename, "6f1797caac6c3680fe14839d127a627c821be067", fetch)
    july, j = reference(original_repo, "2cb6e798486acd547ab08103bb8bee20c95b1cd3",
                        filename, "0c517a203ecf65153c8f9bf49e536956eb9ace4d", fetch)
    initial, i = reference("ajaxorg/ace", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
                           "tool/tmthemes/" + filename, "51666df3fc100fd15ed9156ee4224bcff5c31958", fetch)
    collection, c = reference("filmgirl/TextMate-Themes", collection_rev, filename,
                              "51666df3fc100fd15ed9156ee4224bcff5c31958", fetch)
    current, actual = source_file(source, "tool/tmthemes/" + filename)
    if actual != "d86a0edd29a73726bb317cc86b57120133642067" or initial != collection:
        raise ValueError("idleFingers collection/current identity mismatch")
    relation = idlefingers_input_relation(original, july, initial, current)
    return {"clouds": clouds,
            "idle_fingers": {"original": a, "july": j, "initial_ace": i, "collection": c,
                             "current_ace": verify_blob(current, actual), "relation": relation},
            "limitations": ["Author/source identity does not establish a general license or direct copy path.",
                            "Clouds issue #2 is separately documented contextual permission for an Atom port.",
                            "No original idleFingers grant established."]}



def theme_scope_rows(raw):
    """Bounded comparison of unique scope rows, preserving order and names.

    Normalize hex letter case only; no color blending or scope splitting.
    A scope label is not a copyright or license conclusion.
    """
    parsed = plistlib.loads(raw)
    if not isinstance(parsed, dict) or not isinstance(parsed.get("settings"), list):
        raise ValueError("Expected theme settings list")
    result = {}
    for index, row in enumerate(parsed["settings"]):
        if not isinstance(row, dict) or not isinstance(row.get("settings"), dict):
            raise ValueError("Expected theme scope settings")
        scope = row.get("scope")
        if index == 0 and scope is None:
            scope = "<global>"
        if not isinstance(scope, str) or not scope.strip():
            raise ValueError("Expected nonempty theme scope")
        scope = " ".join(scope.split())
        if scope in result:
            raise ValueError("Duplicate theme scope: " + scope)
        settings = {key: value.lower() if isinstance(value, str)
                    and re.fullmatch(r"#[0-9A-Fa-f]+", value) else value
                    for key, value in row["settings"].items()}
        result[scope] = {"name": row.get("name"), "settings": settings}
    return result


def compare_theme_scope_rows(target, predecessor):
    a, b = theme_scope_rows(target), theme_scope_rows(predecessor)
    common = [scope for scope in a if scope in b]
    return {"target_rows": len(a), "predecessor_rows": len(b),
            "common_scopes": common,
            "common_order_equal": common == [scope for scope in b if scope in a],
            "common_names_equal": [scope for scope in common
                                   if a[scope]["name"] == b[scope]["name"]],
            "equal_settings": [scope for scope in common
                               if a[scope]["settings"] == b[scope]["settings"]],
            "equal_hex_settings": [
                {"scope": scope, "key": key, "value": value}
                for scope in common for key, value in a[scope]["settings"].items()
                if isinstance(value, str) and re.fullmatch(r"#[0-9a-f]+", value)
                and value == b[scope]["settings"].get(key)]}


def katzenmilch_research(source, fetch, source_file):
    author_repo = "eibbors/Bubububububad"
    author_rev = "20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75"
    blob = "3878ffe9c3b7911bc27d6cca60e24661bc496b03"
    original, author = reference(author_repo, author_rev, "Katzenmilch.tmTheme", blob, fetch)
    first, first_pin = reference(author_repo, "9eaa8a2459c8a90658f9640193b7a22d936b862a",
                                "Katzenmilch.tmTheme", blob, fetch)
    imported, import_pin = reference("ajaxorg/ace", "ab6aa3be5c59b2202a737f90b78c488b419a241d",
                                    "tool/tmthemes/Katzenmilch.tmTheme", blob, fetch)
    current, actual = source_file(source, "tool/tmthemes/Katzenmilch.tmTheme")
    if actual != blob or not (original == first == imported == current):
        raise ValueError("Katzenmilch exact input relation changed")
    readme, readme_pin = reference(author_repo, author_rev, "README.md",
                                  "859fd09f1358b7a9e90b8e6c8dc1aef04a2709f0", fetch)
    for marker in (b"Text Ex Machina", b"Coal Graal", b"Monokai", b"Katzen-Milch"):
        if marker not in readme:
            raise ValueError("Katzenmilch README lineage marker missing")
    pins = (
        ("bubububububad", author_repo, author_rev, "Bubububububad.tmTheme",
         "45572b337d1c35bf8b651b598dd9093b899a56da", 27, 27, ["invalid"]),
        ("boneyfied", author_repo, author_rev, "Boneyfied.tmTheme",
         "d5ed6036e9a516b64f54353dbc1be0d11329025c", 29, 27, ["invalid"]),
        ("coal_graal", "baskerville/Coal-Graal.tmTheme", "4acaa1b729b83badadb74111bbf1af1d3d9a53cc",
         "Coal Graal.tmTheme", "599f2e9aa4d62eb2f0f99aed493aef953f104ea5", 23, 23, ["invalid"]),
        ("text_ex_machina", "filmgirl/TextMate-Themes", "5f55dce00d448310305538795424ad352258ef47",
         "Text Ex Machina.tmTheme", "cf83e83a7c23877f62f4174e8b9f7bef3987dcd9", 22, 15, []),
        ("monokai_2010", "ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67",
         "tool/tmthemes/Monokai.tmTheme", "fb01ff36d194c6d24a9d68ba6c32ea06e01c109e", 22, 15, []),
        ("monokai_2013", "ajaxorg/ace", "4d88770435f1700b8de66630d97fef8b3d82b890",
         "tool/tmthemes/Monokai.tmTheme", "c179cbe2f97509d5f1d96132641e50707c7b223f", 29, 15, []),
    )
    comparisons = {}
    settings = {}
    for name, repo, rev, path, digest, count, common, equal in pins:
        raw, pin = reference(repo, rev, path, digest, fetch)
        result = compare_theme_scope_rows(original, raw)
        if (result["target_rows"] != 27 or result["predecessor_rows"] != count
                or len(result["common_scopes"]) != common or result["equal_settings"] != equal):
            raise ValueError("Katzenmilch comparison drift: " + name)
        if name in {"bubububububad", "coal_graal"} and (
                not result["common_order_equal"] or len(result["common_names_equal"]) != common):
            raise ValueError("Katzenmilch ordered scope/name relation changed: " + name)
        comparisons[name] = {"reference": pin, **result}
        settings[name] = theme_scope_rows(raw)
    target = theme_scope_rows(original)
    expected_invalid = {"foreground": "#dfdfd5", "background": "#cc1b27"}
    for rows in (target, settings["bubububububad"], settings["coal_graal"]):
        if not all(rows["invalid"]["settings"].get(k) == v for k, v in expected_invalid.items()):
            raise ValueError("Katzenmilch invalid palette relation changed")
    selections = {name: rows["<global>"]["settings"]["selection"]
                  for name, rows in (("katzenmilch", target),
                                     ("bubububububad", settings["bubububububad"]),
                                     ("coal_graal", settings["coal_graal"]))}
    if selections != {"katzenmilch": "#6405d044", "bubububububad": "#6405d069",
                      "coal_graal": "#6405d0"}:
        raise ValueError("Katzenmilch selection relation changed")

    rev = "4d88770435f1700b8de66630d97fef8b3d82b890"
    initial_css, css_pin = reference("ajaxorg/ace", rev, "lib/ace/theme/katzenmilch.css",
                                   "e2526b93e20ea1bcd9d8673928d62951a9bdb33c", fetch)
    _, converter_pin = reference("ajaxorg/ace", rev, "tool/tmtheme.js",
                                 "003748a36cf0b043f58fbc83f9e3a5f0ee68580c", fetch)
    _, license_pin = reference("ajaxorg/ace", rev, "tool/tmthemes/LICENSE",
                               "08f1380f3a9bce3135253bc69f5861dec3dcae17", fetch)
    _, policy_pin = reference("ajaxorg/ace", rev, "CONTRIBUTING.md",
                              "c44edcb03f4dad8762678dab9332749558798da3", fetch)
    before, before_pin = reference("ajaxorg/ace", "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612",
                                   "src/theme/katzenmilch.css.js",
                                   "9f6660a878f57f6bc0cf429925d3ccfa61a59cae", fetch)
    after, after_pin = reference("ajaxorg/ace", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
                                 "src/theme/katzenmilch.css.js",
                                 "83322ad4dcd62c621613096595473e29ccf27963", fetch)
    css, css_blob = source_file(source, "src/theme/katzenmilch-css.js")
    if css_blob != after_pin["git_blob"] or css != after:
        raise ValueError("Katzenmilch current CSS identity changed")
    for raw in (initial_css, css):
        match = re.search(rb"\.ace-katzenmilch \.ace_invalid\s*\{([^}]+)\}", raw)
        if not match or not all(v in match[1] for v in
                                (b"color: #DFDFD5", b"rbackground-color: #CC1B27")):
            raise ValueError("Katzenmilch retained invalid selector changed")
        if b"rgba(100, 5, 208, 0.27)" not in raw:
            raise ValueError("Katzenmilch retained selection value changed")
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    if re.findall(png, initial_css) or re.findall(png, before) or len(re.findall(png, after)) != 2:
        raise ValueError("Katzenmilch PNG lineage changed")
    return {"original": author, "first_author": first_pin, "author_readme": readme_pin,
            "imported": import_pin, "current_input": verify_blob(current, blob),
            "comparisons": comparisons, "selection_colors": selections,
            "retained_invalid_values": expected_invalid,
            "initial_css": css_pin, "converter": converter_pin,
            "directory_terms": license_pin, "contribution_policy": policy_pin,
            "before_indent_guides": before_pin, "after_indent_guides": after_pin,
            "current_css": verify_blob(css, css_blob), "png_occurrences_before": 0,
            "png_occurrences_after": 2, "license_status": "review-open",
            "limitations": ["Scope/name identity is structural evidence, not full settings identity or rights clearance.",
                            "Monokai snapshots and Text Ex Machina collection are comparison witnesses, not established exact inputs.",
                            "Ace directory terms and contribution policy do not prove upstream authority or signed CLA.",
                            "PNG history establishes Ace addition, not independent graphic rights clearance."]}



def merbivore_research(source, fetch, source_file):
    """Pin original, derived and comparison witnesses, not a rights grant."""
    collection = "5f55dce00d448310305538795424ad352258ef47"
    author_rev = "d0bf68845043230e2e3623fd397b6393822ad03a"
    rails, rails_pin = reference("ryanb/textmate-themes", author_rev, "railscasts.tmTheme",
                                "1d21e5b0bdc028bb24719ab9901265bf1eb629be", fetch)
    _, license_pin = reference("ryanb/textmate-themes", author_rev, "LICENSE",
                               "6b518349cf25dad2dc9d4dc11df80988d6547d08", fetch)
    mirror, mirror_pin = reference("filmgirl/TextMate-Themes", collection, "Railscasts.tmTheme",
                                   "e5c92726f028162a2a8a953ca3739595bb54c9dd", fetch)
    rows = {}
    originals = {}
    current_pngs = {}
    pins = (
        ("merbivore", "Merbivore.tmTheme", "ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96",
         "41afeb81f5d65e901ce3bfab8819e6e2649daa12", "0843474c72471d967bfecd78e4fd56226386d867",
         "e0ab764b9e9bfa66e59dc7b374e53303a24a27e6", "7d25560322a31d655b61166d3919844effdcb3e6",
         "e31a8b2f799907b9083ce6d28b71897bc96fbf2a", "4ee7fa731998150af1d3c0d2187100b9336439b1",
         "0f9c89a79698f833af45ad5135aefa8c606291e6", "0178e9d61829deb7b19b9842a7a99d887aafb98b",
         "2dba7da1391627c4a55f654bd4906851ad2f6ad3",
         24, 21, "#161616", "#ad2ea4", "#fc6f09", "#58c554", "#8dff0a", "#990000", "#519f50", "#454545"),
        ("merbivore_soft", "Merbivore Soft.tmTheme", "0a4c97cea018e77e834e22c4e749cb9126274038",
         "60c4cc94d138e03dbdd26fe4efc78ef5da00e287", "672278bb260403d31989b02ff956f05ea8ea6669",
         "c9e407f23cd202b02ea10ad69b4883cc0bb905c3", "6ab63324eb992ed873f8d48acd54401a80e693df",
         "bd198362a301f471de6b4799c37b0b772321beff", "55e401b1d76c891a4de37734d2342835841965d8",
         "038273cb824219b5eff1a9107eb1ff9c3b1feacf", "aaa93787310d60e225d530c1cb972d3d289f83dd",
         "14acf11e779e9c90067206b5f2f6fb35d2b91345",
         26, 22, "#1c1c1c", "#ac4bb8", "#fc803a", "#7fc578", "#8ec65f", "#fe3838", "#b3e5b4", "#494949"),
    )
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    for (name, filename, original_blob, current_blob, inline_blob, presplit_blob, split_blob,
         gmate_blob, first_png_blob, new_png_blob, active_png_blob, css_blob,
         current_count, unchanged, background, comment, keyword, numeric, string,
         invalid, escape, selection) in pins:
        original, collection_pin = reference("filmgirl/TextMate-Themes", collection, filename,
                                              original_blob, fetch)
        imported, import_pin = reference("ajaxorg/ace", "2eea795ed9d70a8126c6527621b00040d32d32f4",
                                         "lib/ace/theme/textmate/" + filename, original_blob, fetch)
        moved, moved_pin = reference("ajaxorg/ace", "abd7a158583ae06fa95d14716977f119d8b89d15",
                                     "tool/tmthemes/" + filename, original_blob, fetch)
        updated, updated_pin = reference("ajaxorg/ace", "9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea",
                                         "tool/tmthemes/" + filename, current_blob, fetch)
        current, actual = source_file(source, "tool/tmthemes/" + filename)
        if not (original == imported == moved) or actual != current_blob or updated != current:
            raise ValueError("Merbivore exact input identity changed: " + name)
        originals[name] = original
        relation = compare_theme_scope_rows(original, current)
        if (relation["target_rows"] != 23 or relation["predecessor_rows"] != current_count
                or len(relation["common_scopes"]) != 23
                or len(relation["equal_settings"]) != unchanged):
            raise ValueError("Merbivore input evolution changed: " + name)
        rails_relation = compare_theme_scope_rows(original, rails)
        expected_equal = ["invalid", "constant.character.escaped, constant.character.escape, string source, string source.ruby",
                          "markup.inserted", "markup.deleted",
                          "meta.diff.header, meta.separator.diff, meta.diff.index, meta.diff.range"] if name == "merbivore" else []
        if (rails_relation["predecessor_rows"] != 29 or len(rails_relation["common_scopes"]) != 20
                or len(rails_relation["common_names_equal"]) != 20
                or not rails_relation["common_order_equal"] or rails_relation["equal_settings"] != expected_equal):
            raise ValueError("Merbivore Railscasts witness relation changed: " + name)
        # 2009 generated GtkSourceView witness: seven specific attributes,
        # not a grant for the TextMate originals or evidence Ace used this port.
        gmate, gmate_pin = reference("gmate/gmate", "7800175a9f685f92ea9e6a834fb2293968b6863d",
                                     "styles/" + filename.replace(".tmTheme", ".xml"), gmate_blob, fetch)
        style_attrs = {}
        for match in re.finditer(rb'<style\s+name="([^"]+)"([^>]*?)/>', gmate):
            style_attrs[match[1].decode()] = dict(
                (k.decode(), v.decode().lower()) for k, v in
                re.findall(rb'(\w+)="([^"]*)"', match[2]))
        witness = (("text", "background", background), ("text", "foreground", "#e6e1dc"),
                   ("cursor", "foreground", "#ffffff"), ("current-line", "background", "#333435"),
                   ("def:comment", "foreground", comment), ("def:keyword", "foreground", keyword),
                   ("def:string", "foreground", string), ("def:decimal", "foreground", numeric))
        for selector, attr, value in witness:
            if style_attrs.get(selector, {}).get(attr) != value:
                raise ValueError("Merbivore early GMate witness changed: " + name)
        inline, inline_pin = reference("ajaxorg/ace", "1c6de6babe4b8e031feab04dbda818384b978d3d",
                                        "lib/ace/theme/" + name + ".js", inline_blob, fetch)
        header, _ = historic_header(inline, b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
        if b"Michael Schwartz" not in header:
            raise ValueError("Merbivore original contributor missing: " + name)
        pre, pre_pin = reference("ajaxorg/ace", "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf",
                                 "lib/ace/theme/" + name + ".js", presplit_blob, fetch)
        pre_header, pre_body = historic_header(pre, b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
        split, split_pin = reference("ajaxorg/ace", "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
                                     "lib/ace/theme/" + name + ".css", split_blob, fetch)
        if b"Fabian Jakobs" not in pre_header or split_css_source(pre_body) != split:
            raise ValueError("Merbivore historical CSS transfer changed: " + name)
        first_png, first_png_pin = reference("ajaxorg/ace", "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9",
                                             "lib/ace/theme/" + name + ".css", first_png_blob, fetch)
        new_png, new_png_pin = reference("ajaxorg/ace", "0c1a22b3db602536878724f2a66963192f248ec7",
                                         "lib/ace/theme/" + name + ".css", new_png_blob, fetch)
        active_png, active_png_pin = reference("ajaxorg/ace", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
                                               "src/theme/" + name + ".css.js", active_png_blob, fetch)
        changed_active, changed_active_pin = reference("ajaxorg/ace", "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
                                                       "src/theme/" + name + ".css.js", css_blob, fetch)
        css, css_actual = source_file(source, "src/theme/" + name + "-css.js")
        if css_actual != css_blob or css != changed_active:
            raise ValueError("Merbivore current CSS identity changed: " + name)
        a, b, c, d = [re.findall(png, raw) for raw in (first_png, new_png, active_png, css)]
        if (re.findall(png, inline) or re.findall(png, split)
                or [len(x) for x in (a, b, c, d)] != [1, 1, 2, 2]
                or a[0] == b[0] or b[0] != c[0] or c[0] != d[0] or c[1] == d[1]):
            raise ValueError("Merbivore embedded PNG history changed: " + name)
        current_pngs[name] = d
        # Match specific current CSS selectors, not just free-floating colors.
        css_lower = css.decode("utf-8").lower()
        invalid_rule = re.search(r"\.ace_invalid(?:,\s*[^{}]+)?\s*\{([^}]+)\}", css_lower)
        escape_rules = re.findall(r"\.ace_constant\.ace_character\.ace_escape\s*\{([^}]+)\}", css_lower)
        if (not invalid_rule or "color: #ffffff" not in invalid_rule[1]
                or "background-color: " + invalid not in invalid_rule[1]
                or not any("color: " + escape in rule for rule in escape_rules)):
            raise ValueError("Merbivore current retained rules changed: " + name)
        for value in (background, comment, keyword, numeric, string, selection, "#e6e1dc",
                      "#ffffff", "#404040", "#333435"):
            if value not in css_lower:
                raise ValueError("Merbivore retained palette value missing: " + name)
        rows[name] = {"collection": collection_pin, "first_ace_input": import_pin, "moved_input": moved_pin,
                      "updated_input": updated_pin, "current_input": verify_blob(current, current_blob),
                      "input_evolution": relation, "railscasts_comparison": rails_relation,
                      "collection_railscasts_comparison": compare_theme_scope_rows(original, mirror),
                      "gmate_2009": gmate_pin, "gmate_matching_attributes": len(witness),
                      "original_inline": inline_pin, "before_css_split": pre_pin,
                      "split_css": split_pin, "css_source_transfer_exact": True,
                      "first_indent_png": first_png_pin, "replacement_indent_png": new_png_pin,
                      "active_indent_png": active_png_pin, "replacement_active_png": changed_active_pin,
                      "current_css": verify_blob(css, css_blob), "png_count": len(d),
                      "license_status": "review-open"}
    family = compare_theme_scope_rows(originals["merbivore"], originals["merbivore_soft"])
    if (family["target_rows"] != 23 or family["predecessor_rows"] != 23
            or len(family["common_scopes"]) != 23 or len(family["common_names_equal"]) != 23
            or not family["common_order_equal"] or len(family["equal_settings"]) != 6):
        raise ValueError("Merbivore family relation changed")
    if (current_pngs["merbivore"][0] == current_pngs["merbivore_soft"][0]
            or current_pngs["merbivore"][1] != current_pngs["merbivore_soft"][1]):
        raise ValueError("Merbivore family PNG relation changed")
    return {"themes": rows, "family": family, "railscasts": rails_pin,
            "railscasts_mit_reference": license_pin, "railscasts_collection": mirror_pin,
            "railscasts_collection_relation": compare_theme_scope_rows(mirror, rails),
            "limitations": ["Railscasts is a strongly related source-family witness, not established exact intermediate input.",
                            "GMate port terms do not grant rights to original TextMate files.",
                            "Historical Ace tri-license and BSD wrapper do not establish contributor authority or executed relicensing consent.",
                            "Review-only MIT notice is not a new library or license assignment for Merbivore."]}



def mono_industrial_input_relation(ace, collection):
    old = b"-//Apple Computer//DTD PLIST 1.0//EN"
    new = b"-//Apple//DTD PLIST 1.0//EN"
    if ace.count(old) != 1 or collection.count(new) != 1 or ace.replace(old, new, 1) != collection:
        raise ValueError("Mono Industrial input differs beyond DOCTYPE")
    result = compare_plist(ace, collection)
    if not result["parsed_equal"] or result["external_settings_count"] != 34:
        raise ValueError("Mono Industrial parsed input relation changed")
    return {"exact_except": "DOCTYPE public identifier", **result}


def mono_industrial_research(source, fetch, source_file):
    name = "mono_industrial"
    filename = "monoindustrial.tmTheme"
    original_blob = "81f8eb701c1989e4e7257c3717a3deb05e5b6171"
    imported, imported_pin = reference("ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67",
                                      "tool/tmthemes/" + filename, original_blob, fetch)
    collection, collection_pin = reference("filmgirl/TextMate-Themes", "5f55dce00d448310305538795424ad352258ef47",
                                          filename, "3596802a4ad5740fa2fd608ceddad35fba9d46f4", fetch)
    current, actual = source_file(source, "tool/tmthemes/" + filename)
    if actual != original_blob or current != imported:
        raise ValueError("Mono Industrial current input changed")
    relation = mono_industrial_input_relation(imported, collection)
    parsed = plistlib.loads(imported)
    if parsed["uuid"] != "EEA328BA-54E5-49DC-81F3-1F25BF8AF163":
        raise ValueError("Mono Industrial UUID changed")
    rows = theme_scope_rows(imported)
    globals_ = rows["<global>"]["settings"]
    expected = {"background": "#222c28", "foreground": "#ffffff", "caret": "#ffffff",
                "invisibles": "#666c6880", "lineHighlight": "#0c0d0c40", "selection": "#91999466"}
    if globals_ != expected or rows["invalid"]["settings"]["background"] != "#990000ad":
        raise ValueError("Mono Industrial source palette changed")
    early, early_pin = reference("ajaxorg/ace", "c654ffacd01e4dcdaf5d93cfeabdaa97087036ec",
                                 "src/ace/theme/MonoIndustrial.js", "964c14651d06fb13ed4647e9f66479be70f791c0", fetch)
    _, converter_pin = reference("ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67",
                                  "tool/tmtheme.js", "934c49977c8d5f64f4585a58c15d7ec941cff70c", fetch)
    _, license_pin = reference("ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67",
                                "tool/tmthemes/LICENSE", "08f1380f3a9bce3135253bc69f5861dec3dcae17", fetch)
    gmate, gmate_pin = reference("gmate/gmate", "7800175a9f685f92ea9e6a834fb2293968b6863d",
                                 "styles/Mono Industrial.xml", "a0bf3df880340ac668af2d468400ab5ccd07ff8f", fetch)
    npp, npp_pin = reference("notepad-plus-plus/notepad-plus-plus", "56a236af40108b0c736797e4631ad513fb182110",
                             "PowerEditor/installer/themes/Mono Industrial.xml",
                             "8063936338e1b6d7ebd9ff725038452c82a81f65", fetch)
    if (b"tm2gtksw2(Alexandre da Silva)" not in gmate or b"GNU Library General Public" not in gmate
            or b"Copyright (c) 2008 Fabio Zendhi Nagao" not in npp
            or b"Thanks for the original Textmate theme author." not in npp
            or b"Permission is hereby granted" not in npp):
        raise ValueError("Mono Industrial port notice changed")
    # Bounded exact named attribute witnesses, not a conversion replay.
    styles = {}
    for match in re.finditer(rb'<style\s+name="([^"]+)"([^>]*?)/>', gmate):
        styles[match[1].decode()] = {k.decode(): v.decode().lower()
                                     for k, v in re.findall(rb'(\w+)="([^"]*)"', match[2])}
    gmate_values = (("text", "background", "#222c28"), ("text", "foreground", "#ffffff"),
                    ("cursor", "foreground", "#ffffff"), ("def:comment", "foreground", "#666c68"),
                    ("def:comment", "background", "#151c19"), ("def:decimal", "foreground", "#e98800"),
                    ("def:keyword", "foreground", "#a39e64"))
    for selector, attr, value in gmate_values:
        if styles.get(selector, {}).get(attr) != value:
            raise ValueError("Mono Industrial GMate witness changed")
    c = re.search(rb'<LexerType name="c"[^>]*>(.*?)</LexerType>', npp, re.S)
    if not c:
        raise ValueError("Mono Industrial Notepad++ C lexer missing")
    styles = {}
    for match in re.finditer(rb'<WordsStyle\s+name="([^"]+)"([^>]*?)/>', c[1]):
        styles[match[1].decode()] = {k.decode(): v.decode().lower()
                                     for k, v in re.findall(rb'(\w+)="([^"]*)"', match[2])}
    npp_values = (("DEFAULT", "fgColor", "ffffff"), ("DEFAULT", "bgColor", "222c28"),
                  ("COMMENT", "fgColor", "666c68"), ("NUMBER", "fgColor", "e98800"),
                  ("OPERATOR", "fgColor", "a8b3ab"), ("INSTRUCTION WORD", "fgColor", "c23b00"),
                  ("STRING", "fgColor", "ffffff"))
    for selector, attr, value in npp_values:
        if styles.get(selector, {}).get(attr) != value:
            raise ValueError("Mono Industrial Notepad++ witness changed")
    def ace_pin(rev, path, blob):
        return reference("ajaxorg/ace", rev, path, blob, fetch)
    split, split_pin = ace_pin("8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
                              "lib/ace/theme/mono_industrial.css", "3eaf1cae368bb0a6a02f2eaeef0ba09f7a556dd3")
    first, first_pin = ace_pin("4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9",
                              "lib/ace/theme/mono_industrial.css", "8f9056bb4dfaa3a3cd1e7478c77aa6a5e13cf852")
    normal, normal_pin = ace_pin("0c1a22b3db602536878724f2a66963192f248ec7",
                                "lib/ace/theme/mono_industrial.css", "83e8bd7b3bba40d03f8e5c9a2299ca363eb48735")
    active, active_pin = ace_pin("f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
                                "src/theme/mono_industrial.css.js", "6e1cdfc9e4423797ad4c424206d135552eeaeeca")
    changed, changed_pin = ace_pin("7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
                                  "src/theme/mono_industrial.css.js", "507facfd00bbcdfe11ae9021cff0bffd9906f2d8")
    css, css_blob = source_file(source, "src/theme/mono_industrial-css.js")
    if css != changed or css_blob != changed_pin["git_blob"]:
        raise ValueError("Mono Industrial current CSS identity changed")
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    a, b, c, d = [re.findall(png, raw) for raw in (first, normal, active, css)]
    if (re.findall(png, early) or re.findall(png, split)
            or [len(x) for x in (a, b, c, d)] != [1, 1, 2, 2]
            or a[0] == b[0] or b[0] != c[0] or c[0] != d[0] or c[1] == d[1]):
        raise ValueError("Mono Industrial PNG history changed")
    # Match the four alpha settings by specific selector/declaration roles.
    # Initial names use underscores, later names use hyphens.
    alpha_rules = (("ace_selection", "background", "rgba(145,153,148,0.40)"),
                   ("ace_invisible", "color", "rgba(102,108,104,0.50)"),
                   ("ace_active-line", "background", "rgba(12,13,12,0.25)"),
                   ("ace_invalid", "background-color", "rgba(153,0,0,0.68)"))
    for selector, prop, value in alpha_rules:
        for raw in (early, css):
            compact = re.sub(rb"\s+|\\\n", b"", raw.lower()).replace(b"ace_active_line", b"ace_active-line")
            rule = re.search(rb"\." + selector.encode() + rb"\{([^}]+)\}", compact)
            if not rule or (prop + ":" + value).encode() not in rule[1]:
                raise ValueError("Mono Industrial retained alpha rule changed: " + selector)
    def rgb_prefixes(raw):
        return {match.lower().decode() for match in re.findall(rb"#([0-9a-fA-F]{6})(?:[0-9a-fA-F]{2})?\b", raw)}
    input_rgb = rgb_prefixes(imported)
    css_rgb = rgb_prefixes(css)
    css_rgb.update("".join(f"{int(value):02x}" for value in m)
                   for m in re.findall(rb"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*[\d.]+)?\)", css))
    if (len(input_rgb), len(css_rgb), len(input_rgb & css_rgb)) != (29, 21, 17):
        raise ValueError("Mono Industrial RGB-prefix evidence changed")
    return {"collection": collection_pin, "first_ace_input": imported_pin,
            "current_input": verify_blob(current, original_blob), "input_relation": relation,
            "earliest_ace_css": early_pin, "converter": converter_pin, "directory_terms": license_pin,
            "gmate_2009": gmate_pin, "gmate_matching_attributes": len(gmate_values),
            "notepadpp_2009": npp_pin, "notepadpp_matching_attributes": len(npp_values),
            "split_css": split_pin, "first_indent_png": first_pin, "replacement_indent_png": normal_pin,
            "first_active_png": active_pin, "replacement_active_png": changed_pin,
            "current_css": verify_blob(css, css_blob), "png_count": len(d),
            "retained_alpha_roles": [r[0] for r in alpha_rules],
            "input_rgb_prefix_count": len(input_rgb), "css_rgb_prefix_count": len(css_rgb),
            "common_rgb_prefixes": sorted(input_rgb & css_rgb), "css_only_rgb_prefixes": sorted(css_rgb - input_rgb),
            "license_status": "review-open",
            "limitations": ["Original author and original source grant not established.",
                            "GMate and Notepad++ are independent port witnesses, not established Ace inputs.",
                            "Copyright date 2008 is not a verified publication timestamp.",
                            "RGB-prefix counts ignore alpha; four specific roles are checked separately.",
                            "Historical source identity and later Ace licensing are not original-rights clearance."]}



def vibrant_ink_input_relation(initial, mirror, collection):
    """The two independent early witnesses differ by exactly one edit each."""
    old_selection, new_selection = b"#3833E3E0", b"#35493CE0"
    old_doctype = b"-//Apple//DTD PLIST 1.0//EN"
    new_doctype = b"-//Apple Computer//DTD PLIST 1.0//EN"
    if (mirror.count(old_selection) != 1
            or mirror.replace(old_selection, new_selection, 1) != initial):
        raise ValueError("Vibrant Ink mirror differs beyond selection")
    if (collection.count(old_doctype) != 1
            or collection.replace(old_doctype, new_doctype, 1) != initial):
        raise ValueError("Vibrant Ink collection differs beyond DOCTYPE")
    return {"mirror_exact_except": "selection", "collection_exact_except": "DOCTYPE",
            "mirror_plist": compare_plist(mirror, initial),
            "collection_plist": compare_plist(collection, initial)}


def vibrant_ink_research(source, fetch, source_file):
    filename = "Vibrant Ink.tmTheme"
    original_blob = "67d774a6bf8369d6810a2fcdd7543568e5a5f0f1"
    initial, initial_pin = reference("ajaxorg/ace", "2eea795ed9d70a8126c6527621b00040d32d32f4",
                                    "lib/ace/theme/textmate/" + filename, original_blob, fetch)
    moved, moved_pin = reference("ajaxorg/ace", "abd7a158583ae06fa95d14716977f119d8b89d15",
                                "tool/tmthemes/" + filename, original_blob, fetch)
    mirror, mirror_pin = reference("pluton1/vibrant-ink-textmate", "0ef01203b304de02afdc610d16a8d3c964aa5965",
                                  "VibrantInk.tmTheme", "1bc1b5fcd817144dcbf2b3e467101585d31db2d8", fetch)
    collection, collection_pin = reference("filmgirl/TextMate-Themes", "5f55dce00d448310305538795424ad352258ef47",
                                          filename, "c81a56f3f3aff7040bfbdbc6822c8df10e5a05bb", fetch)
    current_blob = "a1e5cf288b8fb82ef8a6d2182feef521d886aa4b"
    updated, updated_pin = reference("ajaxorg/ace", "9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea",
                                     "tool/tmthemes/" + filename, current_blob, fetch)
    current, actual = source_file(source, "tool/tmthemes/" + filename)
    if initial != moved or updated != current or actual != current_blob:
        raise ValueError("Vibrant Ink input identity changed")
    for raw in (initial, mirror, collection, current):
        if plistlib.loads(raw)["uuid"] != "4B7A9AA6-C472-4460-BA48-199E2624956B":
            raise ValueError("Vibrant Ink UUID changed")
    relation = vibrant_ink_input_relation(initial, mirror, collection)
    evolution = compare_theme_scope_rows(initial, current)
    old, new = theme_scope_rows(initial), theme_scope_rows(current)
    removed = sorted(old.keys() - new.keys())
    added = sorted(new.keys() - old.keys())
    if (evolution["target_rows"] != 37 or evolution["predecessor_rows"] != 38
            or len(evolution["common_scopes"]) != 35 or len(evolution["equal_settings"]) != 34
            or removed != ["constant.numeric.ruby", "support.function.activerecord.rails"]
            or added != ["constant.numeric", "invalid, invalid.deprecated", "support.function"]):
        raise ValueError("Vibrant Ink scope evolution changed")
    old_global, new_global = old["<global>"]["settings"], new["<global>"]["settings"]
    global_changes = {key: [old_global[key], new_global[key]] for key in old_global
                      if old_global[key] != new_global.get(key)}
    if global_changes != {"background": ["#000000", "#0f0f0f"],
                          "selection": ["#35493ce0", "#6699cc"],
                          "lineHighlight": ["#333300", "#333333"]}:
        raise ValueError("Vibrant Ink global palette changes differ")
    # Earlier independently converted ports are corroboration, not Ace inputs.
    gmate, gmate_pin = reference("gmate/gmate", "7800175a9f685f92ea9e6a834fb2293968b6863d",
                                 "styles/Vibrant Ink.xml", "6bb203a6bd847e5736e0a1896dbff544433152bd", fetch)
    npp, npp_pin = reference("notepad-plus-plus/notepad-plus-plus", "56a236af40108b0c736797e4631ad513fb182110",
                             "PowerEditor/installer/themes/Vibrant Ink.xml",
                             "610901d5ae23ffd81f9cd1e8aca99a324e91db32", fetch)
    if (b"tm2gtksw2(Alexandre da Silva)" not in gmate or b"GNU Library General Public" not in gmate
            or b"by Justin Palmer" not in npp or b"2007.11.16" not in npp
            or b"GNU Free License" not in npp):
        raise ValueError("Vibrant Ink historical port notice changed")
    styles = {}
    for match in re.finditer(rb'<style\s+name="([^"]+)"([^>]*?)/>', gmate):
        styles[match[1].decode()] = {k.decode(): v.decode().lower()
                                     for k, v in re.findall(rb'(\w+)="([^"]*)"', match[2])}
    witnesses = (("text", "background", "#000000"), ("text", "foreground", "#ffffff"),
                 ("cursor", "foreground", "#ffffff"), ("def:comment", "foreground", "#9933cc"),
                 ("def:keyword", "foreground", "#ff6600"), ("def:string", "foreground", "#66ff00"),
                 ("def:decimal", "foreground", "#339999"))
    for selector, attr, value in witnesses:
        if styles.get(selector, {}).get(attr) != value:
            raise ValueError("Vibrant Ink GMate witness changed")
    def ace_pin(rev, path, blob):
        return reference("ajaxorg/ace", rev, path, blob, fetch)
    inline, inline_pin = ace_pin("1c6de6babe4b8e031feab04dbda818384b978d3d",
                                "lib/ace/theme/vibrant_ink.js", "a6bf79215c9d0036848680076f07ea4ea3066d73")
    header, _ = historic_header(inline, b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
    if b"Michael Schwartz" not in header:
        raise ValueError("Vibrant Ink original contributor missing")
    pre, pre_pin = ace_pin("0e6bf2bd822015eeaa26d9133c2de199c59fbfdf",
                           "lib/ace/theme/vibrant_ink.js", "18c3ce2468789b206e61ed97ada4720dd7bb330d")
    pre_header, pre_body = historic_header(pre, b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
    split, split_pin = ace_pin("8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
                              "lib/ace/theme/vibrant_ink.css", "9144a27568cc8d95d8d26e9f86ba4705710b6508")
    if b"Fabian Jakobs" not in pre_header or split_css_source(pre_body) != split:
        raise ValueError("Vibrant Ink historical CSS transfer changed")
    first, first_pin = ace_pin("4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9",
                              "lib/ace/theme/vibrant_ink.css", "7aebc35c0ee20517cf250bf077e2c9bfe514e060")
    normal, normal_pin = ace_pin("0c1a22b3db602536878724f2a66963192f248ec7",
                                "lib/ace/theme/vibrant_ink.css", "d0cd2582b8cfc4693bd63a58ba67497b61894874")
    active, active_pin = ace_pin("f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
                                "src/theme/vibrant_ink.css.js", "da8c51af50ee7d9619898bf8122289c0140cc0d0")
    changed, changed_pin = ace_pin("7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
                                  "src/theme/vibrant_ink.css.js", "87b296cb71029cb8ec6a134d2ad14fb76e0c8b96")
    css, css_blob = source_file(source, "src/theme/vibrant_ink-css.js")
    if css != changed or css_blob != changed_pin["git_blob"]:
        raise ValueError("Vibrant Ink current CSS identity changed")
    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    a, b, c, d = [re.findall(png, raw) for raw in (first, normal, active, css)]
    if (re.findall(png, inline) or re.findall(png, split)
            or [len(x) for x in (a, b, c, d)] != [1, 1, 2, 2]
            or a[0] == b[0] or b[0] != c[0] or c[0] != d[0] or c[1] == d[1]):
        raise ValueError("Vibrant Ink embedded PNG history changed")
    # Retained named roles, not just free-floating palette values.
    retained = (("keyword", "#ff6600", "ace_keyword"),
                ("comment", "#9933cc", "ace_comment"),
                ("string", "#66ff00", "ace_string"),
                ("constant", "#339999", "ace_constant"),
                ("string.regexp", "#44b4cc", "ace_string.ace_regexp"),
                ("entity.other.attribute-name", "#99cc99", "ace_entity.ace_other.ace_attribute-name"))
    for scope, value, selector in retained:
        if old[scope]["settings"].get("foreground") != value:
            raise ValueError("Vibrant Ink original retained value changed: " + scope)
        rules = re.findall(rb"([^{}]+)\{([^{}]+)\}", css.lower())
        if not any(("." + selector).encode() in selectors
                   and re.search(rb"(?<![\w-])color:\s*" + value.encode() + rb"(?:\s|;|$)", body)
                   for selectors, body in rules):
            raise ValueError("Vibrant Ink CSS retained role changed: " + selector)
    # Ace port used the revised globals before the plist was updated.
    for raw in (inline, css):
        for value in (b"#0f0f0f", b"#6699cc", b"#333333"):
            if value not in raw.lower():
                raise ValueError("Vibrant Ink revised global palette missing")
    return {"initial_input": initial_pin, "moved_input": moved_pin, "mirror_2009": mirror_pin,
            "collection_2010": collection_pin, "input_relation": relation, "updated_input": updated_pin,
            "current_input": verify_blob(current, current_blob), "input_evolution": evolution,
            "removed_scopes": removed, "added_scopes": added, "global_changes": global_changes,
            "gmate_2009": gmate_pin, "gmate_matching_attributes": len(witnesses), "notepadpp_2009": npp_pin,
            "original_inline": inline_pin, "before_css_split": pre_pin, "split_css": split_pin,
            "css_source_transfer_exact": True, "first_indent_png": first_pin,
            "replacement_indent_png": normal_pin, "first_active_png": active_pin,
            "replacement_active_png": changed_pin, "current_css": verify_blob(css, css_blob),
            "png_count": len(d), "retained_color_roles": [r[0] for r in retained],
            "license_status": "review-open",
            "limitations": ["Historical HTTP provenance and contemporaneous original license not recovered; later scoped Palmer MIT confirmation recorded in R5.6e.4c, not reproduced by this public-source gate.",
                            "Historical consent for a JavaScript syntax addon does not cover the color theme.",
                            "Early port declarations are not original-source grants or evidence of Ace importing port code.",
                            "Pinned source and palette relations are not legal clearance."]}



def ordered_theme_scope_rows(raw):
    """Preserve duplicate scope occurrences and unscoped separators.

    This is a bounded row comparison, not a scope-selector parser,
    precedence calculation, or legal assessment. Keep the existing
    strict unique-scope comparator unchanged for its original callers.
    """
    parsed = plistlib.loads(raw)
    if not isinstance(parsed, dict) or not isinstance(parsed.get("settings"), list):
        raise ValueError("Expected theme settings list")
    result, counts = {}, {}
    for index, row in enumerate(parsed["settings"]):
        if not isinstance(row, dict) or not isinstance(row.get("settings"), dict):
            raise ValueError("Expected theme scope settings")
        scope = row.get("scope")
        if scope is None:
            scope = "<global>" if index == 0 else "<unscoped>"
        elif (not isinstance(scope, str) or not scope.strip()
              or scope.strip() in {"<global>", "<unscoped>"}):
            raise ValueError("Invalid theme scope")
        else:
            scope = " ".join(scope.split())
        occurrence = counts.get(scope, 0) + 1
        counts[scope] = occurrence
        settings = {key: value.lower() if isinstance(value, str)
                    and re.fullmatch(r"#[0-9A-Fa-f]+", value) else value
                    for key, value in row["settings"].items()}
        result[(scope, occurrence)] = {"name": row.get("name"), "settings": settings}
    return result


def compare_ordered_theme_scope_rows(earlier, later):
    a, b = ordered_theme_scope_rows(earlier), ordered_theme_scope_rows(later)
    common = [key for key in a if key in b]

    def label(key):
        return {"scope": key[0], "occurrence": key[1]}

    return {
        "earlier_rows": len(a), "later_rows": len(b),
        "common_rows": [label(key) for key in common],
        "common_order_equal": common == [key for key in b if key in a],
        "equal_names": [label(key) for key in common if a[key]["name"] == b[key]["name"]],
        "equal_settings": [label(key) for key in common if a[key]["settings"] == b[key]["settings"]],
        "removed": [label(key) for key in a if key not in b],
        "added": [{**label(key), **b[key]} for key in b if key not in a],
        "changed": [{**label(key), "earlier": a[key], "later": b[key]}
                    for key in common if a[key] != b[key]],
    }


def official_textmate_family_research(source, fetch, source_file):
    pins = {}
    raw = {}

    def pin(key, repo, rev, path, blob):
        raw[key], pins[key] = reference(repo, rev, path, blob, fetch)

    def tm(key, rev, filename, blob):
        pin(key, TEXTMATE, rev, "Themes/" + filename, blob)

    def ace(key, rev, path, blob):
        pin(key, "ajaxorg/ace", rev, path, blob)

    tm("pastels_early", "54c6aca1206e6b02a07d3259eabc683b0fafe33e",
       "Pastels on Dark.plist", "470b474bdb28d0e271d9bf84b45b6ddae6de6759")
    tm("pastels_author_edit", "2d56b38ff0676f8bbeab79ad794b72fcaa5c412c",
       "Pastels on Dark.plist", "da229678260ce98d457134c3f31913f2b6a9b310")
    tm("pastels_official", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b",
       "Pastels on Dark.tmTheme", "e3928606e60f437527a03eb5f96fda92cde95bf4")
    tm("twilight_first", "0abc270ac68f7c87414e90298f9248424e860995",
       "Twilight.plist", "0b7bd29fd577b6afe881e389ae63f1829a184af7")
    tm("twilight_powers", "acc947b8798bc13886899931ba2a8bde0b66d5b8",
       "Twilight.tmTheme", "14fe02115899ebb37a54553fc63d6c36f2397eef")
    tm("twilight_before_dawn", "27d498b3089908b933746baed7ffc47042f23afd",
       "Twilight.tmTheme", "7d5a406f415726b09598e2883a4b18e773875b76")
    tm("twilight_official", "c2fcd871773e33529fecd77fd484f8aa9b66fe8b",
       "Twilight.tmTheme", "a83f7ecbbe46792e321a1c823fb56d159bade152")
    tm("dawn_first", "2051f9e0de00ba461cd6f64cac770bc6eb86f9ad",
       "Dawn.tmTheme", "a6092b33d6800cbd8dac2f7b6ca9d26abfc286fc")
    tm("dawn_august", "4de4cd67024105ce3ce7381d461f6fd4f82a0a8d",
       "Dawn.tmTheme", "6f84d88977e02432b69696db17227c6638125053")
    tm("dawn_official", "2746dd84db7e3ba0d6a40000c42278854cb73460",
       "Dawn.tmTheme", "12cff9b6e2e9d6e1255678e7af2a685116c5ac32")
    for key, filename, initial_rev, current_blob in (
            ("dawn", "Dawn.tmTheme", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
             "12cff9b6e2e9d6e1255678e7af2a685116c5ac32"),
            ("pastels", "Pastels on Dark.tmTheme", "cba64d86be96864665b26e109603f021e1141e67",
             "47b836318087d53ac60db65b83c29ca07afa327f"),
            ("twilight", "Twilight.tmTheme", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
             "a5984e82e22654f4df93363c23f882645e6df3b4")):
        path = "tool/tmthemes/" + filename
        ace(key + "_import", initial_rev, path, pins[key + "_official"]["git_blob"])
        current, actual = source_file(source, path)
        if raw[key + "_official"] != raw[key + "_import"] or actual != current_blob:
            raise ValueError("Official TextMate family input identity changed: " + key)
        raw[key + "_current"] = current
        pins[key + "_current"] = {"path": path, **verify_blob(current, current_blob)}
    ace("pastels_update", "9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea",
        "tool/tmthemes/Pastels on Dark.tmTheme", "47b836318087d53ac60db65b83c29ca07afa327f")
    ace("twilight_update", "f5a5e70507374ff9e5b8baa71deff9c904bab8d3",
        "tool/tmthemes/Twilight.tmTheme", "a5984e82e22654f4df93363c23f882645e6df3b4")
    if (raw["pastels_update"] != raw["pastels_current"]
            or raw["twilight_update"] != raw["twilight_current"]
            or raw["dawn_import"] != raw["dawn_current"]):
        raise ValueError("Official TextMate family final input changed")

    comparisons = {}
    for label, earlier, later, expected in (
            ("pastels_initial_to_author_edit", "pastels_early", "pastels_author_edit", (32, 58, 30, 13)),
            ("pastels_author_edit_to_official", "pastels_author_edit", "pastels_official", (58, 58, 49, 49)),
            ("pastels_official_to_ace", "pastels_official", "pastels_current", (58, 60, 57, 45)),
            ("twilight_initial_to_official", "twilight_first", "twilight_official", (37, 42, 23, 20)),
            ("twilight_official_to_ace", "twilight_official", "twilight_current", (42, 43, 42, 42)),
            ("twilight_before_dawn_to_dawn_first", "twilight_before_dawn", "dawn_first", (42, 33, 19, 1)),
            ("twilight_current_to_dawn_current", "twilight_current", "dawn_current", (43, 32, 19, 0)),
            ("pastels_official_to_twilight_current", "pastels_official", "twilight_current", (58, 43, 9, 0)),
            ("pastels_current_to_twilight_current", "pastels_current", "twilight_current", (60, 43, 10, 1))):
        comparison = compare_ordered_theme_scope_rows(raw[earlier], raw[later])
        counts = (comparison["earlier_rows"], comparison["later_rows"],
                  len(comparison["common_rows"]), len(comparison["equal_settings"]))
        if counts != expected:
            raise ValueError("Official TextMate family scope relation changed: " + label)
        comparisons[label] = comparison
    tw = comparisons["twilight_official_to_ace"]
    if (tw["removed"] or tw["changed"] or not tw["common_order_equal"]
            or len(tw["added"]) != 1
            or tw["added"][0]["scope"] != "entity.name.function, support.function.any-method"
            or tw["added"][0]["settings"] != {"fontStyle": "bold", "foreground": "#ac885b"}):
        raise ValueError("Twilight added function row changed")
    p, t, p_old = [ordered_theme_scope_rows(raw[k]) for k in
                   ("pastels_current", "twilight_current", "pastels_official")]
    shared_globals = {key: value for key, value in p[("<global>", 1)]["settings"].items()
                      if value == t[("<global>", 1)]["settings"].get(key)}
    if shared_globals != {"caret": "#a7a7a7", "invisibles": "#ffffff40",
                          "lineHighlight": "#ffffff08", "selection": "#ddf0ff33"}:
        raise ValueError("Pastels/Twilight shared global settings changed")
    if any(p_old[("<global>", 1)]["settings"].get(k) == v for k, v in shared_globals.items()):
        raise ValueError("Pastels inherited global values were already present")
    if (p[("keyword.markup.attribute-name", 1)]["settings"] ==
            p[("keyword.markup.attribute-name", 2)]["settings"]
            or t[("<unscoped>", 1)]["settings"] != {}):
        raise ValueError("Duplicate or unscoped row evidence changed")

    ace("dawn_first_css", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
        "src/ace/theme/Dawn.js", "d1167a67ac074639ee4d62cbc10f264b1bf4184a")
    ace("twilight_first_css", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
        "src/ace/theme/Twilight.js", "05a94a13dd38ba1162a19cde2815b5a46730806c")
    ace("initial_converter", "242cfb76eb3eb68d3ad8806c98b1e79428eac336",
        "tool/tmtheme.js", "0540a3766b92c38f79c507c4b4d5e5cf69addd9a")
    for marker in (b'"Dawn": "Dawn"', b'"Twilight": "Twilight"'):
        if marker not in raw["initial_converter"]:
            raise ValueError("Historical converter mapping changed")
    ace("twilight_before_pastel_css", "832e4402d621b877514ce29adcf998149204eed3",
        "lib/ace/theme/twilight.js", "ea5f0ecaaf47ab31f9a15ac06641a300a92834e4")
    ace("pastel_first_css", "f6cae22c2c431692ee7a1160edb473170b8f2fe4",
        "lib/ace/theme/pastel_on_dark.js", "c3fa64e89d0dae8fba580b77e64c82a709cd7b20")
    header, _ = historic_header(raw["pastel_first_css"], b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
    if "André Fiedler".encode("utf-8") not in header:
        raise ValueError("Pastel initial Ace author marker changed")

    def blocks(body, theme):
        if body.count(b'var cssText = "') != 1:
            raise ValueError("Expected historical inline CSS")
        css = split_css_source(body.replace(b'var cssText = "', b'exports.cssText = "', 1))
        result = {}
        for match in re.finditer(rb"([^{}]+)\{([^{}]*)\}", css):
            for selector in match[1].strip().split(b","):
                key = re.sub(rb"^\.ace-" + theme + rb"(?=\s|\.|$)",
                             b".ace-theme", selector.strip())
                value = re.sub(rb"\s*([:;,])\s*", rb"\1", match[2].strip())
                value = re.sub(rb"\s+", b" ", value).removesuffix(b";")
                if key in result:
                    raise ValueError("Unexpected duplicate historic CSS selector")
                result[key] = value
        return result

    a = blocks(raw["pastel_first_css"], b"pastel-on-dark")
    b = blocks(raw["twilight_before_pastel_css"], b"twilight")
    common = [key for key in a if key in b]
    equal = [key for key in common if a[key] == b[key]]
    nonempty = [key for key in equal if a[key]]
    if (len(a), len(b), len(common), len(equal), len(nonempty)) != (35, 35, 35, 24, 17):
        raise ValueError("Initial Pastel/Twilight CSS relation changed")
    historical_css = {"pastel_selectors": len(a), "twilight_selectors": len(b),
                      "common_selectors": len(common),
                      "equal_blocks": [key.decode() for key in equal],
                      "equal_nonempty_blocks": [key.decode() for key in nonempty]}

    png = rb"data:image/png;base64,([A-Za-z0-9+/=]+)"
    png_rows = {}
    active_2022 = {}
    active_current = {}
    for name, split_blob, first_blob, normal_blob, active_blob, final_blob in (
            ("dawn", "86fe47dd20cbef142fc2d6a7603e9935c837d963",
             "d26edebfb8326307b97b0c89686bb626d0350a00",
             "2857035d6b154c6e2075276e2a8f23aeaff4cbdf",
             "a691c26bbbee1020423deb5a4fff20db667003bc", "a691c26bbbee1020423deb5a4fff20db667003bc"),
            ("pastel_on_dark", "31460fb7a8922924296d951a8d500147982bac2b",
             "104d516875841f4b975ae72f8e4b91d47206b7b3",
             "729a7b65a4c24b4c7f991612a8450f849b5f2c7c",
             "16b2a1fabba424a9abb7f62f7bd047d3443c55a5", "a7eb58a309b2202cbc619a47e615c40bd7055897"),
            ("twilight", "a9637b09fc2aa8218e667dd9ddff743def863f11",
             "6b7df599d76336327023fbd4afd0d9ac5128fe2f",
             "5ee32e93ad0e53bc877cf65d644fb65d78fe92db",
             "99d526f9fb35f6a6428612d63804ee30b8d2aa7b", "bf76dda502d36d459c63bc43989775f0c12c5062")):
        keys = []
        for label, rev, path, blob in (
                ("split", "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
                 "lib/ace/theme/" + name + ".css", split_blob),
                ("first_normal", "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9",
                 "lib/ace/theme/" + name + ".css", first_blob),
                ("replacement_normal", "0c1a22b3db602536878724f2a66963192f248ec7",
                 "lib/ace/theme/" + name + ".css", normal_blob),
                ("first_active", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
                 "src/theme/" + name + ".css.js", active_blob),
                ("after_2023", "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
                 "src/theme/" + name + ".css.js", final_blob)):
            key = name + "_" + label
            ace(key, rev, path, blob)
            keys.append(key)
        current, actual = source_file(source, "src/theme/" + name + "-css.js")
        if current != raw[keys[-1]] or actual != final_blob:
            raise ValueError("Official family current CSS drift: " + name)
        split, first, normal, active, final = [re.findall(png, raw[key]) for key in keys]
        if (list(map(len, (split, first, normal, active, final))) != [0, 1, 1, 2, 2]
                or first[0] == normal[0] or normal[0] != active[0] or active[0] != final[0]
                or (active[1] == final[1]) != (name == "dawn")):
            raise ValueError("Official family PNG lineage drift: " + name)
        active_2022[name], active_current[name] = active[1], final[1]
        png_rows[name] = {"history": keys, "current": verify_blob(current, final_blob),
                          "active_replaced_in_2023": active[1] != final[1]}
    if (len(set(active_2022.values())) != 1
            or active_current["pastel_on_dark"] != active_current["twilight"]
            or active_current["dawn"] == active_current["twilight"]):
        raise ValueError("Official family shared PNG relations changed")
    return {"pins": pins, "comparisons": comparisons,
            "pastels_twilight_shared_globals": shared_globals,
            "pastel_twilight_historical_css": historical_css, "png_history": png_rows,
            "license_status": "review-open",
            "limitations": ["Original SVN license bytes at 2005-2006 contributions not recovered.",
                            "Official repository and direct author contributions are positive evidence, not automatic clearance.",
                            "Duplicate-preserving row and CSS comparisons are not full converter replay."]}



def standard_css_blocks(raw):
    """Bounded flat-rule comparison; preserve multiplicities and declarations.

    Accept the inspected separate CSS or its literal CommonJS wrapper.
    Normalize only whitespace, old ace_ class spelling and theme prefix.
    Not a general CSS parser, cascade evaluation or rights determination.
    """
    css = re.sub(rb"/\*[\s\S]*?\*/", b"", raw).strip()
    if css.startswith(b"module.exports = \x60"):
        if not css.endswith(b"\x60;"):
            raise ValueError("Unexpected CSS module terminator")
        css = css[len(b"module.exports = \x60"):-2]
    result = []
    end = 0
    for match in re.finditer(rb"([^{}]+)\{([^{}]*)\}", css):
        if css[end:match.start()].strip():
            raise ValueError("Unexpected non-flat CSS")
        end = match.end()
        for selector in match[1].strip().split(b","):
            key = re.sub(rb"^\.ace-[\w-]+", b".ace-theme", selector.strip())
            key = re.sub(rb"\.ace_[\w-]+", lambda m: m[0].replace(b"_", b"-"), key)
            key = re.sub(rb"\s+", b" ", key)
            value = re.sub(rb"\s*([:;,])\s*", rb"\1", match[2].strip())
            value = re.sub(rb"\s+", b" ", value).removesuffix(b";")
            result.append((key, value))
    if css[end:].strip() or not result:
        raise ValueError("Incomplete flat CSS comparison")
    return result


def compare_standard_theme_css(earlier, later):
    from collections import Counter
    a, b = standard_css_blocks(earlier), standard_css_blocks(later)
    common = Counter(k for k, _ in a) & Counter(k for k, _ in b)
    equal = Counter(a) & Counter(b)
    return {"earlier_rows": len(a), "later_rows": len(b),
            "common_rows": sum(common.values()), "equal_blocks": sum(equal.values()),
            "equal_nonempty_blocks": sum(n for (_, body), n in equal.items() if body)}


def space_chaos_css(raw):
    # Inspect the minified literal only; never evaluate the historical JS.
    matches = re.findall(rb'b\.cssText="([^"]*)",b\.cssClass', raw)
    if len(matches) != 1 or b"\\" in matches[0]:
        raise ValueError("Unexpected Space Editor CSS literal")
    return matches[0]


def space_chaos_history(snapshots, initial, current):
    """Five exact pre-port CSS change points; compare without attributing authorship."""
    from collections import Counter
    import base64

    if len(snapshots) != 5:
        raise ValueError("Space Editor change point census drift")
    css = [space_chaos_css(raw) for raw in snapshots]
    transitions = [compare_standard_theme_css(a, b) for a, b in zip(css, css[1:])]
    first = [compare_standard_theme_css(a, initial) for a in css]
    retained = [compare_standard_theme_css(a, current) for a in css]

    def counts(rows):
        return [(r["earlier_rows"], r["later_rows"], r["common_rows"], r["equal_blocks"])
                for r in rows]

    if (counts(transitions) != [(54, 55, 54, 51), (55, 55, 55, 53),
                               (55, 55, 55, 50), (55, 55, 55, 52)]
            or counts(first) != [(54, 34, 32, 27), (55, 34, 33, 29), (55, 34, 33, 29),
                                 (55, 34, 33, 31), (55, 34, 33, 31)]
            or counts(retained) != [(54, 42, 30, 22), (55, 42, 30, 23), (55, 42, 30, 23),
                                    (55, 42, 30, 25), (55, 42, 30, 25)]):
        raise ValueError("Space Editor historical CSS relation changed")
    stable = Counter(standard_css_blocks(current))
    for snapshot in css:
        stable &= Counter(standard_css_blocks(snapshot))
    if sum(stable.values()) != 22 or any(not body for _, body in stable):
        raise ValueError("Space Editor stable retained CSS relation changed")
    images = [[{"bytes": len(png), "sha256": sha(png)}
               for png in (base64.b64decode(value, validate=True) for value in
                           re.findall(rb"data:image/png;base64,([A-Za-z0-9+/=]+)", raw))]
              for raw in snapshots + [initial, current]]
    expected_images = [{"bytes": 340, "sha256": "d631409e41aebec94f9b4a9ab4e0e872c7622d7be9b65b143575efcd43acd6fd"},
                       {"bytes": 478, "sha256": "4aabb2174f650b9c2d9d2e6762766be00aa44b098704dbeae053658b762c4ab3"}]
    if images != [expected_images, expected_images, [], [], [], [], []]:
        raise ValueError("Space Editor historical image relation changed")
    return {"transitions": transitions, "vs_first_ace": first, "vs_retained_ace": retained,
            "stable_retained_nonempty_rows": sum(stable.values()),
            "stable_retained_selectors": sorted(k.decode("ascii") for (k, _), n in stable.items() for _ in range(n)),
            "embedded_pngs": images, "authority_status": "review-open"}


def remaining_standard_theme_research(source, fetch, source_file):
    import base64

    pins, raw, comparisons, graphics = {}, {}, {}, {}
    ace_repo = "ajaxorg/ace"

    def pin(key, repo, rev, path, blob):
        raw[key], pins[key] = reference(repo, rev, path, blob, fetch)

    def ace(key, rev, path, blob):
        pin(key, ace_repo, rev, path, blob)

    def comparison(key, earlier, later, expected):
        result = compare_standard_theme_css(earlier, later)
        actual = tuple(result[k] for k in ("earlier_rows", "later_rows", "common_rows", "equal_blocks"))
        if actual != expected:
            raise ValueError("Standard theme CSS relation changed: " + key)
        comparisons[key] = result

    # Seven pinned initial (or separately extracted) CSS snapshots, later
    # normal-indent boundaries, active-indent addition and current literal CSS.
    rows = (
        ("ambiance", "df4816a769c0ddc5a8453b27054a550862a41f0e",
         "fba5dcc35a08302984c7b43278d2099c51e7109c",
         "a6ce721d92867ac5791814076f9da79f642de287", "6468d9b4fe66325a8a7cf85fbf50314f67a2f9e2",
         "49b32141bad534677926b7096fb4596cc0097a66", "90a803b6e0bb638735b827cc34bc17b2d275c925",
         (51, 54, 42, 37), (1, 2, 3), True),
        ("chaos", "ba4c463ba9f7190c53d7455cead138a4ddea6bff",
         "a2b6c9eb8a3528188e3a7a6a97e540f6e14dc174",
         "3d2e291c0c225c071635cee10ba0ec0f0859ce53", "e45c95c7b3ed1eecf0884a7fab8d6443490e0c9f",
         "503669d5dc8e82e82ffbc3ed7c91a8c90ab28125", "503669d5dc8e82e82ffbc3ed7c91a8c90ab28125",
         (34, 42, 31, 28), (0, 0, 0), False),
        ("crimson_editor", "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
         "e38910aae60a4389f9a5945ef80ac19677bb093b",
         "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9", "433ed071874831f85b192bb5e00539027a8a2d6c",
         "c8a14e18b589fa4b34714e4413e67bd6ab660211", "c8a14e18b589fa4b34714e4413e67bd6ab660211",
         (36, 36, 12, 10), (0, 1, 2), False),
        ("eclipse", "8a3e7b0f00e7cf7e0f10e693f0502a3da6920576",
         "c39a8470aed38b147838717337b9f3e85b4fb33c",
         "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9", "55c34f899595b57d77127402cf14a9952361fe93",
         "628885d08f0c891aca6f3471dfbcdc74953cd898", "628885d08f0c891aca6f3471dfbcdc74953cd898",
         (27, 30, 8, 5), (0, 1, 2), False),
        ("gob", "75c000988ba29a7ed447d7dc7ebf9857cb5a664b",
         "2c2b50de80de07cebedca07767f313456782fa75",
         "f27feef9b5af3122c28912c098e120f8f8268158", "b31f914586dc5f4514d3f9cadf0e02dc451f85f5",
         "1e72cff638d49b3a3db00746ebee560d86460fd3", "56f17f37b9dadb1222db242de6e2d3f68efd1249",
         (38, 39, 38, 38), (1, 1, 2), True),
        ("sqlserver", "ede82e7137516dcc0f4e6afa155fa4e93f8d35c4",
         "a752280d25d1e8953a0e3ad471baa83330e48d72",
         "cd1c5a42c9d8a92e50d53f49146feb9ff85486aa", "ff6d1e1c10bd9de1079d3e9f4d343daba2d0e19c",
         "e3aa79f48b96030387ba0613018437791933a786", "e3aa79f48b96030387ba0613018437791933a786",
         (47, 43, 35, 25), (1, 1, 2), False),
        ("terminal", "1042f2a1060a6b3f791ac13a6a4d0270bbf59bc6",
         "911ef755fcf881033c76b1e4f4954197809e5faf",
         "0c1a22b3db602536878724f2a66963192f248ec7", "e6a94acab2bb2d70c48c24bfd6a672a90056c6f7",
         "8c38e6d7a986df01620a58714010ca8121f021f1", "ec889ae9034988e2668d7a4cb51bde485bc1866d",
         (45, 45, 40, 36), (1, 1, 2), True),
    )

    def pngs(data):
        return [base64.b64decode(value, validate=True) for value in
                re.findall(rb"data:image/png;base64,([A-Za-z0-9+/=]+)", data)]

    for name, rev, blob, normal_rev, normal_blob, active_blob, final_blob, expected, counts, replaced in rows:
        path = "lib/ace/theme/" + name + ".css"
        ace(name + "_initial", rev, path, blob)
        ace(name + "_normal", normal_rev, path, normal_blob)
        path = "src/theme/" + name + ".css.js"
        ace(name + "_active_2022", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a", path, active_blob)
        ace(name + "_after_2023", "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a", path, final_blob)
        current, current_blob = source_file(source, "src/theme/" + name + "-css.js")
        if current_blob != final_blob or current != raw[name + "_after_2023"]:
            raise ValueError("Standard theme current CSS drift: " + name)
        raw[name + "_current"] = current
        comparison(name + "_initial_current", raw[name + "_initial"], current, expected)
        initial, normal, active, final = [pngs(raw[name + "_" + suffix]) for suffix in
                                          ("initial", "normal", "active_2022", "after_2023")]
        if (tuple(map(len, (initial, normal, active))) != counts or len(final) != counts[-1]
                or active[:-1] != final[:-1] or bool(active and active[-1] != final[-1]) != replaced
                or (normal and active[:len(normal)] != normal)):
            raise ValueError("Standard theme PNG history changed: " + name)
        if any(not url.strip(b" \t\"'").startswith(b"data:image/png;base64,")
               for url in re.findall(rb"url\(([^)]*)\)", current)):
            raise ValueError("Unexpected external current theme image URL")
        graphics[name] = {"initial_count": len(initial), "normal_boundary_count": len(normal),
                          "current_count": len(final), "active_replaced_2023": replaced,
                          "current": [sha(image) for image in final]}

    pin("sky_css", "Gozala/sky-edit", "f30d568501478254e9533e7ff1c19d0e6b5a0e2f",
        "data/theme.css", "e2db3a7fb4453e717ab8d00f7ffaa1640334cbc8")
    pin("sky_noise", "Gozala/sky-edit", "f30d568501478254e9533e7ff1c19d0e6b5a0e2f",
        "data/noise.png", "432e05bfd1ad12acf98c5c9b7fc4bfca2f817e25")
    pin("sky_noise_first", "Gozala/sky-edit", "88d24bb15e0a63e3629aa200896e8b05cb3e1889",
        "data/noise.png", "432e05bfd1ad12acf98c5c9b7fc4bfca2f817e25")
    pin("sky_package", "Gozala/sky-edit", "f30d568501478254e9533e7ff1c19d0e6b5a0e2f",
        "package.json", "f2b5117c61438ab2356ee250b3ac6f61d1272c00")
    pin("codemirror_first", "codemirror/codemirror5", "28a2d8f3c66914678be5b6ca8292fa657e97b724",
        "theme/ambiance.css", "ce13212c754456cfc67ff08b6fd0fc8e2f1ae345")
    pin("codemirror_before_ace", "codemirror/codemirror5", "2151b96b3291496a6a2debffa2de188ccb2ae362",
        "theme/ambiance.css", "9902ecad7069d05cda5f10e05d8b64997ce3abe5")
    pin("codemirror_license", "codemirror/codemirror5", "2151b96b3291496a6a2debffa2de188ccb2ae362",
        "LICENSE", "3916e96b2dd2b96c863f9cd8e9709109f67512ed")
    noise = raw["sky_noise"]
    if (raw["sky_noise_first"] != noise or len(noise) != 17742
            or noise[:24] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\xc8\x00\x00\x00\xc8"
            or any(pngs(raw[key]) != [noise] for key in
                   ("codemirror_first", "codemirror_before_ace", "ambiance_initial"))
            or pngs(raw["ambiance_current"])[0] != noise):
        raise ValueError("Ambiance historical noise texture identity changed")
    if (b'"type" : "MIT"' not in raw["sky_package"]
            or b"Copyright (C) 2012 by Marijn Haverbeke" not in raw["codemirror_license"]
            or b"glyphicons-halflings.png" not in raw["sky_css"]
            or b"glyphicons" in raw["ambiance_current"]):
        raise ValueError("Ambiance source or notice evidence changed")
    comparison("sky_ace_initial", raw["sky_css"], raw["ambiance_initial"], (81, 51, 48, 43))
    comparison("sky_ace_current", raw["sky_css"], raw["ambiance_current"], (81, 54, 41, 34))

    pin("space_first", "chaoscollective/Space_Editor", "a3bfaa44505faf41c6f3f5f450138cb6be0035ac",
        "public/js/theme-chaos.js", "b02f6604e8e7d7d76601694ff38644caa8c0f553")
    pin("space_january_update", "chaoscollective/Space_Editor", "f5323dc67a68bc6f0e0edde87fd9b10b37cf18f5",
        "public/js/theme-chaos.js", "371192f615239d47238f69d15a62c647f736ae6a")
    pin("space_march_update", "chaoscollective/Space_Editor", "45dc19c03363f812d0df37f576f0db192cc1d100",
        "public/js/theme-chaos.js", "dcb05ee6a28da4d0751d03c0d76286cd748eeca0")
    pin("space_may_update", "chaoscollective/Space_Editor", "d0fa8ecf19cb2b2446cc9b18818459722ac7b722",
        "public/js/theme-chaos.js", "3bfcca8cacdce9f7d49e378a86cdf08c3edbdd06")
    pin("space_may_final", "chaoscollective/Space_Editor", "6178b182a1b9548b9bc42b44edf345bf00cb88d9",
        "public/js/theme-chaos.js", "5db6d481f0644ad98230ef47ef55161d80be8440")
    pin("space_before_ace", "chaoscollective/Space_Editor", "c7a9a38cbac8cb7bc0bde19e78e7c78b78273b5f",
        "public/js/theme-chaos.js", "5db6d481f0644ad98230ef47ef55161d80be8440")
    if raw["space_may_final"] != raw["space_before_ace"]:
        raise ValueError("Space Editor pre-port bytes changed after May update")
    space_history = space_chaos_history([raw[k] for k in ("space_first", "space_january_update",
        "space_march_update", "space_may_update", "space_may_final")], raw["chaos_initial"], raw["chaos_current"])
    space_css = space_chaos_css(raw["space_before_ace"])
    comparison("space_ace_initial", space_css, raw["chaos_initial"], (55, 34, 33, 31))
    comparison("space_ace_current", space_css, raw["chaos_current"], (55, 42, 30, 25))

    ace("crimson_first", "3ce714ebd42c0bd0a887f4ec4a63fd6ad844cd59",
        "lib/ace/theme/crimson_editor.js", "e48349ceb20ee7635797854db1d20ff568abc658")
    ace("crimson_presplit", "0e6bf2bd822015eeaa26d9133c2de199c59fbfdf",
        "lib/ace/theme/crimson_editor.js", "c098153754b2cad51ca54be3129dcf504d32d5f7")
    _, body = historic_header(raw["crimson_presplit"], b"Version: MPL 1.1/GPL 2.0/LGPL 2.1")
    if split_css_source(body) != raw["crimson_editor_initial"]:
        raise ValueError("Crimson Editor exact CSS split changed")
    ace("eclipse_early", "fe837c321a2c1fba90ca62cc77386ed6cd7532c5",
        "css/eclipse.css", "5206e22a30f0a4647db7e8c09c3aab394a1d9e7d")
    ace("eclipse_renamed", "140d80a15ea8bf28b605fed68d77acfa48a6acd9",
        "src/ace/theme/eclipse.css", "91cb5ee599ca1e5815464438352dbe2c9101045f")
    ace("eclipse_inline", "db7575829c87ccfa7407b2162220cd3d7d580d53",
        "lib/ace/theme/eclipse.js", "c97ae0d0a09d67aaa283924fa964be257ffc8ec8")
    for value in (b"127, 0, 85", b"42, 0, 255", b"63, 95, 191", b"104, 104, 91", b"181, 213, 255"):
        if value not in raw["eclipse_early"] or value not in raw["eclipse_current"]:
            raise ValueError("Eclipse retained RGB roles changed")

    ace("terminal_tomorrow_parent", "c17238765bc457e4940b259b0d5300e1cd577125",
        "lib/ace/theme/tomorrow_night_bright.css", "065e2f001529be4161c9e4044483a2cb058e8327")
    ace("sqlserver_chrome_parent", "f0b3aa0a6f697898fb07a36a92019b0db5902b4e",
        "lib/ace/theme/chrome.css", "c91e802afeb05d3d6f9e1c0d4af1bd4f8d4a2878")
    ace("gob_twilight_parent", "9357d1f95277b105e3101e75d1f3c3c077b5f9c0",
        "lib/ace/theme/twilight.css", "ae353dae6248a3cfd55c9596f893f5ade0e74e45")
    comparison("tomorrow_terminal_initial", raw["terminal_tomorrow_parent"], raw["terminal_initial"], (45, 45, 45, 29))
    comparison("tomorrow_terminal_current", raw["terminal_tomorrow_parent"], raw["terminal_current"], (45, 45, 40, 24))
    comparison("chrome_sqlserver_initial", raw["sqlserver_chrome_parent"], raw["sqlserver_initial"], (39, 47, 38, 37))
    comparison("chrome_sqlserver_current", raw["sqlserver_chrome_parent"], raw["sqlserver_current"], (39, 43, 33, 23))
    comparison("twilight_gob_initial", raw["gob_twilight_parent"], raw["gob_initial"], (38, 38, 38, 5))
    for value in (b"#E78C45", b"#7AA6DA", b"#E7C547", b"#B9CA4A", b"#D54E53"):
        if value not in raw["terminal_tomorrow_parent"] or value not in raw["terminal_current"]:
            raise ValueError("Terminal retained Tomorrow palette changed")
    light = [pngs(raw[name + "_current"]) for name in ("crimson_editor", "eclipse", "sqlserver")]
    if not light[0] == light[1] == light[2]:
        raise ValueError("Shared light-theme PNG relation changed")
    dark = [pngs(raw[name + "_current"])[-1] for name in ("ambiance", "gob", "terminal")]
    if not dark[0] == dark[1] == dark[2]:
        raise ValueError("Shared dark-theme active PNG relation changed")
    return {"pins": pins, "comparisons": comparisons, "graphics": graphics,
            "space_chaos_history": space_history,
            "ambiance_noise_sha256": sha(noise), "ambiance_noise_git_blob": git_blob_sha1(noise),
            "license_status": "review-open",
            "limitations": ["Flat-rule multiset comparison, not cascade or complete converter replay.",
                            "Space Editor permission is documented in issue #9, not a new automatic grant.",
                            "Exact image lineage is not proof of original texture authorship.",
                            "No inference of proprietary editor file import from names or visual inspiration."]}


def historic_header(raw, marker):
    start = b"/* ***** BEGIN LICENSE BLOCK *****"
    end = b"***** END LICENSE BLOCK ***** */\n\n"
    if not raw.startswith(start) or raw.count(end) != 1:
        raise ValueError("Unexpected historical theme header boundary")
    header, body = raw.split(end, 1)
    if marker not in header or not body.startswith(b"define("):
        raise ValueError("Unexpected historical theme license or body")
    return header + end, body


def split_css_source(raw):
    # This is a physical source-text relation, not a JS string decoder.
    # Only the observed backslash/LF continuation is accepted.
    prefix = b'exports.cssText = "'
    if raw.count(prefix) != 1:
        raise ValueError("Expected unique historical CSS assignment")
    tail = raw.split(prefix, 1)[1]
    # Match only the literal and its own terminator. Later JS statements
    # may independently end in a quote and semicolon.
    match = re.match(rb'((?:\\\n|[^"\\\r\n])*)";(?=\n|$)', tail)
    if match is None:
        raise ValueError("Unexpected historical CSS literal terminator")
    literal = match.group(1)
    restored = literal.replace(b"\\\n", b"\n")
    if b"\\" in restored or b'"' in restored or b"\r" in restored:
        raise ValueError("Unexpected historical CSS escape")
    return restored


def historic_license_research(fetch, source, source_file):
    old_marker = b"Version: MPL 1.1/GPL 2.0/LGPL 2.1"
    bsd_marker = b"Distributed under the BSD license:"
    rows = []
    def pin(revision, name, blob, ext="js"):
        return reference("ajaxorg/ace", revision,
                         "lib/ace/theme/" + name + "." + ext, blob, fetch)
    for name, old_blob, header_blob, pre_split_blob, css_blob, split_blob, bsd_blob in HISTORIC_THEME_LICENSES:
        early = "clouds_mignight" if name == "clouds_midnight" else name
        old, old_pin = pin(HEADER_PARENT, early, old_blob)
        licensed, header_pin = pin(HEADER_COMMIT, early, header_blob)
        header, body = historic_header(licensed, old_marker)
        if body != old:
            raise ValueError("Historical header-only relation failed: " + name)
        inline = b'var cssText = "' in body
        if inline != (name not in {"eclipse", "textmate"}):
            raise ValueError("Historical inline CSS scope drift: " + name)
        pre_split, pre_split_pin = pin(SPLIT_PARENT, name, pre_split_blob)
        _, pre_split_body = historic_header(pre_split, old_marker)
        css, css_pin = pin(SPLIT_COMMIT, name, css_blob, "css")
        if split_css_source(pre_split_body) != css:
            raise ValueError("Historical CSS extraction differs: " + name)
        wrapper, split_pin = pin(SPLIT_COMMIT, name, split_blob)
        _, wrapper_body = historic_header(wrapper, old_marker)
        if ("./" + name + ".css").encode() not in wrapper_body:
            raise ValueError("Historical CSS wrapper reference differs: " + name)
        bsd, bsd_pin = pin(BSD_COMMIT, name, bsd_blob)
        _, bsd_body = historic_header(bsd, bsd_marker)
        if bsd_body != wrapper_body:
            raise ValueError("BSD wrapper body differs: " + name)
        rows.append({"theme": name, "pre_header": old_pin, "licensed_2010": header_pin,
                     "header_only": True, "inline_css_2010": inline,
                     "licensed_before_split": pre_split_pin, "split_css": css_pin,
                     "split_wrapper": split_pin, "bsd_wrapper": bsd_pin,
                     "css_source_transfer_exact": True, "bsd_wrapper_body_equal": True,
                     "disposition": "excluded-reassessment-open" if name in {"kr_theme", "kuroir", "monokai", "dracula"} else "retained-review-open"})
    root, root_pin = reference("ajaxorg/ace", BSD_COMMIT, "LICENSE",
                               "4760be2a6220cf545129b233e20574f2a7bb630e", fetch)
    current, _ = source_file(source, "LICENSE")
    if root != current:
        raise ValueError("Historical BSD root license differs from current")
    return {"themes": rows, "bsd_root_license": root_pin,
            "limitations": ["Header declarations do not prove authority over third-party inputs.",
                            "CSS transfer is source-text equality, not runtime JS decoding.",
                            "Later changes and original-input license exceptions remain separate.",
                            "krTheme and Kuroir remain physically excluded; reassessment is not restoration."]}



# Remaining wrappers in the September 2012 relicensing merge tree.
# These pins establish a wrapper declaration, not an inline CSS grant.
ADDITIONAL_BSD_THEME_WRAPPERS = (
    ("chrome", "4f26b06c45ebd09b24b9238ace0fd1705f4ff70f"),
    ("crimson_editor", "943930d9ec067b2d08c7c803685638bfbdd1a2c7"),
    ("dreamweaver", "25a7fcba3157c7004746b1d128d9077b3523b48e"),
    ("github", "b5839dd40a0c70a3eed3158bcce67bd0a013572f"),
    ("merbivore", "254fdad0827be303d323331f9f0115a1e4ecb783"),
    ("merbivore_soft", "d5e7dbbd0333c3f2e33161e0b26b7dfbbf88a226"),
    ("pastel_on_dark", "2867215093c3388a777910d06ed8cdcfd10f3933"),
    ("solarized_dark", "2b09b3378bada7b233c822fa5c32e4a99cd9028c"),
    ("solarized_light", "e4095c1e4f274b8b0b3552f93e96517f10b755b3"),
    ("tomorrow", "e740a080243df08ea074d3b1fc6e47fcc989579f"),
    ("tomorrow_night", "b943b414ef5f9e2fdad5e6c9182d46ba40e5cdef"),
    ("tomorrow_night_blue", "e3874f09029f430cbf61112be1cac46fab744ee1"),
    ("tomorrow_night_bright", "5f18ee4496108add8797f9b740a7fd1057b6fb25"),
    ("tomorrow_night_eighties", "fff11892a272cb6eef01c4fe895c711066b7484f"),
    ("vibrant_ink", "28bd0496a30b9adbb47f1c8a68959623204e7b56"),
)


def additional_bsd_wrappers(fetch):
    rows = []
    for name, blob in ADDITIONAL_BSD_THEME_WRAPPERS:
        raw, pin = reference("ajaxorg/ace", BSD_COMMIT,
                             "lib/ace/theme/" + name + ".js", blob, fetch)
        header, body = historic_header(raw, b"Distributed under the BSD license:")
        if (b"Copyright (c) 2010, Ajax.org B.V." not in header or
                ("./" + name + ".css").encode() not in body):
            raise ValueError("Unexpected historical BSD wrapper: " + name)
        rows.append({"theme": name, "wrapper": pin,
                     "declaration": "BSD-3-Clause", "css_scope": "separate-file",
                     "license_status": "review-open"})
    return rows


def krtheme_input_relation(original, imported):
    # Only these two exact value substitutions are permitted. Do not
    # collapse metadata, scopes, whitespace or unrelated settings.
    changes = ((b"<string>#000000</string>", b"<string>#0B0A09</string>"),
               (b"<string>#E97A5459</string>", b"<string>#FFB16F52</string>"))
    expected = original
    for old, new in changes:
        if expected.count(old) != 1:
            raise ValueError("Unexpected krTheme original color multiplicity")
        expected = expected.replace(old, new, 1)
    if expected != imported:
        raise ValueError("Unexpected krTheme input relation")
    return {"exact_except": ["background", "invisibles"],
            "plist": compare_plist(original, imported),
            "disposition": "excluded-reassessment-open"}


def krtheme_reassessment(fetch, source, source_file):
    original, origin_pin = reference("kennethreitz-archive/krTheme.tmTheme",
        "ec21b6d65a3d38d699b47b76026b2746f38d1681", "krTheme.tmTheme",
        "6b4da423a8e7a9f005ed0cd20436a74bd2d1def4", fetch)
    imported, import_pin = reference("ajaxorg/ace",
        "cba64d86be96864665b26e109603f021e1141e67", "tool/tmthemes/krTheme.tmTheme",
        "65c5c9b6aac1d42dc65c1ee537093404fe207b64", fetch)
    current, blob = source_file(source, "tool/tmthemes/krTheme.tmTheme")
    if current != imported or blob != "65c5c9b6aac1d42dc65c1ee537093404fe207b64":
        raise ValueError("Current krTheme input drift")
    css, _ = source_file(source, "src/theme/kr_theme-css.js")
    css_pin = verify_blob(css, "3f7d001d2ab54d56e56f9f69835964b931bde849")
    readme, readme_pin = reference("kennethreitz-archive/krTheme.tmTheme",
        "ec21b6d65a3d38d699b47b76026b2746f38d1681", "Readme.md",
        "b9618416c8e135efd9e84520495b551415eb1bd4", fetch)
    if b"Copyright 2010 Kenneth Reitz. All Rights Reserved." not in readme:
        raise ValueError("Historical krTheme author notice drift")
    return {"author_input": origin_pin, "ace_import": import_pin,
            "current_css_source": css_pin, "author_readme": readme_pin,
            "relation": krtheme_input_relation(original, imported),
            "limitations": ["Near-identical plist is evidence of close lineage, not copying direction.",
                            "Ace historical declarations do not establish upstream author permission.",
                            "Research only; excluded runtime payload is not restored."]}



# Earliest located wrapper under its current name (or re-addition for
# Gruvbox). iPlastic is a rename; a snapshot is not proof of first creation.
# name, revision, wrapper path/blob, separate CSS path/blob, declaration.
POST_BSD_THEMES = (
    ("ambiance", "df4816a769c0ddc5a8453b27054a550862a41f0e", "lib/ace/theme/ambiance.js", "4c74d6f8ae8718cd5f209b04c571887951352e7a", "lib/ace/theme/ambiance.css", "fba5dcc35a08302984c7b43278d2099c51e7109c", "mit-labelled-bsd"),
    ("chaos", "ba4c463ba9f7190c53d7455cead138a4ddea6bff", "lib/ace/theme/chaos.js", "9ee83720c367e8f435307755b51716dc153e25cd", "lib/ace/theme/chaos.css", "a2b6c9eb8a3528188e3a7a6a97e540f6e14dc174", "mit-labelled-bsd"),
    ("cloud9_day", "87ad55daf243bdc619e15fbf220dc5ded235ed4c", "lib/ace/theme/cloud9_day.js", "7e999aec70b0a2cbf49d6a27458c29412aaa3475", "lib/ace/theme/cloud9_day.css", "8df0dbe5ddaaddb6495193073b95a2ca49607081", "ajax-bsd"),
    ("cloud9_night", "87ad55daf243bdc619e15fbf220dc5ded235ed4c", "lib/ace/theme/cloud9_night.js", "b88197f631631ef79af09226b74b5761313d05de", "lib/ace/theme/cloud9_night.css", "5577fd2d454b1ee3f063ac33b20e20f9ab75c2ef", "ajax-bsd"),
    ("cloud9_night_low_color", "87ad55daf243bdc619e15fbf220dc5ded235ed4c", "lib/ace/theme/cloud9_night_low_color.js", "7d24cc55ce3b2b67f54512bc357fa2c59385036b", "lib/ace/theme/cloud9_night_low_color.css", "bbeaf2690914b336d5dfbe5087c40a17ea245225", "ajax-bsd"),
    ("cloud_editor", "b0ee067fadaf9593ed2207f363a402eb9ab8d57a", "src/theme/cloud_editor.js", "23a5eb5a835ebf0d87fb4ad621f97ac261bea157", "src/theme/cloud_editor-css.js", "4ec44de04bda12403d959bbc60839f9038b65d42", "root-only"),
    ("cloud_editor_dark", "b0ee067fadaf9593ed2207f363a402eb9ab8d57a", "src/theme/cloud_editor_dark.js", "9aa93b85cd3fe1fb8dff8e4ca3f705ebea80eabf", "src/theme/cloud_editor_dark-css.js", "14df54d84370abb16788bdaeee50d3f15cdcf29c", "root-only"),
    ("dracula", "3f3faa50800f19f395de95b64be6789cc7665a64", "lib/ace/theme/dracula.js", "24b0e5dc57fcd1ec6eba070642a366058eb6b08b", "lib/ace/theme/dracula.css", "17d7df82f626314e7ffafecb96f61e61d61c6373", "ajax-bsd"),
    ("github_dark", "3f29428f1d9e6c1c16d1d37be8e54e6b435a6a05", "src/theme/github_dark.js", "cb66c090ed5e9139180ea9099f837ec0619207f2", "src/theme/github_dark.css.js", "116ab49a9449e6b59f46b868ed7a5050a6467a1a", "root-only"),
    ("github_light_default", "e78b1acabe5f599b3c5da31a7839a3e9274fc86e", "src/theme/github_light_default.js", "434e31677f54e553c16d38039d5cd3ccdac577e5", "src/theme/github_light_default-css.js", "a44571416044088b456a27ed4edc4e8789fb652e", "root-only"),
    ("gob", "75c000988ba29a7ed447d7dc7ebf9857cb5a664b", "lib/ace/theme/gob.js", "4b8e487d230fcfab530e0abc0f56cebfcb7c772e", "lib/ace/theme/gob.css", "2c2b50de80de07cebedca07767f313456782fa75", "ajax-bsd"),
    ("gruvbox", "d9199ac2d8efb42f2781126ee125cff5f00ceef9", "lib/ace/theme/gruvbox.js", "67d90430a208226366874409852af3b748f502d3", "lib/ace/theme/gruvbox.css", "48a4161e6866f562d091fccf506d83f4559c447f", "mit-labelled-bsd"),
    ("gruvbox_dark_hard", "f03ae9d3f5a76e12d3fbbdff41cbb1c070530c27", "lib/ace/theme/gruvbox_dark_hard.js", "2cd402ab9b96b080709fd2962cf0444d4b089b0e", "lib/ace/theme/gruvbox_dark_hard.css", "a0f30186b1a5fbee3e765b2b35bc7295165ec521", "ajax-bsd"),
    ("gruvbox_light_hard", "f03ae9d3f5a76e12d3fbbdff41cbb1c070530c27", "lib/ace/theme/gruvbox_light_hard.js", "e33217c61b4e9aa1f0a5d68da0dfb21b55e8bf90", "lib/ace/theme/gruvbox_light_hard.css", "8a106cadd7713c986ae14671cc12d05e1300fc80", "ajax-bsd"),
    ("iplastic", "fb5f272f815d4ea44eb0e1279cf858137624f37a", "lib/ace/theme/iplastic.js", "ff784196953be3797d3db8dbf6617edd78aa72fb", "lib/ace/theme/iplastic.css", "b07dc8f926c47006c1e8d16eb11493170f3dcdff", "ajax-bsd"),
    ("katzenmilch", "4d88770435f1700b8de66630d97fef8b3d82b890", "lib/ace/theme/katzenmilch.js", "4787483dac3b41518a56a8d1f016f5de9cdb88bc", "lib/ace/theme/katzenmilch.css", "e2526b93e20ea1bcd9d8673928d62951a9bdb33c", "ajax-bsd"),
    ("kuroir", "4d88770435f1700b8de66630d97fef8b3d82b890", "lib/ace/theme/kuroir.js", "cef6a50b5741eba87d688ef1ddb285c91a8c3a5b", "lib/ace/theme/kuroir.css", "fe2ba3027bbb64f0e59b0d6812f5ba227b993934", "ajax-bsd"),
    ("nord_dark", "1f20fd2c15bb8acd1178cf92d5438ca3acd894ac", "lib/ace/theme/nord_dark.js", "70af5da870c8c2d3a0af70a1e0a21d0b4ccb2747", "lib/ace/theme/nord_dark.css", "f1b8efa13e5ca5436faef70be0984e5ed1033f9f", "ajax-bsd"),
    ("one_dark", "87b220585c5ae0af7b9c3ddb7889aa1fb0715bf2", "lib/ace/theme/one_dark.js", "a088df130a0d35645ffa2fb8d2bcfc52a81c99da", "lib/ace/theme/one_dark.css", "897f45a49de86f85f0e7c1963247bd58a46966ab", "ajax-bsd"),
    ("sqlserver", "ede82e7137516dcc0f4e6afa155fa4e93f8d35c4", "lib/ace/theme/sqlserver.js", "ab657483aa140c8b38aed5fb7f992e34492c8660", "lib/ace/theme/sqlserver.css", "a752280d25d1e8953a0e3ad471baa83330e48d72", "ajax-bsd"),
    ("terminal", "6f6ec76f7b84f02789297128882d8b89475fcbb6", "lib/ace/theme/terminal.js", "d7ff36ae392e2bb38a89e5335fbdf8ecc85b9aaa", "lib/ace/theme/terminal.css", "911ef755fcf881033c76b1e4f4954197809e5faf", "ajax-bsd"),
    ("xcode", "ecfdc5fbc4691b7d3933416b65da340768111f04", "lib/ace/theme/xcode.js", "c6cba5b9cd68e24700684410ce20bf5118636ffa", "lib/ace/theme/xcode.css", "c457d2f7a0c60f726d35a3b8dbe1bff0158c4247", "ajax-bsd"),
)


def later_wrapper_declaration(raw):
    if (b"Copyright 2011 Irakli Gozalishvili." in raw
            and b"Permission is hereby granted" in raw
            and b"Distributed under the BSD license:" in raw):
        return "mit-labelled-bsd"
    if (b"Copyright (c) 2010, Ajax.org B.V." in raw
            and b"Distributed under the BSD license:" in raw
            and b"Redistribution and use in source and binary forms" in raw
            and b"Neither the name of Ajax.org" in raw):
        return "ajax-bsd"
    if re.search(rb"copyright|licen[cs]e|permission is hereby", raw, re.I):
        raise ValueError("Unclassified historical theme wrapper declaration")
    return "root-only"


def post_bsd_theme_research(fetch, source, source_file):
    rows = []
    roots = {}
    current_license, _ = source_file(source, "LICENSE")
    for name, revision, js_path, js_blob, css_path, css_blob, expected in POST_BSD_THEMES:
        js, js_pin = reference("ajaxorg/ace", revision, js_path, js_blob, fetch)
        css, css_pin = reference("ajaxorg/ace", revision, css_path, css_blob, fetch)
        declaration = later_wrapper_declaration(js)
        if declaration != expected:
            raise ValueError("Historical wrapper declaration drift: " + name)
        css_name = css_path.rsplit("/", 1)[-1]
        if not any(candidate.encode() in js for candidate in
                   (css_name, css_name.removesuffix(".js"))):
            raise ValueError("Historical CSS reference drift: " + name)
        markers = re.compile(rb"copyright|licen[cs]e|permission is hereby|based on|adapted from|ported from", re.I)
        css_hits = [{"line": i, "text": line.decode("utf-8", errors="replace")}
                    for i, line in enumerate(css.splitlines(), 1) if markers.search(line)]
        if bool(css_hits) != (name == "dracula"):
            raise ValueError("Historical CSS marker scope drift: " + name)
        if expected == "root-only" and revision not in roots:
            license_raw, roots[revision] = reference("ajaxorg/ace", revision, "LICENSE",
                "4760be2a6220cf545129b233e20574f2a7bb630e", fetch)
            if license_raw != current_license:
                raise ValueError("Historical root license differs: " + name)
        rows.append({"theme": name, "wrapper": js_pin, "css": css_pin,
                     "wrapper_declaration": declaration, "css_marker_hits": css_hits,
                     "root_license": roots.get(revision) if expected == "root-only" else None,
                     "license_status": "review-open"})
    # PR #5597 identifies the official VS Code theme, not a precise release.
    # This pre-port repository snapshot supplies a historical license lead.
    _, primer = reference("primer/github-vscode-theme",
        "38b50d41bdc6b190b7351e220956af043221d763", "LICENSE",
        "fcc8ec1341626589ac053947aea5279928966bc3", fetch)
    return {"themes": rows, "github_light_default_license_reference": primer,
            "limitations": ["Snapshot under current name, not necessarily first creation.",
                            "Wrapper declarations do not establish separate CSS or external rights.",
                            "Root-only means no individual declaration found in pinned wrapper.",
                            "Primer reference is not exact port source/version; notice retained separately."]}


def verify_theme_history_coverage(retained, early, additional, later):
    names = [row["theme"] for group in (early, additional, later) for row in group]
    if len(names) != len(set(names)) or set(names) != set(retained) | {"kr_theme", "kuroir", "monokai", "dracula"}:
        raise ValueError("Historical theme coverage differs from retained family")
    if {"kr_theme", "kuroir", "monokai", "dracula"} & set(retained):
        raise ValueError("Excluded themes remain absent during reassessment")
    return {"retained_count": len(retained), "historical_count": len(names),
            "excluded": ["kr_theme", "kuroir", "monokai", "dracula"], "retained": sorted(retained),
            "status": "historical-snapshot-coverage-not-license-clearance"}



def primer_port_evidence(fetch, source, source_file):
    import json
    repo = "primer/github-vscode-theme"
    rev = "38b50d41bdc6b190b7351e220956af043221d763"
    palette, palette_pin = reference(repo, rev, "src/classic/colors.json",
        "56b4c173dbb931fea43ca95f7deada58a543a998", fetch)
    package, package_pin = reference(repo, rev, "package.json",
        "9ba47ac5951a4b5e8b89729090a788ad73778d85", fetch)
    meta = json.loads(package)
    if (meta["publisher"], meta["name"], meta["version"]) != ("GitHub", "github-vscode-theme", "6.3.4"):
        raise ValueError("Primer reference identity drift")
    if not any(row["label"] == "GitHub Light Default" for row in meta["contributes"]["themes"]):
        raise ValueError("Primer reference theme missing")
    css, css_pin = reference("ajaxorg/ace", "e78b1acabe5f599b3c5da31a7839a3e9274fc86e",
        "src/theme/github_light_default-css.js", "a44571416044088b456a27ed4edc4e8789fb652e", fetch)
    current, _ = source_file(source, "src/theme/github_light_default-css.js")
    if current != css:
        raise ValueError("GitHub Light Default CSS changed since introduction")
    values = {v.lower() for group in json.loads(palette).values()
              for v in (group if isinstance(group, list) else [group])}
    values = {"#ffffff" if v == "#fff" else v for v in values}
    colors = {v.decode("ascii").lower() for v in re.findall(rb"#[0-9a-f]{6}\b", css, re.I)}
    if (len(colors), len(colors & values)) != (18, 15):
        raise ValueError("Primer bounded palette comparison drift")
    return {"palette": palette_pin, "package": package_pin, "css": css_pin,
            "historical_reference_version": meta["version"], "port_version": None,
            "css_hex_colors": sorted(colors), "shared": sorted(colors & values),
            "not_shared": sorted(colors - values), "current_css_equal": True,
            "limitations": ["PR #5597 identifies official extension, not exact variant/version.",
                            "Color overlap alone is not source or rights proof."]}


def iplastic_catalog_relation(original, copies, catalog, readme, old_license, new_license):
    """Exact source-family evidence, not an attribution or authority grant."""
    import json
    parsed = plistlib.loads(original)
    if (parsed.get("author") != "Jeroen van der Ham"
            or parsed.get("uuid") != "4FCFA210-B247-11D9-9D00-000D93347A42"
            or not copies or any(raw != original for raw in copies)):
        raise ValueError("iPlastic catalog input identity drift")
    rows = [r for r in json.loads(catalog) if r.get("FileName") == "iPlastic.tmTheme"]
    if (len(rows) != 1 or rows[0].get("Author") != "Jeroen van der Ham"
            or b"Jeroen van der Ham" not in readme
            or b"Copyright (c) 2013, Colorsublime.com" not in old_license
            or b"All advertising materials mentioning features or use of this software" not in old_license
            or b"<COPYRIGHT HOLDER>" not in old_license
            or b"Copyright (c) 2015 Colorsublime.com" not in new_license
            or b"Permission is hereby granted, free of charge" not in new_license
            or b"All advertising materials" in new_license):
        raise ValueError("iPlastic catalog attribution/license chronology drift")
    return {"copies_equal": len(copies), "original_author": parsed["author"],
            "catalog_license_scope": "review-only", "license_status": "review-open"}


def iplastic_research(source, fetch, source_file):
    """Pin catalog, earlier Ace assets, later additions and exact delivery."""
    import base64
    try:
        from .audit_supply_chain import PACKAGE, read_file
        from .ace_asset_overlay import transform_iplastic, strip_iplastic_png
    except ImportError:
        from audit_supply_chain import PACKAGE, read_file
        from ace_asset_overlay import transform_iplastic, strip_iplastic_png
    pins, raw = {}, {}
    catalog = "Colorsublime/Colorsublime-Themes"
    theme_blob = "7253df6a7516986b50acb280acb6d8d2959d8b7b"
    pre_import = "3ed0053d4760da52f37ce9e1146b6949cfd98809"
    mit = "35bb2455a2167d5c55afdd537caf71f39ae15723"
    parent = "a2e05ac438e9021d0858f3dffb51fbc2b719d812"

    def pin(key, repo, rev, path, blob):
        raw[key], pins[key] = reference(repo, rev, path, blob, fetch)

    for key, rev in (
        ("catalog_initial", "98d89d261d0b5971091a9f2fcd2ebf7e439762b1"),
        ("catalog_september", "9996485689fa0514c53bc689d29defd3c8b6d9f2"),
        ("catalog_october", "a2e86ccbd2c7bd4f0258ab42fa814dc705d2e098"),
        ("catalog_pre_import", pre_import), ("catalog_mit", mit),
    ):
        pin(key, catalog, rev, "themes/iPlastic.tmTheme", theme_blob)
    pin("catalog_metadata", catalog, pre_import, "themes.json", "a0b2bf43f001a6120bc906b5c7d09fe95dc903e2")
    pin("catalog_readme", catalog, pre_import, "README.md", "d8c0c738ae4e130cdac43416c9f34c45b43aa538")
    pin("catalog_old_license", catalog, pre_import, "LICENSE", "a7344373fa257f98d9c1165e94cea8bf4b29999d")
    pin("catalog_new_license", catalog, mit, "LICENSE", "882f8dc49b9015cb3af11c567d4c6f30b1fde5fa")
    pin("textmate", TEXTMATE, GROUP_TEXTMATE_REV, "Themes/iPlastic.tmTheme", theme_blob)
    pin("ace_input", "ajaxorg/ace", "cba64d86be96864665b26e109603f021e1141e67",
        "tool/tmthemes/iPlastic.tmTheme", theme_blob)
    pin("sublime_legacy", "SublimeText/LegacyColorSchemes", "49e791bf9a76d32b8c354d6c2a7a57ea99faffb2",
        "iPlastic.tmTheme", theme_blob)
    current_input, blob = source_file(source, "tool/tmthemes/iPlastic.tmTheme")
    verify_blob(current_input, theme_blob)
    if blob != theme_blob:
        raise ValueError("iPlastic current input tracked pin drift")
    comparison = iplastic_catalog_relation(raw["textmate"], [
        raw[k] for k in ("catalog_initial", "catalog_september", "catalog_october",
                         "catalog_pre_import", "catalog_mit", "ace_input", "sublime_legacy")
    ] + [current_input], raw["catalog_metadata"], raw["catalog_readme"],
        raw["catalog_old_license"], raw["catalog_new_license"])
    for key, rev, path, blob in (
        ("parent_editor", parent, "lib/ace/css/editor.css", "cef995c8f38992ddbb8ab853f35de19e0ca034e6"),
        ("parent_monokai", parent, "lib/ace/theme/monokai.css", "a3a063dfdc728ea66c50ee5838a78f841ac783ca"),
        ("initial_css", "22f802a9ffe3acd91ffde1d235576c4de77134f8",
         "lib/ace/theme/sublime.css", "1999abf27a86791e29955ab964d855853bbdd9b2"),
        ("merged_css", "fb5f272f815d4ea44eb0e1279cf858137624f37a",
         "lib/ace/theme/iplastic.css", "b07dc8f926c47006c1e8d16eb11493170f3dcdff"),
        ("before_active", "17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612",
         "src/theme/iplastic.css.js", "7ab01f749c130662272c124518a7703ec0b3eac6"),
        ("after_active", "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
         "src/theme/iplastic.css.js", "b34f955fadfcbb3bc4013b7bfc04f5204b0c8515"),
    ):
        pin(key, "ajaxorg/ace", rev, path, blob)
    current, blob = source_file(source, "src/theme/iplastic-css.js")
    if blob != pins["after_active"]["git_blob"] or current != raw["after_active"]:
        raise ValueError("iPlastic current CSS identity drift")
    css_comparisons = {}
    for key, left, right, expected in (
        ("initial_to_merged", raw["initial_css"], raw["merged_css"], (41, 41, 41, 38)),
        ("merged_to_current", raw["merged_css"], current, (41, 42, 41, 41)),
        ("before_active_to_current", raw["before_active"], current, (41, 42, 41, 41)),
    ):
        result = compare_standard_theme_css(left, right)
        if tuple(result[k] for k in ("earlier_rows", "later_rows", "common_rows", "equal_blocks")) != expected:
            raise ValueError("iPlastic CSS multiset drift: " + key)
        css_comparisons[key] = result

    def pngs(data):
        return [base64.b64decode(p, validate=True) for p in
                re.findall(rb"data:image/png;base64,([A-Za-z0-9+/=]+)", data)]

    initial, merged, before, after = (pngs(raw[k]) for k in
        ("initial_css", "merged_css", "before_active", "after_active"))
    if ([len(initial), len(merged), len(before), len(after)] != [2, 2, 2, 3]
            or initial[0] != merged[0] or initial[0] not in pngs(raw["parent_editor"])
            or initial[1] not in pngs(raw["parent_monokai"]) or initial[1] in after
            or merged != before or merged != after[:2]):
        raise ValueError("iPlastic prior/shared graphic lineage drift")
    pin("upstream_build", "ajaxorg/ace-builds", "c9ea63c0a0a436fbb477c918d6736644f77cab9f",
        "src-min-noconflict/theme-iplastic.js", "3acd29655a2e7fcede83d6e42c72e4747d63f171")
    delivered = read_file(PACKAGE, "vendor/ace/theme-iplastic.js")
    if (pngs(raw["upstream_build"]) != after
            or transform_iplastic(raw["upstream_build"]) != delivered
            or pngs(delivered) != [after[0], strip_iplastic_png(after[1]), after[2]]
            or after[0] not in pngs(read_file(PACKAGE, "vendor/ace/ace.js"))):
        raise ValueError("iPlastic actual delivery/overlay lineage drift")
    return {"pins": pins, "catalog": comparison, "current_input": verify_blob(current_input, theme_blob),
            "css_comparisons": css_comparisons, "initial_png_sha256": [sha(p) for p in initial],
            "current_source_png_sha256": [sha(p) for p in after],
            "delivered_png_sha256": [sha(p) for p in pngs(delivered)],
            "delivered_sha256": sha(delivered), "overlay_exact": True,
            "fold_predates_contribution": True, "initial_indent_from_parent_monokai": True,
            "active_indent_later_contribution": True, "license_status": "review-open",
            "limitations": ["Catalog equality and public contributor consent do not establish original or third-party authority.",
                            "CSS multiset is not semantic equivalence or copyrightability.",
                            "No claim of independent creation or whole-theme grant."]}


def sphinx_krtheme_reference(fetch):
    repo = "kennethreitz/kr-sphinx-themes"
    rev = "010ddb33d2aaca5d3ba7e18c372bcb8850d6b07b"
    license_raw, license_pin = reference(repo, rev, "LICENSE",
        "81f4d30592d3b4270b2f52a135769c1b3df2c36b", fetch)
    readme, readme_pin = reference(repo, rev, "README.rst",
        "e8179f9690f0d3b8b9f5873cd4939614e8aa8027", fetch)
    style, style_pin = reference(repo, rev, "flask_theme_support.py",
        "33f47449c11d241e36c83d7f95d819bbe56e2c8f", fetch)
    if (b"Copyright (c) 2010 Kenneth Reitz." not in license_raw
            or b"Copyright (c) 2010 by Armin Ronacher." not in license_raw
            or b"Redistribution and use" not in license_raw
            or b"based on tango style" not in style):
        raise ValueError("Sphinx krTheme reference drift")
    return {"license": license_pin, "readme": readme_pin, "pygments_style": style_pin,
            "scope": "separate-sphinx-project-not-textmate-grant"}


def verify_theme_dispositions(matrix, embedded, historical):
    if (matrix["schema"] != 1 or matrix["review_status"] != "independent-review-pending"
            or matrix["ace_source_commit"] != "68d7fd1c0f5ac50cdb610bf06b86074eab3be652"):
        raise ValueError("Unexpected theme disposition identity")
    expected = {}
    for group in (historical["historical_ace_theme_licenses"]["themes"],
                  historical["additional_bsd_theme_wrappers"]):
        for row in group:
            expected[row["theme"]] = "ajax-bsd"
    for row in historical["post_bsd_themes"]["themes"]:
        expected[row["theme"]] = row["wrapper_declaration"]
    names = [row["theme"] for row in matrix["rows"]]
    if (len(names) != len(set(names)) or set(names) != set(expected)
            or set(names) != set(historical["theme_history_coverage"]["retained"]) | {"kr_theme", "kuroir", "monokai", "dracula"}):
        raise ValueError("Theme disposition coverage mismatch")
    for row in matrix["rows"]:
        theme = row["theme"]
        excluded = theme in {"kr_theme", "kuroir", "monokai", "dracula"}
        if (row["distribution"] != ("excluded" if excluded else "retained")
                or row["disposition"] != ("excluded-reassessment-open" if excluded else "retained-review-open")
                or row["historical_declaration"] != expected[theme]
                or row["review_priority"] not in {"standard", "elevated"}
                or not row["remaining_review"].strip()):
            raise ValueError("Unexpected theme disposition: " + theme)
        components = sorted(c["id"] for c in embedded["components"] if c["kind"] == "library"
                            and any(loc["file"] == "vendor/ace/theme-" + theme + ".js"
                                    for loc in c["locations"]))
        if row["additional_components"] != components or (excluded and components):
            raise ValueError("Theme additional notice mapping mismatch: " + theme)
    return matrix


def research(source, work, fetch, source_file):
    licenses = {}
    for family, pin in LICENSES.items():
        _, licenses[family] = reference(*pin, fetch)
    rows = []
    for name, family, path, blob, ace_path, ace_blob, js_path, js_blob in THEMES:
        repo, commit = LICENSES[family][:2]
        raw, external = reference(repo, commit, path, blob, fetch)
        ace_path = "tool/tmthemes/" + ace_path
        ace_raw, actual = source_file(source, ace_path)
        if actual != ace_blob:
            raise ValueError("Ace theme reference pin mismatch: " + name)
        row = {"theme": name, "family": family, "external": external,
               "ace": {"path": ace_path, **verify_blob(ace_raw, ace_blob)},
               "plist": compare_plist(raw, ace_raw),
               "license_reference": family, "license_status": "review-open"}
        if js_path is not None:
            js_raw, row["external_ace_port"] = reference(repo, commit, js_path, js_blob, fetch)
            dest = work / "external-theme" / (name + ".js")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(js_raw)
        rows.append(row)
    return {"licenses": licenses, "themes": rows,
            "historical_textmate": historical_textmate(source, fetch, source_file),
            "grouped_textmate": grouped_textmate(source, fetch, source_file),
            "clouds_idlefingers": clouds_idlefingers_research(source, fetch, source_file),
            "katzenmilch": katzenmilch_research(source, fetch, source_file),
            "merbivore": merbivore_research(source, fetch, source_file),
            "mono_industrial": mono_industrial_research(source, fetch, source_file),
            "vibrant_ink": vibrant_ink_research(source, fetch, source_file),
            "official_textmate_family": official_textmate_family_research(source, fetch, source_file),
            "remaining_standard_themes": remaining_standard_theme_research(source, fetch, source_file),
            "historical_ace_theme_licenses": historic_license_research(fetch, source, source_file),
            "additional_bsd_theme_wrappers": additional_bsd_wrappers(fetch),
            "krtheme_reassessment": krtheme_reassessment(fetch, source, source_file),
            "post_bsd_themes": post_bsd_theme_research(fetch, source, source_file),
            "primer_port_evidence": primer_port_evidence(fetch, source, source_file),
            "sphinx_krtheme_reference": sphinx_krtheme_reference(fetch),
            "iplastic_author_catalog": iplastic_research(source, fetch, source_file),
            "limitations": ["Pinned reference identity and comparisons are not historical lineage or license clearance.",
                            "Differences are evidence, not failures; pin drift fails closed."]}
