# R5.9b.12 — Vibrant Ink original authority and historical downstream licensing scope

2026-12-23. Research-only continuation of R5.6e.2f/2f.2 and
[the integrated Palmer grant](ACE_VIBRANT_INK_RESEARCH.md#r56e4c--vibrant-ink-mit-attribution-integration-2026-12-03).
No new license declaration, release clearance or outreach.

## Original material and custody

The later express MIT confirmation from Justin Palmer (2026-12-02)
for his original theme remains the active scoped basis for
`ace-theme-vibrant-ink-original`. Preserve the existing copyright +
MIT notice and seven retained role witnesses. It does not purport to
license separate Prototype/Script.aculo.us syntax resources,
Schwartz's own port modifications or later Ace graphics/contributions.
It does not establish a contemporaneous 2006 MIT declaration.
The private EML is not re-read here; existing custody and prior
reviewer-reported RSA verification remain as recorded.

Re-read the previously supplied local archive
`tm-vibrantink-theme-prototype-bundle.zip` (SHA-256
`283b009d54ca286bd56a4be647e6f95ae47b951813cfb91f615ccce8849ede6b`).
Six entries, three regular members, all CRCs and all three previous
SHA-256 pins independently checked. The 9,942-byte theme (SHA-256
`a45025e30fa0bfaae06456201f3243fb79cc66b05d97e0168a05486cb5e6f08a`)
is byte-identical to Ace's March 2011 input (Git blob
`67d774a6bf8369d6810a2fcdd7543568e5a5f0f1`). The 428-byte info
plist and 3,623-byte syntax plist remain separate, not covered by
the theme grant. This proves archive/file identity, not original
HTTP/WARC provenance. Private bytes are neither committed nor used
by public CI.

## Earlier historical ports and exact source lineage

