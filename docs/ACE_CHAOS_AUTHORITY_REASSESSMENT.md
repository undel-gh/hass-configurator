# R5.9b.6 — Chaos / Space Editor original contribution authority and downstream licensing scope

2026-12-22. Research baseline `a8e613fa5e160349935b3297cc66f5de8a7b54f9`,
tree `cc3a6171a42eeaf2faaa41e4dfc7d46cdc6e2096`. Evidence refinement,
not a new license declaration, legal opinion, or acceptance. No runtime,
distribution, third-party notices, component metadata or outreach change.

## 1. New source finding: Merbivore antecedent, not an entirely independent palette

R5.9b.1 compared the five public active Space CSS change points. The
complete first Space repository tree at [a3bfaa44, 2012-01-26](https://github.com/chaoscollective/Space_Editor/tree/a3bfaa44505faf41c6f3f5f450138cb6be0035ac/public/js)
also contains four backup filenames and a directory of 23 separate
bundled Ace theme modules. All 27 files, plus active Chaos, resolve to
immutable blobs. The names suggest 2011 editing dates, **not independently
authenticated creation dates**. All four are demonstrably present no later
than the January 2012 initial commit. The earliest-labelled backup is
[theme-chaos (10:4:11 8:53 PM).js](https://github.com/chaoscollective/Space_Editor/blob/a3bfaa44505faf41c6f3f5f450138cb6be0035ac/public/js/theme-chaos%20%2810%3A4%3A11%208%3A53%20PM%29.js),
blob `caf1b317682f5dfc20969ae3da494876060a4af4`.

| Backup filename stamp | Blob SHA-1 | Normal selector occurrences | Exact normalized blocks vs delivered Chaos |
|---|---|---:|---:|
| 10:4:11 8:53 PM | caf1b317682f5dfc20969ae3da494876060a4af4 | 49 | 13 |
| 10:8:11 11:35 AM | 20c0c1a0a81409b87399e2a0f655db4825850506 | 50 | 21 |
| 10:8:11 4:18 PM | 542a8473f8c4b8209173f5d17e43b9bc0aff85dd | 50 | 21 |
| 11:12:11 12:05 PM | 039d461d8f02b7833845d60988293a7bfbdd3212 | 52 | 22 |

The third backup has **two distinct literals**: normal Chaos (exactly
the second backup's CSS) and a separate 50-row tiny variant. Count
them separately; do not combine duplicate prefixes or execute the JS.
No copy of these backups becomes part of the application.

The earliest-labelled backup is a direct textual adaptation of
[the bundled Merbivore CSS](https://github.com/chaoscollective/Space_Editor/blob/a3bfaa44505faf41c6f3f5f450138cb6be0035ac/public/js/ace/theme-merbivore.js)
(blob `e9e842920df1399d663cd30206430911678e20e5`).
Replacing the `.ace-merbivore` prefix with `.ace-chaos`, then replacing
the **one exact gutter block** (background, foreground, border), produces
the complete backup CSS byte-for-byte, including original whitespace.
49/49 selector occurrences, 48/49 equal normalized blocks (27 nonempty).
The full 23-theme same-tree comparison independently distinguishes
Merbivore from the next candidate, Merbivore Soft (34 equal blocks)
and Vibrant Ink (30). This is source-text correspondence, not merely
palette similarity or name speculation.

The bundled Merbivore CSS is itself the exact physical CSS literal
from [Ace a99dbc54, 2011-08-18](https://github.com/ajaxorg/ace/blob/a99dbc54bb763d159f4ded475688df1647dd7ddf/lib/ace/theme/merbivore.js)
after removing only the observed source backslash/LF continuation
and resulting line breaks. The same CSS relation holds at four
further selected Sep/Nov 2011 Ace revisions. August 12 is an earlier
40-row version; the Dec 13/20 witnesses contain a 27-row later version.
The 2011-03-02 [initial Ace Merbivore port](https://github.com/ajaxorg/ace/commit/1c6de6babe4b8e031feab04dbda818384b978d3d)
and August exact source name Michael Schwartz as contributor under
the historical tri-license. Existing [Merbivore research](ACE_MERBIVORE_RESEARCH.md)
traces the underlying input to Matthew Swasey's theme family and
historical Wiki/Railscasts leads; this does not establish a grant by
Swasey or a new exact Railscasts-source match. The Space backup is an
Ace-derived work in its own right. **Do not treat permission for Space's
own modification as resolving inherited Merbivore rights.**

## 2. Current retained expression and direct contributors

Compare full nonempty selector/declaration occurrences using existing
bounded multiset normalization (case and declaration order preserved,
theme prefix and old class spelling normalized, whitespace normalized,
no last-wins row collapse). The exact earliest-backup transformation
above does not rely on this normalization.

- 13 nonempty blocks are common to bundled historical Merbivore,
  all four normal backup CSS literals, all five active Space change
  points (plus unchanged October), first Ace Chaos, and current Chaos.
  11 also appear in Schwartz's initial March 2011 Ace port; the two
  not identical there are attribute-name styling and markup underline.
  Seven of the 13 are also identical in current retained Merbivore.
- The [2010 Merbivore plist](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Merbivore.tmTheme)
  and [2011 Ace import](https://github.com/ajaxorg/ace/blob/2eea795ed9d70a8126c6527621b00040d32d32f4/lib/ace/theme/textmate/Merbivore.tmTheme)
  are byte-identical (`ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96`).
  Nine of the stable blocks have ten specific input field/value
  correspondences: caret (normal/overwrite), invisibles, general
  constant, language constant, library constant, numeric constant,
  invalid foreground/background, and attribute name. These are
  bounded role/field mappings with exact declarations, not ownership
  determinations or proof of a protectable amount.
- The 25 equal blocks between pre-port Space and current Chaos divide
  into the 13 stable exact inherited blocks and 12 not in that stable
  exact subset. The latter are not asserted to be independently created
  or exclusively authored by the Space team. They include changed
  syntax palette, gutter warnings/errors and fold.
- 13/42 is a row-occurrence measure, not a copyright percentage.
  Excluding only the current Merbivore module would not remove its
  inherited expression in current Chaos. **Linked acceptance needed**.

| Active Space change-point | Git author name | GitHub author association observed (account) | Newly added equal rows vs current, relative to direct parent |
|---|---|---|---:|
| a3bfaa44 | root | no linked account | initial |
| f5323dc6 | Default Username | no linked account | 1 (fold) |
| 45dc19c0 | Default Username | no linked account | 0 |
| d0fa8ecf | Default Username | no linked account | 2 (warning/error) |
| 6178b182 | Adam | akumpf, ID 243480 | 0 |

All four direct-parent theme bodies are identical to the preceding
observed active change point. The two early PNGs disappeared before
the port as previously verified in B1; no new archive/layer absence
claim is made here. The anonymous actor names and lack of link do
not prove third-party authorship, nor can they be equated to Wolfe
or Kumpf.

Adam Kumpf's [own project portfolio](https://projects.kumpf.cc/) describes
building Space together with Matt Wolfe and the decision to release
its code openly; this corroborates identity and participation, not
title or a specific grant. The date labelled there is May 29, 2012,
not proof against the earlier Git tree. The same public GitHub account
ID 243480 is associated with Space commit 6178b182 and
[Ace PR #1332](https://github.com/ajaxorg/ace/pull/1332)'s contribution
[3d2e291c](https://github.com/ajaxorg/ace/commit/3d2e291c0c225c071635cee10ba0ec0f0859ce53).
PR #1332 explicitly relates the contribution to the original Space
appearance. Its parent/head comparison verifies 39 existing rows
unchanged and three new rows (indent guide, fold, fold hover), with
two of those exact rows retained today. The merged CSS equals the
contributed source. Direct knowingly made contribution in the BSD Ace
project is positive evidence for Kumpf's own contributed material,
not an explicit grant covering all original Space changes or the
earlier Merbivore material.

## 3. Permission and downstream limits

[Space issue #9](https://github.com/chaoscollective/Space_Editor/issues/9)
is direct, public and specific: Matt Pardee asks to modify and include
the team's theme in Ace core for general public use; Matt Wolfe
[mattwolfe / ID 105754](https://github.com/chaoscollective/Space_Editor/issues/9#issuecomment-11356170)
affirmatively agrees and encourages changes. Pardee reports the actual
[PR #1156](https://github.com/ajaxorg/ace/pull/1156) merge immediately
afterward. The first CSS commit and merged CSS are byte-identical;
the BSD root license in the original Ace port, Kumpf's 2013 PR head,
and current source is the same `4760be2a6220cf545129b233e20574f2a7bb630e`.
The original wrapper contains Gozalishvili's MIT permission text
under a BSD label; its copyright/permission as a wrapper does not
identify the Space or Merbivore palette's authors.

The initial and selected pre-port Space roots have no bounded
root rights-file candidate; neither initial nor October package
metadata declares license(s). October README calls the project
open source and invites forks, without license terms. The inspected
October notes have no bounded rights marker. Dependency licenses
are not project terms. Space issue #3/#7 OWNER comments corroborate
the group's own development and publication context. Wolfe's reply
has API association NONE as observed, not evidence that he lacked
authority in 2012; Kumpf's first-person collaboration and direct
later Ace contribution materially corroborate the project-level
permission. Conversely, neither a current account association nor
the owner account identifies the author of the initial root and
three anonymous changes or establishes every underlying right.

Positive evidence: express modification/inclusion and public-use
permission, publicly fulfilled, in an already-BSD project; separate
direct co-creator contribution to that project. Missing evidence:
explicit downstream copying/redistribution of modified source/binaries
and sublicensing/commercial scope on BSD terms by applicable
rightsholders; original contributor title/authority (including unknown
actors); Swasey/Schwartz/inherited Merbivore rights. No exclusive
ownership, executed CLA, or blanket BSD/MIT grant inferred from
any of these. This is a conservative evidence disposition, not a
determination that downstream use is necessarily unlawful.

Public discussion observations on 2026-12-22 (mutable GitHub API
records, not Git objects/authenticated signatures). For exact
reinspection, SHA-256 of original UTF-8 body strings:

| Record | Account | Body SHA-256 |
|---|---|---|
| Space #9 request | mattpardee | f18968cc594859a91049943401bf835d4b7c5ff1000eaaf059aee58f1baa5a75 |
| #9 comment 11356170 | mattwolfe | 32bfe527972eb95f9836021987ac6b49253292b977d0e5ee008c762557854ceb |
| #9 comment 11359139 | mattpardee | f3554c15cfd024956876d3900a6f819861e8cc072f3a142c78f724a6a2a2f318 |
| #9 comment 11360495 | mattpardee | 458f267d607a4226188e48af765046ee10331a2f0b395ae9033de8c6cfb75231 |
| [#7 comment 9838004](https://github.com/chaoscollective/Space_Editor/issues/7#issuecomment-9838004) | chaoscollective | 81740f8a2f542fb2682314a920dc955732c5eca11ecee1587914065dc06511bb |
| [#3 comment 9837861](https://github.com/chaoscollective/Space_Editor/issues/3#issuecomment-9837861) | chaoscollective | b78c6085308c76a5943abfc5251dcc3c8db51b148daf9ef021a7e268150433bf |
| Ace PR #1156 | mattpardee | 181a066b739db6d6c23ba0d56bbcfaf49fecd8c375a7d0f8b8f9a52c758cddde |
| Ace PR #1332 | akumpf | 41d50d92ce1a77d0e5f6653c95b2c5c3de82106927177d77f495cf0a9599de10 |

No new request posted. No public portfolio or discussion body included
as a runtime source. In the coordinated inquiry batch, if authorized,
ask Wolfe/Kumpf about original contributors, exact modification and
downstream distribution scope; extend the **existing** Merbivore
original/port clarification scope to the 13 linked historical blocks,
not a duplicate request or a grant for the entire Chaos theme.

## 4. Replay and disposition

`ace-chaos-authority.json` binds 26 exact commit preimages,
83 complete immediate tree preimages, 62 path witnesses (52 distinct
blobs) across the three repositories. The separate runner reconstructs
tree/commit hashes, checks full initial backup and template roster,
verifies both authority-scope root/package markers and direct parents,
fetches immutable files, hashes and compares actual bytes. It retains
normalized row/role identities, account-independent contributor
deltas and exact delivered Chaos and Merbivore source-CSS matches.
CI emits `chaos-authority.json` in the native artifact on the
executing checkout. Historical text is not executed. Six local
unit tests cover graph/body, incomplete roster, escape and exact
one-block template-change negatives. Local source replay uses
GitHub base64 bodies independently validated against their Git blobs.

Maintain `chaos-authority` priority A, retained-review-open pending
a linked decision. Preserve existing priorities/dispositions, historical
NOTICE credits and review-only Merbivore reference; no additional
active SPDX license or new component identity. No physical exclusion
or palette rewrite authorized. If the combined rights cannot be
resolved proportionately, recommend evaluating Chaos with the
Merbivore family as an optional-theme remediation group; each
scope and migration/removal would require maintainer approval.
No independent review or release signoff.

Previous R5.9b.5 exact-HEAD CI: 9/9 successful (migration 51041509463,
offline 51041509661, retained 51041509670). Native ZIP artifact
17540441090 downloaded; observed SHA-256
`49c833a3baafeed5dae31ea7afa9d5b60a626110acf684a9d108bae769808621`
matches published digest, all ZIP CRC entries PASS, contained
`early-ace-theme-authority.json` binds to `a8e613fa...` and
corroborates 20 commits/50 trees/54 file witnesses and early CSS
relations. Not an inspection of every B5 artifact.

PR #36 and #32 remain Draft/HOLD; issues #9, #24, #33–#35, #37,
real HAOS, P1/AT-12/public-release gates unaffected.


## R5.9b.7 — Original Merbivore authority and linked Chaos (2026-12-22)

[Reassessment](ACE_MERBIVORE_AUTHORITY_REASSESSMENT.md): the two
original 2008 Swasey commits and exact Merbivore/Soft bytes are recovered
from two preserved Git histories, superseding the earlier original-byte
gap. The complete bounded 12-commit author segment contains no rights
file; Railscasts is present before Merbivore, and the original pair
matches the exact 2011 Ace input. Ten inherited Chaos field/value
relations are now tied to original author bytes. March 2012 contributor
header replacement and September BSD transition are verified; header
history does not establish individual consent. Original grant, old
Wiki and linked Space/port downstream rights remain open. No new
outreach, exclusion, license designation, priority or release approval.


## R5.9b.8 — idleFingers original authority and upstream Railscasts (2026-12-22)

[Reassessment](ACE_IDLEFINGERS_AUTHORITY_REASSESSMENT.md): the complete
four-commit Timewell history and three separate TextMate bundle commits
are verified, without a root/adjacent rights file. Dated first-person
Bates June 2008 About credit links the RailsForum post; December link
change identifies FluidSyntax. Exact first 2010 Ace idleFingers module
reproduced from original input and pinned converter/templates; nine
unchanged CSS blocks, 21 original-field/current-CSS correspondences.
Comparison to Bates and both Swasey inputs distinguishes exact scopes,
semantic aliases and ordinary shared values (invisibles, invalid
foreground, italic comment); no new direct idleFingers-to-Chaos CSS
derivation or broader grant. Original pre-Git publication/terms and
individual downstream authority remain open. Existing request and
B6/B7 linked gates unchanged. No outreach, exclusion or clearance.


## R5.9b.12 linked authority evidence

R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. See [Vibrant Ink reassessment](ACE_VIBRANT_INK_AUTHORITY_REASSESSMENT.md). No change to existing linked-exclusion or outreach decisions.
