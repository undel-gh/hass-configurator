# R5.6e.3 — Consolidated theme licensing assessment and author clarification plan

Baseline `f245164ddf284f1a823840fca01f77e619843aa3`, 2026-12-01.
Proposed working assessment under R5.6d.3, independent review pending.
No license clearance, new license assignment, new exclusion, restoration,
contact authorization, runtime change or merge authorization.

## Scope, evidence and stopping rules

Canonical matrix remains [ace-theme-dispositions.json](ace-theme-dispositions.json).
This action plan is separate from historical declaration, review priority and
disposition; no change to these fields. Machine-readable companion:
[ace-theme-clarification-plan.json](ace-theme-clarification-plan.json).
48 historical theme IDs, 44 retained (31 standard and 13 elevated), four excluded after R5.9a.5.4. Earlier counts and action-plan tables below are historical; see the canonical machine registers for the current projection. Root Ace BSD and file-level historical declarations
are not blanket grants over original themes. Compare actual retained CSS,
wrapper, input and embedded assets, not only names or palette overlap.
Do not require every author to reply where sufficient applicable terms
and notices already exist; do not treat silence or absence of markers
as consent. Known restrictive terms or substantive unresolved retained
expression require resolution, compatible permission or separately
approved physical remediation. See proportional policy and individual
reports. All release decisions remain subject to independent review.

## Verified baseline

