# Ace theme disposition matrix (R5.2j)

Proposed review dispositions, not legal clearance or release acceptance. The [machine-readable matrix](ace-theme-dispositions.json) is canonical. All retained rows require independent review. krTheme, Kuroir, Monokai and Dracula are physically excluded (R5.9a.5.4). BSD denotes a historical wrapper declaration, not authority over third-party inputs. MIT-labelled-BSD denotes MIT permission text with a BSD heading. Root-only denotes absence of an individual declaration in the inspected wrapper. Additional records refer to `third_party/embedded.json` (base Ace notices and scoped TextMate reference apply separately). Priority is proposed review order, not a risk rating. See [R5.6d.3 proportional review policy](ACE_THEME_PROPORTIONAL_REVIEW.md).

| Theme | Historical declaration | Additional attribution | Priority | Disposition | Remaining review |
|---|---|---|---|---|---|
| ambiance | mit-labelled-bsd | ace-theme-gozalishvili-wrappers | standard | retained-review-open | MIT wrapper notice retained; CSS origin and external rights review. R5.6e.3a: Sky Edit MIT package declaration and same-author CodeMirror/Ace contributions; exact 17742-byte noise image identity across all three. CodeMirror MIT review-only reference added; pre-Sky texture origin remains open. |
| chaos | mit-labelled-bsd | ace-theme-gozalishvili-wrappers | standard | retained-review-open | MIT wrapper notice retained; CSS origin and external rights review. R5.6e.3a: Space Editor #9 express permission to modify/include in Ace core; PR #1156 and #1332 confirm origin; 31/34 initial CSS blocks equal, no PNG. Scope/authority review, no new query by default. R5.9b.12: public Ace PR #172 adds contemporaneous evidence that its Merbivore/Soft importer had not established original permission; same three Schwartz carriers in SourceKit and Ace, no new grant. Linked Chaos scope from R5.9b.6/7 unchanged. |
| chrome | ajax-bsd | — | standard | retained-review-open | R5.6a: Cummings-generated CSS introduced f1e5e6f, restored to pre-import palette at 520c0b8 and merge 994a0b3. None of nine import-only color values in current CSS; current 33 values subset of pre-import 35. Prefer retain, no separate Cummings outreach unless retained expression found; independent CSS lineage review remains open. |
| cloud9_day | ajax-bsd | — | elevated | retained-review-open | R5.6e.1: 2016 c9 SDK nested Ace BSD; 2022 PR #4715 explicit grant. TextMate shares all 39 historical selectors, 32 identical declarations; current 33/40. Proposed elevated linked TextMate retained-expression review; no separate outreach or grant inferred. |
| cloud9_night | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | R5.6e.1: 2016 nested Ace BSD and 2022 PR #4715 grant; Tomorrow Night Bright-derived CSS, 38/44 historical and 39/45 current common declarations equal. Scoped original Tomorrow MIT notice mapped; exact original c9 authorship and source scope open. |
| cloud9_night_low_color | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | R5.6e.1: 2016 nested Ace BSD and 2022 PR #4715 grant; Night/Tomorrow Night Bright-derived CSS, 26/36 historical and 27/37 current common declarations equal to Bright. Scoped original Tomorrow MIT notice mapped; exact original c9 authorship and source scope open. |
| cloud_editor | root-only | — | standard | retained-review-open | R5.6e.1: initial PR #5404 lacks explicit grant despite template; contemporaneous root BSD and CONTRIBUTING, source history traced. Pre-import Apache-2.0 Cloudscape palette color matches only; downstream #1951 uses Ace. No proven external CSS import or separate component; standard independent review. |
| cloud_editor_dark | root-only | — | standard | retained-review-open | R5.6e.1: same #5404/root BSD and CONTRIBUTING; 1/26 common original declarations equal to pre-import One Dark, two color matches. Pre-import Apache-2.0 Cloudscape palette color matches only. No proven external CSS import or separate component; standard independent review. |
| clouds | ajax-bsd | — | elevated | retained-review-open | R5.6e.2a: exact Fred LeBlanc author/collection/2010 Ace/current input; author issue #2 (2014) permits particular Atom port with suggested author credit/link; actual Atom port declares MIT. Strong contextual evidence, not general grant for Ace. Attribution added, scope review open. |
| clouds_midnight | ajax-bsd | — | elevated | retained-review-open | R5.6e.2a: exact Fred LeBlanc author/collection/2010 Ace/current input; related Clouds issue #2 Atom-port permission positive but explicit Midnight scope not established. Attribution added, scope review open. |
| cobalt | ajax-bsd | — | elevated | retained-review-open | R5.6b: Jacob Rus original 2006 contribution credits Wilson Miner Slate, exact 2009 source imported with 2010 directory grant; current converter active and payload mapped. Original Slate attachment/terms and retained derivative scope unresolved. Seek bounded clarification from Rus/Miner, prefer retain if sufficient. R5.6e.2f.2: supplied Slate 35-row raw source recovered, 32/14 common/equal with 2006 Cobalt, 28/10 current; two named retained CSS colors. Terms and exact historical acquisition open. |
| crimson_editor | ajax-bsd | — | standard | retained-review-open | BSD wrapper; separate CSS and external source review. R5.6e.3a: iebuggy 2011 initial tri-licensed Ace inline CSS, exact split and later BSD wrapper; retained named RGB roles, no established original proprietary file import. |
| dawn | ajax-bsd | — | standard | retained-review-open | R5.6e.2: David Powers initial 2006 contribution and exact 2008 TextMate source; official bundle and Ace directory permission evidence. Timing/authority and independent review open. R5.6e.2f.2: supplied early Dawn raw plist differs from official Aug 13 2006 only string scope; 29/31 settings equal in current input. No express grant in file; standard review-open. R5.6e.2g: direct Powers contribution and Wiki reversal of Twilight; first pair 19 common/1 equal settings, current 19/0. 2006 open SVN policy witness and exact official bundle input support standard review; no separate grant inferred. |
| dracula | ajax-bsd | — | elevated | excluded-reassessment-open | R5.9a.5.4: maintainer-approved physical exclusion; original Monokai grant and linked Dracula inherited-material rights unresolved. Tomorrow Night retained as dark default; no restoration without new rights review and explicit approval. Historical evidence in ACE_DRACULA_INHERITED_RIGHTS.md and history/ace-dark-theme-exclusions.json. |
| dreamweaver | ajax-bsd | — | standard | retained-review-open | R5.6b: Adam Jimenez 2011 inline tri-licensed Ace contribution precedes Jim Isaacs plist addition; 2012 CSS unchanged at import and converter disabled. Current 35/43 selectors match normalized initial declarations; only 3/34 current color values in Isaacs input. Proposed retain and standard review priority; defer Isaacs outreach absent retained-source evidence. Independent lineage review open. |
| eclipse | ajax-bsd | — | standard | retained-review-open | BSD and exact 2012 split; pre-inline CSS origin review. R5.6e.3a: Jakobs April 2010 earliest separate CSS, Viereck 2011 inline conversion, 2012 split; retained original RGB roles and shared Ace guide PNGs. Earliest root license absent, later historical declarations verified. |
| github | ajax-bsd | ace-theme-github-gollum, ace-theme-github-smeagol | standard | retained-review-open | R5.6c.4: @trans (author of Smeagol 2012 license declaration) confirms bounded project BSD scope; Tom Preston-Werner's 2008 CSS is byte-identical to Gollum 2010 CSS and remains present at his 2010-07-13 MIT grant. 59/60 Smeagol rules match that licensed CSS; only .gu differs and its purple/bold rule is not found in initial/current Ace Legacy GitHub. Existing exact Gollum MIT notice is primary scoped attribution; retain Smeagol BSD references conservatively pending independent disposition. Immediate Ace input and earlier production GitHub origin still open; proposed standard retention review, no new outreach or clearance. [Evidence](ACE_THEME_LINEAGE_RESEARCH.md) |
| github_dark | root-only | ace-theme-tomorrow | standard | retained-review-open | R5.6c closeout: retain Tomorrow MIT attribution and explicit PR #5154 grant; three of four changed palette values match historical MIT palettes, #9fcef6 unresolved. Proposed standard priority for independent review; isolated color uncertainty not a standalone blocker absent evidence of retained third-party expression. No Primer grant inferred. |
| github_light_default | root-only | ace-theme-github-light-default | standard | retained-review-open | Primer MIT notice retained; exact source variant/version open. |
| gob | ajax-bsd | — | standard | retained-review-open | BSD wrapper; separate CSS and external source review. R5.6e.3a: Totten PR #3263 under BSD; same-parent Twilight 38/38 common and 5 equal blocks, 38/38 original blocks retained in current plus active guide. Internal template evidence, no external import established. |
| gruvbox | mit-labelled-bsd | ace-theme-gozalishvili-wrappers, ace-theme-gruvbox-original | standard | retained-review-open | MIT scheme/wrapper notices retained; independently review proposed non-blocking 2016 revert/2017 re-addition disposition. |
| gruvbox_dark_hard | ajax-bsd | ace-theme-gruvbox-hard, ace-theme-gruvbox-original | standard | retained-review-open | Original and port MIT notices retained; exact Briles version open. |
| gruvbox_light_hard | ajax-bsd | ace-theme-gruvbox-hard, ace-theme-gruvbox-original | standard | retained-review-open | Original and port MIT notices retained; exact Briles version open. |
| idle_fingers | ajax-bsd | — | elevated | retained-review-open | R5.6e.2a: Damien Timewell July 2008 author input differs from first Ace only XML DOCTYPE; current input appends collab.user1 only. 2011 official TextMate organization bundle preserves later author version but no own license found. Historical ports not original grant. Elevated, original rights open. |
| iplastic | ajax-bsd | — | elevated | retained-review-open | R5.6e.2b/.1/.2: original TextMate equals official Sublime legacy input; personal modified input and executed CLA open. Three PNGs traced to 2015/2022; pinned HP sRGB ICC removed from curated source only. Original graphics rights, artifact/browser acceptance and independent review remain open. |
| katzenmilch | ajax-bsd | — | elevated | retained-review-open | R5.9b.10: seven Eibbor and six Coal Graal commits verified; GPLv3 gpl.txt co-added with original Coal Graal (correction to earlier no-license-file statement). Ten Coal role/field RGB links, four retained in five Ace declarations including nonoperative keyword/invalid backgrounds. PRs #1702/#2175 merged, wrapper exact, CSS replay bounded and not exact; original grant, GPL scope, CLA/port authority open. Existing Eibbor/Ace requests unanswered; conditional Dejean clarification only with approval. [Evidence](ACE_KATZENMILCH_AUTHORITY_REASSESSMENT.md) |
| kr_theme | ajax-bsd | — | elevated | excluded-reassessment-open | Near-identical Reitz TextMate input (two color changes); All Rights Reserved. Sphinx license separate. No restoration without independent reassessment and explicit approval. |
| kuroir | ajax-bsd | — | elevated | excluded-reassessment-open | R5.6d.1: maintainer-approved physical exclusion; optional light theme, unresolved Stanley Rost source and Ricalde adaptations, disproportionate outreach cost. Historical pins retained; no infringement finding. Restore only after rights reassessment, independent review and explicit approval. |
| merbivore | ajax-bsd | — | elevated | retained-review-open | R5.6e.2d: 2009 GMate generated witness; 2011 Michael Schwartz Ace tri-license port and exact pre-existing plist import; 2012 exact CSS split and BSD wrapper. Strong Railscasts 2008 MIT source-family relation (20 ordered scope/name rows; retained palette/structure); original grant and individual relicensing scope open. Review-only MIT reference; no whole-theme license assignment. R5.6e.2f.1: Wiki credits Mig; historical commits strongly corroborate Matthew Swasey, who cloned Railscasts in March 2008. Original grant remains open. R5.6e.2f.2: 2008 development commits and 2009 Swasey post explicitly credit old Merbivore wiki color inspiration; exact wiki source and theme grant open. R5.6e.2f.2 addendum: Merb homepage and Collective extracted Wiki CSS do not establish original syntax palette; framework MIT not theme grant. R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. |
| merbivore_soft | ajax-bsd | — | elevated | retained-review-open | R5.6e.2d: Same 23 ordered scope/name rows as Merbivore; 2009 GMate witness and 2011 Michael Schwartz port/import. Railscasts 2008 MIT related source-family, zero equal complete settings in Soft, shared globals and family lineage. Review-only MIT reference; original grant and individual relicensing scope open. R5.6e.2f.1: Wiki credits Mig; corroborated Matthew Swasey attribution, original grant remains open. R5.6e.2f.2: 2008 muted-version commit and 2009 author post; old wiki color inspiration distinct from inferred Railscasts scope ancestry, grant open. R5.6e.2f.2 addendum: Merb homepage and Collective CSS are bounded negative palette witnesses; old Wiki source remains open. R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. |
| mono_industrial | ajax-bsd | — | elevated | retained-review-open | R5.6e.2e: 2009 GMate/Notepad++ independent port witnesses; 2008 Nagao copyright not publication proof. 2010 collection and unchanged Ace plist exact except DOCTYPE, 34 settings. Fabian Jakobs 2010 Ace port, historical tri-license/BSD; four alpha roles and 17/21 RGB prefixes retained. PNG history traced. Original author/grant open; no third-party port license assigned. R5.6e.2f.1: Wiki identifies Rob Rix as mirror publisher and solace.homeip.net as author's host; original author still unresolved. R5.9b.11: November 2009 Notepad++ add/December rename, December 2009 Garside exact plist and first Ace JS replay; 12 equal retained blocks, two GMate alpha-composite roles. Original/dependent authority still open. |
| monokai | ajax-bsd | — | elevated | excluded-reassessment-open | R5.9a.5.4: maintainer-approved physical exclusion; original Monokai grant and linked Dracula inherited-material rights unresolved. Tomorrow Night retained as dark default; no restoration without new rights review and explicit approval. Historical evidence in ACE_DRACULA_INHERITED_RIGHTS.md and history/ace-dark-theme-exclusions.json. |
| nord_dark | ajax-bsd | ace-theme-nord | standard | retained-review-open | Original MIT notice and contribution grant; exact source/intermediate port open. |
| one_dark | ajax-bsd | ace-theme-one-dark | standard | retained-review-open | Original MIT notice and contribution grant; exact source/intermediate port open. |
| pastel_on_dark | ajax-bsd | — | standard | retained-review-open | R5.6e.2: Mats Persson historical official TextMate input; 2006 author consent for distinct CodeStyler adaptation (not general grant), later Ace input modified; independent scope review. R5.6e.2g: direct Persson July 2005 edit, scoped 2006 CodeStyler consent, Fiedler 2010 Ace port with 35 common/24 equal CSS blocks versus prior Twilight; 45/58 official settings unchanged, four Twilight globals adopted. Official bundle terms positive, standard review-open. |
| solarized_dark | ajax-bsd | ace-theme-solarized | standard | retained-review-open | MIT notice retained; exact external version and individual relicensing evidence open. |
| solarized_light | ajax-bsd | ace-theme-solarized | standard | retained-review-open | MIT notice retained; exact external version and individual relicensing evidence open. |
| sqlserver | ajax-bsd | — | standard | retained-review-open | BSD wrapper; separate CSS and external source review. R5.6e.3a: Yarbrough PR #2457 states SSMS visual imitation; immediate-parent Chrome 38 common/37 equal blocks, current 33/23. No Microsoft code/assets established; theme separate from snippet/folding. |
| terminal | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | BSD wrapper; separate CSS and external source review. R5.6e.3a: h3rb 2013 BSD contribution; immediate-parent Tomorrow Night Bright 45 common/29 equal blocks, current 40/24. Extend existing Tomorrow MIT attribution for retained material; no new library. |
| textmate | ajax-bsd | — | elevated | retained-review-open | R5.6b: exact Mac Classic 2007 input imported 2010 with directory grant, renamed 2012. Ace tm.css predates import; 2012 converter disables TextMate and CSS unchanged by rename. Current core CSS follows early Ace lineage; precise external scope/rights not cleared. High architectural importance (core default); retain pending independent review. |
| tomorrow | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | MIT notice and direct author contribution; exact version and promised CLA unverified. |
| tomorrow_night | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | MIT notice and direct author contribution; exact version and promised CLA unverified. R5.9a.5.4 exact retained dark default; same scoped rights, independent acceptance remains open. |
| tomorrow_night_blue | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | MIT notice and direct author contribution; exact version and promised CLA unverified. |
| tomorrow_night_bright | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | MIT notice and direct author contribution; exact version and promised CLA unverified. |
| tomorrow_night_eighties | ajax-bsd | ace-theme-tomorrow | standard | retained-review-open | MIT notice and direct author contribution; exact version and promised CLA unverified. |
| twilight | ajax-bsd | — | standard | retained-review-open | R5.6e.2: Michael Sheets historical contribution and exact initial official TextMate input; later Ace scope change; independent review of directory grant and authority. R5.6e.2f.2: December 2006 cosmix article corroborates bundled TextMate distribution; no separate grant inferred. R5.6e.2g: Sheets first August 2005 .plist, Powers/Ballard contributions, 42/42 official settings unchanged plus Ace function scope; 2006 open SVN policy witness, Dawn/Pastel family relations traced. Standard review-open. |
| vibrant_ink | ajax-bsd | ace-theme-vibrant-ink-original | elevated | retained-review-open | R5.6e.2f/2f.2: Palmer original 2006 theme, recovered ZIP exact first Ace input, 34/37 original settings unchanged in current input, seven retained selector/color roles mapped, 2011 Schwartz port and later CSS/PNG history. R5.6e.4c: direct MIT confirmation dated 2026-12-02 integrated as scoped original-theme record and holder-specific NOTICE with pinned full MIT text. Original-author permission resolved at scoped level; no historical license document inferred. Prototype/Script.aculo.us excluded; original HTTP provenance, Schwartz port/relicensing, later Ace additions and independent attribution integration review remain open. No whole-theme MIT assignment. R5.9b.12: exact March 1 SourceKit predecessor and all three Schwartz port blobs match March 2 Ace; PR #172 explicitly discussed unresolved historical original permission. December updated-input CSS exactly replayed (2016 bytes, 27 blocks), March first-port replay nonexact, ten equal nonempty retained blocks. March 2012 contributor header change preserves CSS; September BSD wrapper body/CSS unchanged. Existing Palmer scoped MIT grant unchanged; individual downstream port/relicensing, later contributions/graphics and original HTTP provenance remain open. |
| xcode | ajax-bsd | — | elevated | retained-review-open | R5.6a: exact Paolino source at 88df84da; matching UUID and 12/13 six-digit CSS colors, not full conversion replay. Original repository archived, no express grant in its two-commit history; seek author's own contribution permission and source clarification through public contact. R5.9b.13: both original Paolino commits and first-person July 2010 publication verified; two August tag/attribute additions persist in Ace; 2011 Lickel and 2012 ElDeveloper fork changes distinct, 2014 Atom MIT metadata with later explicit credits not upstream grant. Ace PRs #931/#957 recovered; exact wrapper and first CSS 2296-byte formatted candidate plus one explicit duplicate, 26 equal nonempty retained blocks and 22 named original role links. PRs #4715/#4802 exact inverse Xcode edits, #4895 separate active guide permission. Original grant/method and individual downstream scope remain open; existing request unanswered. |

## R5.6e.3 action plan

The canonical matrix above is unchanged by the proposed
[consolidated assessment](ACE_THEME_CONSOLIDATED_ASSESSMENT.md).
The [machine-readable action plan](ace-theme-clarification-plan.json)
covers all 48 IDs and distinguishes further research, review,
existing and proposed contact routes, and excluded themes.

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
