# R5.6e.1 — Cloud9 and Cloud Editor theme family assessment

Scope: five retained themes, independent review pending. Depth unchanged:
source lineage, original and later contribution evidence, contradictory
license checks, CSS/payload comparisons, external design palette investigation.
Baseline afcc6aa0; corrective test-count commit f6cb453e4bfda7fe53f645a527417b6e8004bba2 (see CI below).

## Historical Cloud9 family

[Ace PR #4715](https://github.com/ajaxorg/ace/pull/4715), Andrew Nester,
2022-05-29/30, describes transfer from c9 branch and contains explicit
permission to use, modify, copy and redistribute contribution under terms
of choice. It adds all three CSS/wrappers to master and changes other
themes. Branch endpoint returned 404; this does not prove branch never
existed or no historical copies survive. Historical c9/core path-filtered
history locates the June 2016 vendor import (c9bot, c9-auto-bump 3.1.2814),
then 2017 move into plugins and 2021 snapshot. Earliest recovered copy,
not original creation or proof of author. All three 2016 and 2021 CSS
Git blobs identical. Cloud9 SDK root license is non-commercial/restrictive,
but section 1.5 expressly preserves separate open-source license terms;
nested Ace LICENSE at both snapshots is byte-identity by Git blob to Ace
BSD-3-Clause. The 2021 nested package.json names Ace and BSD New; do not
infer a published version for historical themes. Original 2022 Ace wrappers
carry Ajax.org BSD text. Separate nested license and contribution grant
are positive evidence; neither proves rights to every prior input.

### Endpoint identities and static payload validation

| Theme | 2016/2021 c9 blob | Ace initial master CSS blob | Ace 1.45.2 CSS blob | Shipped/build blob |
| --- | --- | --- | --- | --- |
| cloud9_day | ec1b56b1ab13f0b64e4140f7126724930a3b9e5e | 8df0dbe5ddaaddb6495193073b95a2ca49607081 | 57a08a0c8adccedec3f8e3a8c4b94ee304065b87 | a002a0b931b1f06f254f7f3a7332bc27a149bc96 |
| cloud9_night | e30842b390ca5590b903f471fa3174de3cb01fde | 5577fd2d454b1ee3f063ac33b20e20f9ab75c2ef | a43e550817176199735e28b3cc24f0cb04542aac | 954366fbaa887a0283c598349dac86e05a209769 |
| cloud9_night_low_color | 99d1344eabe1a6feba0c7a5b8f8c6734955969a4 | bbeaf2690914b336d5dfbe5087c40a17ea245225 | fc2d55e9b7bf68575ac3191cd57515cd2cd048a1 | 546d10d70198729cce2c39ad89ecbcefb3b1107f |
| cloud_editor | — | 4ec44de04bda12403d959bbc60839f9038b65d42 | a6cc1eb93ccea561cd860d262e29d594d5b278f9 | bb64b11470f5cd2d3077e4ee8834c7e80b89ea12 |
| cloud_editor_dark | — | 14df54d84370abb16788bdaeee50d3f15cdcf29c | 3ac9ddd6930a026903b88aadb371051192adbb70 | 67c34eab819d68001ac81af9553205b3baaa35d5 |

All five shipped minified JS blobs match fetched exact upstream Ace Builds
c9ea63c0a0a436fbb477c918d6736644f77cab9f content. Extracted first .exports string without executing JS;
all escapes were literal backslash-n, decoded to newlines, and compared to
the literal contents of current source module.exports template. All five
equal exactly (lengths 3319, 3443, 3416, 4531, 5075 characters respectively).
No full rebuild or independent artifact inspection performed here.

### Normalized CSS evidence

Simple block comparison: strip outer template and CSS comments, regex
`([^{}]+)\\{([^{}]*)\\}`, expand comma-separated selectors, normalize first
theme-class prefix to .THEME, collapse selector whitespace, trim declaration
block and whitespace around colon/semicolon/comma, remove final semicolon,
preserve case and declaration order, last selector wins. No semantic CSS
parser, no cascade equivalence, no ownership percentage, no base64
case-folding. Counts specific to compared snapshots.

| Left vs right | Left selectors | Right selectors | Shared | Equal |
| --- | ---: | ---: | ---: | ---: |
| 2016 Cloud9 Day vs 2022 import | 39 | 39 | 39 | 39 |
| 2016 Cloud9 Night vs 2022 import | 44 | 46 | 44 | 44 |
| 2016 Cloud9 Low Color vs 2022 import | 38 | 38 | 38 | 38 |
| 2022 Day vs current | 39 | 40 | 39 | 39 |
| 2022 Night vs current | 46 | 47 | 46 | 46 |
| 2022 Low Color vs current | 38 | 39 | 38 | 38 |
| 2016 Day vs TextMate | 39 | 39 | 39 | 32 |
| 2016 Day vs Chrome | 39 | 39 | 36 | 22 |
| Current Day vs TextMate | 40 | 40 | 40 | 33 |
| 2016 Night vs Tomorrow Night Bright | 44 | 44 | 44 | 38 |
| 2016 Low Color vs Tomorrow Night Bright | 38 | 44 | 36 | 26 |
| 2016 Low Color vs Night | 38 | 44 | 36 | 32 |
| Current Night vs Tomorrow Night Bright | 47 | 45 | 45 | 39 |
| Current Low Color vs Tomorrow Night Bright | 39 | 45 | 37 | 27 |
| Current Low Color vs Night | 39 | 47 | 39 | 35 |

2016 Day differs from TextMate only gutter/background, storage/keyword
color, step/stack marker and gutter-active-line. The 2016 Night differs
from Bright only gutter, print-margin, background, multiselect radius,
active-line and gutter-active-line; Low Color additionally changes token
grouping/color (#DAA637 in four shared selectors). Matching indent-guide
data URI declarations contribute to matches; no distinct image-origin
grant inferred. Current CSS retains comparable structure and colors.
Original TextMate ancestry predates these snapshots; original Tomorrow
author PR #432 merged 2011-09-28, explicit MIT source notice already
retained (promised CLA not inspected). Earlier bright CSS split history
2012-05-11 and changes through 2022 further establish precedence, but
exact c9 creation/author and direct copy event not recovered. Strong
derived/shared-expression evidence, not proof of independent authorship.

Disposition: Day retain/elevated linked TextMate review, not separate
license or new outreach. Both night variants retain/standard, extend
ace-theme-tomorrow existing MIT partial component to their locations.
No SDK license imported into runtime, no additional notice duplication.

## Cloud Editor light/dark

[Ace PR #5404](https://github.com/ajaxorg/ace/pull/5404), Marin Sokol,
2023-11-29/30, adds two new accessible modern themes. Initial CSS/wrappers
root BSD, no individual wrapper header. PR body lacks explicit grant
despite contemporaneous PR template containing it; CONTRIBUTING.md
explicitly describes BSD and invites PRs. Review comments formatting only.
Do not infer signed CLA or employer authority. Initial CSS has no external
image URL; current CSS likewise no url() in either. Both current payloads
exactly match upstream source/build.

Path-filtered CSS history (all visible entries at target source):
- Light: #5404 2023-11-30; #5473 and #5474 2024-01-29; #5492 2024-03-01;
  #5558 2024-05-21; #5627 2024-08-19; #5633 2024-08-26;
  #5812 2025-05-23; #5815 2025-06-03; #5873 2025-10-02.
- Dark: #5404; #5432 2023-12-19; #5473/#5474; #5492; #5523 2024-04-03;
  #5558; #5627; #5812/#5815/#5873.
Changes include contrast, snippet markers, annotation, diff, and gutter
accessibility/internal UI improvements. History does not independently
establish original color scheme authorship or per-commit external rights.

| Initial vs current | Initial | Current | Shared | Equal |
| --- | ---: | ---: | ---: | ---: |
| Cloud Editor Light | 45 | 54 | 43 | 24 |
| Cloud Editor Dark | 45 | 54 | 43 | 31 |

Initial light/dark share 43/45 selectors, zero identical declarations.
Compare initial CSS with pre-import parent 95af5608 candidates:
One Dark, GitHub Dark, Tomorrow Night Bright, Chrome, TextMate.
Light 0 equal declarations with each; Dark 1 with One Dark, Chrome,
TextMate, zero with other two. One Dark shares 26 selectors, only two
distinct six-digit color values #282c34 and #e8e8e8. No strong retained
expression match to these candidates; not exhaustive all themes.
GitHub Light Default absent at this parent; excluded from comparison.

### Cloudscape evidence

Pre-import Cloudscape snapshot b032180beff66946ab7bf3d960ef36d9f5766d80 (2023-11-20):
both palette files explicitly Amazon.com/affiliates copyright and
SPDX Apache-2.0. Classic and visual-refresh examined separately,
six-digit hex values case-insensitive, distinct counts, no CSS semantic
comparison; classic imports visual-refresh base.

| Theme | Distinct initial colors | Classic matches | Visual-refresh matches | Current distinct | Current classic | Current visual-refresh |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Light | 14 | 3 | 1 | 20 | 7 | 1 |
| Dark | 16 | 2 | 1 | 26 | 5 | 2 |

Initial light classic #d13212, #906806, #0073bb; visual-refresh #ffffff.
Initial dark classic #ff5d64, #44b9d6; visual-refresh #e0ca57.
Current additional matches: light #f2f3f3, #16191f, #545b64, #eaeded;
dark #d5dbdb, #95a5a6, #2a2e33 and #ffffff. These show contextual
palette relationship, not copying a token file or exact source. No
additional Apache license component asserted.

[Cloudscape PR #1951](https://github.com/cloudscape-design/components/pull/1951)
merged 2024-02-12, explicitly identifies themes added in Ace 1.32.0
and implements compatibility version checks. This is downstream usage,
not a pre-import source or grant for Ace. Later #1999 makes themes opt-in.
Focused search for distinctive #9749d1/#c674dc in Cloudscape default
branch found no results; not evidence of absence in historical private
or public sources. Remaining palette provenance and contributor authority
open. Recommend both retain/standard with independent review; no
unsupported One Dark or Cloudscape license mapping. Escalate if concrete
retained third-party material is identified.

## Evidence pins

All listed evidence records were obtained in this investigation from
pinned source files; build blob equality checked against fork. The
historical research source and current runtime mapping are distinct.
- [c9/core / LICENSE ](https://github.com/c9/core/blob/7e1ac98f51b85e8bed401c593774ef73ada3cd07/LICENSE) — `95c506ef3c90fd4f4847b0b6af5bc30d0aa5a70c`, marker `1.5 Certain items`
- [c9/core / node_modules/ace/LICENSE ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/LICENSE) — `4760be2a6220cf545129b233e20574f2a7bb630e`, marker `Copyright (c) 2010, Ajax.org B.V.`
- [c9/core / plugins/node_modules/ace/LICENSE ](https://github.com/c9/core/blob/7e1ac98f51b85e8bed401c593774ef73ada3cd07/plugins/node_modules/ace/LICENSE) — `4760be2a6220cf545129b233e20574f2a7bb630e`, marker `Copyright (c) 2010, Ajax.org B.V.`
- [c9/core / node_modules/ace/lib/ace/theme/cloud9_day.css ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/lib/ace/theme/cloud9_day.css) — `ec1b56b1ab13f0b64e4140f7126724930a3b9e5e`, marker `#FBFBFB`
- [c9/core / plugins/node_modules/ace/lib/ace/theme/cloud9_day.css ](https://github.com/c9/core/blob/7e1ac98f51b85e8bed401c593774ef73ada3cd07/plugins/node_modules/ace/lib/ace/theme/cloud9_day.css) — `ec1b56b1ab13f0b64e4140f7126724930a3b9e5e`, marker `#FBFBFB`
- [ajaxorg/ace / lib/ace/theme/cloud9_day.css ](https://github.com/ajaxorg/ace/blob/87ad55daf243bdc619e15fbf220dc5ded235ed4c/lib/ace/theme/cloud9_day.css) — `8df0dbe5ddaaddb6495193073b95a2ca49607081`, marker `#FBFBFB`
- [ajaxorg/ace / src/theme/cloud9_day-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/cloud9_day-css.js) — `57a08a0c8adccedec3f8e3a8c4b94ee304065b87`, marker `#FBFBFB`
- [ajaxorg/ace-builds / src-min-noconflict/theme-cloud9_day.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-cloud9_day.js) — `a002a0b931b1f06f254f7f3a7332bc27a149bc96`, marker `ace/theme/cloud9_day`
- [c9/core / node_modules/ace/lib/ace/theme/cloud9_night.css ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/lib/ace/theme/cloud9_night.css) — `e30842b390ca5590b903f471fa3174de3cb01fde`, marker `#E78C45`
- [c9/core / plugins/node_modules/ace/lib/ace/theme/cloud9_night.css ](https://github.com/c9/core/blob/7e1ac98f51b85e8bed401c593774ef73ada3cd07/plugins/node_modules/ace/lib/ace/theme/cloud9_night.css) — `e30842b390ca5590b903f471fa3174de3cb01fde`, marker `#E78C45`
- [ajaxorg/ace / lib/ace/theme/cloud9_night.css ](https://github.com/ajaxorg/ace/blob/87ad55daf243bdc619e15fbf220dc5ded235ed4c/lib/ace/theme/cloud9_night.css) — `5577fd2d454b1ee3f063ac33b20e20f9ab75c2ef`, marker `#E78C45`
- [ajaxorg/ace / src/theme/cloud9_night-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/cloud9_night-css.js) — `a43e550817176199735e28b3cc24f0cb04542aac`, marker `#E78C45`
- [ajaxorg/ace-builds / src-min-noconflict/theme-cloud9_night.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-cloud9_night.js) — `954366fbaa887a0283c598349dac86e05a209769`, marker `ace/theme/cloud9_night`
- [c9/core / node_modules/ace/lib/ace/theme/cloud9_night_low_color.css ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/lib/ace/theme/cloud9_night_low_color.css) — `99d1344eabe1a6feba0c7a5b8f8c6734955969a4`, marker `#DAA637`
- [c9/core / plugins/node_modules/ace/lib/ace/theme/cloud9_night_low_color.css ](https://github.com/c9/core/blob/7e1ac98f51b85e8bed401c593774ef73ada3cd07/plugins/node_modules/ace/lib/ace/theme/cloud9_night_low_color.css) — `99d1344eabe1a6feba0c7a5b8f8c6734955969a4`, marker `#DAA637`
- [ajaxorg/ace / lib/ace/theme/cloud9_night_low_color.css ](https://github.com/ajaxorg/ace/blob/87ad55daf243bdc619e15fbf220dc5ded235ed4c/lib/ace/theme/cloud9_night_low_color.css) — `bbeaf2690914b336d5dfbe5087c40a17ea245225`, marker `#DAA637`
- [ajaxorg/ace / src/theme/cloud9_night_low_color-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/cloud9_night_low_color-css.js) — `fc2d55e9b7bf68575ac3191cd57515cd2cd048a1`, marker `#DAA637`
- [ajaxorg/ace-builds / src-min-noconflict/theme-cloud9_night_low_color.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-cloud9_night_low_color.js) — `546d10d70198729cce2c39ad89ecbcefb3b1107f`, marker `ace/theme/cloud9_night_low_color`
- [ajaxorg/ace / src/theme/cloud_editor-css.js ](https://github.com/ajaxorg/ace/blob/b0ee067fadaf9593ed2207f363a402eb9ab8d57a/src/theme/cloud_editor-css.js) — `4ec44de04bda12403d959bbc60839f9038b65d42`, marker `#9749d1`
- [ajaxorg/ace / src/theme/cloud_editor-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/cloud_editor-css.js) — `a6cc1eb93ccea561cd860d262e29d594d5b278f9`, marker `#9749d1`
- [ajaxorg/ace-builds / src-min-noconflict/theme-cloud_editor.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-cloud_editor.js) — `bb64b11470f5cd2d3077e4ee8834c7e80b89ea12`, marker `ace/theme/cloud_editor`
- [ajaxorg/ace / src/theme/cloud_editor_dark-css.js ](https://github.com/ajaxorg/ace/blob/b0ee067fadaf9593ed2207f363a402eb9ab8d57a/src/theme/cloud_editor_dark-css.js) — `14df54d84370abb16788bdaeee50d3f15cdcf29c`, marker `#c674dc`
- [ajaxorg/ace / src/theme/cloud_editor_dark-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/cloud_editor_dark-css.js) — `3ac9ddd6930a026903b88aadb371051192adbb70`, marker `#c674dc`
- [ajaxorg/ace-builds / src-min-noconflict/theme-cloud_editor_dark.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-cloud_editor_dark.js) — `67c34eab819d68001ac81af9553205b3baaa35d5`, marker `ace/theme/cloud_editor_dark`
- [c9/core / node_modules/ace/lib/ace/theme/textmate.css ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/lib/ace/theme/textmate.css) — `18e2b4ee6939ce941361b42fe0d7fc919eac9c4b`, marker `rgb(3, 106, 7)`
- [ajaxorg/ace / src/theme/textmate-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/textmate-css.js) — `f9954255941a3f10c5a7d9e70b9de5edd836ffe7`, marker `rgb(3, 106, 7)`
- [c9/core / node_modules/ace/lib/ace/theme/tomorrow_night_bright.css ](https://github.com/c9/core/blob/106832d7b6f5f10fd83553db34e84c6478b42af3/node_modules/ace/lib/ace/theme/tomorrow_night_bright.css) — `c0c33739a331fffca4229d7e8ab94aba28f8840a`, marker `#E78C45`
- [ajaxorg/ace / src/theme/tomorrow_night_bright-css.js ](https://github.com/ajaxorg/ace/blob/95af5608b655259d12cdbc4ca28cf450f9e649c7/src/theme/tomorrow_night_bright-css.js) — `1d0b598958375323f2273d60f9648e9698e58001`, marker `#E78C45`
- [ajaxorg/ace / LICENSE ](https://github.com/ajaxorg/ace/blob/b0ee067fadaf9593ed2207f363a402eb9ab8d57a/LICENSE) — `4760be2a6220cf545129b233e20574f2a7bb630e`, marker `Copyright (c) 2010, Ajax.org B.V.`
- [ajaxorg/ace / CONTRIBUTING.md ](https://github.com/ajaxorg/ace/blob/b0ee067fadaf9593ed2207f363a402eb9ab8d57a/CONTRIBUTING.md) — `fbfb7de127ddff2d450187ba9aedb6795e77ea35`, marker `The Ace source code is released under the BSD License`
- [ajaxorg/ace / .github/PULL_REQUEST_TEMPLATE.md ](https://github.com/ajaxorg/ace/blob/b0ee067fadaf9593ed2207f363a402eb9ab8d57a/.github/PULL_REQUEST_TEMPLATE.md) — `6bdaa999fc45c5676086faa986da6a6b561d5e3a`, marker `By submitting this pull request`
- [cloudscape-design/components / style-dictionary/classic/color-palette.ts ](https://github.com/cloudscape-design/components/blob/b032180beff66946ab7bf3d960ef36d9f5766d80/style-dictionary/classic/color-palette.ts) — `26a2507abf5461ff4575f6730510171bc77d5684`, marker `#d13212`
- [cloudscape-design/components / style-dictionary/visual-refresh/color-palette.ts ](https://github.com/cloudscape-design/components/blob/b032180beff66946ab7bf3d960ef36d9f5766d80/style-dictionary/visual-refresh/color-palette.ts) — `ef869109f3cd516b8588ceb5b5cf557970000ece`, marker `#e0ca57`
- [cloudscape-design/components / LICENSE ](https://github.com/cloudscape-design/components/blob/b032180beff66946ab7bf3d960ef36d9f5766d80/LICENSE) — `67db8588217f266eb561f75fae738656325deac9`, marker `Apache License`
- [cloudscape-design/components / src/code-editor/ace-themes.ts ](https://github.com/cloudscape-design/components/blob/463e9eb3805559da03e735476fa4ba716cc30ac0/src/code-editor/ace-themes.ts) — `8348ce0bbc9976a2acbfc6698a70625392ef11fb`, marker `cloud_editor_dark`
- [cloudscape-design/components / src/code-editor/util.ts ](https://github.com/cloudscape-design/components/blob/463e9eb3805559da03e735476fa4ba716cc30ac0/src/code-editor/util.ts) — `d96e6c01e36ab059d64d77c5c6dd27bf33a09d1b`, marker `supportsCloudEditorThemes`

## CI and release boundary

afcc6aa0: research 46448131983 and rehearsal 46448131891 SUCCESS,
Offline foundation 46448131972 FAILURE: two stale count assertions
(test_supply_chain 493 vs 492; test_vendored_assets 473 vs 472).
Corrective commit f6cb453e4bfda7fe53f645a527417b6e8004bba2 updates expected counts only, CI not yet verified.
R5.6e.1 adds evidence/mappings, not vendor or runtime changes. No local
suite execution, published artifact inspection or new outreach. No
clearance; all existing issue gates and Draft/HOLD remain.
