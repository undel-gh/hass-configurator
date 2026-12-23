# R5.9b.7 — Merbivore original authority and linked Chaos residual scope

2026-12-22; baseline `0d5e3ee9f30cc9119a60078c09ecd10c5ae10010`.
Research only. This supersedes the earlier finding that the exact original
Swasey theme bytes were not recovered. It does **not** supersede the
review-open license disposition.

## 1. Original author history recovered

A date-bounded GitHub commit search for Merbivore (2008–2009), rather
than another lookup of the deleted original repository URL, found two
surviving histories: [bryanjswift/tmthemes](https://github.com/bryanjswift/tmthemes)
and [geoffgarside/TextMate-Themes](https://github.com/geoffgarside/TextMate-Themes).
Both contain the two exact commits previously observed only indirectly
in [author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md). The mirrors
preserve the same Git objects, not two independent acts of publication
or two additional grants. The author/committer names, messages, parent
links, timestamps/offsets and full immediate tree preimages were
reconstructed and verified against Git object IDs.

| Change point (author-local date) | Exact commit | Root tree |
| --- | --- | --- |
| Root, April 20 2008 | `aec38164c82c212010591255c594de3e8c0ed9fe` | Five theme files |
| July archive's HEAD (commit May 16) | `0fb7c92743cde2ec87770a99df6e250dc4db426f` | `a834ed5176054462c5c0cf6f6565fcb14ca3b969` |
| Railscasts + Vibrant Ink, August 7 | `476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e` | `6431f6f87fc90f06d4d5970b9d2c424798470c0e` |
| Merbivore, August 29 (August 30 UTC) | `71325dcb6b10985734963ae5becaab208f52ca6c` | `521371199ace11afcb2d4827f1d01890235e739d` |
| Merbivore Soft, September 19 | `9a0aa6afe16768309602ba2ba64f288f8f4963c3` | `b47fe84d27c8c0e92944386ff13df122d08e96b2` |
| Last observed Swasey commit, January 22 2009 | `00b2131cbedd0ea24bb79d36ca6a6be8091925f0` | Fifteen theme files |

The complete 12-commit linear author segment (root through January 22)
is reconstructed; all root entries in all twelve trees are ordinary
`.tmTheme` blobs. No LICENSE, COPYING, README, companion notice or
subdirectory occurs there. In the two introduction commits the only
tree delta is addition of the named theme; both remain unchanged
through the end of the segment. [First addition](https://github.com/bryanjswift/tmthemes/commit/71325dcb6b10985734963ae5becaab208f52ca6c)
explicitly identifies merbivore.com syntax highlighting as inspiration;
[second addition](https://github.com/geoffgarside/TextMate-Themes/commit/9a0aa6afe16768309602ba2ba64f288f8f4963c3)
identifies a muted variant. These independent historical objects
corroborate the wiki and author blog. They identify original contribution,
not exclusive title to every setting nor a permissive grant.

| File | Recovered 2008 blob | Later exact witnesses |
| --- | --- | --- |
| Merbivore.tmTheme | `ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96` | Both mirrors, 2010 filmgirl, 2011 Ace import |
| Merbivore Soft.tmTheme | `0a4c97cea018e77e834e22c4e749cb9126274038` | Both mirrors, 2010 filmgirl, 2011 Ace import |
| Railscasts.tmTheme | `e5c92726f028162a2a8a953ca3739595bb54c9dd` | August 7 parent, both additions, second mirror, 2010 filmgirl |

Both original plist files contain only name, settings and UUID fields;
the bounded rights-marker/companion check is empty. The proof covers
these exact trees and two original theme bodies, not unpublished
agreements, all author works, all fork heads or every historical
website. The original mig/tm_themes endpoint was previously unavailable;
this finding is a recovery from the preserved Git history, not a recovery
of its old hosting endpoint or an executed license.

## 2. Railscasts antecedent and remaining source authority

Swasey's August 7 **sibling Railscasts file precedes his original
Merbivore addition**, and even precedes [Bates' August 14 GitHub
import](https://github.com/ryanb/textmate-themes/tree/d0bf68845043230e2e3623fd397b6393822ad03a).
This upgrades the earlier structural inference: the exact 21-row
Railscasts variant compared in R5.6e.2d was already present in the
author's own tree. The 29-row Ryan Bates release and the 21-row sibling
remain distinct; no exact edit-from-parent claim. Bates' first-person
[About page](https://railscasts.com/about/) additionally identifies
idleFingers as inspiration/base for his theme; do not extend Bates'
MIT grant to third-party material. The separate idleFingers residual
scope is already open; no new direct idleFingers-to-Merbivore import
is established by this statement.

| Comparison | Ordered common scope/name rows | Equal full settings |
| --- | ---: | ---: |
| Bates Railscasts → original Merbivore | 20 | 5 |
| Swasey sibling Railscasts → original Merbivore | 20 | 5 |
| Bates Railscasts → original Soft | 20 | 0 |
| Swasey sibling Railscasts → original Soft | 20 | 0 |

The same five Merbivore settings are equal to both Railscasts witnesses:
invalid, combined escape/interpolation, inserted markup, deleted markup
and combined diff header. This is a source-family relation, not evidence
that all settings are protected or that Swasey directly edited one exact
Railscasts byte stream. Bates' exact 1053-byte MIT license SHA-256
`88ace283fc2c29172e5d2b49b35a91e2194588cb0a0f7a6c985a9640896004bc`
remains a review-only scoped reference. No new license designation,
third-party grant or notice is asserted.

New parallel-port lead: [Matt Swasey's 2009 Emacs setup
submodule change](https://github.com/johnyerhot/emacs-rails-kit/commit/e29daf7bb1994383ecd6e95c80b2b47f375dc34f)
points explicitly to his mig/color-theme-merbivore repository, confirming
the link in his original blog. The removed in-tree Lisp file
(`05f6b390a861d4052a4618537af13c21d40f1068`) has no license
header in the fetched source; the [Nick Parker October 2009
import](https://github.com/developernotes/emacs-setup/commit/15820341c7fbd371a2920fb5d033af49b34fec6f)
and [2012 exceedhl port](https://github.com/exceedhl/color-theme-merbivore/blob/b528a83ec0fba9559977e4d4e58728b33a6ac8da/color-theme-merbivore.el)
are separate Lisp witnesses, not the original TextMate grant or Ace
source. These connector observations are supplemental, not in the
58-body replay. Software Heritage exact revision/origin calls were
inaccessible through the web retrieval route, not evidence of absence.
GMate's 2009 tree contains the two generated XML files but no matching
original Merbivore plist. The documented old Wiki's exact syntax
palette remains open; earlier negative comparators are not a grant.

## 3. Ace contributor and BSD transition

The initial 2011 Schwartz port and immediate import of both original
plists now have byte-identical **2008 author-source** antecedents.
The source and its port are separate contributions. The root
tri-license and both original wrappers name Michael Schwartz as
contributor; bounded August–December witnesses continue naming him.

New exact header change point: [Garen Torikian's March 22 2012 commit
a0038069](https://github.com/ajaxorg/ace/commit/a0038069b89d5a9775355d94eb8055f208788d16),
parent `1178b03f37bced5243f6dc984acfd885b6b320dc`. In each
historical header the only byte change replaces Schwartz with Fabian
Jakobs. The CSS separately adds one storage selector (27 → 28
normalized blocks for Merbivore, 28 → 29 for Soft). This does **not**
identify Fabian as original source author, extinguish Schwartz's
rights, or evidence consent to BSD relicensing. The December 2011
plist modifications retain 23 original scope identifiers with 21/22
equal settings respectively.

May 2012 split preserves the pre-split physical CSS literal
byte-for-byte in both themes. September 6 2012 BSD wrapper transition
at `8b971619b73f23df37c8ef915bd76d656b711943` preserves both JS
bodies after the license block and both CSS files byte-for-byte; root
BSD LICENSE already present at the immediate parent. See B5 for
root-level transition. Historical source and project licensing context
are strong, but an executed Schwartz CLA, individual consent to BSD
downstream distribution, and original Swasey authority remain open.

## 4. Linked Chaos residual scope

B6 proved exact August 2011 Merbivore source reuse by the earliest
labelled Chaos backup and 13 nonempty blocks surviving through all
normal backups, active sources and the first Ace port to current
Chaos (11 in initial Ace Merbivore; 7 also current Merbivore). Replay
the 10 exact field/value correspondences against the **recovered
original Swasey 2008 input**, not merely the 2010 collection:
all ten across nine blocks agree. Distinguish the nine input-linked
blocks from other inherited Ace-specific/layout roles. Current source
CSS exactly equals the extracted delivered CSS for all three carriers.

The Railscasts-matching invalid role (white on #990000) occurs in
current Merbivore and in the B6 inherited Chaos block; Soft changes
the background to #FE3838. The #519F50 escape rule persists in
Merbivore only (the other repeated escape selector is preserved, not
silently collapsed). No corresponding exact role in Soft or Chaos.
The deprecated invalid block in Chaos is an inherited Ace CSS block,
not a separate proved original TextMate scope. The three historical
diff settings are not new Chaos grants. The stronger original source
proof does not attribute every inherited CSS declaration to Bates or
Swasey. No independent resolution of the upstream Wiki contribution,
Schwartz port, early Space modifications or Space-wide downstream
redistribution scope follows.

**Disposition:** retain review-open for Merbivore, Soft and Chaos.
If separately authorized, coordinate one original-author request
covering the two exact 2008 files, own contribution authority, Wiki
palette and Railscasts input lineage, and downstream modification/
redistribution (explicitly including the inherited portion of Chaos).
Separately clarify Schwartz's own Ace port and historical BSD
authority and retain B6's Space contributor/scope gate. Do not ask
any contributor to grant rights they do not hold. If this path
fails, a separately approved exclusion/replacement plan must cover
all linked delivered expression, not just the two Merbivore IDs.
No new communication, priority or contact register change authorized.

## 5. Evidence and limits

`docs/ace-merbivore-authority.json`: 29 immutable Git commits, 76
complete immediate trees, 58 repository/ref/path bindings (including
separate mirror body reads), independently reconstructed object IDs.
The replay verifies all body Git hashes and reports SHA-256, full
ordered plist comparisons, exact original additions, contributor
header and CSS deltas, split and BSD invariance, and delivered CSS
identity. B6's immediately preceding verified report is consumed
with exact checkout and CSS digest checks; input roles are recomputed
from the 2008 plist. No old JS/Lisp execution, no original theme payload
added to distribution. The graph is a bounded proof, not a complete
checkout of all upstream projects.

Baseline B6 exact-HEAD CI: 9/9 jobs success (51079660109,
51079660127, 51079660181). Native artifact 17555534948 downloaded,
ZIP CRC and SHA-256
`e451a5e6618394d70afcabb0eff463ab4d15ab53b8758d6a78aeb32aebbc5023`
verified; its Chaos report names exact baseline and reports 26 commits,
83 trees, 62 bodies, 13 inherited rows and 10 roles. Other artifacts
not inspected in this round. Local B7 source replay and all four new
unit controls passed. Full Python discovery: 449 tests, 434 passed, 15
archive-gated skips (exact npm archive unavailable locally); no
failures. Residual-register verification and unchanged production tree
passed. B7 independent review and exact-HEAD
CI/artifact inspection remain pending.

No runtime, vendor, NOTICE, inventory, SBOM, package identity or
distribution-gate change. No license clearance, merge, issue closure
or public-release/P1/AT-12 signoff. PR #36 and PR #32 remain Draft/HOLD.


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
