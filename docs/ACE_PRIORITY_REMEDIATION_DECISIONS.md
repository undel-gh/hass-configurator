# R5.9a — Maintainer decision checkpoint (2026-12-07)

Based on research HEAD `c0521e45cbfe00213dd153a9d1799abb577b9385` and maintainer's explicit decisions in the project conversation. This record supersedes the proposed recommendations where specified, not the research evidence or independent review. The previous machine register remains a proposal snapshot: its null decisions and research-only flags are intentional. This separate decision record distinguishes direction approved in principle from implemented/accepted remediation. No runtime change or external communication in this commit.

| ID | Maintainer direction | Next bounded action | Implementation status |
| --- | --- | --- | --- |
| D1 Ambiance | Replace independently created texture if it resolves the identified texture-rights gap | Prepare deterministic first-party procedural texture from independent functional requirements, not original PNG pixels, metadata, palette sampling or a transformed original. Verify ownership/provenance of new generator and output; preserve other two PNGs. Compare gutter/text readability and rendering; exact original absence in application, wheel, sdist and layers. | Replacement direction approved in principle; implementation and acceptance pending. Remaining CSS rights separate. |
| D2 XQuery / JSONiq | Wait for eXide reply; maintainer reports Wolfgang Meier actively works on GitHub | Keep issue #939 and existing payload unchanged; do not repeat or escalate request now. Four-override removal remains fallback proposal only. No inference from maintainer activity or silence. | Deferred; no removal authorized. |
| D3 BCP47 | Request original grant and develop fallback | Seek Porges's explicit MIT or equivalent permissive grant for original 2011/2015 expression and downstream adaptations, and separately ask Baleiko about acquisition if appropriate. Public author profile and website lead corroborated (Stack Overflow profile links porg.es, GitHub Porges links same domain); appropriate contact/delivery still to verify. Prepare independent RFC 5646 syntax contract and test plan; no runtime replacement until separate decision. | Outreach direction approved; not sent, no new grant. Fallback research approved, implementation pending. |
| D4 SVG | Maintainer asks why open SVG standard is a rights problem | Distinguish ordinary technical identifiers, copied expressive documentation/selection, and compatibility policy. No established copyright violation in current list. Treat names required by open standards as low-risk factual/functional identifiers; do not require individual author grants for standard names. Consider bounded standards/CC0 projection as conservative evidence, not mandatory replacement solely for matching identifiers. 32 elements and 62 attributes supported by BCD/WHATWG witnesses; two SMIL names and seven noncanonical exceptions are primarily validation-policy questions. Preserve current behavior until decision; assess actual selection/materiality and avoid overengineering. | Decision open; no generator or removal authorized. |
| D5 Monokai | Wait for author answer and prepare fallback | Continue existing issue; review Dracula as preferred candidate alongside One Dark, Nord Dark and Tomorrow Night; actual rights and UX tests before selection. No automatic theme removal, selector/default/fallback migration or restored asset. | Fallback research approved; replacement not authorized. |

## SVG source and rights boundary

