# R5.9b.8 — idleFingers original authority and upstream Railscasts lineage

2026-12-22; baseline `6afb77cc4dab1b1a05c7a8062449229722307979`.
Research only. Builds on [R5.6e.2a](ACE_CLOUDS_IDLEFINGERS_RESEARCH.md),
[B6](ACE_CHAOS_AUTHORITY_REASSESSMENT.md) and
[B7](ACE_MERBIVORE_AUTHORITY_REASSESSMENT.md). No license clearance.

## 1. Complete bounded original and separate bundle history

The complete reachable linear history returned for the original
[idlefingers/idlefingers_textmate_theme](https://github.com/idlefingers/idlefingers_textmate_theme)
repository consists of four commits. The separate
[textmate/idlefingers_textmate_theme](https://github.com/textmate/idlefingers_textmate_theme)
history adds three commits. Reconstructed Git object preimages and the
complete immediate root/adjacent directory trees verify all seven
change points, with byte-verified README and theme bodies.

| Date (UTC) | Commit | Change |
| --- | --- | --- |
| 2008-06-21 | `3ada1adf0eb45f3e47fe76ef89ac5236f0396a43` | Root, README only |
| 2008-06-21 | `094d026fccf9639991ee3f04084da0710852c2f9` | First theme, 31 settings |
| 2008-07-17 | `2cb6e798486acd547ab08103bb8bee20c95b1cd3` | Exact constant-scope expansion |
| 2011-10-04 | `a059734d666c9aa8a5e4c9da6967fabb0762a20b` | Author tweaks, 28/31 full settings unchanged |
| 2011-10-04 | `02edd997da292fa6996e341738d311e16474b210` | Michael Sheets wraps exact later theme as bundle |
| 2012-07-27 | `604cf1f2023edc078475c8fcd729479f2719acfe` | Daniel Grady, description only |
| 2012-09-11 | `165408ef68fc4340dab594f6f6124ddd4c12e916` | Adds semanticClass only |

The first previously omitted root is README only; its immediate
child adds the actual theme. All four original author/committer
preimages reconstruct; author names Damien Timewell / Damien
use the same fluidsyntax.com domain. Original roots contain only
README and (after the first commit) the theme. The README is exactly
the installation instruction, unchanged throughout both histories.
All three bundle roots contain README, Themes (with the sole
idleFingers.tmTheme) and info.plist. There is no root or adjacent
rights file in these exact trees, no original plist rights-marker
or companion candidate, and no authority inferred from the
repository hosting platform.

Both original and later bundle metadata corroborate Damien Timewell;
the bundle's ROT13 contact metadata uses the same historical domain,
and both descriptions credit RailsCasts popularity. Names/domain
correspondence is attribution evidence, not proof of exclusive title
or consent by all contributors. This is a separate TextMate bundle,
not the TextMate themes.tmbundle; the latter's license is not applied
to it. The 2011 change affects three settings rows (global invisibles
and line highlight, interpolated string, executed escape); current
Ace input still matches the July 2008 authority branch with one
later Ace collab row, not this 2011 palette. Existing [author
request #1](https://github.com/idlefingers/idlefingers_textmate_theme/issues/1)
is open with zero comments at inspection; no new query is sent.

## 2. First-person historical Railscasts attribution and publication links

New immutable primary source: Ryan Bates' [first About page
commit, June 28 2008](https://github.com/ryanb/railscasts/commit/876881c297e8c56c9d6d10a90494a3063e47d5c2)
explicitly says his TextMate theme is based on idleFingers and
links to the specific RailsForum post:
`http://railsforum.com/viewtopic.php?pid=4378#p4378`.
The same page separately links the downloadable
`http://media.railscasts.com/resources/textmate_theme.zip`.

[December 31 2008 commit](https://github.com/ryanb/railscasts/commit/8612a74f9933884f8426d1eba5d8ec9376fd52e6):
the exact sole About file byte delta from parent `05395ba8`
replaces that source URL with
`http://fluidsyntax.com/blog/articles/idlefingers-textmate-theme`.
The historical domain matches Timewell's original Git author
records and later bundle metadata. This is stronger than the
present mutable [About page](https://railscasts.com/about/) alone:
an identified first-person 2008 derivation credit and two specific
historical source pointers. No assertion those pages have been
recovered. Exact forum/blog archive requests, archive availability
queries, and indexed date-bounded searches did not yield their
contents through the available web route. This is a retrieval
limitation, not evidence that no archive or grant exists.
Do not repeat previously negative archive requests without a new lead.
If obtainable, inspect those exact original publications and their
terms/linked downloads; a recovered page alone would not prove
every version or downstream permission.

Chronology matters:
[Swasey's March 9 2008 GtkSourceView clone](https://github.com/mig/gedit-themes/blob/d3fca9392825805223f7a55fedc49ca4e60fb7ad/railscasts.xml)
already credits Ryan Bates' RailsCasts TextMate theme. This
predates the recovered June Timewell Git import. Thus the original
pre-Git theme and actual earlier Bates input cannot be identified
merely from later exact June/July Git bytes. Swasey's GTK clone has
its own LGPL v2-or-later declaration; not an original TextMate grant
or evidence its code entered Ace. No inference that August Bates
Git import originated Railscasts or that the July Timewell SHA was
the actual input.

Three distinct licensing contexts:
- RailsCasts **site code**: initially restricted educational-use
  terms; [July 21 2008 change](https://github.com/ryanb/railscasts/commit/8647a7958bb1ccb2c0a6c236595be2f0e02502e5)
  changes root LICENSE to MIT while the About file is byte-identical.
  The two exact LICENSE blobs are `e79900b7b850e5d804d58f597c1cd69ff8375939`
  and `bcfc3c957663184d3d33ae62343ca8b0fcd1cfd5`.
- November 18/19 separate [About CC](https://github.com/ryanb/railscasts/commit/9685245274e896197c067f21b79d2256e9dc27ce)
  and [clarification](https://github.com/ryanb/railscasts/commit/d91f2e0cd51b267c02d608366eb2c6ade01fce60)
  concern episodes, not themes. Do not assign CC-BY-NC-ND or
  site licensing to a linked theme.
- [Bates' August 14 2008 theme repository](https://github.com/ryanb/textmate-themes/tree/d0bf68845043230e2e3623fd397b6393822ad03a)
  has its own MIT LICENSE (existing exact B7 pin). It establishes
  the declaration for Bates' own theme contribution, not original
  idleFingers title. Preserve the existing review-only MIT source
  reference; no whole-theme designation.

## 3. Bounded original source lineage comparisons

Compare the complete ordered, occurrence-preserving scope rows,
strict exact scope strings after whitespace normalization, with
hex-case-only normalization of settings. No splitting or silently
equating different selector scopes. The independent semantic
aliases are reported separately.

| idleFingers input | Comparator | Common rows / equal names | Equal full settings | Shared order |
| --- | --- | ---: | ---: | --- |
| June 2008 | Bates Railscasts / Swasey sibling Railscasts (each) | 8 / 5 | 1 | Equal |
| July 2008 | Bates / Swasey sibling (each) | 7 / 4 | 1 | Equal |
| June 2008 | Swasey Merbivore / Soft (each) | 10 / 5 | 0 | Different |
| July 2008 | Swasey Merbivore / Soft (each) | 9 / 4 | 0 | Different |

The one exactly equal complete settings dictionary with either
Railscasts is comment (italic, #BC9458). Specific additional retained
role values in both Railscasts witnesses: selection, invisibles,
string #A5C261, invalid foreground #FFFFFF, plus same empty
support.function fontStyle; Bates' August Git input also shares
editor/source backgrounds with idleFingers but the Swasey sibling
changes them. In explicit role aliases, idleFingers keyword has
same #CC7833 as Railscasts keyword/storage; idleFingers entity.name
has same #FFC66D as Railscasts function/parameter scope. These
are observed correspondences, not exact scope identities. June
vs July row census differs due to expanded constant scope, not
an extra identical complete settings dictionary.

Across idleFingers → both Railscasts versions → both Swasey versions,
three original exact roles survive in all five plists and all four
current CSS carriers (idleFingers, Merbivore, Soft, Chaos):
invisibles #404040, invalid foreground #FFFFFF, and italic comment
font style. The latter is not an exact full comment block in
Merbivore/Soft/Chaos; invalid backgrounds differ (idleFingers #FF0000,
Merbivore and Chaos #990000, Soft #FE3838). The original
selection #5A647EE0 occurs in idleFingers, both Railscasts and original
Merbivore, not original Soft; its exact alpha-converted CSS survives
only in current idleFingers. Thus B7's Railscasts-matching
invalid **complete** block is not a complete idleFingers block.
Of the B6 inherited Chaos input links, invisibles and invalid
foreground are common individual values in the earlier family, not
an additional 13-block inheritance claim or proof of a protectable
contribution. No new direct idleFingers-to-Chaos CSS copy claim.
These ordinary colors and font style alone do not decide ownership,
protectability or substantial copying.

## 4. Exact 2010 Ace converter replay and later license context

The original June/July scope-only change, DOCTYPE-only 2010 import
and single collab addition to current input are independently
rechecked with the existing fail-closed relation. The original
2010 Ace [commit 242cfb76](https://github.com/ajaxorg/ace/commit/242cfb76eb3eb68d3ad8806c98b1e79428eac336)
includes the converter and both templates. A new independent Python
replay of the 18 supported scope mappings, global color substitutions,
specific observed alpha formatting (224/255 → 0.88), italic/underline
and foreground/background declarations, CSS and JS template escaping
reproduces the entire first module **byte-for-byte**:
2750 bytes, Git blob `a530fe8d001ee979965d18f09c3d9a67922fca5d`,
SHA-256 `e1647a87583db0a491adb84b3ae67b1f5870f0f3d659a32158160d78d8aef628`.
No historical JS or native parser execution. Replaying June input
also gives the same carrier: the historical converter supports
constant but not support.constant, and ignores DOCTYPE metadata.
Only raw input proof distinguishes the July source, not output
equality. This supersedes prior non-replay limitation specifically
for the exact 2010 idleFingers carrier.

Current delivered CSS exactly equals upstream source in all four
carriers. Using the newer multiplicity-preserving flat block method
(normalized theme prefix and old ace_ spelling), 33 initial / 31
current rows, 12 common selector occurrences, 9 exact nonempty
equal blocks. This method differs from the earlier last-selector
comparison (8 equal); no cascade equivalence is inferred.
Eleven exact field/declaration links cover the nine blocks:
selection, bracket/invisible, active line, keyword, constant,
invalid pair, string, comment pair. Ten further field/value
correspondences in current CSS include global text, cursor,
gutter-active, support constant/function, variable parameter,
regexp, tag, entity. These ten are correspondence evidence, not
claims of exact unchanged 2010 CSS blocks. Collab and later guide
graphics remain separate Ace additions.

Historical wrapper:
- 2010-10-25 first unheadered generated JS; repository root LGPL-3
  text present at that point. Generated input is third-party
  original material; root context is not a grant by Timewell.
- 2010-11-18 `bb6854ae` adds historical MPL/GPL/LGPL header
  naming Fabian Jakobs; immediate parent's JS body is exactly
  unchanged and root LICENSE unchanged.
- 2011-01-15 `76445227` changes the corporate name in the header
  from Ajax.org Services B.V. to Ajax.org B.V.; immediate parent
  body unchanged. No individual consent established by these changes.
- May 2012 split exact; September 2012 BSD header change preserves
  JS body and CSS exactly, with root BSD text already present
  at immediate parent. See B5 for root-level transition.
- Historical converter-generated CSS does not transfer original
  theme ownership to the converter author. Preserve the separate
  original and Ace contribution authority questions.

## 5. Disposition and reproducible evidence

Retain idleFingers elevated/review-open; preserve existing
Timewell credit, B7 review-only Bates MIT reference, and all
linked gates. The existing Timewell issue remains the appropriate
route; if separately approved, coordinate clarification of original
pre-Git publication/own contribution, applicable downstream
modification and redistribution and any scope extending to
Railscasts-derived materials (without asking Timewell to grant
others' changes). Retain separate Swasey, Schwartz, Space Editor
rights/authority inquiries. A future remediation assessment should
use original role and exact block evidence, not presume requiring
removal of Merbivore/Soft/Chaos solely from the three ordinary
shared values. Existing B6/B7 exact inherited Merbivore scope
and related exclusion decision remain intact. No outreach,
priority change, exclusion, active grant, NOTICE, inventory,
SBOM, package identity, runtime or distribution change.

`docs/ace-idlefingers-authority.json`: 31 Git commits, 88 complete
immediate trees, 65 immutable repository/ref/path bindings;
reconstruct all object IDs, fetch exact bodies and verify Git blob
and SHA-256 evidence. CI replays original/bundle tree census,
original input, historical site license/source link distinction,
ordered rows/aliases, exact generated carrier, wrapper transitions
and linked delivered-role evidence. No historical source execution.
No claim complete archive acquisition, rights title or chain-of-title
closure. Local exact source replay and all six new unit controls passed; full
Python discovery 455 tests, 440 passed, 15 archive-gated skips
(exact archive unavailable locally), zero failures. Residual-register
verification passed. Independent review and B8 CI/artifact inspection
pending.

B7 exact HEAD CI 9/9 success (51083584650, 51083584792, 51083585090).
Downloaded native artifact 17557638791, SHA-256
`6586b8b15ed3ecd15530c0e3f6e28fe42b59da012903a0eab86c2feb68f9828d`
and ZIP CRC verified. Its Merbivore report names precise B7 HEAD
and reports 29 commits, 76 trees, 58 body witnesses, 10 original
Chaos roles. Other artifacts not inspected.

PR #36/#32 Draft/HOLD; no issue closure, merge, license clearance,
real HAOS or P1/AT-12/public-release signoff.
