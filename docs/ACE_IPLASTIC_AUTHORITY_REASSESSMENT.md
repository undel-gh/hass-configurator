# R5.9b.14 — iPlastic original contribution authority and historical Colorsublime licensing boundary

2026-12-23. Baseline `2c5336d2ef5486cef0b941776c31842e392a03c5`,
tree `778349585e492afa5e0dd4529293747b2d84b15d`. Research only.
This extends [R5.6e.2b.3](ACE_IPLASTIC_ICC_RESEARCH.md#r56e2b3--author-clarification-and-historical-colorsublime-lineage-2026-12-06)
and [R5.9b.4](ACE_TEXTMATE_SVN_AUTHORITY_REASSESSMENT.md). No new
license assignment, outreach, distribution change or release clearance.

## 1. Original author and repository-policy chronology

The first-person September 12, 2005 [TextMate mailing-list thread](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/NO4Y5GRCOOQGO2YC2PGPPFHWRF5WFJDE/)
identifies Jeroen van der Ham as the original author and records inspiration from
SubEthaEdit (SEE), Vim and other sources. On September 14,
[creating themes](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/QOANP4ZBIPOPMHYXPQOSCOS6AQCJWSLU/?sort=date)
also identifies Eclipse and describes expanding the scheme and testing it
primarily with Python. These descriptions do not identify actual copied
third-party files or confer rights from the named editors. No inference
of wholly independent creation or proprietary editor license is made.

The original Git-SVN trunk mirror now recovers the first observed
publication and the actual copy from Settings to Themes. All selected
variants retain UUID `4FCFA210-B247-11D9-9D00-000D93347A42`.

| Date / witness | Source and conclusion |
|---|---|
| 2005-04-21 parent `79edb760` | `Settings/Simple Theme.tmScopeSettings` and root LICENSE absent. |
| 2005-04-21 [79096837](https://github.com/lilyball/textmate-bundles/commit/79096837f8dbae0ae4862c0e74f385ca1c3a7716) | SVN user jeroen adds Simple Theme, 14 settings, blob `c59e1a3a41`; no root LICENSE yet. Bounded first path publication, not proof of first ever creation. |
| 2005-05-26 [a4db53e3](https://github.com/lilyball/textmate-bundles/commit/a4db53e38aa0d172b521d4d364aa34847d0ca076) → [f3f35ff9](https://github.com/lilyball/textmate-bundles/commit/f3f35ff90c70f60eb9c90973cf8f5b69db01c87c) | duff renames the colorset to iPlastic then renames path to `Settings/iPlastic colors.tmScopeSettings`; exact blob `d1f0da4485`, 16 settings. |
| 2005-07-01 [9e83339f](https://github.com/lilyball/textmate-bundles/commit/9e83339f76d0a9522b15c25abfca33eef6a6d5a4) → [24f9916c](https://github.com/lilyball/textmate-bundles/commit/24f9916c478ba2534032005c91e662130908d2f6) | Root LICENSE introduced at r1279; iPlastic already present and identical across parent and child (`401130733b`, 19 settings). |
| 2005-07-22 [22d77eaf](https://github.com/lilyball/textmate-bundles/commit/22d77eaf89b35a61f3e48e8c65ea816fcaf57e12) | r1358, maintains root LICENSE; exact same bytes copied to `Themes/iPlastic.plist` (parent absence confirmed). Corresponding official commit `54c6aca1`. |
| 2005-08-11 [16c08470](https://github.com/lilyball/textmate-bundles/commit/16c08470b3eca756806669a5c0990e8af1fdee22) | jeroen edits XML scopes under the published root permission, 22 settings. |
| 2005-09-13 [f9f07314](https://github.com/lilyball/textmate-bundles/commit/f9f07314dedcceb1edcc2cc1a14ef832124adbe5) / [5967f6e2](https://github.com/textmate/themes.tmbundle/commit/5967f6e29c1b3620c07986559dd5c3f3ea495fc8) | r1782, author Jeroen van der Ham; 23 settings, blob `33a5ab50bd`, changes XML highlighting after discussion. Corrected July root permission still present. |
| 2005-11-10 [0b2f9375](https://github.com/lilyball/textmate-bundles/commit/0b2f9375de042f829b96a568b316badadff825db) | Renamed to .tmTheme with exact September bytes. |
| 2007-06-11 [2d50fd07](https://github.com/lilyball/textmate-bundles/commit/2d50fd07b0d9db37cb1af01629f82f5fb2504653) / [c2fcd871](https://github.com/textmate/themes.tmbundle/commit/c2fcd871773e33529fecd77fd484f8aa9b66fe8b) | r7505, Ciarán Walsh adds author metadata using SVN history (explicitly a best guess); first-person statement and matching original author commits corroborate it. `7253df6a7516986b50acb280acb6d8d2959d8b7b`. |
| 2011-12-14 [58f102e8](https://github.com/textmate/themes.tmbundle/commit/58f102e87b6a2c8eafaea5f19af82fe8e120115f) → 2012-08-15 [98aec6a4](https://github.com/textmate/themes.tmbundle/commit/98aec6a46f1ac637ee786c650f16b8314caadec7) | Original author changes background to opaque; later revert restores transparency. Both under unchanged official README permission; newer official variants are not the exact Ace input. |

Three paired full-tree/official-subtree observations share complete Themes
tree IDs, original SVN UUID/revision and author timestamp: r1358
`179abbfb9f64c5ec2d21302bd84c6991e3ed59ea`, r1782
`778f797baeadb662e12273a437db92caa4f8aa27`, r7505
`071c066b0b83c0816077c1ef49640b534aa009e0`. The mirrors have different
SVN path strings; the original SVN service was not recovered.
The 716-byte original root license and 715-byte corrected root license
have the broad copying/use/modification/sale/distribution grant, with
file-specific license exceptions, already assessed in B4. The corrected
text matches the exact 2010 Ace directory declaration after location
wording/terminal whitespace normalization. Ten selected source inputs
have no own license marker or companion filename candidate in bounded
checks of actual bodies and complete immediate directories.

**Materially stronger original-author evidence**: the author personally
contributed to the actual covered repository after the permissive policy
appeared, and returned to the official project in 2011 under its express
permission. That is positive historical authority evidence for the
original scope, distinct from a later catalog notice. No independent
express author grant over all inputs, proof of assignment, or license
over third-party expressions follows from participation. The name
Simple Theme initially predates the root policy; the policy addition
and subsequent author changes are specifically evaluated, not
retroactively treated as proof of a license at first publication.

## 2. Catalog and Ace port boundary

- November 2010 Ace input addition [cba64d86](https://github.com/ajaxorg/ace/commit/cba64d86be96864665b26e109603f021e1141e67)
  (parent input and directory license both absent) includes exact 2007
  canonical bytes and directory permission. It predates Colorsublime;
  the 2015 Ace runtime port is a separate contribution.
- [Colorsublime root 6ac26583](https://github.com/Colorsublime/Colorsublime-Themes/commit/6ac26583750503cbce352a37f55aa1d21591b334)
  has an Apache 2.0 LICENSE but **no iPlastic**; its direct child
  [98d89d26](https://github.com/Colorsublime/Colorsublime-Themes/commit/98d89d261d0b5971091a9f2fcd2ebf7e439762b1)
  adds the exact canonical theme and changes the LICENSE to the
  noncanonical four-clause BSD-like text, with advertising condition.
  That same license and theme are present at March 25, 2015
  pre-import `3ed0053d` (catalog and README credit Jeroen), and at
  November 5 `c825bedc`; direct child
  [35bb2455](https://github.com/Colorsublime/Colorsublime-Themes/commit/35bb2455a2167d5c55afdd537caf71f39ae15723)
  replaces the catalog LICENSE with MIT, keeping the theme identical.
  [Issue #216](https://github.com/Colorsublime/Colorsublime-Themes/issues/216)
  records approval by catalog maintainer Gianluca Guarini, not an
  original-holder grant. The API-normalized merge message at c825bedc
  omits one trailing space: restoring exactly that space yields the
  requested Git commit object hash (no terminal newline).
- [Sublime legacy root 83b477b3](https://github.com/SublimeText/LegacyColorSchemes/commit/83b477b3f21f2e4b151c33174adfacd94ad37f7e)
  (2017) preserves exact canonical theme bytes, no root LICENSE, and
  README describing previous inclusion in Sublime Text 2/older 3.
  Later `49e791bf` preserves theme bytes. This supports an alternative
  distribution route, not evidence that the author used one specific
  catalog or that Sublime licensed the theme.
- In [Ace PR #2421](https://github.com/ajaxorg/ace/pull/2421),
  [mortalis13's 2015 statement](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91218253)
  identifies personal modification of a Sublime scheme; the
  [follow-up](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91328248)
  identifies iPlastic. Immutable first-parent chain
  `a2e05ac4 → 22f802a9 → c458f96d → fb5f272f` proves initial
  Sublime CSS and wrapper, edit, then rename and old-path absence.
  The historical merged PR comment is retained; the PR API's named
  merge SHA a555a532 returns 404 via Git object API and is not included
  in this proof. Current source/delivery are independently verified.
  Exact personal modified input is not recovered; no generator
  equivalence claim. The contemporary CONTRIBUTING.md requires CLA,
  and [reviewer requested one](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91189482).
  Neither merger report nor historical BSD licensing declaration proves
  execution or applicability of that CLA.
- [mortalis13's December 6, 2026 response](https://github.com/ajaxorg/ace/pull/2421#issuecomment-7458066447)
  remains positive own-contribution use/include consent with qualified
  catalog and graphic recollection, not an explicit answer to every
  requested BSD term or a grant over others' works. No duplicate request.

The TextMate permission route is the positive original-policy evidence;
the catalog's successive terms are a separate historical scope, not
automatically imposed upon or superseded for the whole Ace port. No
new notice, component, SPDX assignment or license identity follows.

## 3. Exact retained role and graphics evidence

The initial April settings contain keyword #0000FF and numeric #0066FF;
both remain in the canonical input and current Ace rules. September
2005 author edit adds #3366CC to the italic attribute rule (previously
italic only), still present in 2007 input and current Ace CSS (hex case
normalized for the role correspondence). Selection #BAD6FD is also
shared. These named roles materially connect the historical source
to the runtime; other styles differ, and matching color/style values
are not a copyrightability conclusion.

| Bounded normalized CSS census | Earlier / later rows | Shared rows | Equal blocks |
|---|---:|---:|---:|
| Parent Monokai → first Sublime | 38 / 41 | 38 | 4 |
| First → April 10 revised | 41 / 41 | 41 | 39 |
| Revised → renamed iPlastic | 41 / 41 | 41 | 40 |
| Renamed → current | 41 / 42 | 41 | 41 |
| Pre-active-guide → current | 41 / 42 | 41 | 41 |

The 2015 wrapper is exact after case-sensitive name replacements;
CSS changes are not a pure rename. The duplicate numeric rule is
preserved in the multiset. Four original role matches are checked
against normalized blocks, not claimed to be all semantic links.

The fold widget is byte-identical to earlier Ace editor CSS and
delivered core; original first normal guide is exact parent Monokai,
replaced in the April 10 edit (the replacement is unchanged through
rename and until today's source). The separate 2022 active guide is
added at `f1f6517a` (#4895), unchanged at release 1.45.2. The recorded
shared contribution scope remains separate from mortalis13's own
permission; no new grant over its earlier or shared graphics. The
existing ICC-removal transform reproduces exact delivered carrier;
all three delivered PNGs match the previously assessed bytes.
No claim of arbitrary transformed-image absence.

## 4. Replay and disposition

`docs/ace-iplastic-authority.json`: 35 Git commit objects, 80 complete
immediate tree objects, 71 file witnesses (34 unique bodies), 25
bounded path absences, three cross-publication pairs. All commit/tree
IDs reconstruct locally, all raw bodies verified as Git blobs and
reported SHA-256. No upstream source executable is run. Native CI
fetches only immutable witness paths and verifies the hashes; mutable
discussion/mail citations are documented separately and are not
build-time dependencies. Local cached-body replay passed. Four
focused regression tests enforce path/commit/tree/body mutations and
no disposition promotion. CI and independent cumulative review are
separate gates.

**Disposition:** retain/elevated/retained-review-open. Original
historical TextMate authority evidence materially strengthened;
original third-party/inspiration boundary, exact personal input,
specific downstream catalog authority, express mortalis13 terms/CLA
and inherited/normal/later guide rights remain scoped residuals.
Do not reopen removed HP ICC as an active payload. Preserve existing
notice and inventory, no extra author outreach and no runtime update.
PR #36 and #32 Draft/HOLD; issues #9/#24/#33–#35/#37 remain governed
by their own gates. License clearance NOT GRANTED.