| Witness | Finding | Authority boundary |
| --- | --- | --- |
| [vim-scripts mirror](https://github.com/vim-scripts/vibrantink) 2007-02-05, 2007-04-10, 2007-07-30, 2009-03-05 | Jo Vermeulen explicitly credits John Lam's initial Vim port and Palmer's original theme. Public-domain declaration appears with v1.2, not in v1.0/1.1; retains credit in v1.3. | Port-specific declaration; no authority over Lam's or Palmer's material inferred. GitHub API reported four commit roots; their trees and blobs verify, but raw commit preimages could not be reconstructed. Do not equate imported author dates with original release timestamps. |
| [Swasey Gedit variants](https://github.com/mig/gedit-themes/commit/550c05902e30b304b17a996daa81bb835d042253), [clone](https://github.com/mig/gedit-themes/commit/7b9f2e7d2949decc68aad392a0b57729e5237428) | March 2008 fun/nerd variants; June 2008 Vibrant Ink clone credits Matthew Swasey. Five named colors match original palette roles: comment, keyword, function, constant, string. Different globals, no direct Ace reuse demonstrated. | Separate port, not new original grant, no scope extension to Merbivore. |
| [Garside collection](https://github.com/geoffgarside/TextMate-Themes/commit/476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e) 2008-08-07 | First-addition parent lacks theme; Vibrant Ink and Railscasts added together by Swasey. Blob `c81a56f3f3aff7040bfbdbc6822c8df10e5a05bb` equals FilmGirl 2010 and is semantically identical to original except DOCTYPE, as earlier bounded raw comparison already established. | Redistributed collection, not Palmer permission. |
| [GMate March 2009](https://github.com/gmate/gmate/commit/7800175a9f685f92ea9e6a834fb2293968b6863d) | Converted GTK theme with prior LGPL-2-or-later notice and seven role/attribute witnesses. | Independent conversion, not original license or demonstrated Ace input. |
| [pluton1 July 2009](https://github.com/pluton1/vibrant-ink-textmate/commit/0ef01203b304de02afdc610d16a8d3c964aa5965) | Same UUID and scope settings aside from selection color. | Mirror, not rights holder. |
| [Notepad++ November 2009](https://github.com/notepad-plus-plus/notepad-plus-plus/commit/5b23ddeefb7dd5cec85e70ab65d309f1f001a952), [December rename](https://github.com/notepad-plus-plus/notepad-plus-plus/commit/56a236af40108b0c736797e4631ad513fb182110) | First-addition parent absence, exact unchanged rename from bin to installer. Tyler's port identifies Palmer and a 2007-11-16 date; ambiguous GNU Free License label. | Do not map the label to a particular GNU license or infer an original grant. |
| [CodeMirror June 2012](https://github.com/codemirror/codemirror5/commit/1156123453ae99a814aa5b1d99d728d3afeddce0) | Credits Mike Griffin; source header identifies Visual Studio schema. Different keyword, string, comment, atom and number roles; original MIT root unchanged from parent. | Later independent comparator, not source of 2011 Ace port or evidence that all same-named themes share a license. |

## Direct contributor evidence: SourceKit and Ace PR #172

[SourceKit 2011-03-01](https://github.com/mjschwart/sourcekit/commit/33b15335f88b6845e248d1930a7d1891e7ba54f2)
predates [Ace 2011-03-02](https://github.com/ajaxorg/ace/commit/1c6de6babe4b8e031feab04dbda818384b978d3d).
Both original commit objects independently reconstructed; matching
author name/email, same Michael Schwartz contributor header and
historical MPL-1.1/GPL-2.0-or-later/LGPL-2.1-or-later alternatives.
SourceKit parent lacks all three modules; SourceKit theme options
add them, README identifies Ace as embedded editor. Root has no
separate license candidate. The same three JS blobs transfer
byte-for-byte, not merely matching color values:

| Theme | Git blob |
| --- | --- |
| Vibrant Ink | `a6bf79215c9d0036848680076f07ea4ea3066d73` |
| Merbivore | `0843474c72471d967bfecd78e4fd56226386d867` |
| Merbivore Soft | `672278bb260403d31989b02ff956f05ea8ea6669` |

Public API also returned the SourceKit commit in two surviving
forks (GunioRobot and jmuk); these are copies, not independent
grants. Original kenotron/sourcekit URL and earlier mrpants fork
were unavailable in checked API responses. No inference of
unpublished material from those failures.

[Original Ace PR #172](https://github.com/ajaxorg/ace/pull/172)
opened 2011-03-02 17:28:32 UTC and merged 2011-03-07 20:37:54 UTC.
Public GitHub PR/issue-comment observations (not a signed CLA):
Schwartz described the preceding SourceKit work and direct port of
original TextMate files. On [March 3 at 09:39:07 UTC](https://github.com/ajaxorg/ace/pull/172#issuecomment-829587),
maintainer Fabian Jakobs requested the original files conditionally
on licensing permitting inclusion. In [Schwartz's March 3 at 22:31:02 UTC response](https://github.com/ajaxorg/ace/pull/172#issuecomment-832138),
he reported little licensing information, referred to the
user-submitted Wiki/freeware listing for Merbivore and original blog
and file for Vibrant Ink, reasoned the authors were independent of
MacroMates, and offered removal if necessary. Neither freeware
classification nor this personal inference establishes permission.
The original file appeared in `2eea795e` and moved in `abd7a158`
with its bytes intact; the Ace directory declaration is separate.

This is strong affirmative evidence of Schwartz's own public port
contribution and intended historical file-level tri-license, but
also contemporaneous evidence that underlying permission had not
been established in that exchange. It is not proof no permission or
CLA existed; no executed applicable individual CLA or later BSD
election recovered. PR merge and present package BSD do not supply
missing scope. Palmer's later express MIT confirmation resolves his
own original-material scope independently of the 2011 discussion.
The same exchange specifically leaves Swasey original Merbivore/Soft
rights unresolved; preserve R5.9b.6/7 linked Chaos dependency
rather than assuming removal of one carrier clears the other.

## Independent converter and retained-role replay

March 2011: use the contemporary 22-entry scope dictionary and CSS
template in a bounded in-memory comparator, not execute historical
JavaScript (Vibrant Ink not listed in the then converter's theme
catalog). December 2011: use 36 entries, derived fold and selected
word styles, empty-rule removal and exact historical CSS template.

| Candidate input | Template | Candidate / recorded CSS bytes | Equal nonempty blocks | Exact |
| --- | --- | ---: | ---: | --- |
| Original | March | 2256 / 2289 | 14 | No |
| Updated | March (counterfactual) | 2349 / 2289 | 21 | No |
| Original | December | 1745 / 2016 | 19 | No |
| Updated | December | 2016 / 2016 | 27 | Yes |

March port deliberately differs: language/constant role assignment,
bracket color, regexp absence, omitted empty collaboration rule.
The three revised globals appear before the December input update
(background, selection, active line). Updated input also changes
two removed scopes into general numeric/support.function and
adds invalid/deprecated settings; do not identify their original
author just from similar RGB values. December exact CSS replay is
not an assertion that the historical converter ran unmodified
(the script asks for uppercase Theme.tmpl.js, the tree contains
lowercase theme.tmpl.js). The JS template names Fabian Jakobs while
recorded December carrier still names Michael Schwartz; no
whole-carrier identity claimed.

March first CSS vs current CSS: 35 vs 32 normalized rows, 18 common
selectors, 10 equal nonempty blocks. These include original role
correlations (comment, keyword, string, invisibles), revised
selection/active-line, numeric, invalid/deprecated and support
function roles. Individual color equality is not a determination
of protectability or entire-file license scope. The previous seven
original retained role witnesses remain separate. Full row-level
differences and census are retained in the generated report.

March 22, 2012 `a0038069` changes the contributor header from
Schwartz to Jakobs and reindents the last two JS lines, without
changing the CSS literal. May 11 `8a3e7b0f` split preserves
physical CSS bytes. September 6 `8b971619` adds BSD wrapper header
while root license already BSD and body/CSS identical to
`c0b23a78`. Earlier `28bd0496a30b9adbb47f1c8a68959623204e7b56`
is the BSD JS *blob*, not a commit ID. Later indent and active
guide images are verified separately by the previous replay,
not covered by the Palmer grant. Ace 1.45.2 current CSS literal
equals delivered theme literal.

## Reproducibility and disposition

`ace-vibrant-ink-authority.json`: 44 pinned revisions (40 original
commit-object preimages verified; four Vim API-reported roots
separately pinned), 146 exact tree-object preimages, 85 file-path
witnesses (53 unique bodies), 15 explicit path absences. Fetch
immutable public bodies, check Git blob hashes and record SHA-256;
replay earlier Vibrant Ink research solely from the verified
graph. Public PR comments and private EML are documentary evidence,
not claimed as graph-verified or re-fetched by CI. Optional local
private archive check does not output private bytes. Native
research CI runs proof tests and retains
`vibrant-ink-authority.json` in the research artifact.

Retained/elevated/retained-review-open. Scoped Palmer MIT attribution
unchanged. Individual Schwartz port/relicensing authority, later
Ace contributions, graphics, original HTTP custody and independent
integration review remain open; only existing Ace coordination
route, no duplicate Palmer request. Merbivore/Soft and linked Chaos
remaining rights unchanged. No new runtime, NOTICE, inventory,
SBOM, distribution identity, priority, exclusion or default change.
PR #32/#36 Draft/HOLD, license clearance NOT GRANTED, no
P1/AT-12/public-release signoff or issue closure. Cumulative
independent review pending.
