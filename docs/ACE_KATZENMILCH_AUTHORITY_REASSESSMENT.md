# R5.9b.10 — Katzenmilch original contribution authority and historical upstream lineage

2026-12-22. Baseline `5e1c23537d2cc55fcde8dc5a8a554d972669cb59`.
Retained, elevated, review-open. Research only; no new outbound request,
runtime migration, license designation, component or release approval.

## 1. Complete author and predecessor histories

Reconstruct Git commit/tree objects and check raw blob identities for
all seven commits of the observed Eibbor default-branch history and all
six of Bastien Dejean's Coal Graal history. Both direct parent chains
start at a root commit. The author's name in the first chain and
self-credit in its README are Eibbor Srednuas; the second chain is by
Bastien Dejean, matching the Coal Graal plist's creator field.

| Eibbor commit | Date (UTC) | Change |
| --- | --- | --- |
| [80cf3166](https://github.com/eibbors/Bubububububad/commit/80cf31662aa83f1f0da55a67214ee071a667a75c) | 2012-08-18 | Bubububububad initial input |
| [f8ad2cf7](https://github.com/eibbors/Bubububububad/commit/f8ad2cf7d49c7eda1f7ee1505932dd5a38c739c6) | 2012-08-18 | Boneyfied added |
| [83b4afc6](https://github.com/eibbors/Bubububububad/commit/83b4afc606155d0f64ac78903fc45917a8842865) | 2012-08-18 | README change |
| [e65c7e2a](https://github.com/eibbors/Bubububububad/commit/e65c7e2a5454c554abe0f9fc3f597ff450e3c734) | 2012-08-19 | Boneyfied fix, Bubububububad gray background |
| [9eaa8a24](https://github.com/eibbors/Bubububububad/commit/9eaa8a2459c8a90658f9640193b7a22d936b862a) | 2012-09-29 | Katzenmilch and two sibling themes added |
| [e1c56ff6](https://github.com/eibbors/Bubububububad/commit/e1c56ff65e0aa8de00f0a1ba02132c38d9b3ba85) | 2012-09-30 | Remove screenshots and fix README |
| [20ba138d](https://github.com/eibbors/Bubububububad/commit/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75) | 2012-09-30 | README screenshots update |

All seven README bodies explicitly identify Text Ex Machina, Coal
Graal and Monokai as inspiration for the author's theme palette; first
Katzenmilch README describes it as a light adaptation of Bubububububad.
All three author snapshots containing Katzenmilch preserve exact
`3878ffe9c3b7911bc27d6cca60e24661bc496b03`, also exact Ace 2014 input,
PR #2175 tip/merge and current input. No separate license file in the
complete observed author root/images trees, no express license in the
README or input rights-marker scan. README installation/sharing
context is positive evidence of intent to share, not authority to
sublicense. Images' tree identities checked; no pixel inspection.
Two early Boneyfied witnesses (same blob
c89ff5ce4870039b8c8aacc475768db0c485f380) contain a malformed string
closing tag; both are explicitly validated as malformed and raw
rights-marker scanned, not silently parsed with a forgiving parser.
The subsequent fix parses normally. No sibling theme is added to the
distribution. These are bounded source/creator facts, not title proof.

### Material correction: Coal Graal GPLv3 evidence

Prior R5.6e.2c said the initial Coal Graal tree lacked a license file.
**That statement was incorrect.** The complete six-commit history
reveals the following:

| Coal Graal commit | Date (UTC) | Root contents / result |
| --- | --- | --- |
| [eb162509](https://github.com/baskerville/Coal-Graal.tmTheme/commit/eb1625098f944f6e119b7b81be93ea9b2b2199bc) | 2010-07-31 | README only |
| [4acaa1b7](https://github.com/baskerville/Coal-Graal.tmTheme/commit/4acaa1b729b83badadb74111bbf1af1d3d9a53cc) | 2010-07-31 | **Theme and gpl.txt added together** |
| [b75f0a77](https://github.com/baskerville/Coal-Graal.tmTheme/commit/b75f0a772d3f3e89943abda186dfa0ed115161ca) | 2010-07-31 | README edit |
| [c0b90227](https://github.com/baskerville/Coal-Graal.tmTheme/commit/c0b902279c2936d2b2f7d02750d7b54a9ba36fe4) | 2010-07-31 | README edit |
| [bc291b86](https://github.com/baskerville/Coal-Graal.tmTheme/commit/bc291b864db15e1acd749920abf9bcab2137c482) | 2010-08-01 | README preview update |
| [33d4a4f4](https://github.com/baskerville/Coal-Graal.tmTheme/commit/33d4a4f43745fb6acad755b172bfd8c7388e3e6a) | 2011-01-06 | README preview update |

All five trees after the initial README-only commit contain the
unchanged original theme `599f2e9aa4d62eb2f0f99aed493aef953f104ea5`
and [gpl.txt](https://github.com/baskerville/Coal-Graal.tmTheme/blob/4acaa1b729b83badadb74111bbf1af1d3d9a53cc/gpl.txt)
blob `94a9ed024d3859793618152ea559a168bbcbb5e2` (35,147 bytes,
SHA-256 `8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903`).
Actual bytes are the GPL version 3, 29 June 2007, full document including
application instructions. Local comparison to Debian GPL-3 differs only
in four historical URL spellings. This is not a generic downstream
repository license or a GitHub license detector result: it is
author-side contemporaneous root license-text evidence. The GPL text
is adjacent to the exact original from its first publication in Git.

The inspected README revisions contain title/preview or no substantive
statement; none explicitly applies the document to a named file.
The plist's creator field is not a license notice. GitHub's current
license metadata is null, which cannot override the actual tree.
No version choice (only/or-later), special exception, alternative
permissive grant, or scope statement recovered. The single Coal Graal
[issue #1](https://github.com/baskerville/Coal-Graal.tmTheme/issues/1)
has a 2012 creator response about discontinuing TextMate use, no licensing
clarification. Thus the GPLv3 text is strong affirmative license-context
evidence and a material copyleft scope question, not a basis for a
conclusive SPDX GPL assignment to all descendants, nor evidence of
a permissive grant. Do not ignore it because recognition metadata is
null. Under [GPLv3](https://www.gnu.org/licenses/gpl-3.0.en.html),
covered derivative material would require assessment of applicable
terms; the role/color comparison below does not decide whether such
protected expression exists. No conclusion that Ace or the entire
application is GPL-licensed or that inclusion violates GPL.

## 2. Concrete inherited-source boundary

The prior full-settings census remains: 27 common ordered scope/name
rows with Bubububububad, 23 with Coal Graal, only invalid equal in full;
zero equal full settings for tested Text Ex Machina or Monokai witnesses.
New role/field RGB comparison preserves exact scope labels, considers
same-field colors and token foreground-to-background (alpha
ignored only for RGB correspondence). No cross-scope or arbitrary
palette match. In all seven Bubububububad snapshots, 20 such relations
with Coal Graal persist. Ten survive in Katzenmilch's original plist
through those same intermediate role/field relations.

| Coal Graal role / field | Katzenmilch field/value | Current Ace CSS |
| --- | --- | --- |
| global selection #6405D0 | selection #6405D044 | selection background AND selected-word border rgba(100,5,208,0.27) |
| invalid foreground #DFDFD5 | same foreground | color #DFDFD5 |
| invalid background #CC1B27 | same background | rbackground-color #CC1B27 |
| keyword foreground #A3AAD8 | background #A3AAD80e | rbackground-color rgba(163,170,216,0.055) |
| function.misc foreground #E3E4A9 | background #E3E4A90a | unsupported exact scope |
| function.predicate foreground #A5DF93 | background #A5DF930a | unsupported exact scope |
| function.io foreground #DFB3AC | background #DFB3AC0a | unsupported exact scope |
| variable.other.external-symbol foreground #BBDFDD | background #BBDFDD0a | unsupported exact scope |
| entity.name.class foreground #B998DF | background #B998DF22 | unsupported exact scope |
| entity.name.structure foreground #B998DF | background #B998DF0a | unsupported exact scope |

Four original role/field relations survive in five normalized CSS
declarations, in both original Ace CSS and delivered current CSS;
six unsupported scopes are not emitted by this converter and are not
positive delivered-role witnesses. The two rbackground-color
declarations are physically present but not operative standard CSS
properties. Do not overlook the keyword background just because it
is nonoperative; equally, do not claim these bytes are necessarily
protectable. Earlier report covered invalid/selection only; keyword
is the additional concrete retained relation. Bounded same-scope
comparison yields no such role/field RGB relations for the exact
Text Ex Machina 22-row file and Monokai 2010/2013 comparison files;
not proof of absence of all influence, other versions, naming or
common color conventions. The supplied archive evidence for Ratzloff
remains unchanged; no newly inferred grant.

## 3. Original Ace contribution authority: recovered PR associations

Direct GitHub commit-to-PR queries identify two PRs previously not
located in R5.6e.2c:

| PR | Contributor | Scope / public merged_at UTC |
| --- | --- | --- |
| [#1702 Themes](https://github.com/ajaxorg/ace/pull/1702) | nightwing (account ID 341801) | carrier 4d887704, child c563f15e; 2013-12-09 12:03:10 |
| [#2175 Fix several small issues](https://github.com/ajaxorg/ace/pull/2175) | nightwing (same account) | 2014 input ab6aa3be, PR tip 6814187c and merge 58a5afac; 2014-10-06 23:57:39 |

Commit/tree proof verifies 4d887704's direct precursor lacks both
carrier paths and input, 4d887704 and its child still lack input;
predecessor 14fc8ada of ab6aa3be lacks it; the added exact author
plist persists through verified #2175 tip and merge tree.
#2175 merge commit has verified second parent equal to PR tip.
#1702 public merged metadata and its two commits are observed, but
the reported merge SHA f8404a4e8d473f1739f33a558d01cab46c7d3224
cannot be obtained (Git object 404, commit API 422). No claim of
reconstructed #1702 merge commit or full ancestry through every
unrelated intervening commit. #2175 merge author is Harutyun
Amirjanyan; the PR record provides positive scoped contribution
history independent of interpreting commit display names alone.

Both PRs have observed zero conversation comments, zero inline
review comments and zero reviews; neither body expressly grants
original creator rights. #2175 describes Cloud9 fixes. At original
carrier parent/addition and input addition, identical root BSD
(`4760be2a...`), directory permission (`08f1380f...`) and CLA-before-merge
policy (`c44edcb0...`) are present. That is supporting evidence
of expected Ace contribution terms, not executed CLA verification,
original Eibbor authority, Dejean exception, or retroactive license
for inherited material. No new request for private CLA copies.

The later [PR #4895](https://github.com/ajaxorg/ace/pull/4895) by
mkslanc includes express permission to use/modify/copy/redistribute
that contribution under chosen terms. Exact parent/child of
f1f6517a verifies both indent-guide PNG CSS rules added in 2022
and removal of those two additions recovers predecessor bytes.
This is scoped positive downstream Ace contribution evidence
for the guide feature, separate from the original palette; not
a grant of the 2012 plist or independent pixel ownership.

### Public observations (mutable metadata, checked 2026-12-22)

| Record | ID | SHA-256 of API UTF-8 body |
| --- | ---: | --- |
| PR #1702 | 10403635 | 50fafd40266d76772a59e656d11bd7c0a1af74033d14f8536f409953dfa83432 |
| PR #2175 | 22257597 | 742b0008e0875b4b5bd9d12032736cd9a5d16db93ca3f9533b7d1553cf42f2f2 |
| PR #4895 | 1025048371 | adc83775e8b1df533a31a1aff1d8e99811da6787d9b30a1e5c219aa302fe5516 |
| [Ace #6038](https://github.com/ajaxorg/ace/issues/6038) | 6730408491 | 5914a6f45a5a55bca1fc330f67bb9000b8805d914d5b3194b7ed0d8e96e13ef3 |
| [Eibbor #4](https://github.com/eibbors/Bubububububad/issues/4) | 6730540223 | baff9d9ef6923ccd83b02180bab038a69c742b5a77579d346fadb59ba2f4e24e |

Last two issues remain open, both zero comments; Eibbor #4 asks
about own and inherited material and permissive downstream scope.
No reply after posting; no duplicate send. Eibbor's #1 Atom-port
announcement and its link-update comment are third-party statements,
not creator consent. #2 screenshot discussion and #3 contrast issue
give no licensing grant. Historic screenshot domain not revisited;
issue #2 reports unsafe/failed links.

## 4. Bounded independent converter replay and CSS history

Replay the 53-scope 2013 converter's new-file branch using the exact
later-added input, known to predate Ace import through author's 2012
commit. Independent implementation of matching, fallback/style
extraction, fixed-point JS-style alpha formatting and template fill.
Do not execute the historical JS or treat this as evidence of which
input was on the original contributor's local machine.

The JS wrapper matches first carrier **byte-for-byte** (2013 Ajax
BSD header and text-require). The CSS candidate is **not byte-identical**.
Raw normalized flat-rule comparison yields 29 candidate rows,
31 historical rows, 29 common-selector occurrences, 9 exact
nonempty equal blocks. First CSS contains 15 rbackground-color
properties that candidate emits as background-color. A **separate
diagnostic counterfactual only** renames this property in the historic
comparison body: 26/29 candidate blocks match; remaining candidate
differences are cursor and two active-line declarations; historical
adds duplicate gutter selector occurrence and overwrite cursor.
No normalization used to assert actual byte equality or modify runtime.
First CSS has a leading duplicate gutter selector before the generated
comment; multiplicity preserved. These differences are consistent
with intermediate/hand-modified rules but exact editing sequence
not recovered. The 2013 converter includes logic preserving prior
manually edited rules; local existence of such file not established.

Actual first vs current CSS: 31/34 selector occurrences, 31 common,
29 exact nonempty blocks including 5 inherited Coal Graal declarations.
Actual 2015 cleanup checkpoint is commit
[6d3de383](https://github.com/ajaxorg/ace/commit/6d3de383c09b7cf59bfd523908ac28a0d10d9473);
`659f7fa6b8d9798dc15c00e67b57b00ad8a3ca1d` is its **CSS blob, not
commit SHA** (correction to R5.6e.2c). Sampled 2014/2015 path-history
bodies, 2022 extension rename exact identity, subsequent CommonJS
wrapper preserves CSS body. Both guide rules isolated and exact
current source equality after 2022 addition; 2023 rename commit
e14902e0 signed Git object preimage verified (not independent PGP
signature validation); current source and delivered single-quoted
literal exactly equal. No new graphics or runtime change.

## 5. Disposition and reproducible evidence

`docs/ace-katzenmilch-authority.json`: 31 commit objects including one
signed-object preimage, 85 tree preimages, 106 path/blob witnesses
(45 unique bodies); identical bodies fetched once per blob, all path
identities checked from immutable trees. `scripts/research_katzenmilch_authority.py`
generates native research artifact `katzenmilch-authority.json`.
Mutable issue/PR statements and the local Debian license comparison
are separate from immutable Git proof. The actual fetched gpl.txt
body is verified by hash in replay, not added to application.

| Scope | Result |
| --- | --- |
| Eibbor authorship and precise source | Strong evidence; original grant open |
| Coal Graal author/first publication GPLv3 text | Confirmed; license application/version/derivative scope requires resolution |
| Coal Graal retained roles | Four field relations / five declarations, including two nonoperative properties |
| Original Ace contributor and import PRs | Verified public merged associations; CLA execution and original-source authority open |
| Text Ex Machina and Monokai influences | Weaker bounded relations; no new grant |
| Later guide addition | Scoped Ace contribution permission; not original theme permission |
| Current Katzenmilch | Retained, elevated, review open; existing credits preserved |

Recommendation: retain the existing Eibbor and Ace-maintainer request
routes; in the future conditional Dejean contact, explicitly clarify
the contemporaneous GPLv3 text's application, version choice and
whether separately compatible permissive terms may cover exact
retained contributions/derivatives. Include keyword relation in
addition to invalid/selection, subject to independent review.
If not resolved, separately assess bounded physical exclusion
and migration feasibility or explicit authorized residual disposition.
No automatic activation of conditional outreach, GPL designation,
license notice, component, exclusion or priority change. The new
evidence must be assessed in the accumulated independent review,
not treated as clearance. PR #36/#32 Draft/HOLD; issues #9/#24/
#33–#35/#37 remain open; no P1/AT-12/public-release signoff.
