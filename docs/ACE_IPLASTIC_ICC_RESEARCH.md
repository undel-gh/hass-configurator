# R5.6e.2b / R5.6e.2b.1 — iPlastic and embedded ICC profile inventory

Baseline a101e6e89ceb3221067d1b5405521f91f543f196; 2026-12-01. Research only; no runtime
change, new author contact, license clearance, or approval of merge.
PR #36/#32 Draft/HOLD and existing release gates remain.

## Historical iPlastic input and contribution

Original author Jeroen van der Ham; see ACE_TEXTMATE_FAMILY_RESEARCH.md
and upstream [PR #2421](https://github.com/ajaxorg/ace/pull/2421).
The official SublimeText/LegacyColorSchemes 1.0.1 commit
49e791bf9a76d32b8c354d6c2a7a57ea99faffb2 contains iPlastic.tmTheme,
blob 7253df6a7516986b50acb280acb6d8d2959d8b7b, exactly equal to the
historical TextMate and Ace converter input. Its README says these
schemes were part of Sublime Text 2 and older Sublime Text 3 builds.
The 2017 snapshot is not the contributor's exact personal 2015 input.
PR author explicitly described copying styles from a personally modified
Sublime theme and identified iPlastic as its predecessor. Official
distribution, file equality, and historical TextMate directory terms
are positive provenance evidence, not proof of all downstream grants.

CONTRIBUTING.md is identical on PR base 6070fe96 and final contributor
commit fb5f272f (blob 062af59c3df8d04d2dc3f4a7e1bb470d474d7d85).
Requires CLA before acceptance and links Individual/Corporate forms.
This verifies contemporaneous policy, not executed CLA or exact signed
terms. The PR contains a request and subsequent merge, no public signed
agreement. BSD wrapper alone does not clear third-party input/assets.

Initial CSS 22f802a9 has the fold-widget PNG (148 base64 characters)
and a 100-character Monokai indent-guide replaced before merge.
Renamed CSS fb5f272f has the same fold-widget and 3732-character
indent-guide. Commit f1f6517a (2022-08-09, PR #4895) adds the
196-character active indent-guide; CSS blob b34f955f is identical to
current source. All three current base64 payloads match that 2022
snapshot. Exact current source and build were retrieved; the shipped
theme blob is 3acd29655a2e7fcede83d6e42c72e4747d63f171. Origin and
rights of original fold/indent graphic expression remain open.

## Current inventory, bounded manual pass

All 46 retained theme files at baseline were fetched and blob IDs
matched against the non-truncated recursive tree. Literal PNG URIs
were base64-decoded and chunk boundaries inspected; 83 occurrences,
82 without iCCP, one with iCCP (iPlastic), 5 themes with no embedded PNG.
No other image URI MIME types found in these theme files. This is
occurrence count, not unique-image count; the manual first pass did
not validate all CRCs.

All six standalone repository PNGs (hass-poc-configurator.png and
screenshots/{exec,filebrowser,lint,main,network}.png) were fetched
as base64, size/blob matched, and chunk boundaries inspected: no iCCP.
They are outside MANIFEST.in's explicit application resource scope
and Dockerfile's copied package tree; separate source distribution
contents still require artifact inspection.

Additional bounded pass: ace.js contains 16 literal PNGs (no iCCP
among parsed chunk sequences; one has one byte after IEND) and 8 SVG
URIs. materialize.min.js has one GIF URI. No image URI in dev.html,
style.css, material-icons.fallback.css, materialize/MDI CSS, jQuery,
js-yaml, ui-handlers.js, ace-bootstrap.js, configurator.py, or checked
Ace ext-themelist/modelist/settings_menu/language_tools. SVG/GIF and
unread source files are not exhaustively cleared. Full recursive
package report, artifact/installed/image inspections and independent
review remain pending.

## Exact ICC identity and experiment

Original 1x2 RGBA PNG: 2798 bytes, SHA-256
57e684600581437dffbfd4e56dad91b9ab9ee9092e4b0bd3e8bfe6040230003b.
Chunk data lengths IHDR 13, pHYs 9, iCCP 2639, cHRM 32, IDAT 25,
IEND 0. CRC of each chunk verified locally on the copied upstream
base64. iCCP name Photoshop ICC profile; decompressed 3144 bytes,
description sRGB IEC61966-2.1, profile version 2.1, RGB,
Copyright (c) 1998 Hewlett-Packard Company. SHA-256:
3f6d674174f3804eb0dabdac90ae17486e898c5063a66f861c116ea033da8301.
Exact hash matches the Debian Lintian
[non-free-files entry, 2.144.0](https://sources.debian.org/src/lintian/2.144.0/data/cruft/non-free-files) (reviewer 2 confirmed the same SHA-256 and HP claim on 2026-12-01; historical 2.143.0 entry was previously inspected and its indexed text still corroborates the hash, but the versioned URL is reported unavailable);
see also [historical Debian discussion](https://lists.debian.org/debian-devel/2014/05/msg00312.html).
These are risk/provenance evidence, not a judgment of infringement or
proof that every same-description profile is identical.
[libuv #2670](https://github.com/libuv/libuv/issues/2670) is a related
removal precedent, not a grant. Different HP/ICC profile versions or
conditional terms do not establish this exact binary's license.

Experimental removal of ONLY the full iCCP chunk (2651 bytes) leaves
147 bytes, SHA-256
04c89454e9be7b06913724f78b478b88b1362d6ebe246f55bcc9bf2346e7eba6.
All other chunks, including IDAT, remain byte-identical.
Pillow RGBA decode before/after and LittleCMS conversion from original
ICC to generated sRGB both yielded [(255,255,255,0),(130,130,130,255)].
No re-encoding or candidate runtime file committed. Pixel equality
does not by itself prove browser color-management equivalence.

## Reproducible research checks

scripts/audit_embedded_image_profiles.py scans the application package
tree, records literal base64 image occurrences, parses PNG chunk
framing/CRC and bounded zlib ICC header/hash, reports a hypothetical
strip digest without writing any payload. Reports standalone profile
candidates, SVG/GIF markers, unsupported image encodings/formats and
opaque files; not a comprehensive media/rights validator. It does not
execute JS, decode arbitrary font/archive containers, perform complete
image decoding or test rendered browser colors. The CI gate pins the
46-theme/83-PNG/one-profile baseline and exact candidate digest; findings
outside theme scope remain review evidence, not an absence guarantee.
Four local synthetic tests passed in isolated environment and the
original PNG profile/strip hashes were locally verified. Full checkout
and new CI report not yet inspected. A separate review record with
exact location/markers is added; no fictitious library, license ID,
PURL, notice file or version. Theme count/priority unchanged.

## Original proposed removal gate (historical)

1. Review full source scan; bound additional candidates and opaque formats.
2. Keep the upstream npm lock and archive verification immutable. Apply
   an explicit, deterministic, narrowly scoped overlay only after
   validating the original archive/file and unique original PNG hash.
   Require exact candidate hash, all other chunks and JS bytes unchanged;
   reject unexpected changes, duplicate/missing matches or malformed data.
3. Maintain separate original and delivered hashes; adapt curated profile,
   vendor manifest verification, rebuild and artifact checks consistently.
   Do not silently replace the upstream hash or refresh npm dependencies.
4. Verify source/wheel/sdist/installed/Docker layer absence of the removed
   profile by parsing nested image payloads (not just filenames or raw
   ICC bytes); inspect distributable layers and negative controls.
5. Exercise iPlastic fold and indent guide behavior in browser direct
   and Ingress tests, worker/theme restore and warm-cache/upgrade paths;
   document rollback and retained graphics rights separately.
6. Move removed material to historical provenance, not active inventory
   or VEX; retain immutable evidence and removal rationale. Update NOTICE
   and review state only after verified physical absence.

Disposition remains retained-review-open/elevated. No blanket legal
clearance, no exclusion, no remediation signoff.

## R5.6e.2b.2 — curated source integration

The approved overlay is implemented in scripts/ace_asset_overlay.py. The
immutable npm lock still pins the original theme JS (8c98884b6bd39df240807826d4691b8614b92ec196b7e01cd30148406c89a4de);
the delivered theme JS is pinned independently (7efb1f02234af4fa71dda3ecddbda80a476dd3e4bcbf0ef4974e6c973c2e5f0f).
Only the target base64 payload changes. Main vendoring and migration rehearsal
share the transform and the delivered-family validation. The source image
inventory now checks delivered coverage and parsed ICC absence. The removed
review record is preserved in docs/history/ace-1.45.2-iplastic-removed-icc.json,
not the active component inventory or SBOM. Full CI, artifact/layer inspection,
browser equivalence, real HAOS and independent review remain pending. No license
clearance or merge authorization is implied.

### Distribution acceptance gates

Native upstream evidence retains the original minified/unminified source comparison;
its report records the delivered hash and explicit transformation relation separately.
Wheel/sdist and docker-save regular members are inspected for the exact removed ICC,
original PNG/JS and full pinned upstream archive, including literal PNG data URIs
and renamed members. Large files use bounded overlapping scans; arbitrary nested
archives and dynamic encodings are not cleared by these checks. Direct and simulated
Ingress browser probes decode the three actual computed CSS image resources and
compare the indent guide's visible sRGB pixel against the measured baseline.
Passing gates and review of current evidence remain required.

### Inspected exact-HEAD evidence (2026-12-01)

Implementation HEAD `a0fe528b5a3c1b6bf7d860ecf0b890cb615c3da4`.
All seven jobs in runs 46638813715, 46638813749 and 46638813801
completed successfully. Actual downloaded ZIPs checked locally against
GitHub SHA-256 metadata, CRC clean:

| Artifact | ID | SHA-256 |
| --- | --- | --- |
| Source supply chain | 15484735162 | 48cc6ec1628725676b8bf1f806dba5f333786a253eeedb57aab90dd2ee291888 |
| Offline E2E / installed | 15485360319 | b754ce74d72be5722f3a9ae313c2997af15af0585f75602c004f6307518c73fd |
| Rehearsal | 15482892644 | 69667ace545dfaf2fefb414eadc500801afe2cf55698dc183b3ae6cabee93fd8 |
| Native payload research | 15481688767 | b7bda09e26f6ca200c278e9e7476caefceed0eaa56204895c5378e62322c8154 |
| Retained rebuild research | 15482872272 | 4392034df85b63bf28e7b01a216a9976cb493c40e42ecc0a5923507361a9e523 |
| Pre-overlay source baseline (run 46633195096, HEAD 1a189c16) | 15479777170 | c51e2fabdbb92d654c371fa860c3e0fecf5ec54d3c61d9955c724183a79c6a42 |

Comparing the two source image reports by multiset of (path, SHA-256):
111 occurrences on each side, 110 unchanged, exactly one original
iPlastic PNG replaced by its pinned stripped digest. No other vendor
payload or upstream lock change in the three-commit Git comparison;
only theme-iplastic.js and vendor/manifest.json modified under vendor.
Delivered scan: 590 package files, 100 PNG / 10 SVG / 1 GIF occurrences,
46 themes / 83 theme PNGs, zero ICC hits and zero issue rows.
15 opaque font resources remain outside ICC parsing; the one-byte
trailer after IEND in ace.js is unchanged, not an ICC candidate.
SBOM has 58 entries and unchanged component refs; the historical ICC
was a review record, never a versioned active SBOM library.

Actual Docker layer report: 10 layers, 480 JS members, 25836 regular
members, one bounded large-member scan, zero hits. Installed wheel,
sdist and Docker reports each verify 579 application resources, five
first-party checks and curated vendor closure. Source CI logs confirm
492 vendor resources and 9 first-party resources verified in both
archives, 241 Python tests; browser logs: 44 passed / 1 skipped in
full suite, 21 passed each installed wheel/sdist, 16 Docker, 28
rehearsal. Both new iPlastic direct/simulated Ingress probes passed
in full browser suite and rehearsal. Native report has 9/9 source
relations, 46 static upstream theme comparisons and separate iPlastic
delivered hash/relation; rebuild report exact-runtime-rebuild-match.
Rehearsal report verifies 472 Ace and 492 vendor resources plus two
js-yaml files. These are author-inspected evidence, not independent
review or actual Supervisor warm-cache/upgrade acceptance.

Additional distribution-boundary negative controls are added in
tests/test_icc_distribution_gates.py: whiteout and overwritten lower
layer, renamed literal resource in both packaging gates, exact
historical profile with changed iCCP name/compression and full npm
archive rejection. No historical binary fixture is distributed.
New controls require CI on their own HEAD; the results above apply
only to the inspected implementation HEAD. iPlastic remains elevated /
retained-review-open. No issue closure or merge authorization.

### Reviewed distribution-control HEAD 23fdc1be (2026-12-01)

Exact HEAD `23fdc1bed0e45d5945c6c4a3d285b88ec4225cae`: all seven jobs
in [offline foundation](https://github.com/undel-gh/hass-configurator/actions/runs/46641039143),
[migration rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46641039141), and
[retained rebuild/native research](https://github.com/undel-gh/hass-configurator/actions/runs/46641039166)
completed successfully. Actual ZIPs downloaded and checked locally; every
published SHA-256 matches and all member CRCs pass:

| Artifact | ID | SHA-256 |
| --- | --- | --- |
| Source supply chain | 15484338892 | 1e4cbd9f4c4e48188ffa3e48ec863343daf3b02b69cd56b1e61fde34bff7a3b7 |
| Offline E2E / installed | 15484429315 | c18475e59ed4bb372c1c8166f0cef1cc6f910a255e2ab96553a6551ce305d23b |
| Rehearsal | 15484677513 | 116b4ff2a4f01ca0852929db4f01cd34612d6409e4c8ebb54c994a68543eb9e2 |
| Native payload research | 15484752308 | d6064193b1310438576e2d88703b21483efe06240c57601df2f6f3bb6e360fd2 |
| Retained rebuild research | 15484423686 | f0e02af4e8a7b4d153efc50e01322afed8695573703f770bbb301c3b18d1986e |

Actual reports reconfirm 590 package files, 111 image occurrences (100 PNG,
10 SVG, 1 GIF), 46 themes / 83 theme PNGs, zero ICC hits and issue rows,
15 opaque fonts; exact stripped PNG digest matches. Source SBOM 58 entries,
no active ICC component. Docker report: 10 layers / 480 JS / 25836 regular
members / one bounded scan / zero hits. Installed wheel, sdist and Docker
reports each verify 579 application resources, five first-party resources
and curated closure; only Docker is checked against the exact Python lock.
Runtime-attempt report is empty. Rehearsal report records exact HEAD,
472 Ace and 492 vendor resources plus two js-yaml files; native report
records exact HEAD, nine native source relations, 46 static upstream theme
comparisons and the separate pinned iPlastic delivery relation. Rebuild
report records exact HEAD and exact-runtime-rebuild-match. Python job log:
245 tests, OK without skips, all four new distribution controls and five
upstream-dependent overlay tests executed successfully. Both wheel and
sdist verified 492 vendor and nine first-party resources.

Independent review 1 reports 245/245 unittest, 245 pytest and 1609 subtests
without skips, independent exact transformation, independent wheel/sdist,
Kuroir and iPlastic direct/Ingress checks; scoped REQUEST CHANGES solely
for P4 provenance-documentation inconsistencies. Independent review 2
reports 245 unittest cases (seven archive-dependent local skips, covered
by CI), independent byte/pixel equality and scoped APPROVE with two P4
link/text findings. Both report no P1-P3 findings. Their ZIP-content
inspection is not asserted; the archive inspection above is author-side.
The corrective documentation changes reconcile active counts and the
one transformed resource, date the historical ICC record, update the
Lintian link based on review 2's version-specific evidence and clarify
four snippet link labels (malformed raw Markdown not reproduced at the
reviewed SHA). The author could not independently fetch Lintian 2.144.0
in this session; the reviewer-confirmed hash is not a new rights grant.

No new runtime payload changes, exclusions or rights dispositions. Both
PRs remain Draft/HOLD; issues #9/#24/#33/#34/#35/#37 remain open. New
corrective HEAD requires its own CI and scoped re-review; actual Supervisor
upgrade/rollback and remaining license clearance remain separate gates.