Exact-head [Offline foundation](https://github.com/undel-gh/hass-configurator/actions/runs/46699271041),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46699271043)
and [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46699271780)
all SUCCESS. Actual ZIP downloads (not only metadata); both SHA-256
match GitHub, zipfile.testzip() returned None:

| Artifact | ID | SHA-256 |
| --- | --- | --- |
| Native payload research | 15515526064 | 0c7672ea31375e4c23d7b20f3a1ae8db657f59e6308c5ed125ba97e4d80372b8 |
| Supply chain source | 15515721017 | fb8c20f514e28220a4ff77503f6dba1caca3a8e119cd7d5231f9d519b58d0e8f |

Native report source_checkout matches exact baseline; status
native-source-mapped-payload-review-open. Its external_theme_research
official_textmate_family contains 38 evidence pins, all nine comparison
counts match the prior report, 35/24/17 Pastel/Twilight CSS relation,
all three PNG history outcomes confirmed. History coverage 48/46/2;
46 static upstream theme comparisons (separate curated iPlastic relation),
52 nonempty upstream snippets and 150 generated empty stubs (not retained
counts). Source embedded-upstream-evidence reports 51 records and 76
notices verified; 58 source SBOM components. Image-profile report:
591 files read, 111 images, 46 theme files, 83 theme PNGs, 0 ICC profile
occurrences, 0 issue rows, 15 opaque files. Retained markers 472 Ace.
Author-side artifact inspection only; E2E/install, rehearsal and rebuild
ZIP contents not inspected in this round. No local full suite or actual
HAOS acceptance performed. Green CI does not determine legal rights.

## Action groups

| ID | Count | Proposed next action |
| --- | ---: | --- |
| standard-retain-review | 31 | Independent evidence/notice review; no new author query by default |
| priority-license-scope | 2 | Monokai existing-thread clarification and linked Dracula inherited-material review; release gates |
| core-linked-review | 2 | TextMate/Cloud9 Day joint review and scoped Ace request |
| existing-clarification | 4 | Maintain existing Cobalt/Xcode threads, Vibrant Ink scoped grant/port follow-up and iPlastic own-consent residual scope; Legacy GitHub now standard review, existing unanswered Ace-port query preserved |
| new-clarification-candidate | 7 | Grouped candidate source/rights inquiries |
| excluded-no-restore | 2 | Preserve exclusions; no restoration or outreach by default |

R5.6e.3a completed the seven previously generic CSS provenance checks.
See [remaining standard theme research](ACE_REMAINING_STANDARD_THEME_RESEARCH.md).
All seven move to standard-retain-review, not clearance. New Ambiance
Sky Edit/CodeMirror image evidence and Chaos scoped permission; Terminal
Tomorrow MIT notice mapping extended. No new mandatory author request
or elevated priority. Independent review of residual scope and actual
new artifacts still required.

## Per-theme action register

Rows cover every historical ID once. Actual delivery locations are
in JSON; TextMate's CSS is inside ace.js and its wrapper separate.
Additional mapped components below are the canonical library mappings,
not all review-only evidence references. All excluded rows have no
delivery location.

| Theme | Group | Existing library mapping | Basis / residual issue |
| --- | --- | --- | --- |
| ambiance | standard-retain-review | ace-theme-gozalishvili-wrappers | R5.6e.3a: Sky Edit MIT package declaration and same-author CodeMirror/Ace contributions; exact 17742-byte noise image identity across all three. CodeMirror MIT review-only reference added; pre-Sky texture origin remains open. Explicit release gate: establish asset-specific rights/authority for the 17742-byte pre-Sky Edit noise PNG, or separately approve a bounded replacement/removal; package-level MIT does not establish texture rights. [Evidence](ACE_REMAINING_STANDARD_THEME_RESEARCH.md) |
| chaos | standard-retain-review | ace-theme-gozalishvili-wrappers | R5.9b.6: Space #9 express modification/inclusion, Kumpf direct Ace contribution; exact historical Merbivore ancestor and 13 nonempty inherited retained blocks. Positive own-contribution evidence; downstream scope/anonymous changes and linked Merbivore authority remain release gates. [Evidence](ACE_CHAOS_AUTHORITY_REASSESSMENT.md) R5.9b.12: public Ace PR #172 adds contemporaneous evidence that its Merbivore/Soft importer had not established original permission; same three Schwartz carriers in SourceKit and Ace, no new grant. Linked Chaos scope from R5.9b.6/7 unchanged. |
| chrome | standard-retain-review | — | Current palette restored to pre-Cummings import, no import-only colors retained; review CSS expression, default light role. [Evidence](ACE_THEME_TARGETED_RESEARCH.md) |
| cloud9_day | core-linked-review | — | 2016 nested Ace BSD, 2022 explicit contribution grant; R5.9b.5 strengthens linked early TextMate original Ace and transition authority; no separate grant, retain joint scope review. [Evidence](ACE_EARLY_THEME_AUTHORITY_REASSESSMENT.md) |
| cloud9_night | standard-retain-review | ace-theme-tomorrow | 2016 SDK BSD and explicit 2022 contributor grant; Tomorrow Bright relationship and mapped MIT notice. [Evidence](ACE_CLOUD_THEME_RESEARCH.md) |
| cloud9_night_low_color | standard-retain-review | ace-theme-tomorrow | Same SDK/PR route and Tomorrow-family MIT notice; bounded CSS relation. [Evidence](ACE_CLOUD_THEME_RESEARCH.md) |
| cloud_editor | standard-retain-review | — | Root BSD/CONTRIBUTING and PR #5404; no explicit contributor grant in PR, no proven external CSS import; verify retained source. [Evidence](ACE_CLOUD_THEME_RESEARCH.md) |
| cloud_editor_dark | standard-retain-review | — | Same root and PR route; only limited palette/One Dark similarities; no proven external import. [Evidence](ACE_CLOUD_THEME_RESEARCH.md) |
| clouds | new-clarification-candidate | — | R5.9b.9: complete Fred author Git and Rob Atom history; exact first Ace carrier replay. Atom consent precedes port commits; all 9 MIT metadata declarations are downstream. 17 light-only, 7 shared and no Midnight-only role matches in 27 comparisons. Original grant, historical directory authority and Ace redistribution/derivative scope remain open; existing follow-up unanswered. [Evidence](ACE_CLOUDS_AUTHORITY_REASSESSMENT.md) |
| clouds_midnight | new-clarification-candidate | — | R5.9b.9: exact original input and first Ace carrier replay; 2014 permitted light Atom port has 7 shared role matches but no Midnight-only matches in 27 comparisons. No express Midnight grant or downstream Ace authority; existing coordinated follow-up unanswered. [Evidence](ACE_CLOUDS_AUTHORITY_REASSESSMENT.md) |
| cobalt | existing-clarification | — | Official Rus contribution under recovered r1279 grant, exact r11567 Ace input; existing scoped Slate MIT attribution and residual Rus/Ace rights review. [Evidence](ACE_AUTHOR_ARCHIVE_RESEARCH.md) |
| crimson_editor | standard-retain-review | — | R5.6e.3a: iebuggy 2011 initial tri-licensed Ace inline CSS, exact split and later BSD wrapper; retained named RGB roles, no established original proprietary file import. [Evidence](ACE_REMAINING_STANDARD_THEME_RESEARCH.md) |
| dawn | standard-retain-review | — | R5.9b.4: recovered r1279 root permission predates Powers r4563 contribution; r9020 exact Ace import. Strong original-source grant evidence; Twilight/Ace derivative scope and independent review remain. [Evidence](ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md) |
| dracula | priority-license-scope | ace-theme-dracula | R5.9a.5.2: documented 2013 Monokai-sublime ancestry and retained scoped role witnesses. Existing Zeno MIT covers own material; original Monokai grant/scope unresolved. Elevated linked review; assess existing Monokai response and retained expression together. Optional Dracula exclusion preferred if unresolved at release; no new outreach or removal authorized. See ACE_DRACULA_INHERITED_RIGHTS.md. [Evidence](ACE_DRACULA_INHERITED_RIGHTS.md) |
| dreamweaver | standard-retain-review | — | Jimenez tri-licensed CSS predates Isaacs plist, disabled converter; defer Isaacs outreach absent retained-source evidence. [Evidence](ACE_THEME_LINEAGE_RESEARCH.md) |
| eclipse | standard-retain-review | — | R5.9b.5: April 2010 Jakobs CSS shares same-parent tm scaffold (19 common/9 equal blocks), 6/7 selected retained values. Inline corrected tri-license and exact split/BSD transition/current CSS verified. Earliest root license absent; contributor/title, antecedents and shared graphics review remain. [Evidence](ACE_EARLY_THEME_AUTHORITY_REASSESSMENT.md) |
| github | standard-retain-review | ace-theme-github-gollum, ace-theme-github-smeagol | R5.6c.4: @trans (author of Smeagol 2012 license declaration) confirms bounded project BSD scope; Tom Preston-Werner's 2008 CSS is byte-identical to Gollum 2010 CSS and remains present at his 2010-07-13 MIT grant. 59/60 Smeagol rules match that licensed CSS; only .gu differs and its purple/bold rule is not found in initial/current Ace Legacy GitHub. Existing exact Gollum MIT notice is primary scoped attribution; retain Smeagol BSD references conservatively pending independent disposition. Immediate Ace input and earlier production GitHub origin still open; proposed standard retention review, no new outreach or clearance. [Evidence](ACE_THEME_LINEAGE_RESEARCH.md) |
| github_dark | standard-retain-review | ace-theme-tomorrow | Explicit PR grant and Tomorrow MIT; isolated #9fcef6 uncertainty not standalone blocker absent additional retained expression. [Evidence](ACE_THEME_LINEAGE_RESEARCH.md) |
| github_light_default | standard-retain-review | ace-theme-github-light-default | Primer MIT and PR grant; exact variant unresolved, no unsupported version claim. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| gob | standard-retain-review | — | R5.6e.3a: Totten PR #3263 under BSD; same-parent Twilight 38/38 common and 5 equal blocks, 38/38 original blocks retained in current plus active guide. Internal template evidence, no external import established. R5.9b.4: inherited official Twilight input has dated root grant evidence; separate Twilight/Ace CSS adaptation rights remain, no automatic separate author contact. [Evidence](ACE_REMAINING_STANDARD_THEME_RESEARCH.md) |
| gruvbox | standard-retain-review | ace-theme-gozalishvili-wrappers, ace-theme-gruvbox-original | Pertsev MIT/X11 original, Gozalishvili header; re-addition after missing CLA revert, assess independence and obligations, not proof signed CLA. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| gruvbox_dark_hard | standard-retain-review | ace-theme-gruvbox-hard, ace-theme-gruvbox-original | Original and Briles MIT evidence and notices; exact port version unresolved. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| gruvbox_light_hard | standard-retain-review | ace-theme-gruvbox-hard, ace-theme-gruvbox-original | Same scoped original/port MIT evidence; exact port version unresolved. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| idle_fingers | new-clarification-candidate | — | Exact author input evolution, DOCTYPE-only import; original grant unresolved. [Evidence](ACE_CLOUDS_IDLEFINGERS_RESEARCH.md) |
| iplastic | existing-clarification | — | Public own-contribution consent, exact Colorsublime 2013/2015 catalog witness; original grant, personal source, express terms and shared/retained graphics scope open. [Evidence](ACE_IPLASTIC_ICC_RESEARCH.md) |
| katzenmilch | new-clarification-candidate | — | R5.9b.10: seven Eibbor and six Coal Graal commits verified; GPLv3 gpl.txt co-added with original Coal Graal (correction to earlier no-license-file statement). Ten Coal role/field RGB links, four retained in five Ace declarations including nonoperative keyword/invalid backgrounds. PRs #1702/#2175 merged, wrapper exact, CSS replay bounded and not exact; original grant, GPL scope, CLA/port authority open. Existing Eibbor/Ace requests unanswered; conditional Dejean clarification only with approval. [Evidence](ACE_KATZENMILCH_AUTHORITY_REASSESSMENT.md) |
| kr_theme | excluded-no-restore | — | Physically excluded; original All Rights Reserved evidence, unrelated Sphinx license; Monokai fallback must be reconsidered if Monokai removed. [Evidence](ACE_THEME_PROPORTIONAL_REVIEW.md) |
| kuroir | excluded-no-restore | — | Physically excluded by maintainer; unresolved Rost/Ricalde scope, Chrome fallback; no restoration without approval. [Evidence](ACE_THEME_LINEAGE_RESEARCH.md) |
| merbivore | new-clarification-candidate | — | Swasey original/Schwartz port and Wiki/Railscasts leads remain open. R5.9b.6: exact historical Merbivore-to-Chaos ancestor, 13 inherited retained Chaos blocks (7 also current Merbivore); linked authority/remediation scope. [Evidence](ACE_CHAOS_AUTHORITY_REASSESSMENT.md) R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. |
| merbivore_soft | new-clarification-candidate | — | Same author/family; separate Soft scope included; old Wiki source and own grant open. [Evidence](ACE_MERBIVORE_RESEARCH.md) R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. |
| mono_industrial | new-clarification-candidate | — | December 2009 Garside anonymous plist exact except DOCTYPE to Ace, exact first JS replay, 12 retained equal blocks; Rob Rix mirror lead only, original grant/downstream authority open. [Evidence](ACE_MONO_INDUSTRIAL_AUTHORITY_REASSESSMENT.md) |
| monokai | priority-license-scope | — | Author archive exact input lineage plus site-wide CC BY-NC-SA 1.0 NL link; applicability and alternative permissive permission unresolved. App dark default and krTheme fallback. [Evidence](ACE_AUTHOR_ARCHIVE_RESEARCH.md) |
| nord_dark | standard-retain-review | ace-theme-nord | Original MIT and explicit PR #4203 grant; exact revision/intermediate open. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| one_dark | standard-retain-review | ace-theme-one-dark | Original MIT and explicit PR #4415 grant; exact revision/intermediate open. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| pastel_on_dark | standard-retain-review | — | R5.9b.4: actual pre-grant Persson Settings file at r1279, exact r1358 conversion, direct post-grant r1363 author edit and r7505 Ace import. Strong original-source grant evidence; Fiedler/Twilight CSS and antecedent source scope remain. [Evidence](ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md) |
| solarized_dark | standard-retain-review | ace-theme-solarized | Schoonover MIT and historical port credit; PR #917 BSD wrapper; exact revision/individual relicensing scope open. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| solarized_light | standard-retain-review | ace-theme-solarized | Same original/port evidence and notice. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| sqlserver | standard-retain-review | — | R5.6e.3a: Yarbrough PR #2457 states SSMS visual imitation; immediate-parent Chrome 38 common/37 equal blocks, current 33/23. No Microsoft code/assets established; theme separate from snippet/folding. [Evidence](ACE_REMAINING_STANDARD_THEME_RESEARCH.md) |
| terminal | standard-retain-review | ace-theme-tomorrow | R5.6e.3a: h3rb 2013 BSD contribution; immediate-parent Tomorrow Night Bright 45 common/29 equal blocks, current 40/24. Extend existing Tomorrow MIT attribution for retained material; no new library. [Evidence](ACE_REMAINING_STANDARD_THEME_RESEARCH.md) |
| textmate | core-linked-review | — | Core default CSS in ace.js; R5.9b.4 scoped Mac Classic grant; R5.9b.5 direct April Jakobs lineage before import (19 common/11 equal blocks), 7/7 selected retained values, inline tri-license and exact split/BSD transition/current CSS. Strong bounded Ace authority, individual contributions and joint scope remain. [Evidence](ACE_EARLY_THEME_AUTHORITY_REASSESSMENT.md) |
| tomorrow | standard-retain-review | ace-theme-tomorrow | Kempson direct contribution PR #432 and MIT notice; exact original version/CLA execution unresolved, not automatic blocker. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| tomorrow_night | standard-retain-review | ace-theme-tomorrow | Same direct contribution and MIT notice; variant-specific mapping. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| tomorrow_night_blue | standard-retain-review | ace-theme-tomorrow | Same direct contribution and MIT notice; variant-specific mapping. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| tomorrow_night_bright | standard-retain-review | ace-theme-tomorrow | Same direct contribution and MIT notice; variant-specific mapping. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| tomorrow_night_eighties | standard-retain-review | ace-theme-tomorrow | Same direct contribution and MIT notice; variant-specific mapping. [Evidence](ACE_WORKER_ATTRIBUTION.md) |
| twilight | standard-retain-review | — | R5.9b.4: r1279 permission predates Sheets r1546 contribution, exact r7505 Ace import and 42/42 original settings unchanged plus Ace function scope. Strong official source grant evidence; later CSS/graphics and independent review remain. [Evidence](ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md) |
| vibrant_ink | existing-clarification | ace-theme-vibrant-ink-original | Recovered 2006 ZIP exact first Ace input; Palmer expressly confirms MIT for original theme on 2026-12-02, scoped attribution integrated in ace-theme-vibrant-ink-original. Seven retained CSS roles mapped, private EML custody pinned and reviewer 2 reports valid DKIM RSA. Original-author grant resolved at scoped level; Schwartz port/relicensing, later Ace modifications, independent integration review and original HTTP provenance remain open; separate JS syntax addon excluded. [Evidence](ACE_VIBRANT_INK_RESEARCH.md) R5.9b.12: exact March 1 SourceKit predecessor and all three Schwartz port blobs match March 2 Ace; PR #172 explicitly discussed unresolved historical original permission. December updated-input CSS exactly replayed (2016 bytes, 27 blocks), March first-port replay nonexact, ten equal nonempty retained blocks. March 2012 contributor header change preserves CSS; September BSD wrapper body/CSS unchanged. Existing Palmer scoped MIT grant unchanged; individual downstream port/relicensing, later contributions/graphics and original HTTP provenance remain open. |
| xcode | existing-clarification | — | Exact archived Paolino source and retained CSS correspondence; existing query asks independent recreation vs copied material and scope. [Evidence](ACE_THEME_TARGETED_RESEARCH.md) R5.9b.13: both original Paolino commits and first-person July 2010 publication verified; two August tag/attribute additions persist in Ace; 2011 Lickel and 2012 ElDeveloper fork changes distinct, 2014 Atom MIT metadata with later explicit credits not upstream grant. Ace PRs #931/#957 recovered; exact wrapper and first CSS 2296-byte formatted candidate plus one explicit duplicate, 26 equal nonempty retained blocks and 22 named original role links. PRs #4715/#4802 exact inverse Xcode edits, #4895 separate active guide permission. Original grant/method and individual downstream scope remain open; existing request unanswered. |

## Existing requests — fresh status

Five public requests made 2026-11-30 checked through actual GitHub issue
and comment API on 2026-12-01. Four issues open with zero comments;
one comment on closed Ace PR #799, no later reply in inspected thread.
No response does not establish refusal; only one day has passed.
Private Miner email reported sent and no reply as of 2026-12-01 by
maintainer; correspondence not independently accessible. Do not repost or duplicate these requests.

| Existing route | Status | Plan |
| --- | --- | --- |
| monokai-existing: https://github.com/Monokai/monokai/issues/2 | open-no-reply-2026-12-01 | Add recovered 2006 article footer CC BY-NC-SA 1.0 NL and exact original download identity; does it cover the plist, and is there a separate permissive grant for original material retained in Ace, including commercial downstream distribution and modifications? Preferred attribution? No Monokai Pro rights requested. |
| cobalt-rus: https://github.com/textmate/themes.tmbundle/issues/16 | open-no-reply-2026-12-01 | Already asks Slate terms and Rus own contribution scope. Optional supplement with recovered Slate raw blob and actual retained roles if useful; no duplicate issue. |
| slate-miner: Maintainer-reported email; not independently inspected | maintainer-reported-sent-no-reply-2026-12-01 | Original Slate terms and permission for retained derivative; optional same-thread evidence supplement, no unsolicited duplicate. |
| github-port: https://github.com/ajaxorg/ace/pull/799#issuecomment-7282129784 | posted-no-new-reply-2026-12-01 | Immediate Gollum/GitHub/other source and terms; parent PR closed, clarification unanswered. |
| smeagol: https://github.com/rubyworks/smeagol/issues/55 | reply-received-historical-scope-reconciled-review-pending-2026-12-09 | [Reply](https://github.com/rubyunworks/smeagol/issues/55#issuecomment-7545196565): 2012 declaration author confirms limited project scope, recommends earlier Gollum MIT; no new grant. |
| xcode-existing: https://github.com/crmne/jekyll-vitepress-theme/issues/49 | open-no-reply-2026-12-01 | Paolino own historical theme grant, independent recreation or source file, attribution; do not contact Apple absent actual proprietary source evidence. |

Monokai: the original article's CC BY-NC-SA 1.0 Netherlands footer
is a concrete adverse-scope signal, not definitive license assignment
to the theme. Recovered plist exact LF-normalized mirror and 21/22
settings relation; don't ignore NC/SA because app is free. Supplement
the existing request with archive link and evidence, only on approval.
Adequate resolution: author confirms scope excludes theme AND supplies
or identifies applicable permissive rights, or explicitly grants
compatible use/modification/redistribution of own retained material
including commercial distribution, with any notices. Other rights
remain separately assessed. If unresolved at maintainer release
decision, propose separately reviewed physical exclusion/migration:
dark UI default, saved preference, krTheme fallback, curated
profile, manifest, wheel/sdist/all Docker layers, browser/direct/Ingress
and HAOS warm-cache/rollback. Do not choose replacement or implement
without explicit approval. Alternatives require adequate independent
license assessment. Free-of-charge or restricted separate distribution
is not the chosen permissive-release policy.

## Proposed first clarification round (not sent)

One coordinated Ace request plus seven targeted contacts; two of
the seven (Palmer and Rix) require current public identity/channel
verification before use. Fred covers both Clouds variants, Swasey
both Merbivore variants; Rix is provenance-only. No individual
message to every historic contributor. Confirm appropriate channel
before posting; do not open unrelated issues to attract attention.
Repository API confirms Clouds, idleFingers, Eibbor and Ace repos
not archived and issues enabled, but does not prove recipients read
them. mig/gedit-themes is identity evidence, not automatically a
suitable support channel. Do not expose private contact addresses.

| Recipient / case | Themes | Proposed channel | Narrow question |
| --- | --- | --- | --- |
| ace-maintainers | textmate, cloud9_day, clouds, clouds_midnight, idle_fingers, iplastic, katzenmilch, merbivore, merbivore_soft, mono_industrial, vibrant_ink | https://github.com/ajaxorg/ace/issues | One scoped maintainer coordination request referencing exact family reports: 2010 directory license authority/exceptions, 2012 tri-license-to-BSD evidence or applicable contribution grant (especially Schwartz and Jakobs), initial TextMate CSS vs Mac Classic and Cloud9 Day, iPlastic #2421 and Katzenmilch contribution scope; ask only confirmation of relevant grant/scope, not private CLA copies. Separate author rights remain separate. |
| fredleblanc | clouds, clouds_midnight | https://github.com/fredleblanc/Clouds/issues/2 | Confirm whether both exact Clouds and Midnight original inputs and Ace adaptations may be modified and redistributed including commercial use under a permissive license; extend Atom-specific 2014 consent only with author confirmation; preserve requested credit/link. |
| idlefingers | idle_fingers | https://github.com/idlefingers/idlefingers_textmate_theme | Damien Timewell: original 2008 input grant, Ace DOCTYPE-only import/added collab row, required attribution; repository issue route available, verify suitable channel. |
| mig | merbivore, merbivore_soft | https://github.com/mig/gedit-themes (identity witness; use appropriate verified public contact, not unrelated issue) | Matthew Swasey: original 2008 grants for both variants, own permission, old Wiki syntax source/terms and whether Railscasts settings were a starting point. Exact original repository/download recovery optional if grant and retained scope sufficient. |
| justin-palmer | vibrant_ink | Private EML response 2026-12-02; custody in ACE_AUTHOR_ARCHIVE_RESEARCH.md | Scoped MIT confirmation integrated; no duplicate outreach by default. Separate Schwartz port/relicensing and syntax addon scope. |
| eibbors | katzenmilch | https://github.com/eibbors/Bubububububad | Own Katzenmilch/Bubububububad contribution and inherited Coal Graal material, actual source/terms and attribution; distinguish inspiration from copying. |
| mortalis13 | iplastic | https://github.com/ajaxorg/ace/pull/2421#issuecomment-7458066447 | Own use/include consent received 2026-12-06; likely Colorsublime input independently corroborated, inherited fold/first indent and 2022 active guide outside own-origin inference. No duplicate request; clarify only specific remaining scope if needed. Verify executed CLA separately via Ace. No request for rights to removed HP ICC. |
| rob-rix | mono_industrial | Historical Wiki rbrtrx/yeahnah.org; current identity/contact needs verification | Source-history inquiry only: identify original author, surviving source or original terms of solace.homeip.net theme mirrored by Rix. Do not ask mirror publisher to license another author's work. |

Sequence: seek approval for Monokai same-thread supplement first;
parallel coordinated Ace question and seven bounded candidate
contacts if keeping optional themes is desirable. Existing requests
remain separate; no immediate reminder. If any adequate grant is
already identified in independent review, cancel corresponding
unneeded query rather than demanding redundant consent. Ace cannot
grant rights it does not hold; original author permission cannot
alone resolve separate port/graphics rights. Record evidence with
exact URLs/commit/blob, response date/identity/authority, scope and
required notices. Preserve explicit terms verbatim where appropriate;
never claim a signed CLA from a request, promise or merge alone.
No private agreement documents requested, only confirmation of
applicable rights and scope.

## Conditional second round / not default

| Recipient | Trigger and purpose |
| --- | --- |
| textmate-maintainers | Only if independent review or first Ace response leaves substantive common scope unresolved: historical SVN root license text/date, coverage/exceptions for official contributors. Coordinate with existing Cobalt request; not GPL editor question. |
| mjschwart | One bundled clarification for own ports and original acquisition/permission, if Ace maintainer response does not resolve historical BSD transition. |
| baskerville | If Eibbor/reviewer confirms retained Coal Graal expression needs own grant, clarify contemporaneous GPLv3 gpl.txt applicability/version and separate compatible permissive terms for exact retained invalid, selection and keyword roles and downstream modifications/redistribution. Conditional route remains unsent; no automatic outreach. |
| van-der-ham | If actual customized source retains original material and official bundle permission judged insufficient, ask own original theme rights and credit; not the Ace graphics. |
| mono-original | Own original theme terms and permission; Nagao/da Silva are only source leads if Rix/Ace cannot identify origin. |

Powers, Persson, Sheets, Fiedler, Chris Thomas and other official
TextMate contributors: no automatic individual request given direct
official contributions, common SVN policy evidence, exact directory
terms and no specific adverse declaration found. Use common maintainer
clarification first if substantive issue remains. Defer Ratzloff,
Bates, Nagao, da Silva, Dupont/Katz, Cummings, Isaacs and unrelated
port authors unless actual retained material/necessary source lead
emerges. For Railscasts preserve scoped MIT reference without
assigning entire Merbivore MIT. For GitHub Dark do not contact Primer
over isolated RGB uncertainty absent evidence of protected material.
For Gruvbox MIT/X11 + port/wrapper notices and 2017 re-addition
review, do not demand historical CLA document from all contributors
if sufficient alternative rights established. These are prioritization
decisions, not a waiver of missing necessary permissions.

## Decision procedure and release gates

1. Review completed R5.6e.3a evidence; reviewers examine all 48 rows and this plan,
   including official license timing and authority, known restrictive
   signal, standard residual gaps, iPlastic graphics rights, linked
   TextMate core CSS and actual retained material. Distinguish
   historical uncertainty from a substantive rights obstacle.
2. Maintainer explicitly approves any proposed first-round contact
   and its channel; supplement existing requests instead of duplication.
   Preserve provenance/notice mapping and source pins. If reply
   establishes an adequate compatible grant, record and independently
   review before changing disposition.
3. For optional themes without sufficient rights basis, propose
   physical removal with user-facing preference fallback and
   complete distribution closure. One bounded inquiry may be enough
   before such a proposal. No fixed timeout or silence-to-permission
   conversion. Priorities reflect evidence and dependency importance,
   not legal exemptions. No unapproved exclusions.
4. For TextMate, Chrome, Monokai and linked Cloud9 Day, assess core
   and default dependency impact. TextMate CSS in ace.js means
   removing only theme-textmate.js is insufficient; assess actual
   compiled payload and renderer initialization. No ad hoc removal.
5. R5.6f reconciles NOTICE, embedded inventory, SBOM, current
   curated runtime, source/package/image evidence and exact-head
   independent technical review, after actual rights/remediation
   decisions. No claim that all notice obligations are already closed.
   Real HAOS acceptance including upgrade/rollback, #9/#24/#33/#34/#35/#37,
   P1/AT-12 and public release signoff remain separate and OPEN.
   PR #36/#32 Draft/HOLD.

No author outreach, runtime changes, new license files, priority
downgrades or new exclusions in this increment. This plan has
no automatic legal decision function. New exact-head CI pending.

## R5.6e.3a addendum (2026-12-01)

[Remaining standard themes](ACE_REMAINING_STANDARD_THEME_RESEARCH.md)
updates this current action register; baseline CI/artifact section above
remains the historical R5.6e.3 evidence. 31 standard candidates, 15
elevated, 2 excluded. All six existing contacts unanswered as of today
(five public routes previously verified, Miner maintainer-reported).
No outreach, exclusion or priority changes; new CI and independent
review pending.

## R5.6e.3b — Independent review reconciliation (2026-12-01)

Reviewed exact HEAD `5405dffa531693d9588f1e298717b0667870bd70`. Both supplied independent reviewers issued **scoped technical APPROVE** for research/provenance, audit tooling and scoped notice/inventory mappings. Reviewer 1: no new P1–P5. Reviewer 2: two nonblocking P4 (documentation lag and evidence custody), no P1–P3/P5. License clearance NOT GRANTED; merge HOLD. The historical pending statements above refer to earlier checkpoints and are superseded by this section for the reviewed HEAD only.

Reviewer 1 independently reports 253 unittest, 253 pytest and 1657 subtests without skips; reviewer 2 reports 253/253 with pinned archive (7 skips without archive), exact native audit, tamper rejection and verified public grants. Both report 52 embedded records, 77 notices, 58 SBOM components and 492 vendor resources. CodeMirror and Railscasts notices independently byte-verified; review-only references do not license entire themes or add library identities. No independent review of current CI ZIP contents claimed by reviewers.

### Exact-HEAD CI and author-side archive inspection (P4-1)

All three workflows SUCCESS (seven jobs as independently reported): [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46706027711), [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46706027809), [rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46706027661). All five actual ZIPs downloaded in this reconciliation; full SHA-256 equals published digest, CRC test clean. JSON reports parsed locally.

| Artifact | ID | SHA-256 |
| --- | --- | --- |
| offline-foundation-e2e | 15519535815 | a78cf3fcb04a3f2e9541f6f46ae7c6083b172de264f087fe52388cbab1148a64 |
| supply-chain-source | 15517971823 | 70a6701f8ec4c50ed17ffec3c0743db528d5d82add2e2e43c1a05caca4b1a86b |
| ace-native-payload-research | 15520145026 | 5bde13f551aa134d909f81eb868f11a169ab36589f4d7243d4a8c38873129d18 |
| ace-retained-rebuild-research | 15519245674 | 1e03852c4f2a5faed41e4d49fddc45702d6cdefe10676e4fd2b0411b393aff25 |
| ace-migration-rehearsal | 15519640560 | 7b60a648d53fa2712d912e8ca2293cdb90ddca8ab1b6370a3e07f3a5448f6170 |

- Source: 52 records, 77 notices, 58 BOM components, 601 source-file entries, 4 literal/48 transformed relations; 472 retained Ace files. Image report 592 files, 111 images, 46 themes/83 theme PNGs/zero detected ICC profiles. **Two diagnostic issue rows** (third_party/embedded.json, text:243754 and text:244010, nonliteral/non-base64 image URI) correspond to the two exact evidence-marker strings `data:image/png;base64,` in the Ambiance record, not actual image payloads. Do not claim zero issue rows; scanner diagnostic handling remains a follow-up, not grounds for blanket suppression.
- Native: exact source_checkout, native-source-mapped-payload-review-open, 9 native source modules, 46 static theme comparisons, 52 static snippet payloads/150 stubs (upstream counts), remaining-standard report 45 pins, 16 comparisons and seven graphics entries. Rehearsal: exact source_checkout, 472 Ace/492 vendor and 2 js-yaml files verified. Rebuild: exact source_checkout, exact-runtime-rebuild-match, five workers, 16 contributing paths, no missing/unexpected paths.
- Installed reports: 581 application resources verified per wheel/sdist/Docker, curated closure true, five first-party resources each; Docker lock_matches true, wheel/sdist false as reported (do not claim lock equality for those variants). Layer report: 10 layers, 480 JS, 25837 regular members, one bounded large member, zero hits; runtime attempts empty. OSV 234 results, not risk acceptance. This is report inspection, not a local independent build or real HAOS acceptance.

### P4-2 — evidence custody (OPEN)

The 13 maintainer-supplied Wayback/MHTML captures and recovered ZIP originals are not in the public checkout. Reviewer 2 independently corroborated Monokai footer text and download offer but could not extract the CC BY-NC-SA 1.0 NL target href; reviewer 1 could not independently verify supplied originals/ZIP bytes. Preserve existing pins and limits. Maintainer to provide restricted reviewer access to exact originals, hash manifest, capture URLs/dates and reproduction instructions; verify SHA-256 against recorded pins before reliance. Do not publish uncertain copyrighted material or private contact data. No originals were transferred or inspected here; custody remains open, not waived. Monokai license applicability remains a release gate.

### Explicit standard-theme release gates

Preserve 31 standard/15 elevated/2 excluded and all canonical dispositions. Seven standard themes require explicit substantive resolution: official TextMate chronology and authority (Dawn, Pastel on Dark, Twilight), inherited Twilight CSS (Gob), asset-specific Ambiance noise PNG rights, Chaos authority/scope, Eclipse historical CSS grant. The register above and machine-readable basis_and_gap fields retain these gates. Later license texts, repository availability and silence are not retrospective grants. Use coordinated Ace/TextMate scope review first; no additional mandatory individual outreach for these themes yet. Ambiance asset-only remediation is a separately approved fallback. No silent waiver; any remaining substantive gap requires adequate evidence or approved remediation before release.

### Other residual rights and next action

REx v5.30 output and Candillon-owned XQLint material (including embedded/minified forms) have independently corroborated public grants; Zorba Apache-2.0 and W3C 2015 existing-publication basis supported, final document-specific attribution still open. Keep XQuery/JSONiq as retain candidates; four eXide methods (checkOutdent, autoOutdent, toggleCommentLines, getNextLineIndent) need adequate grant or separately approved independent replacement. SQL Server 12-trigger A/B/C unchanged. Monokai supplement first, then coordinated Ace request and seven bounded contacts only after explicit maintainer authorization and appropriate channel verification (Palmer/Rix). No new contact, reminder, exclusion, license assignment or runtime change in reconciliation. #9/#24/#33/#34/#35/#37, P1/AT-12, real HAOS/Supervisor/Ingress upgrade/warm-cache/rollback, final artifact and license acceptance remain OPEN. PR #36/#32 Draft/HOLD. Reconciliation commit CI and review do not inherit approval automatically.

## R5.6e.3b addendum — archive replay and reconciliation CI (2026-12-01)

Exact reconciliation HEAD `cebf256fd6192204c862cf1ec7dc122616c2c825`: [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46723718942), [rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46723718763), [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46723718898) all SUCCESS (workflow metadata checked directly; this HEAD's ZIP content inspection not asserted). This supersedes pending CI for that checkpoint only. The additional supplied archive review concerns 5405dffa, not cebf256f; its pending-CI statement is historical and does not invalidate the already recorded exact 5405dffa CI.

R14 supplied independent archive replay: 19/19 received files, 18/18 prior pins, 155/155 content checks, 45/45 consistency, 253 pytest/1657 subtests with pinned archive; scoped PASS with one P4 (unpinned Creative Commons Deed) and no P1–P3. See [custody addendum](ACE_AUTHOR_ARCHIVE_RESEARCH.md#creative-commons-deed-custody-addendum-and-independent-replay-2026-12-01). Deed original and primary HTML independently hashed in this reconciliation; its pin corrects the new documentation P4. Earlier custody P4 substantially addressed for the received files by this reviewer, but Merb screenshot absent, other reviewer replay and explicit article href extraction confirmation outstanding. No blanket custody acceptance or rights clearance. Monokai remains priority release gate. All seven standard gates, existing clarification plan, canonical dispositions and HOLD unchanged. No outreach authorized or sent; no raw originals committed. New documentation commits require their own CI and scoped verification.

## R5.6e.4 — priority outreach sent (2026-12-01)

Maintainer sent both priority requests, independently checked on GitHub:
- [Monokai #2 supplement](https://github.com/Monokai/monokai/issues/2#issuecomment-7324790885): recovered original download and CC BY-NC-SA 1.0 NL footer scope, alternative permissive downstream grant and attribution. No author reply observed.
- [Ace #6038](https://github.com/ajaxorg/ace/issues/6038): open documentation request created 2026-12-01 20:52:13 UTC, documentation/needs-triage, zero comments at verification. Covers historical TextMate directory terms and official family, BSD transition, Schwartz/Jakobs, early Eclipse/TextMate, iPlastic/Gruvbox/Katzenmilch contribution scope. Cloud9 Day question limited to inherited TextMate-related CSS, not a separate grant for Cloud9's own contributions. No private CLA copies requested.

The historical proposed/not-sent sections above are superseded for these two contacts only. Seven targeted first-round contacts remain pending; conditional contacts remain deferred. No reply is not a grant. No additional outreach by this reconciliation, no disposition or distribution changes, no clearance or merge approval. Exact prior HEAD `ea226b61460ab62b9d537cb6f959b5c4293696e2` workflows [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46735235152), [rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46735234894), [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46735235101) all SUCCESS (metadata only, artifact contents not inspected). New documentation HEAD CI pending. PR #36/#32 Draft/HOLD.

## R5.6e.4 — targeted outreach checkpoint (2026-12-02)

Three additional maintainer-posted requests verified directly on GitHub:
- [idleFingers #1](https://github.com/idlefingers/idlefingers_textmate_theme/issues/1), opened 2026-12-01 20:57:10 UTC: original 2008 license, own derivative grant and attribution; open, zero comments.
- [Katzenmilch #4](https://github.com/eibbors/Bubububububad/issues/4), opened 2026-12-01 20:59:29 UTC: Eibbor's own material, Coal Graal lineage and attribution; open, zero comments.
- [iPlastic PR #2421 comment](https://github.com/ajaxorg/ace/pull/2421#issuecomment-7325612594): customized source, own adaptation and initial PNG rights (not removed ICC); no later response observed.

Five of nine planned communications (including Monokai supplement) are now sent. Fred LeBlanc: maintainer reports low GitHub activity; existing [2014 thread](https://github.com/fredleblanc/Clouds/issues/2) still contains historical Atom-port discussion only, no new request posted. Current alternative channel not verified; do not infer refusal, permission or actual unreachability. Matthew Swasey, Justin Palmer and Rob Rix remain unsent pending contact/identity verification. No conditional-round outreach. No new external request sent by this reconciliation. All rights and distribution decisions unchanged.

Prior exact HEAD `db52702fe9542708b12a460a8ae3cce88c28b08c` CI metadata: [Ace retained worker rebuild research](https://github.com/undel-gh/hass-configurator/actions/runs/46742794427) completed/success; [Offline foundation](https://github.com/undel-gh/hass-configurator/actions/runs/46742794535) completed/failure; [Ace migration rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46742794411) completed/success. Artifact contents not inspected. New documentation HEAD CI pending. PR #36/#32 Draft/HOLD.

## R5.6e.4a — remaining author contact verification (2026-12-02)

[Public-channel research](ACE_AUTHOR_CONTACT_VERIFICATION.md): Fred LeBlanc project-linked Dribbble and professional LinkedIn candidates, Matthew Swasey reciprocal GitHub/Keybase identity proof, Justin Palmer historical Caged/alternateidea.com bridge and author-published ScaleRotate contact link. Rob Rix remains a plausible historical TextMate contributor but direct rbrtrx/yeahnah.org linkage and appropriate current channel unresolved. No delivery or current account control verified; no external messages sent. Five of nine communications remain sent, four pending. Canonical dispositions, contact phases, conditional queue, notices, SBOM and runtime unchanged. CI and independent review of new HEAD pending; PR #36/#32 Draft/HOLD.

## R5.6e.4 — Slate scoped MIT grant received (2026-12-02)

[Private evidence custody and scope assessment](ACE_AUTHOR_ARCHIVE_RESEARCH.md#r56e4--slate-author-response-2026-12-02).
Wilson Miner confirms original 2005 publication had no attached license
and grants MIT permission for his original Slate material, to extent
of his rights; requested attribution Slate theme by Wilson Miner.
Supplied PDF export pinned and read author-side, not independently
authenticated mail. No raw correspondence or addresses published.
Cobalt remains elevated/retained-review-open: independent evidence
review, scoped MIT notice/attribution reconciliation, Rus contribution
and official TextMate/Ace scope remain. No whole-Cobalt license
assignment, new runtime component or risk acceptance. This existing
contact reply does not change the five-of-nine new-round outreach count.
Prior exact HEAD `53a76fe87c4b37d884e615e8e9a0f75f63b18832`: [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46745408245),
[native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46745407915),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46745407998)
all SUCCESS (metadata only, ZIP contents not inspected). New HEAD CI and
independent review pending. PR #36/#32 Draft/HOLD.

### Slate original EML evidence update (2026-12-02)

Original EML received (12579 bytes; SHA-256 and reproducible body-hash
method in [custody addendum](ACE_AUTHOR_ARCHIVE_RESEARCH.md#original-eml-custody-and-authentication-evidence-2026-12-02)).
Grant agrees with PDF; receiving Gmail headers report DKIM/SPF/DMARC/ARC
pass; local relaxed body SHA-256 matches four stored DKIM/ARC bh values.
Public DNS key lookup unavailable; RSA and full ARC validation not
independently performed. Independent reviewer replay still pending.
No raw correspondence published; existing scoped MIT grant status and
Cobalt disposition unchanged. Previous exact HEAD `4230c5b81295bb363dee8e27380081e5a1ddbf92`:
[offline](https://github.com/undel-gh/hass-configurator/actions/runs/46846233915),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46846233982),
[native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46846234912)
all SUCCESS (metadata only, artifact contents not inspected). New
documentation HEAD CI pending. PR #36/#32 Draft/HOLD.

### R5.6e.4 — Justin Palmer email sent (2026-12-02) — historical checkpoint, superseded by R5.6e.4c below

Maintainer reports sending the Vibrant Ink licensing clarification email to Justin Palmer. Public contact lead: [ScaleRotate About](https://www.scalerotate.com/about); identity/channel research in [ACE_AUTHOR_CONTACT_VERIFICATION.md](ACE_AUTHOR_CONTACT_VERIFICATION.md). At this historical checkpoint the sent message and delivery had not been independently inspected; the response is now recorded below in R5.6e.4c. This superseded Palmer's prior unsent status. Six of nine planned communications now sent (five publicly verified postings and one maintainer-reported email); Fred LeBlanc, Matthew Swasey and Rob Rix remain pending. No license grant or canonical disposition changes. No private addresses or correspondence published. Regression test updated to preserve the distinction between public postings and maintainer-reported email. Prior exact HEAD `817f2923224a3914c75e2a076614dd68bb96f354`: [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46847913532), [rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46847913270), [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46847913502) all SUCCESS (metadata only, artifacts not inspected). New HEAD CI pending. PR #36/#32 Draft/HOLD.

### R5.6e.4 — Clouds follow-up posted (2026-12-02)

[Public follow-up](https://github.com/fredleblanc/Clouds/issues/2#issuecomment-7341048680) verified directly: asks for both Clouds and Clouds Midnight original material, compatible permissive terms, modifications, commercial redistribution, derivative CSS and attribution. No subsequent author reply observed; historical 2014 Atom-port consent scope unchanged. Supersedes Fred's unsent/alternative-channel-pending status; no duplicate alternative-channel outreach by default. Seven of nine planned communications now sent (six verified public postings and one maintainer-reported email). Matthew Swasey and Rob Rix remain pending. No new grant, canonical disposition, runtime, NOTICE or SBOM changes. Checkpoint test updated alongside the registry. Prior exact HEAD `28b26dbc2e7092882c23addf11a57ceb3b0cb957`: [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46850118820), [rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46850118994), [native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46850118831) all SUCCESS (metadata only; artifact contents not inspected). New HEAD CI and accumulated independent review pending. PR #36/#32 Draft/HOLD.

## R5.6e.4b — Slate MIT attribution integration (2026-12-02)

[Scoped integration and evidence](ACE_AUTHOR_ARCHIVE_RESEARCH.md#r56e4b--slate-mit-attribution-integration-2026-12-02): new partial MIT source-family record ace-theme-slate-original, Cobalt-only exact selector/color markers, holder-specific NOTICE credit and existing pinned full SPDX MIT template. No added runtime resource, version/PURL or vulnerability query; expected 53 embedded records / 77 embedded notices / 59 SBOM components, pending exact-HEAD artifact inspection. Cobalt retains elevated/retained-review-open; only additional_components mapping changed. Slate contact attribution-integrated-review-pending, Rus/official TextMate/Ace scope and independent evidence/attribution review remain open. No new outreach or release clearance. Under maintainer's cumulative review policy, accumulate further attribution increments for Round 15 rather than require independent review of every grant; CI still required per increment. PR #36/#32 Draft/HOLD.

## R5.6e.4c — Vibrant Ink MIT attribution integration (2026-12-03)

Supersedes earlier Palmer no-response/no-grant checkpoints. Both
supplied independent reviews of fd837e79b2546e1b779bed57d8ed143dcdabbc2b
identify the missing integration (reviewer 1 P2 / REQUEST CHANGES;
reviewer 2 P3 / scoped APPROVE). Treat as P2 corrective work.
Direct private author response 2026-12-02 confirms MIT for original
Vibrant Ink material. [Custody and authentication](ACE_AUTHOR_ARCHIVE_RESEARCH.md)
records the EML hash, local four-body-hash match, receiving-server
results and reviewer 2's reported independent RSA verification;
no PDF supplied for this particular grant. [Retained lineage](ACE_VIBRANT_INK_RESEARCH.md)
maps the recovered original exact first Ace input and seven CSS
roles to partial MIT record ace-theme-vibrant-ink-original. Holder-specific
credit and full existing pinned MIT template in NOTICE. No historical
license document, invented copyright year, version, PURL or OSV
identity; no claim to Prototype/Script.aculo.us, Schwartz port/
relicensing, later Ace changes, wrapper or graphics.
Vibrant Ink remains retained/elevated/retained-review-open.
Move its action group from new-clarification-candidate to
existing-clarification; 4 existing / 8 candidate, still 48 rows.
Contact phase retains original proposed-round-1 queue; status
attribution-integrated-review-pending. Seven of nine communications
sent, six public postings and one private reply; Swasey and Rix
remain pending, Fred follow-up sent without new reply. No new
outreach. Independent integration review pending; no blanket
clearance. Expected 67 embedded records, 89 notices, 64 SBOM
components, 472 Ace / 492 vendor. All prior exact HEAD CI 9/9
success; new corrective HEAD CI pending. No runtime changes.
PR #36/#32 Draft/HOLD.

## R5.6e.2b.3 — iPlastic public author clarification (2026-12-06)

R5.6e.2b.3: mortalis13 public reply 2026-12-06 gives consent to use/include his contribution, qualified Colorsublime and PNG recollections, not explicit confirmation of all BSD-3-Clause terms or third-party rights. Colorsublime 2013/2015 catalog theme is byte-identical to historical TextMate/Ace and Sublime legacy input; 2015 pre-import BSD-4-Clause-like advertising text and November MIT transition are catalog provenance only, holder authority unresolved. Original fold-widget already in parent Ace editor CSS, initial indent already in parent Monokai CSS (replaced before merge); normal indent personal creation uncertain, 2022 active indent separate shared Ace contribution. Existing ICC-only overlay and elevated retained-review-open preserved; no new license assignment, component, notice bytes, outreach or runtime change. [Public reply](https://github.com/ajaxorg/ace/pull/2421#issuecomment-7458066447). [Detailed research](ACE_IPLASTIC_ICC_RESEARCH.md#r56e2b3--author-clarification-and-historical-colorsublime-lineage-2026-12-06). Supersedes earlier no-reply checkpoint. Move iPlastic to existing-clarification (5 existing / 7 new candidate, 48 rows); elevated/retained-review-open unchanged. No additional outreach. Seven of nine communications sent; Swasey/Rix pending. Own use consent not express confirmation of every requested BSD term or original author grant; no scoped library record introduced. Actual baseline source artifact inspected for three PNGs; two exact earlier Ace graphics witnesses, one normal-indent candidate and separate 2022 active guide. New CI and independent review pending; no merge/release approval.

## R5.9a.5.2 — Dracula linked inherited rights disposition

[Detailed assessment](ACE_DRACULA_INHERITED_RIGHTS.md). Current canonical totals 30 standard / 16 elevated / 2 excluded, and 30 standard-retain-review / 2 priority-license-scope; earlier historical snapshots and outreach counts remain historical. Dracula elevated and linked to existing Monokai release question, not an assertion that the already-posted request expressly covers Dracula. No new contact authorization; no license, runtime, exclusion or additional component change. Conditional recommendation: if compatible authority or proportionate independent review cannot resolve retained expression, prefer separately approved optional Dracula exclusion rather than piecemeal recolor. Tomorrow Night remains primary D5 research candidate. PR #36/#32 Draft/HOLD.

## R5.6c.4 — Smeagol response and early Gollum MIT scope

[Primary-source assessment](ACE_THEME_LINEAGE_RESEARCH.md#r56c4--smeagol-maintainer-clarification-and-historical-gollum-mit-attribution-reconciliation). Legacy GitHub moves elevated -> standard-retain-review; 31 standard / 15 elevated / 2 excluded, action groups 31 standard / 2 priority-license-scope / 2 core-linked / 4 existing-clarification / 7 new candidates / 2 excluded. Both existing contacts remain in the register; no repeat outreach. Gollum MIT is primary scoped attribution; Smeagol BSD records remain partial conservative historical attribution pending independent review; exact earlier MIT LICENSE unchanged. Dracula remains elevated; D5 decision open. No new license assignment or clearance, no runtime, profile or distribution change.

## R5.9a.5.4 — Combined dark-theme implementation

Monokai and Dracula are excluded-reassessment-open, no active payload locations. The 19 contact rows and historical scoped Dracula MIT evidence survive in the prior tree and exclusion record; neither is an active component. Tomorrow Night remains review-open and is the retained dark default. Current canonical groups: 31 standard, 2 core-linked, 4 existing clarification, 7 new clarification candidate, 4 excluded; the prior priority-license-scope group is superseded by D5. [Implementation record](ACE_COMBINED_DARK_THEME_IMPLEMENTATION.md).

## R5.9b.4 — recovered official SVN-root grant (2026-12-22)

[Reassessment and reproducible Git object proof](ACE_TEXTMATE_SVN_AUTHORITY_REASSESSMENT.md):
r1279 dated root permission (2005-07-01) predates the selected official
theme contributions; r1608 spelling correction, existing Ace notice
equivalent after scope wording/LF. Eight full Themes trees match between
the complete SVN mirror and official subtree import; 20 commits/32 tree
objects rebuilt, 15 file witnesses, five exact Ace imports. Persson's
preexisting Settings file is identical at the root-license addition; his
own later edit is under the dated permission. The historical missing-date
gate is now addressed by affirmative primary-source evidence, not a
later blanket grant. Original-source scope and still-distinct Ace
CSS/graphics/third-party contribution authority require cumulative
review. Retained statuses and contact decisions unchanged. No new
mandatory author outreach solely for date; Ace #6038 remains open.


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