[Prior HTMLHint research](ACE_HTMLHINT_NESTED_RULE_RESEARCH.md) records [issue #542](https://github.com/htmlhint/HTMLHint/issues/542) referencing MDN's SVG attribute index and [PR #828](https://github.com/htmlhint/HTMLHint/pull/828). Near-contemporaneous MDN content and issue's 63 names share relative order; this is lineage evidence, not a finding of protectable selection or infringement. [W3C SVG 1.1](https://www.w3.org/TR/2011/REC-SVG11-20110816/) is an open standard; standard element and attribute spellings are functional identifiers. W3C document-use terms govern documents, not a requirement for individual permission to implement SVG. [MDN documentation license](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license) and [BCD CC0](https://github.com/mdn/browser-compat-data/blob/main/docs/contributing.md) are separate. No copied prose/table formatting established in the current rule arrays. For the nine names, allowReorder/autoReverse are SMIL identifiers; clipPath is an SVG element name, clip-path the presentation attribute; six camelCase on* names are compatibility exceptions, not canonical SVG XML attribute spellings. Current rules allow exceptions globally, not only SVG context. No claim that these nine names are themselves protected or that their removal is needed for copyright clearance. Review functional need and actual selection, not names in isolation; ask maintainer before changing diagnostics.

## CI correction

Exact research HEAD Offline foundation #548 run 47872134955: routing/inventory job 146814146833 failed before full tests in the research-only step with R5.9a decision authorization drift; other three jobs succeeded. Rehearsal #205 and retained research #190 successful. Cause: D5 recommended value keep-existing-request-prepare-dracula-fallback omitted from its enumerated options. Add the exact missing option; keep fail-closed validator and historical proposal unchanged otherwise. This is a genuine metadata consistency bug, not a runtime failure or evidence of any authorization. New exact-HEAD CI required; no artifact content inspection on failed HEAD. No new runtime or license changes. PR #36/#32 Draft/HOLD; clearance NOT GRANTED.

## D3 — Public original-author request (2026-12-07)

Maintainer posted [Porges/Fastre #2 — BCP 47 historical licensing clarification](https://github.com/Porges/Fastre/issues/2) at 2026-12-07T17:32:50Z. Issue body and comments verified via GitHub: open, zero comments at observation. The request names the original Stack Overflow answer 7036171, pinned HTMLHint rule at 2f60ba4c2e5a93feab8880cbc22d915b46954271 and project; asks for an additional MIT grant covering the original expression and associated generation code, modification, redistribution, commercial use and downstream derivatives, with preferred attribution preserved. Fastre is a related regex project, not the established original source repository. This supersedes D3's unsent status only; no permission received, no duplicate outreach, and no new runtime or license assignment. Separate contributor acquisition clarification and independent RFC 5646 fallback research remain open. No external message sent by this documentation update. PR #32/#36 Draft/HOLD.

## R5.9a.1 checkpoint

[Independent texture generation and provenance](ACE_AMBIANCE_TEXTURE_PROVENANCE.md): approved D1 direction developed as a research candidate only; generated output 1196 bytes SHA-256 961b10c3f9f8370b7e6d93af56fe8c337a839f092fb85af005e7f40711113d1f, candidate overlay in memory, no delivered asset or license change. Corrected prior claim that all dark alternatives are selectable: Dracula/One Dark/Nord Dark retained but not in app selector; Tomorrow Night retained and selectable. No D5 change authorized.

## R5.9a.2 checkpoint

Maintainer explicitly requested the deterministic replacement and physical absence verification after R5.9a.1. D1 texture-only overlay integrated with existing MIT project distribution terms; no assertion of exclusive ownership over procedural noise. New delivered carrier 4f4e1a5668f1d65e4499f8a58293bc7a044f6c022f77107a5a640118fb19bdc0; upstream unchanged. [Replacement record](ACE_AMBIANCE_TEXTURE_REPLACEMENT.md). Source/installed/layer/browser CI and independent review remain acceptance gates. D2–D5 decisions unchanged; no additional outreach.

## R5.9a.3 — D4 proportional assessment

[SVG proportional rights assessment](ACE_SVG_PROPORTIONAL_ASSESSMENT.md): recommend retaining existing 71 attribute / 32 element exceptions unchanged with low residual rights risk, no separate mandatory generator or author outreach solely for this exact vocabulary. Actual MDN mechanical filtering 63/65, both arrays ASCII lexically sorted, 1501 serialized bytes, independent BCD/WHATWG/SMIL evidence and separate nine compatibility-policy names. Copyright and database-rights uncertainty explicitly bounded. Recommendation pending maintainer acceptance and independent review; no new license grant, runtime authorization or overall HTMLHint clearance.

## R5.9a.4 — D3 independent syntax feasibility (2026-12-08)

[BCP47 syntax specification and exact replay](ACE_BCP47_SYNTAX_FEASIBILITY.md). Porges/Fastre #2 still has zero comments at observation. The research-only candidate independently implements RFC 5646 structural parsing and duplicate variant/singleton checks separately, not full IANA/extension validity. 552 string fixtures / six non-string checks passed in isolated JavaScript; exact retained/source expression equality, 550 bounded legacy comparisons (141 both accept, 11 both reject, 397 old-only, 1 new-only: X-a). Two long inputs candidate-only. New CI step retains exact-worker research report; current final CI and new artifacts pending. No new license grant, runtime authorization, delivered worker modification or notice/inventory/SBOM change. D3 original-author request remains outstanding; separate maintainer decision required on behavioral changes, warning wording, implementation and physical absence gates. D1 screenshot evidence now shows the actual editor in both passing scenarios (one deduplicated image); qualitative and real HAOS acceptance remain open. D2, D4 and D5 unchanged. PR #36/#32 Draft/HOLD; clearance NOT GRANTED.

## R5.9a.5 — D5 fallback feasibility (2026-12-08)

[Monokai fallback research](ACE_MONOKAI_FALLBACK_FEASIBILITY.md): actual baseline #558/#215/#200 success; source ZIP 16149586841 digest and 15 CRCs verified, BCP47 exact report confirmed. No new author replies. Dracula preferred rights-evidence candidate (exact MIT header/notice), Tomorrow Night already selectable and stronger comment contrast; no candidate newly cleared or selected. Two in-memory first-party candidates, 198 startup / 39 resolver / 18 mode events / 8 rollback checks in isolated JS; current startup server theme precedence and no automatic storage rewrite preserved. Four catalog metadata carriers separate from actual CSS; production cache/browser/physical absence/rights acceptance open. New research CI pending. No runtime, asset, profile, lock, NOTICE, inventory, SBOM, outreach or license change. PR #36/#32 Draft/HOLD; clearance NOT GRANTED.

## R5.9a.5.1 — D5 rendered research and scoped provenance (2026-12-08)

[Dark theme research](ACE_DARK_THEME_RENDERED_RESEARCH.md): actual baseline source ZIP confirms R5.9a.5; #559 full CI still running at observation. Original 2011 Tomorrow Night plist exact through Ace import/current; author Ace port byte-identical in 2011/2013/2022, 2013 LICENSE incorrectly names Base16 Builder, 2022 explicit Tomorrow MIT text matches shipped notice. Dracula 2017 PR #3383 original source and BSD wrapper, exact initial/current MIT notice, contemporaneous MIT Sublime/TextMate scoped palette witnesses, full source/delivered CSS equality for both. Exact shared PNG history (2013/2017 normal, 2022/2023 active) supports Ace-origin contribution scope, not Monokai exclusive asset. Research script and 30 proposed actual Ace browser comparisons added; new CI/PNG inspection pending. No new clearance or selected fallback. No runtime, asset, profile, lock, NOTICE, inventory, SBOM, dependency, license or outreach change. D5 and all other gates remain open; Draft/HOLD.

### R5.9a.5.1 corrective checkpoint — documented Dracula/Monokai ancestry

[Primary-source and rendered-attempt addendum](ACE_DARK_THEME_RENDERED_RESEARCH.md): original author's 2013 direct credit, pinned gallery source, 14/15 global settings and seven normalized ordered dictionaries equal; three retained current Ace CSS roles. Scoped MIT evidence remains but Dracula is not an independent Monokai fallback. Recommend Tomorrow Night as primary candidate, no approval or implementation. Actual #560 source ZIP verified; browser matrix red (20 PNG only, no completed JSON or Tomorrow Night). Corrective synthetic fixture repaint and split assertions, no runtime changes. New lineage evidence CLI and corrective CI pending. No license/notice/inventory/outreach or release decision; PR #36/#32 Draft/HOLD.

Active-line policy refinement: pinned Ace editor.js suppresses the active line when nonempty selection and Dracula's explicit `$selectionColorConflict` flag are both present. The original universal predicate was invalid; test now checks the two states separately and records both. No runtime correction is implied; visual evidence still pending on final corrective HEAD.

## R5.9a.5.2 — Dracula inherited Monokai scope and proportional disposition (2026-12-08)

[Assessment and bounded role census](ACE_DRACULA_INHERITED_RIGHTS.md). Actual #562 Chromium 10/10 pass, 30 PNGs/10 JSONs inspected and hashes verified; whole run red on historical malformed gutter selector count. Correct strict count 31 shared valid initial selectors; three equal blocks remain. Original Monokai mirror 21/21 non-global rules match 2013 gallery, 3/21 match Dracula 2013, five global values. Current 27 mapped color roles, six equal; four selected font-style roles equal; common CSS template/individual values not necessarily protectable, no infringement conclusion. Canonical Dracula elevated linked priority review, still retained-review-open. No response to existing Monokai scope request observed, no new outreach. If substantive scope remains unresolved, recommend separately approved optional Dracula removal rather than superficial recolor. Tomorrow Night primary candidate; no D5 implementation or new clearance. PR #36/#32 Draft/HOLD.

## R5.9a.5.3 — combined exclusion/migration feasibility (2026-12-08)

[Research](ACE_COMBINED_DARK_THEME_MIGRATION.md): actual #563 Chromium artifacts pass; Python red on two Tomorrow Night repeated selectors, now narrowly corrected and regression test added. In-memory only 495 lock / 470 candidate Ace / 25 excluded / 490 candidate vendor, 44 theme carriers, 32 selector IDs. Three bundled themelists filter 43->39; independent textarea map 19->18. Ctrl+, reaches settings menu via Ace core. Normalize saved bare/prefixed/relative IDs, renderer before themeChange and config typed/explicit namespace; preserve worker/snippet and server preference semantics. 211 prototype checks passed in isolated JS; exact new CLI/CI pending. Current validator forbids Monokai exclusion; mandatory future migration/reconciliation gates documented. No distribution, license policy, runtime or metadata changes, no outreach. D5 decision OPEN, Draft/HOLD.

## R5.6c.4a — corrective source pin reconciliation (2026-12-17)

Exact baseline `f4f5e659a1dc36289374b6d6079a8a2e48060d93`, tree `38ed16a715c1637c973ebc7f3e4a96134b77674c`. [Offline foundation #566](https://github.com/undel-gh/hass-configurator/actions/runs/48270461334) failed at the historical in-memory priority remediation probe on stale parent register pin; other three jobs and migration rehearsal #223 / retained worker research #208 passed. Actual [source ZIP 16267437073](https://github.com/undel-gh/hass-configurator/actions/runs/48270461334/artifacts/16267437073), 300163 bytes, SHA-256 `82ef861c0a99b287275507fb9b00c6644bbc57cc2ba5f4ec3fca4e828e96613d`, 11/11 CRC, contains source reconciliation (99 components, 105 embedded records, 115 embedded notices, 1781 properties, zero duplicate property pairs); no later priority/lineage/combined/Legacy GitHub reports in that ZIP. No claim that these later gates or full Python tests passed on #566.

Rebind only the stale parent pin in ace-priority-remediation.json: `4d18c4dc903cbab4ca2268989cdd0e16e3894929` -> `1469d734fe74f76afae4b98564c8319183b4ad91`. Exact Git tree comparison: 12 other priority pins, 8 residual register pins, 14 combined migration and 12 Monokai fallback local pins match. Five historical proposals and four remaining A tasks still exactly partition the nine parent A tasks; all decisions and authorization boundaries unchanged. Regression checks exact parent coverage, no authorization and rejection of the old pin. Historical D5 recommendation in the original proposal is preserved as history, superseded for research by Tomorrow Night / combined feasibility (R5.9a.5.2/.5.3), no selection or exclusion authorized. R5.6c.4 Legacy GitHub standard review retained. No runtime, license, inventory, SBOM, profile, lock, outreach or release change. New exact CI and actual artifact acceptance pending; PR #36/#32 Draft/HOLD.


## R5.9a.5.4 — D5 maintainer implementation authorization (2026-12-21)

The maintainer explicitly requested the combined physical exclusion and Tomorrow Night migration. Existing Monokai #2 comment list rechecked: only the maintainer supplement, no author grant observed. No new outreach. Implement both exclusions and four catalog metadata overlays, retain exact Tomorrow Night carrier, map Monokai/Dracula/krTheme to Tomorrow Night and Kuroir to Chrome. Explicit Save persists canonical theme; no read-time storage rewrite or prefs POST. Historical R5.9a and R5.9a.5.1–.5.3 research records remain historical. Implementation and distribution checks in [R5.9a.5.4](ACE_COMBINED_DARK_THEME_IMPLEMENTATION.md); CI and independent review remain separate. No clearance, merge, issue closure or public-release/HAOS acceptance. D2–D4 unchanged.

## R5.9b.1 — cumulative attribution research checkpoint (2026-12-22)

Maintainer requested continuing attribution and performing one cumulative independent review later. Reviewed baseline `0381e8e5599afa7a91581d61f3b7e2248e1dd535`, tree `3b830568367de15e028ead530fd7edc6949fd291`; D5 and simulated-Ingress bridge already have scoped technical PASS, not release/license acceptance.

- D4 SVG: checked actual previous retained-research ZIP 17464924602 (29266 bytes, SHA-256 `42224d76cba7c80092efa9837271a002f8ae2171a00cb4acd48bf41449b27baa`, CRC 8/8); rule and standards reports both declare the exact reviewed checkout. Retained worker Git blob `63e2c21f5fbe7987bae23da5abacb78bf9f4131b` unchanged; both compact arrays occur once, 71/71 and 32/32 unique, 1039/462 bytes, sorted. Existing 62 attribute BCD/WHATWG, two SMIL, seven noncanonical and 32 element findings remain the bounded witness. Working recommendation for cumulative review: retain as functional vocabulary under existing HTMLHint attribution, low residual risk, no separate mandatory generator or author outreach solely for these two lists. This is a proposed scoped disposition, not explicit maintainer legal acceptance; no new license grant, diagnostic change, or overall HTMLHint clearance. Preserve historical machine proposal and reopen conditions from [R5.9a.3](ACE_SVG_PROPORTIONAL_ASSESSMENT.md).
- D3 BCP47: Porges/Fastre #2 comments still zero; no new grant. Re-ran exact retained worker with Node v24.24.0, 552 strings / six nonstrings, 550 differential cases (141 both accept, 11 both reject, 397 old-only, 1 new-only X-a). Implementation-ready research is not runtime approval. Require explicit decision on deliberate diagnostic-behavior changes before a source overlay/rebuild; no parser introduced, rule disabled, or original expression removed in this round.
- D2 eXide #939 and coordinated Ace #6038: no new comments observed via GitHub. Keep existing requests and defer the four-method remediation; no new messages, no presumption of consent from silence.
- Chaos: [R5.9b.1 source-history addendum](ACE_REMAINING_STANDARD_THEME_RESEARCH.md#r59b1--complete-observed-pre-port-css-change-point-census-2026-12-22) expands the existing Space Editor authority evidence, five change-point blobs across 23 observed default-branch commits, 22 stable nonempty retained CSS rows, exact early PNG removal and bounded zero hits in 627 tracked application files. Original author authority remains unresolved; Wolfe's express permission and Kumpf's contribution remain positive scoped evidence already attributed in NOTICE. New reproducible research report, no new license, no runtime or distribution metadata change.

Local Python suite: 425 discovered, 410 passed, 15 archive/environment-gated skipped (exact npm archive unavailable locally); no failures. Actual five historical source snapshot comparisons passed, five changed source bodies rejected. Exact-HEAD CI and cumulative independent review are separate. No runtime, notice, inventory, SBOM, dependency identity or permission changes; no new external outreach or issue closure. PR #36/#32 Draft/HOLD; clearance NOT GRANTED. Next attribution candidates: Jade/TypeScript shared Vue carrier and PL/SQL vocabulary, keeping unresolved sources explicit and all earlier gates independent.

## R5.9b.2 — shared Vue grammar attribution research (2026-12-22)

[Exact Jade/TypeScript current and historical assessment](ACE_SHARED_VUE_GRAMMAR_RIGHTS.md): 44 observed Jade commits / 21 distinct blobs; four source-only commented fields, four exact active; third retained TypeScript identifier fragment; later Microsoft Apache-2.0/MIT comparative witnesses do not map original/current full fields. Five byte-identical highlighter copies in four carrier files; isolated and two mixed load orders, 31 synthetic tokenizer lines each. 338 historical grammar pin occurrences; canonical and parent register reconciled. Previous R5.9b.1 exact-HEAD 9/9 CI and actual native ZIP 17530321281 CRC7/7 content verified. No new grant or runtime/remediation or outreach authorization; existing notice/inventory/BOM untouched. Local Python 427 tests OK, 15 archive skips. New CI pending, cumulative review later, PR #36/#32 Draft/HOLD. Next candidate PL/SQL vocabulary provenance and proportional assessment.

## R5.9b.3 — PL/SQL vocabulary provenance (2026-12-22)

[PL/SQL findings](ACE_PLSQL_VOCABULARY_RIGHTS.md): additional exact
Ace change-point and historical/current ANTLR comparisons, full retained
word classification and SQL isolation. Proportional retention candidate
only; original acquisition and document-specific rights remain open.
No new permissions, outreach, runtime, license assignment or distribution
metadata changes. 344 pin occurrences; cumulative review pending. PR #36/#32
Draft/HOLD. Previous R5.9b.2 CI 9/9 and inspected native ZIP content
corroborated.

## R5.9b.4 — original TextMate SVN-root license (2026-12-22)

[Evidence](ACE_TEXTMATE_SVN_AUTHORITY_REASSESSMENT.md): dated 2005 root
permission recovered, not merely quoted from later README. Verify 20
commit and 32 tree Git object preimages, eight whole official Themes
tree matches, 15 file witnesses, five exact Ace imports. Existing
license notice equivalent; no new runtime, embedded or SBOM metadata
change. Canonical and parent theme-register pins reconciled; original
source chronology materially resolved, separate retained Ace CSS and
independent acceptance still open. Previous B3 exact-HEAD 9/9 CI,
native ZIP actual content inspected. PR #36/#32 Draft/HOLD.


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


## R5.9b.9 — Clouds / Clouds Midnight original authority and Atom permission boundary (2026-12-22)

[Reassessment](ACE_CLOUDS_AUTHORITY_REASSESSMENT.md): all four Fred
LeBlanc author-history commits and all nine Rob Middleton Atom-port
commits verified. The exact first Ace carriers replay for both source
inputs; 12 and 11 exact retained nonempty CSS blocks respectively.
2014 author consent precedes first Atom commit; all nine package MIT
declarations are downstream. In 27 explicitly compared roles the
actual Atom port has 17 light-only matches, 7 shared, zero
Midnight-only, and 3 neither. No express grant for Midnight or
general downstream Ace licensing identified. The existing coordinated
follow-up remains unanswered; no new outreach, priority, runtime,
NOTICE, component, exclusion or clearance change.


## R5.9b.10 — Katzenmilch original contribution authority and historical upstream lineage (2026-12-22)

[Reassessment](ACE_KATZENMILCH_AUTHORITY_REASSESSMENT.md): seven Eibbor
and six Coal Graal source-history commits verified. Material correction:
GPLv3 gpl.txt was co-added with original Coal Graal, retained in five
trees; applicability/version and derivative scope require review.
Ten bounded Coal Graal RGB role/field relations via Bubububububad,
four survive in five historical/current CSS declarations (including
nonoperative keyword and invalid backgrounds). Public merged Ace
PRs #1702/#2175 identified; JS wrapper exact, candidate CSS not exact
(9 equal blocks, 26 only after explicitly counterfactual property
normalization). Later guide contribution #4895 separate. Original
grant, scope, execution of contributor CLA and downstream authority
remain open. Existing requests unanswered; conditional Dejean
question refined, not sent. No new runtime, NOTICE, component,
license designation, exclusion, priority or clearance.

## R5.9b.11 — Mono Industrial original authority and historical upstream lineage (2026-12-23)

[Reassessment](ACE_MONO_INDUSTRIAL_AUTHORITY_REASSESSMENT.md):
26 commits, 83 trees, 36 file witnesses (24 unique) and six absent
paths. Notepad++ November 2009 first addition and unchanged December
rename; earlier complete December 2009 Garside plist exact except
DOCTYPE to Ace. Independent 2010 converter replay produces the
entire 2,897-byte first JS carrier; 12 equal nonempty current CSS
blocks. GMate alpha-composite roles and RGB-only interpolation
confirmed; both port notices remain documentary only. Rob Rix is
a mirror/source-history lead, not established original author;
original host/mirror, original grant and downstream authority remain
open. No new outreach, runtime, license designation, NOTICE,
component, exclusion, priority or clearance.


## R5.9b.12 — Vibrant Ink original authority and historical downstream licensing scope (2026-12-23)

[Reassessment](ACE_VIBRANT_INK_AUTHORITY_REASSESSMENT.md): 40 exact
commit objects, four separately pinned Vim API roots, 146 exact
trees, 85 file witnesses (53 unique) and 15 path absences. Exact
private ZIP CRC and three member hashes rechecked; theme equals
initial Ace input. March 1 SourceKit predecessor and March 2 Ace
three Schwartz carriers identical. Public PR #172 contemporaneously
records unresolved original permission, relevant also to
Merbivore/Soft and linked Chaos. December CSS replay exact (2,016
bytes, 27 nonempty blocks); March first carrier not a pure
conversion, ten equal nonempty current CSS blocks. Historical
contributor header and BSD wrapper changes do not establish later
individual authority. Existing Palmer scoped MIT unchanged;
Schwartz port/relicensing, later graphics/contributions, historical
HTTP provenance and independent review remain open. No new
outreach, runtime, license designation, NOTICE, component,
exclusion, priority or clearance.


## R5.9b.13 — Xcode original contribution authority and historical downstream licensing scope (2026-12-23)

[Reassessment](ACE_XCODE_AUTHORITY_REASSESSMENT.md): 33 exact
commit objects (five signed preimages), 100 trees, 71 file
witnesses (37 unique), 12 absences. Two Paolino original commits
and contemporaneous first-person publication; August tag and
attribute additions exactly retained. Lickel 2011 and ElDeveloper
2012 fork history separated, 2014 Atom MIT metadata not original
authority. First Ace PR #931 / merged #957 wrapper exact, first
CSS reproduced from 2,296-byte formatted template plus one
explicit duplicate editor rule. 26 equal nonempty first/current
selector rows, 22 named original role links. #4715/#4802 exact
inverse later Xcode edits; normal and active guide history verified.
Existing request unanswered; original grant, construction method
and downstream authority open. No new outreach, runtime, license
designation, NOTICE, component, exclusion, priority or clearance.

## R5.9b.14 — iPlastic original contribution authority and historical Colorsublime licensing boundary (2026-12-23)

[Reassessment](ACE_IPLASTIC_AUTHORITY_REASSESSMENT.md): 35 Git
commits, 80 trees, 71 file witnesses (34 unique), 25 absences.
April original Simple Theme, May exact rename, July root
permission addition with unchanged iPlastic and exact copy to
Themes; August/September original author contributions under the
published permission and 2011 official author edit. Three exact
SVN/subtree correspondences; September attribute role persists.
Colorsublime initial Apache root predates iPlastic, first theme
under advertising-condition text, November 2015 MIT transition is
not original-holder authority. Three 2015 Ace port commits, 41
equal retained CSS blocks and exact existing ICC-only overlay.
Original third-party scope, precise personal input, downstream
catalog authority, express terms/CLA and shared/retained graphics
remain open. Retained/elevated/retained-review-open; no outreach,
license designation, NOTICE, component, runtime, exclusion,
priority or clearance change.
