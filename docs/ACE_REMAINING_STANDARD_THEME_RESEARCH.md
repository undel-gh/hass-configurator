# R5.6e.3a — Remaining standard theme CSS provenance review

Baseline `b4e59c9d6acb091716fd9685fc49556f8484be21`, 2026-12-01.
Exact-head workflows 46701964568 / 46701964642 / 46701964713 all
SUCCESS (metadata, not new ZIP content inspection). Seven remaining
standard themes researched at original CSS, retained material and
graphics level. All retain / standard / retained-review-open.
No runtime/vendor/lock/profile change, new exclusion, restoration,
author contact or release approval.

## Ambiance — Sky Edit, CodeMirror and Ace

[Sky Edit theme history](https://github.com/Gozala/sky-edit/commits/master/data/theme.css)
earliest named history f03f8f6c5de8e35e68771629eedaa0055b36e26e
(2011-09-05), Irakli Gozalishvili. Update 09841029 (2012-02-14)
explicitly says match GCLI style. 88d24bb15e0a63e3629aa200896e8b05cb3e1889
(2012-02-20, Improve theme) adds data/noise.png. April 12 2012
[Sky Edit 0.6.1 snapshot](https://github.com/Gozala/sky-edit/tree/f30d568501478254e9533e7ff1c19d0e6b5a0e2f):
data/theme.css e2db3a7fb4453e717ab8d00f7ffaa1640334cbc8;
data/theme.js 0026415d18330a7a3c69cc63b6200adefc72503e contains
historical Ace tri-license wrapper by Fabian Jakobs;
package.json f2b5117c61438ab2356ee250b3ac6f61d1272c00 explicitly
declares MIT and author Gozalishvili, links jeditoolkit.com/LICENSE.
No root LICENSE file in inspected tree; target license URL not
recovered. Package-level declaration not proof every embedded
third-party graphic is covered.

[CodeMirror 28a2d8f3, 2012-04-17](https://github.com/codemirror/codemirror5/commit/28a2d8f3c66914678be5b6ca8292fa657e97b724)
by same author explicitly ports Sky Edit Ambiance.
theme/ambiance.css ce13212c754456cfc67ff08b6fd0fc8e2f1ae345.
[Pre-Ace August 29 snapshot](https://github.com/codemirror/codemirror5/blob/2151b96b3291496a6a2debffa2de188ccb2ae362/theme/ambiance.css)
9902ecad7069d05cda5f10e05d8b64997ce3abe5.
[Historical root MIT LICENSE](https://github.com/codemirror/codemirror5/blob/2151b96b3291496a6a2debffa2de188ccb2ae362/LICENSE)
3916e96b2dd2b96c863f9cd8e9709109f67512ed, 1228 bytes, SHA-256
ac8c2d7724613151f5874fb48365c6a29ad43e8f8efa12413499625955b6c8c5.
Copyright Marijn Haverbeke 2012; separate subdirectory licenses
excepted, no theme/ LICENSE or COPYING in inspected exact tree.
Preserve whole-file MIT reference in review-only inventory, not
assignment of CodeMirror package/version/PURL to Ace.

[Ace PR #936](https://github.com/ajaxorg/ace/pull/936) Gozala
references CodeMirror demo as same theme. First Ace commit
df4816a769c0ddc5a8453b27054a550862a41f0e (2012-09-13),
lib/ace/theme/ambiance.css fba5dcc35a08302984c7b43278d2099c51e7109c,
wrapper 4c74d6f8ae8718cd5f209b04c571887951352e7a with Gozalishvili
MIT permission text labelled BSD. Same author, post-BSD
Ace contribution. Sky Edit uses Ace selectors; initial Ace CSS
shares 48 selector occurrences and 43 complete normalized blocks
with Sky Edit's 81 rows, of 51 Ace rows. Current 54 rows, 41
common/34 equal. Strong direct source-family relation; do not
infer which exact source file was copied or assert new CodeMirror
runtime code dependency. Common Ace/earlier theme styles and
generic UI declarations not proof of new third-party import.

Original noise.png is 17742 bytes, 200x200 IHDR, Git blob
432e05bfd1ad12acf98c5c9b7fc4bfca2f817e25 at first 2012 addition
and Sky Edit 0.6.1. Binary fetched as base64 from repository.
Exactly equals embedded image in first and August CodeMirror
CSS, first Ace CSS and current Ace literal CSS. No re-encoding
or normalization. Original texture origin before Sky Edit not
established; no evidence recovered of Ubuntu theme file import.
Sky Edit also referenced glyphicons-halflings.png (blob
0b7afb3dbabf943365b1ab3e7c1daed2b3dd843a in tree); neither that
reference nor its image established in current theme, which
has only noise plus two 1x2 indent guides. Do not assign
Glyphicons license merely because present in another repository.
Historical Ambiance CSS includes noise.png URL in a rule but
current CSS has only inline PNG URLs. Existing ICC inventory
reports no ICC hits. Preserve credit and scoped review reference;
original image authorship/authority remain for independent review.
No new author query by default; if necessary ask Gozalishvili
only about original texture/retained material and permission.

## Chaos — direct permission and actual Space Editor source

[Space Editor issue #9, 2012-12-13](https://github.com/chaoscollective/Space_Editor/issues/9):
Matt Pardee asks to modify the theme and add it to Ace core for
public use. Matt Wolfe (mattwolfe) explicitly agrees and encourages
necessary changes. [Ace PR #1156](https://github.com/ajaxorg/ace/pull/1156)
expressly identifies this permission/source. First Ace commit
ba4c463ba9f7190c53d7455cead138a4ddea6bff, author C9
(c9developer), CSS a2b6c9eb8a3528188e3a7a6a97e540f6e14dc174,
wrapper 9ee83720c367e8f435307755b51716dc153e25cd (reused
Gozalishvili MIT-text/BSD-labelled wrapper, not authorship of
Space Editor palette). [Adam Kumpf PR #1332](https://github.com/ajaxorg/ace/pull/1332)
2013-03-28 changes fold and indent guides explicitly to match
original Space Editor. Strong scoped authorization and actual
upstream incorporation; not a new separately declared SPDX
license for entire Space project or proof of all contributors' rights.

Space Editor path history first public/js/theme-chaos.js
a3bfaa44505faf41c6f3f5f450138cb6be0035ac (2012-01-26),
blob b02f6604e8e7d7d76601694ff38644caa8c0f553; author root
does not identify original individual. Adam Kumpf 6178b182
(2012-05-29) updates Ace, blob 5db6d481f0644ad98230ef47ef55161d80be8440,
same as [2012-10-27 latest pre-port snapshot](https://github.com/chaoscollective/Space_Editor/blob/c7a9a38cbac8cb7bc0bde19e78e7c78b78273b5f/public/js/theme-chaos.js).
README at that snapshot ef76e72c994a9456c18135303f1114d62a186a2f
says project open source and invites forks, no express license
text; nested node dependency licenses are not Space terms.
Extract actual literal b.cssText, no JS evaluation. Space 55
selector occurrences versus first Ace 34, 33 common/31 equal;
current 42, 30 common/25 equal. Named syntax roles (e.g.
keyword #00698F, operator #FF308F, number/string #58C554,
support.function #00AEEF, meta.tag #BE53E6) demonstrate source
lineage beyond generic UI. The latest pre-port snapshot and current
Ace theme contain no PNG (earlier Space Editor snapshots did; see below).
Retain existing wrapper notice, credit Chaos Collective and
Pardee; direct permission is strong positive evidence under
existing BSD context. No new license file for Space project,
no automatic outreach; independent assessment of scope/authority.

### R5.9b.1 — complete observed pre-port CSS change-point census (2026-12-22)

Reviewed baseline `0381e8e5599afa7a91581d61f3b7e2248e1dd535`, tree
`3b830568367de15e028ead530fd7edc6949fd291`. Listed the 23 commits returned by
GitHub for Space Editor's default branch (limit 100), from 2012-01-26 to
2012-10-27; fetched `public/js/theme-chaos.js` at all 23 immutable SHAs.
All 23 resolved, five distinct blobs in five successive groups (7, 3, 3,
1, 9 observations in chronological order). This bounds the observed
default-branch history, not every fork, unpublished revision or contributor.
Fetched all five bodies as base64, decoded and independently verified Git
blob SHA-1 and calculated SHA-256. The January and March changes and first
May change were not previously replayed. Last May and October bytes match.

| First observed revision | File Git blob | SHA-256 | Bytes |
| --- | --- | --- | ---: |
| [2012-01-26](https://github.com/chaoscollective/Space_Editor/blob/a3bfaa44505faf41c6f3f5f450138cb6be0035ac/public/js/theme-chaos.js) | `b02f6604e8e7d7d76601694ff38644caa8c0f553` | `38ba48948544722f9dd41588e77904c0adc9ab16be65c8cc8d033afe4ca5a1be` | 4371 |
| [2012-01-29](https://github.com/chaoscollective/Space_Editor/blob/f5323dc67a68bc6f0e0edde87fd9b10b37cf18f5/public/js/theme-chaos.js) | `371192f615239d47238f69d15a62c647f736ae6a` | `3d7448d2da1700453b327c3c62767ee04db6acd08ed911c05e46c9e99ea09bbb` | 4448 |
| [2012-03-30](https://github.com/chaoscollective/Space_Editor/blob/45dc19c03363f812d0df37f576f0db192cc1d100/public/js/theme-chaos.js) | `dcb05ee6a28da4d0751d03c0d76286cd748eeca0` | `bef347321bb2079ae2c3fb173329af8032b9637e8f16318ca613fc56464d98a6` | 3391 |
| [2012-05-26](https://github.com/chaoscollective/Space_Editor/blob/d0fa8ecf19cb2b2446cc9b18818459722ac7b722/public/js/theme-chaos.js) | `3bfcca8cacdce9f7d49e378a86cdf08c3edbdd06` | `74e74b063d073b6ef028570b07968a4467543fe3b106b7be2ca7b163440b55b9` | 3474 |
| [2012-05-29](https://github.com/chaoscollective/Space_Editor/blob/6178b182a1b9548b9bc42b44edf345bf00cb88d9/public/js/theme-chaos.js) | `5db6d481f0644ad98230ef47ef55161d80be8440` | `3bc90bc6b6f0bf702f33449343f0d13de7ac44247f11ef15cc20e77e7aaeb51c` | 3491 |

Replayed the existing `standard_css_blocks` multiset normalization (not
CSS cascade or a measure of protectable expression). The initial Ace CSS
34 rows is pinned at `a2b6c9eb8a3528188e3a7a6a97e540f6e14dc174`;
current CSS 42 rows is pinned at `503669d5dc8e82e82ffbc3ed7c91a8c90ab28125`
in the historical Ace CSS module. Independently decoded the delivered
`theme-chaos.js` JSON string without evaluating its JS; byte-identical to
the 3029-byte source CSS literal after removing the inspected CommonJS
wrapper, SHA-256 `ab9a937d827ba9d13423e3328345df839517801c249fc4cb5543ba3504f4a709`.
Delivered Git blob `14b93d1d38e40edbb33adbfeda0f2c4bbf5310c0`, SHA-256
`f9f4b8c1a5ff24eafeca38a17679588e48599ac0f387dc033db538f4c11f7498`.

| Space revision | Rows | Equal / common vs preceding | Equal / common vs first Ace | Equal / common vs delivered CSS |
| --- | ---: | ---: | ---: | ---: |
| Jan 26 | 54 | — | 27 / 32 | 22 / 30 |
| Jan 29 | 55 | 51 / 54 | 29 / 33 | 23 / 30 |
| Mar 30 | 55 | 53 / 55 | 29 / 33 | 23 / 30 |
| May 26 | 55 | 50 / 55 | 31 / 33 | 25 / 30 |
| May 29/Oct 27 | 55 | 52 / 55 | 31 / 33 | 25 / 30 |

22 nonempty normalized selector/declaration rows are shared by all five
Space snapshots and the delivered CSS. They include cursor, bracket,
keyword/operator, constant, string/comment, variable, tag and attribute
roles. Three further retained rows align with the May snapshots, including
the fold change and CSS-only warning/error presentation. The first observed
snapshot therefore matters for remaining CSS authority: later port consent
and contribution alone do not identify its original authors. No conclusion
about creative authorship from the count. The first two snapshots contain
two exact historical PNGs (warning/error), removed by March 30:
340 bytes `d631409e41aebec94f9b4a9ab4e0e872c7622d7be9b65b143575efcd43acd6fd`,
478 bytes `4aabb2174f650b9c2d9d2e6762766be00aa44b098704dbeae053658b762c4ab3`.
Neither present in subsequent three Space snapshots, initial Ace CSS or
current CSS. Bounded exact raw PNG and canonical base64 byte scans across
627 tracked `hass_configurator/` files found zero hits. No PNG binaries
copied into this repo; no claim about transformed encodings, wheel/sdist,
Docker layers or upstream repository licensing of historical images.

**Authority:** re-read all three [issue #9 comments](https://github.com/chaoscollective/Space_Editor/issues/9),
including Wolfe's [express affirmative response](https://github.com/chaoscollective/Space_Editor/issues/9#issuecomment-11356170)
to modifying the theme and including it in Ace core for general public
use, and Pardee's follow-up reporting merge. [Ace #1156](https://github.com/ajaxorg/ace/pull/1156)
merged at `de81444deb671efdae264014fa3fec54f1374c98` Dec 14; [#1332](https://github.com/ajaxorg/ace/pull/1332)
by Adam Kumpf merged `5f71ad1ecb69bdc9780a4466be2dbeefd46ed8e3`.
The latter is specifically about synchronizing fold/indent with Space.
The project account in [issue #7](https://github.com/chaoscollective/Space_Editor/issues/7#issuecomment-9838004)
described the project as its own initial code dump and in [issue #3](https://github.com/chaoscollective/Space_Editor/issues/3#issuecomment-9837861)
discussed the collaborators' own editor design choices. These support
project-level development/publication context, not Wolfe's exclusive
authority for every row or an explicit grant covering all contributors.
The observed commit list did not expose reliable Git author/account details
for the three additional changes; no assignment inferred. Keep existing
scoped historical credits/permission (already in NOTICE), not a new BSD/MIT
assignment or separate dependency. `chaos-authority` remains review-open:
seek original CSS ownership/authority and downstream distribution scope
only if separately authorized, or evaluate optional theme exclusion if the
gap remains material. No fresh outreach or runtime authorization.

Reproducibility: existing external-theme research now fetches all five
change-point pins plus the unchanged October witness, compares transitions,
first/current multiset relations, the stable rows and exact PNG census.
The verifier was run locally on the five actual Git-blob-verified snapshots
and pinned Ace CSS; all comparisons passed, five palette mutations rejected.
No change to the historical comparison's normalization. The CI report's
new `space_chaos_history` field is evidence, not clearance.

## Crimson Editor

First retrieved Ace path [3ce714eb, 2011-07-21](https://github.com/ajaxorg/ace/commit/3ce714ebd42c0bd0a887f4ec4a63fd6ad844cd59)
iebuggy, lib/ace/theme/crimson_editor.js e48349ceb20ee7635797854db1d20ff568abc658.
Release 0.2.0 CHANGELOG also credits iebuggy. Initial wrapper
tri-license MPL/GPL/LGPL, historical header names Fabian Jakobs
not proof original color scheme by Jakobs. Root LICENSE
853e4fd5a5652c970ee8b122b05a0656b68011e0 at that revision
explicitly tri-licenses project. No associated original PR
recovered via commit/pulls. Initial inline CSS contains current
keyword blue, string rgb(128,0,128), support.function
rgb(192,0,0), comment rgb(76,136,107), numeric rgb(0,0,64)
roles and common Ace UI declarations. Pre-split JS
c098153754b2cad51ca54be3129dcf504d32d5f7 at 0e6bf2bd,
split CSS e38910aae60a4389f9a5945ef80ac19677bb093b at 8a3e7b0f.
Existing BSD wrapper history remains authoritative. Initial/split
CSS has no PNG; first guide added July 2012, normal unchanged
at May 2013, current active added 2022 and unchanged 2023.
No original Crimson Editor program/theme file import established.
Visual/editor name not proof of proprietary material. Bounded
source history; no claim exact upstream inspiration or signed
individual CLA. Keep standard; if reviewer finds substantive
retained expression request precise historical Ace evidence.

## Eclipse

Earliest separate CSS [fe837c32, 2010-04-26](https://github.com/ajaxorg/ace/commit/fe837c321a2c1fba90ca62cc77386ed6cd7532c5)
Fabian Jakobs, css/eclipse.css blob
5206e22a30f0a4647db7e8c09c3aab394a1d9e7d. Parent tree has
css/editor.css and css/tm.css, no Eclipse-named file. No root
LICENSE in inspected earliest tree; don't assign later terms
retroactively. [140d80a1, 2010-09-30](https://github.com/ajaxorg/ace/commit/140d80a15ea8bf28b605fed68d77acfa48a6acd9)
renames to src/ace/theme/eclipse.css
91cb5ee599ca1e5815464438352dbe2c9101045f, adds Eclipse.js
224d916524fff72e2227ee6307b3fa7154162e6f. Subsequent
src -> lib path change, lowercase wrapper, historical tri-license
header and BSD wrapper already pinned in previous audit.
[db757582, 2011-02-15](https://github.com/ajaxorg/ace/commit/db7575829c87ccfa7407b2162220cd3d7d580d53)
Julian Viereck moves CSS inline, adjusts gutter (not exact
identity of full CSS), JS c97ae0d0a09d67aaa283924fa964be257ffc8ec8.
2012 CSS split c39a8470aed38b147838717337b9f3e85b4fb33c.
Named initial RGB values still present: keyword 127,0,85,
string 42,0,255, documentation comment 63,95,191, XML PE
104,104,91, selection 181,213,255. No evidence of actual
Eclipse project stylesheet/config import in examined history;
color similarity alone does not require Eclipse software license.
Same normal and active guide images as Crimson Editor and
SQL Server, later Ace additions. Earliest source terms and
full transformation not established; standard review remains.

## Gob (Green on Black)

[PR #3263](https://github.com/ajaxorg/ace/pull/3263), William
Totten describes green-on-black simple highlighting inspired
by dumb terminals. [75c00098, 2017-04-07](https://github.com/ajaxorg/ace/commit/75c000988ba29a7ed447d7dc7ebf9857cb5a664b)
CSS 2c2b50de80de07cebedca07767f313456782fa75, BSD wrapper
4b8e487d230fcfab530e0abc0f56cebfcb7c772e. Maintainer merge
acknowledged April 9. Exact predecessor Twilight CSS at
9357d1f95277b105e3101e75d1f3c3c077b5f9c0
ae353dae6248a3cfd55c9596f893f5ade0e74e45: 38/38 selector
occurrences common, 5 equal complete blocks. Comparison with
other then-existing Tomorrow Night Bright, Terminal and Monokai
had substantially lower common/equal counts; supports internal
Twilight-shaped template with substantial independent colors,
not exact edit history. Existing official Twilight and Ace
license evidence relevant; no additional external unknown
source or separate grant identified. Initial CSS all 38
normalized blocks still present; current adds active guide.
One initial normal image persists; 2022/2023 guide history
below. No external terminal emulator code import established.

## SQL Server

[PR #2457](https://github.com/ajaxorg/ace/pull/2457) Morgan
Yarbrough (Sevin777) expressly describes creating a theme
imitating SSMS, with extra data-type color. First theme commit
ede82e7137516dcc0f4e6afa155fa4e93f8d35c4 (2015-04-17),
CSS a752280d25d1e8953a0e3ad471baa83330e48d72, BSD wrapper
ab657483aa140c8b38aed5fb7f992e34492c8660. Parent f0b3aa0a
is the earlier folding contribution; folding/snippet license
evidence alone does not cover theme. Parent Chrome CSS
c91e802afeb05d3d6f9e1c0d4af1bd4f8d4a2878: 39/47 selector
occurrences, 38 common and 37 equal complete normalized blocks.
Compared to same-parent Crimson Editor/Eclipse/TextMate
(17/8/25 equal under earlier left-occurrence test), Chrome
is clearly stronger witness. Current SQL Server 43 rows,
33 common/23 equal with historical Chrome. Indicates Ace CSS
adaptation, not proof copied Microsoft stylesheet. Specific
SSMS-inspired keyword #0000FF, comment #008000, string #FF0000,
support.function #FF00FF, data type #11B7BE in current.
Historical normal guide identical to Chrome-family image,
current same two guide images as Crimson/Eclipse. No Microsoft
program source/assets established by PR or CSS evidence;
screenshot comparison is design intent, not redistributed
SSMS screenshot. Keep standard; do not contact Microsoft
unless substantive actual imported material identified.

## Terminal — Tomorrow Night Bright retained lineage

First [1042f2a1, 2013-03-02](https://github.com/ajaxorg/ace/commit/1042f2a1060a6b3f791ac13a6a4d0270bbf59bc6)
h3rb CSS 911ef755fcf881033c76b1e4f4954197809e5faf; wrapper
[6f6ec76f](https://github.com/ajaxorg/ace/commit/6f6ec76f7b84f02789297128882d8b89475fcbb6)
d7ff36ae392e2bb38a89e5335fbdf8ecc85b9aaa, BSD.
No associated original PR retrieved through first/later
commit/pulls. Immediate parent c17238765bc457e4940b259b0d5300e1cd577125
Tomorrow Night Bright CSS 065e2f001529be4161c9e4044483a2cb058e8327.
Both 45 selector occurrences, all 45 common, 29 equal
(nonempty). Current Terminal 45, 40 common and 24 equal.
Other same-parent Tomorrow Night, Eighties, Blue compared:
2/1/1 equal blocks respectively (bounded initial comparison).
Distinct retained roles support substantive Tomorrow Night
Bright lineage: constants #E78C45, functions #7AA6DA,
class #E7C547, strings #B9CA4A, tags #D54E53; original
black-background and invalid colors also overlap. Extend
existing Tomorrow MIT notice mapping to Terminal; no new
library, version or PURL. Do not claim exact edit sequence
or new copyright grant from h3rb's contribution alone.
Normal indent present from inception, replaced May 2013;
active added 2022, replaced 2023. No external terminal
program code import established. Keep standard.

## Shared Ace license context and exact bounded checks

Root BSD license blob 4760be2a6220cf545129b233e20574f2a7bb630e
at Ambiance, Chaos, Gob, SQL Server and Terminal wrapper
introduction. Gob/SQL Server CONTRIBUTING.md blob
062af59c3df8d04d2dc3f4a7e1bb470d474d7d85 explicitly requires
CLA before acceptance. Actual signatures not inspected.
Direct contributions and explicit Chaos permission are
positive evidence; root license not blanket third-party grant.

Comparison preserves duplicate selector occurrences with
multiset intersection, only normalizes whitespace, theme
prefix and old ace_ class spelling; split simple comma groups
and preserve complete declarations, case, image payload text
and declaration order. Not full CSS parsing, cascade,
edit-history replay, or copyrightability threshold.

| Initial/split vs current | Rows | Common | Equal |
| --- | --- | ---: | ---: |
| Ambiance | 51/54 | 42 | 37 |
| Chaos | 34/42 | 31 | 28 |
| Crimson Editor | 36/36 | 12 | 10 |
| Eclipse | 27/30 | 8 | 5 |
| Gob | 38/39 | 38 | 38 |
| SQL Server | 47/43 | 35 | 25 |
| Terminal | 45/45 | 40 | 36 |
| Sky Edit vs initial Ace Ambiance | 81/51 | 48 | 43 |
| Sky Edit vs current Ace Ambiance | 81/54 | 41 | 34 |
| Space Editor vs initial Ace Chaos | 55/34 | 33 | 31 |
| Space Editor vs current Ace Chaos | 55/42 | 30 | 25 |
| Tomorrow Bright parent vs initial Terminal | 45/45 | 45 | 29 |
| Tomorrow Bright parent vs current Terminal | 45/45 | 40 | 24 |
| Chrome parent vs initial SQL Server | 39/47 | 38 | 37 |
| Chrome parent vs current SQL Server | 39/43 | 33 | 23 |
| Twilight parent vs initial Gob | 38/38 | 38 | 5 |

Current exact CSS after 2023-03-02 commit 7f0ed13e; 2022 active
boundary f1f6517a. PNG counts and identities verified, no external
image URL in seven current CSS files. Chaos uses CSS-only guide.
Ambiance large image unchanged, 2012 normal guide and new
active. Crimson/Eclipse first normal 2012-07-15, preserved
through May 2013; SQL Server imported same normal in 2015.
Gob normal from 2017. Terminal normal changed May 2013.
Light trio shares exact pair of 1x2 PNGs; 2022 active remains
unchanged 2023. Ambiance/Gob/Terminal share exact dark active
replacement in 2023. Existing ICC gate applies; no new ICC
profile found by earlier source/installed report. No independent
blanket graphics rights determination.

| Theme | 2022 CSS blob | 2023/current CSS blob | PNGs |
| --- | --- | --- | ---: |
| Ambiance | 49b32141bad534677926b7096fb4596cc0097a66 | 90a803b6e0bb638735b827cc34bc17b2d275c925 | 3 |
| Chaos | 503669d5dc8e82e82ffbc3ed7c91a8c90ab28125 | 503669d5dc8e82e82ffbc3ed7c91a8c90ab28125 | 0 |
| Crimson Editor | c8a14e18b589fa4b34714e4413e67bd6ab660211 | c8a14e18b589fa4b34714e4413e67bd6ab660211 | 2 |
| Eclipse | 628885d08f0c891aca6f3471dfbcdc74953cd898 | 628885d08f0c891aca6f3471dfbcdc74953cd898 | 2 |
| Gob | 1e72cff638d49b3a3db00746ebee560d86460fd3 | 56f17f37b9dadb1222db242de6e2d3f68efd1249 | 2 |
| SQL Server | e3aa79f48b96030387ba0613018437791933a786 | e3aa79f48b96030387ba0613018437791933a786 | 2 |
| Terminal | 8c38e6d7a986df01620a58714010ca8121f021f1 | ec889ae9034988e2668d7a4cb51bde485bc1866d | 2 |

Delivered vendor blobs unchanged:
Ambiance 90373604f4b32b5116c4d1ca815867837a11933b;
Chaos 14b93d1d38e40edbb33adbfeda0f2c4bbf5310c0;
Crimson Editor 9f71d6711ef9213c34d3f1effca3bb35fc79b79b;
Eclipse 7ad09996e313782a32daa01b7b5219185fc55149;
Gob 2d02bea04140f34c4e29e37daac17050eb53778a;
SQL Server 585decf17dc43c31f59a16872bcfb39f199f973b;
Terminal dc925b1c515f08eaefd3e3d76ae9e5f8d29323ca.

## Disposition and consolidation

Seven themes move from proposed standard-css-followup to
standard-retain-review, preserving canonical standard/retained-review-open.
31 standard candidates, 15 elevated, two excluded. New CodeMirror
MIT whole-file reference review-only (not a SBOM component);
existing Tomorrow library/notice now covers nine locations
including Terminal. Embedded records 52 and notices 77 expected;
source SBOM component count unchanged (58). New tests preserve
duplicate CSS occurrences, exact source-family pins, notice
identity and mapping. No new outreach. Wilson Miner email
reported sent and no reply as of 2026-12-01 by maintainer;
private correspondence not independently inspected. Other
existing/proposed requests unchanged. No default requirement
to contact seven standard contributors; consider bounded
clarification if independent review identifies material gaps.
Independent license review, exact-head CI and actual new
artifact content inspection remain pending. Full local suite
not run. PR #36/#32 remain Draft/HOLD; #9/#24/#33/#34/#35/#37
remain open.


## R5.9b.5 — Earliest Ace CSS authority and BSD transition (2026-12-22)

[Reassessment](ACE_EARLY_THEME_AUTHORITY_REASSESSMENT.md) verifies the
April 2010 direct Jakobs HTML/editor CSS and tm.css split, Eclipse
same-parent scaffold, September 2010 LGPL v3 root publication, November
tri-license wrappers, January corrected initial developer attribution,
2011 inline transfer, 2012 exact split and unchanged CSS at the BSD
root/header transition. Current TextMate/Eclipse CSS literals equal
delivered bytes; selected retained roles 7/7 and 6/7. This materially
strengthens bounded Ace original/project authority evidence; does not
prove all contributor consents, external antecedents, shared graphics
or blanket third-party relicense. Preserve canonical dispositions and
priorities, independent cumulative review and Draft/HOLD; no outreach
or production/metadata changes.


## R5.9b.6 — Chaos / Space Editor authority and linked Merbivore scope (2026-12-22)

[Reassessment](ACE_CHAOS_AUTHORITY_REASSESSMENT.md): recovered four
earliest Space-tree backup paths and all 23 bundled theme candidates.
Exact August 2011 Ace Merbivore CSS is the precursor of the earliest
labelled Chaos backup (prefix rename and one gutter block only).
13 nonempty inherited rows survive in current Chaos, 11 from initial
Ace Merbivore, 7 also current Merbivore. Ten specific original-input
field/value mappings across nine retained blocks. Wolfe's project
participation and Kumpf's linked Space/Ace contribution strengthen
original modification authority evidence but anonymous early changes,
downstream license and inherited Merbivore scope remain open. Linked
acceptance/optional remediation, no new outreach, no priority or
disposition change, no runtime/NOTICE/inventory/SBOM change. Draft/HOLD.
