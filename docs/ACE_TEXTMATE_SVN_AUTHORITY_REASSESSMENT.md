# R5.9b.4 — Historical official TextMate theme-directory licensing and original authority reassessment

2026-12-22. Baseline `ebf52d0593e533a3c21473b068389d096ddc10a7`,
tree `3e239afe57d663c5b1b4cf0e5e504aafcf32eced`. New positive
source-specific evidence; **not release clearance**. This supersedes the
missing historical root-license chronology in
[the earlier official theme study](ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md).
It does not supersede the distinct retained CSS, graphics, independent
review or prior remediation requirements.

## 1. Recovered original root permission

The trunk-level Git-SVN mirror [lilyball/textmate-bundles](https://github.com/lilyball/textmate-bundles)
contains the original repository path and SVN UUID
`dfb7d73b-c2ec-0310-8fea-fb051d288c6d` in its commit messages. It is
a historical import rather than a live original SVN service. The separately
published [official themes repository](https://github.com/textmate/themes.tmbundle)
preserves the same SVN identifiers in its subtree import. We recovered,
compared and rehashed actual Git object metadata, complete immediate tree
listings, and specific raw blobs, not just a later license quotation.

| Original SVN rev/date | Git object in full mirror | Root LICENSE |
|---|---|---|
| r1050, 2005-05-22 | [51780919](https://github.com/lilyball/textmate-bundles/commit/51780919a6058b3c3bdb0facf049ca509582c7f7) | not in root |
| r1278, 2005-07-01 10:31:39 UTC | [9e83339f](https://github.com/lilyball/textmate-bundles/commit/9e83339f76d0a9522b15c25abfca33eef6a6d5a4) | not in root |
| r1279, 2005-07-01 10:55:27 UTC | [24f9916c](https://github.com/lilyball/textmate-bundles/commit/24f9916c478ba2534032005c91e662130908d2f6) | `2ceedafcf0d4884a6da5ed82f9928f061ea064c7` |
| r1608, 2005-08-23 | [e80aa702](https://github.com/lilyball/textmate-bundles/commit/e80aa7021d1c2ecfe8b992a116ec99ef88df1bc2) | `4446030e4815a6abda7152a72dabc028ff7e042f` |

r1279 is the direct child of r1278. The only root-tree delta is the addition
of the ordinary `LICENSE` file. The SVN user `duff` announces the
repository-wide permission, subject to exceptions. Its actual
[716-byte license](https://github.com/lilyball/textmate-bundles/blob/24f9916c478ba2534032005c91e662130908d2f6/LICENSE)
has SHA-256 `2656839e5d542df4e09141f7acf5b742d68a23eeac934605ba447e9381e541d5`.
The [715-byte corrected version](https://github.com/lilyball/textmate-bundles/blob/e80aa7021d1c2ecfe8b992a116ec99ef88df1bc2/LICENSE)
has SHA-256 `0b4781488f944d7a2479ab992f730dbae7857c43aa56682a0fcff681054ee10d`.
The exact text delta replaces “falls under” with “fall under”.
Both grant broad copying, use, modification, commercial sale and
distribution, except files with specific terms or companion licenses.
The repository-scoped wording embraces the root Settings and later Themes
directories; it is not limited to freely downloadable binaries or
personal/noncommercial use.

The corrected root text matches the **already delivered**
`third_party/licenses/embedded/ace-tmthemes-reference.txt`, Git blob
`08f1380f3a9bce3135253bc69f5861dec3dcae17`, after replacing the
repository/location wording with directory wording and accounting for
whitespace (final LF). No invented or duplicate license text is required.
The 2010 Ace directory declaration, 2011 official README and 2006
mailing-list evidence remain supporting witnesses, now **not** the earliest
evidence of the permission.

Identity of `duff` is corroborated by the exact matching original
SVN revisions r1358 and r11567 in the official subtree with author
Allan Odgaard, identical author timestamps and Themes tree IDs.
A [contemporary April 2005 mailing-list exchange](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/C53GET2Y2DGZ75SDABOLXIU5CBZ6U3AW/)
identifies that alias with Allan; an
[August 2005 post by Odgaard](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/message/FJWPZKGKBCLHS36JUJRGGMJZJH5TWWYX/)
corroborates it. This is repository maintainer policy, not a purported
blanket assignment of unrelated third-party copyrights. The Git imports
are not signed original SVN commits, and the original SVN server itself
was not recovered; the replicated tree and commit identities substantially
strengthen the historical evidence.

## 2. Cross-publication verification

The machine proof [ace-textmate-svn-authority.json](ace-textmate-svn-authority.json)
records 12 full-mirror commits, eight corresponding official subtree
commits, 32 complete immediate Git tree preimages and 15 selected file
witnesses. All 20 commit and 32 tree IDs independently reconstruct
byte-for-byte as Git objects (including original-author UTC date,
committer dates/offsets and trailing LF). Committer date 2011 in official
Git import is not the original contribution date. For all eight common
SVN revisions the entire Themes tree ID is identical, not merely a
filename or color comparison.

| SVN rev | Original contributor | Complete Themes tree | Files in tree |
|---|---|---|---:|
| 1358 | Allan Odgaard | `179abbfb9f64c5ec2d21302bd84c6991e3ed59ea` | 4 |
| 1363 | Mats Persson | `b075ad06478085b63fbf2c1f3d4593e06117d382` | 4 |
| 1546 | Michael Sheets | `e6d98070ca6db7f74452e6783807df2107dcef97` | 6 |
| 4000 | Jacob Rus | `313e5134e853df47825f9408f9d1c88474dfdee6` | 17 |
| 4563 | David Powers | `33ee05738119817fa58d2b040766b2cbabd2e9c2` | 18 |
| 7505 | Ciarán Walsh (metadata change) | `071c066b0b83c0816077c1ef49640b534aa009e0` | 21 |
| 9020 | David Powers | `083e40592667e026a06d47a01432c91dab7d9cce` | 21 |
| 11567 | Allan Odgaard | `00018e5c0b796199b4e4b4868153f4c16f133eb0` | 21 |

12 theme files are fetched from both repositories at these precise
revisions and verified against entries of the reconstructed trees.
Date-specific root-license blob presence verified in each full mirror
snapshot. For all selected theme/Settings inputs, no adjacent license
companion or separate rights-file name observed in complete immediate
trees; bounded text-marker scan observes no own license declaration.
Both Cobalt witnesses have a **Based on** comment, explicitly preserved
as inherited-material evidence, not treated as an exception-free
original. This is a bounded filename/marker inventory, not proof of
absence of every contractual condition or independently owned input.

## 3. Individual source consequences

**Pastels on Dark.** The May 22, 2005 [Mats Persson settings submission](https://github.com/lilyball/textmate-bundles/commit/51780919a6058b3c3bdb0facf049ca509582c7f7)
predates r1279. Its `Settings/PastelsOnDark.tmScopeSettings` blob
`82caf64962bfd5d77d51668b198b43cb8c51920e` is identical at r1050,
r1278 and r1279 (no scope/byte change when the root permission is added).
At [r1358](https://github.com/lilyball/textmate-bundles/commit/22d77eaf89b35a61f3e48e8c65ea816fcaf57e12)
Odgaard's theme conversion makes both Settings and new Themes files
byte-identical to `470b474bdb28d0e271d9bf84b45b6ddae6de6759`.
Exactly one first-row scope label is removed from the old Settings
file; all remaining bytes match. 31/32 same-scope settings remain
identical, with the old scoped first row now the global row.
**Persson himself** then edits the root-license-covered theme in
[r1363](https://github.com/lilyball/textmate-bundles/commit/a13caf41925ecdf76dbc2c2982128d02ee5db67b),
32 -> 58 rows (30 common/13 equal settings). This is powerful
source-specific evidence beyond a later directory assertion or the
2006 separate CodeStyler consent. The early b5 antecedent and any
unidentified external material are not independently cleared. Ace's
Fiedler/Twilight-related CSS and later edits remain separately assessed.

**Twilight.** Sheets's first theme addition
[r1546](https://github.com/lilyball/textmate-bundles/commit/24342edf89b595a5bd6280b63a119c1875b11f01)
postdates the root grant, with no bounded file-specific exception.
r7505 exact official input and initial Ace import; prior evidence
that the current input retains all 42 official settings rows remains.
The pre-Dawn r4563 Twilight source also matches both repositories.

**Dawn.** Powers's direct addition
[r4563](https://github.com/lilyball/textmate-bundles/commit/5d016cc2b259059c4b1ce0231b1dcecb6d41d859)
is under the already corrected license and the Twilight family
relationship remains. r9020 official file matches the actual Ace
import, with no bounded specific exception observed.

**Gob.** This does not uncover a new Gob license; prior evidence
that Gob inherits Twilight's Ace CSS and the Totten PR grant remain.
The official **underlying Twilight theme** chronology is now much
stronger. It does not by itself clear the independent historical Ace
CSS/graphics or contributors.

**Cobalt.** Direct original contribution at r4000 under root
permission, imported r11567 source exact; both Cobalt files retain
the Slate lineage marker. The previous scoped Slate MIT attribution
is preserved. This evidence strengthens the official Rus input's
scope, not an assignment from every inherited author or overall
Cobalt/Ace clearance.

**Mac Classic / TextMate and Cloud9 Day.** Direct official theme
conversion r1358, r7505 exact Mac Classic input, root grant before
both. Good affirmative evidence for the historical official theme
input. The current TextMate core CSS predates the 2010 input import
and its converter later became disabled; the prior exact early
CSS/retained-expression ambiguity is unchanged. Cloud9 Day shares
this core-source lineage but has separate later contribution evidence.
Do not use the official plist permission as a proxy for unknown
early Ace CSS rights.

The five original-source/Ace initial import matches are explicit:

| Theme source | Official SVN rev | Exact Git blob in Ace |
|---|---:|---|
| Pastels on Dark | 7505 | `e3928606e60f437527a03eb5f96fda92cde95bf4` |
| Twilight | 7505 | `a83f7ecbbe46792e321a1c823fb56d159bade152` |
| Mac Classic | 7505 | `4b789dfea34e1328a9b4a6fa4c7172aeb023310f` |
| Dawn | 9020 | `12cff9b6e2e9d6e1255678e7af2a685116c5ac32` |
| Cobalt | 11567 | `3c685f253c723122c55800f7ce7ee7374963c428` |

## 4. Proposed disposition and boundaries

The specific missing **dated root license** question is resolved at the
evidence level with a recovered pre-contribution repository permission
and strongly corroborated original publication lineage. We recommend
independent consolidated review of this affirmative source-specific
evidence rather than additional individual outreach solely to discover
that date. Direct named contributors, particularly Persson's post-grant
revision, strengthen authority substantially. The existing credit and
license copy suffice to present these sources without a duplicate
notice or new license assignment. No automatic inference that all
preexisting material is owned by the repository maintainer, every
later port is cleared, or every unrelated bundle inherits the same
rights.

The existing [TextMate #16](https://github.com/textmate/themes.tmbundle/issues/16)
and [Ace #6038](https://github.com/ajaxorg/ace/issues/6038) were both
open with zero comments at this check. Do not equate no response with
permission; preserve the coordinated request for residual source scope
and earliest Ace CSS/tri-license-to-BSD evidence (including Eclipse),
not simply date of TextMate root terms. No author message sent.
No additional remediation or runtime action authorized.

Canonical theme plan, dispositions and residual catalog/source pins
reconciled for seven themes (Dawn, Pastel on Dark, Twilight, Gob,
Cobalt, TextMate, Cloud9 Day). No priority, distribution, existing
scope or contact-status promotion; 48 themes (31 standard / 15
elevated / 2 excluded). Existing 104 embedded records, 114 notices
and 98 BOM components unchanged. This evidence is not a new
package identity, copyrightability ruling, or release decision.

## 5. Reproducible verification

```sh
python -m unittest discover -s tests -p test_textmate_svn_authority.py
python scripts/research_textmate_svn_authority.py --output /tmp/textmate-svn-authority.json
```

The verifier reconstructs exact Git commit and tree preimages offline
from the compact source-only evidence register, then downloads and
hash-verifies the two LICENSE bodies, predecessor and selected theme
blobs from the mirror, official publications and five exact Ace imports.
It detects changed authorship, tree omission/injection, duplicate names,
removed file scope, bad blob bytes and modified grant terms. It requires
the entire license-introduction root delta and complete common Themes
tree identity; no Git history rewritten, third-party code executed,
full bundle checkout or source payload added to the application.
Local replay used actual connector-retrieved bytes, verified Git
objects, and the current exact packaged license; CI re-fetches raw
immutable sources and emits a source-bound report. Bounded proof does
not reconstruct every SVN tree recursively, assert license continuity at
every unobserved revision or perform full converter regeneration.

Prior R5.9b.3 exact-HEAD CI: **9/9 SUCCESS**. Actual native artifact
17533729995, SHA-256
`c5c94913c34a4fc4f62248458073e11ed6453305f8b7d477bb36663cf910eabe`,
CRC 9/9; inspected PL/SQL and grammar report content with exact parent
checkout, 344 historical pin occurrences, 273 dictionary positions,
272 distinct names, both 2198/2414 reference lexer counts and 544
word checks per order in two load orders. The native-payload report
also declares the exact parent checkout and 38 official-theme-family
pins, corroborating the earlier retained evidence. Current CI and review
separate.

Local checks: 434 Python tests discovered, 419 passed, 15 archive-gated
skips, no failures; all five new proof tests passed. Actual local proof
replay verified all 20 commits, 32 trees and 15 selected blobs; exact
connector-returned official and Ace import bytes compared to mirror bytes.
Residual planning register verifier passed.

No wheel/sdist/Docker rebuild, HAOS / Supervisor acceptance, license
clearance, merge or public-release signoff. PR #36/#32 Draft/HOLD;
issues #9, #24, #33–35 and #37 remain open.
