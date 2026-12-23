# R5.9b.11 — Mono Industrial original authority and historical upstream lineage

2026-12-23. Baseline `2b2a100586bc63fdf9e49b9ce097e5506e2a08e4`,
tree `ac5a098f67c1a2653707822127bf535bc3fe201d`. Research only.
Prior [Mono Industrial report](ACE_MONO_INDUSTRIAL_RESEARCH.md) and
[wiki evidence](ACE_TEXTMATE_WIKI_RESEARCH.md) remain applicable.
B10 exact-HEAD CI: 9/9 successful jobs in runs 51094110079,
51094110002 and 51094109949. Native evidence ZIP 17561113207 was
downloaded, CRC tested and SHA-256 verified
(`7b6daa9a03d1d379068dcdc197f457e208b7c69b5e97b283464d6b82c9a02abb`);
its Katzenmilch report matches the B10 checkout and 31/85/106/45 census.
This is not independent review or full artifact acceptance.

## Historical source recovery

| Dated witness | Result | Authority boundary |
| --- | --- | --- |
| [GMate 2009-03-31](https://github.com/gmate/gmate/commit/7800175a9f685f92ea9e6a834fb2293968b6863d) | Lexrupy adds converted TextMate themes; immediate parent lacks `styles/Mono Industrial.xml`; blob `a0bf3df880340ac668af2d468400ab5ccd07ff8f`. | Names the conversion tool and Alexandre da Silva; LGPL v2 or later declaration pertains to this generated file, not evidence of original author authority. |
| [Notepad++ 2009-11-25](https://github.com/notepad-plus-plus/notepad-plus-plus/commit/5b23ddeefb7dd5cec85e70ab65d309f1f001a952) | Don Ho adds style themes; immediate parent lacks `PowerEditor/bin/themes/Mono Industrial.xml`; exact blob `8063936338e1b6d7ebd9ff725038452c82a81f65` remains in [pre-release parent](https://github.com/notepad-plus-plus/notepad-plus-plus/tree/b186f2a0550d9fb3371446d31801531723a4a7d7) and is renamed unchanged at [v5.6.3, 2009-12-17](https://github.com/notepad-plus-plus/notepad-plus-plus/commit/56a236af40108b0c736797e4631ad513fb182110). | 2008 Nagao MIT header, but original TextMate creator, converter and source-providing user are credited separately; the original creator and user are unnamed. Copyright year is not proof of a 2008 public release. |
| [Geoff Garside 2009-12-05](https://github.com/geoffgarside/TextMate-Themes/commit/7f5ecffcd410e8a8c4e25ad1c788ad4cdb12bc96) | Adds Mono Industrial and Starlight. Immediate parent lacks the Mono Industrial plist. Exact blob `3596802a4ad5740fa2fd608ceddad35fba9d46f4`. | Collection, not an author-controlled original. No original-author field, original license marker, theme-specific companion or root license candidate in this tree. |
| [bryanjswift/tmthemes](https://github.com/bryanjswift/tmthemes/commit/d8a070da882ffe0b064c86905315744852b65a0b) | Same Garside author/message/time, same file bytes, different parent, committer date 2010-01-07 UTC. | Replayed history, not a second independent original-author witness. |
| [filmgirl 2010-07-07](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/monoindustrial.tmTheme) | Same collection blob. | Earlier known July witness now superseded as earliest recovered plist by December 2009 Garside tree. No proven direct copy route into Ace. |

The already documented dmarkow 2010-10-15 mirror is an additional
previously verified witness, not a new independent author claim. Earliest
directly dated **port** remains March 2009 GMate; earliest reconstructed
Git-pinned complete **plist** in this reassessment is December 2009.
Git object dates alone are not authenticated first-publication dates.

## Ace converter and source authority boundary

[2010-10-25 first Ace carrier](https://github.com/ajaxorg/ace/blob/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec/src/ace/theme/MonoIndustrial.js)
is by Fabian Jakobs; immediate parent's tree lacks this path.
The exact same commit contains the 21-scope converter and both templates.
[2010-11-05 addition](https://github.com/ajaxorg/ace/commit/cba64d86be96864665b26e109603f021e1141e67)
contains the previously absent original plist and directory LICENSE.
The supplied plist is byte-identical to the 2009 Garside witness except
for the single DOCTYPE public identifier; same 34 ordered settings,
UUID `EEA328BA-54E5-49DC-81F3-1F25BF8AF163`, identical parsed data.
The current 1.45.2 input and directory terms have the same blobs.

Independent restricted Python replay of the October converter (21
scope mappings, original overwrite order and style options, original
case and two-significant-digit alpha rounding, template substitutions
and literal escaping) reconstructs the **entire 2,897-byte original
JS carrier exactly**, Git blob `964c14651d06fb13ed4647e9f66479be70f791c0`,
SHA-256 `a54aa90bdd7d78e743620d9b373c1d99a22b3ef624696dd9c0343233fc1f05f0`.
No execution of recovered third-party converter code. Replay proves
the reconstructed input and converter suffice for the actual first
carrier; it does not prove which mirror Jakobs obtained or the
license of the historical input.

First/current normalized CSS comparison: 35 vs 38 selector/block
rows, 17 common, 12 equal nonempty blocks. Normalization is the
existing bounded standard-theme comparison (prefix, underscores,
formatting, preserving declaration order and multiplicity); not a visual equivalence finding.
Equal blocks include two-color comment, constant and numeric,
invalid, invisible, keyword/operator, active line, bracket, selection,
support function and language-variable roles. Four original alpha
settings survive; invisibles also feeds bracket border. No PNG in the first Ace carrier or 2012 split CSS. The 2010 root LGPL context, exact 2010 tri-license wrapper
addition, exact 2012 CSS extraction and 2012 BSD wrapper-only change
are verified against their parent trees; neither wrapper header
establishes the original TextMate creator's grant. Current source
CSS literal equals delivered Ace carrier CSS. Prior guide transitions
are independently pinned again (one normal, later active, two current
payloads); no graphic added to or removed from distribution.

## Stronger independent port relationship, bounded

For two global settings, compute floor((foreground * alpha +
background * (255-alpha))/255) separately per RGB channel:

| Original field | RGBA hex / editor background | Predicted | Actual GMate |
| --- | --- | --- | --- |
| selection | #91999466 / #222C28 | #4e5753 | #4e5753 |
| lineHighlight | #0C0D0C40 / #222C28 | #1c2420 | #1c2420 |

Additionally GMate's Ruby simple interpolation preserves the RGB
and background of the original combined escaped-character scope:
source foreground #E9470000 and background #1A0700, port #e94700
and #1a0700. The zero-alpha semantics do **not** survive. This is a
bounded role/transform relation, not generic RGB overlap or a full
tm2gtksw2 replay. Prior seven named GMate and seven Notepad++ witnesses,
four alpha roles and 17/21 RGB-prefix checks also replay against the
same verified bodies. No proof that Ace used either port; no LGPL/MIT
component addition or assignment to the Ace carrier.

## Original publication and negative search limits

The supplied 2011 Wiki capture explicitly credits Rob Rix (rbrtrx)
for mirroring after the unnamed original author's
`http://solace.homeip.net/` became unavailable, with mirror
`http://yeahnah.org/files/monoindustrial.tmTheme`.
The historical mirror is not original authorship evidence.
Search exact name, UUID, historical host/mirror, pre-March-2009
commit searches, old TextMate lists, Vim/Emacs and Notepad++ port
terms and converter names did not recover a directly dated earlier
original or an original grant. Wayback availability/CDX requests for
the host and mirror were inaccessible; no conclusion of absence
from archive indexes. A search result for a 2008 Notepad++ themes
blog was inaccessible on opening; no verified Mono Industrial
download in that post, not promoted to evidence. Later port and
theme catalog credits do not resolve the original.
No author name should be inferred from converter, collection,
forum alias, mirror or copyright year. Preserve the prior contact
verification boundary; no outreach performed.

## Reproducibility and disposition

`ace-mono-industrial-authority.json`: 26 original Git commits,
83 complete nonrecursive tree witnesses, 36 file-path witnesses
(24 unique bodies), six explicit parent/path absence witnesses.
Reconstruct commit and tree Git object hashes (including original
timezone and terminal-LF framing); validate exact paths and blobs.
Fetch each unique body once at immutable path/ref; check Git blob
hash, record SHA-256; prior research replay uses only verified bytes.
Native research CI adds proof tests and full replay, recording
`mono-industrial-authority.json` in the research artifact.

Retained/elevated/review-open; original author, original publication
terms and independent downstream authority unresolved. Rix only
as an already identified source-history lead, current identity/channel
verification still needed; ask Ace for source acquisition, contributor
and directory-license authority if outreach separately authorized.
No new author contact, runtime, NOTICE, inventory, SBOM, source
license, distribution identity, remediation priority, physical
exclusion or default/theme catalog changes. No clearance or release
signoff, PR #32/#36 remain Draft/HOLD; issues #9/#24/#33–#35/#37
remain subject to separate acceptance gates. Cumulative independent
review remains pending.
