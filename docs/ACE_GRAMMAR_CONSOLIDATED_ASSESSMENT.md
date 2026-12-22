# Consolidated imported grammar attribution assessment — R5.7d.6f

**Review open / Draft HOLD / license clearance NOT GRANTED.** Baseline
`b1c0290cba6708fe520ef0ffaf96d9191cda302c`. This is a bounded assessment of 37 explicit generator-marker
families, not an exhaustive audit of every Ace import, nested payload or
legal conclusion. The [research register](ace-imported-grammar-families.json)
is canonical for historical pins and detailed rights evidence; the
[consolidated machine register](ace-grammar-consolidated-assessment.json)
maps those families to current embedded records and proposes follow-up.
No change to runtime or legal disposition, no new grant, no author outreach,
no authorized exclusion and no merge or release authorization.

## Verified baseline

All three exact-HEAD workflows succeeded: offline 47373814481, rehearsal
47373814618, native 47373814710. Downloaded source ZIP 15860109894
(218617 bytes, nine CRC-clean members, SHA-256
`8e7390e8877d5ee0dc53b8a436ee2bc957230def7b7c596df80823480171b038`);
native ZIP 15860247446 (341993 bytes, seven CRC-clean members, SHA-256
`6f0fb3d3c7f2b127f14071f90553bacd4715e44411c281db4e638275596e423e`).
Actual imported-grammars.json source_checkout equals baseline, 316 pin
occurrences; all four residual disposition checks passed. Actual source
SBOM: 90 components, 26 grammar source-family components with correct
license expressions and no version/PURL. Embedded upstream evidence:
95 records and 107 notices verified. No claim that these counts constitute
license clearance.

## Census and accounting

- 37 families, 33 with primary historical grammar witness (not necessarily exact input), 11 direct and 26 local leads.
- 40 distinct carriers / 41 module-carrier occurrences (Vue carries Jade and TypeScript).
- 24 scoped families / 26 partial records (Rust and Vala each have two).
- Record licenses: 10 MIT, 10 LicenseRef-TextMate-Bundle, 3 Apache-2.0, 2 BSD-3-Clause, 1 BSD-2-Clause-Views. These count records, not whole modes.
- 13 without scoped attribution; all 13 in the two explicit residual review records.
- 21 explicit residual families = 13 without scoped + 8 with scoped. Remaining 16 have scoped attribution but **still review-open**, not cleared.
- 95 embedded records / 107 notices / 90 BOM components total; no inventory or notice change in this increment.

## Complete family matrix

The license column is limited to the referenced partial records, not
a whole-mode license. A dash means no scoped grammar record, not a
finding that no license applies. R denotes membership in one of the
two explicit residual review groups; every row remains review-open.

| Family | Scoped record license(s) | R | Remaining scope / next route |
|---|---|---|---|
| abc | — | Yes | Original Hawkridge grant; Weichel contribution/CLA scope; later Atom MIT template does not cure original rights. author-clarification. |
| actionscript | LicenseRef-TextMate-Bundle | — | Exact input revision and earlier contributor authority; bounded official grant with exceptions. review-scoped. |
| alda | MIT | Yes | Atom MIT mapped only; intermediate VS Code deltas and MPL source-form obligations if covered material remains. nested-rights. |
| apache_conf | BSD-2-Clause-Views | — | Direct source/license and mapped material; exact complete conversion/other contributions not cleared. review-scoped. |
| assembly_x86 | BSD-3-Clause | — | Historical BSD grant; exact input and other contributions open. review-scoped. |
| autohotkey | — | Yes | GeSHi vocabulary deterministically removed; independent AHK input/grant remains unresolved. remediated-vocabulary-residual. |
| batchfile | — | Yes | Historical mirrors and ebundles lead, original installed Sublime input and grant not established. source-acquisition. |
| clue | MIT | — | Bounded MIT source; exact conversion and other contributions open. review-scoped. |
| dart | BSD-3-Clause | — | Historical BSD scope; separate Javadoc/DocCommentHighlightRules lineage and converter review. review-scoped. |
| elixir | Apache-2.0 | — | Historical Apache declaration and full text; exact import and modified-file notice duties need review. review-scoped. |
| erlang | LicenseRef-TextMate-Bundle | — | Exact official grant excerpt; input revision and earlier contributor authority open. review-scoped. |
| forth | LicenseRef-TextMate-Bundle | Yes | Original 2008 two ordered groups attributed; 2012-only and unmapped material remain. nested-rights. |
| haskell | LicenseRef-TextMate-Bundle | — | Exact official grant excerpt; input revision and earlier contributor authority open. review-scoped. |
| hjson | MIT | — | Historical MIT scope; exact conversion and other contributions open. review-scoped. |
| ini | LicenseRef-TextMate-Bundle | — | Exact official grant excerpt; input revision and earlier contributor authority open. review-scoped. |
| io | LicenseRef-TextMate-Bundle | — | Exact official grant excerpt; input revision and earlier contributor authority open. review-scoped. |
| jade | — | Yes | External original contributions; generated BSD header and Ace transition do not establish grant. author-clarification. |
| jssm | MIT | — | Historical MIT scope; exact conversion and other contributions open. review-scoped. |
| julia | MIT | — | Historical MIT scope; precise import revision and other contributions open. review-scoped. |
| logiql | — | Yes | Original LogicBlox bundle and grant not recovered; later Atom MIT manifest insufficient. source-acquisition. |
| mel | LicenseRef-TextMate-Bundle | Yes | Two original long TextMate rules attributed; intermediate hoolymama/MayaSublime changes open. nested-rights. |
| mips | — | Yes | Multiple historical contributors, no express original grant; separate Ace C/C++ reuse. author-clarification. |
| nasal | MIT | — | Immutable input URL and MIT; scope grammar only, other contributions open. review-scoped. |
| pig | MIT | Yes | Upstream Tommy Chheng MIT scope; Chris Longo intermediate and expansions unresolved. nested-rights. |
| plsql | — | Yes | Ace SQL derivation and PR grant; Oracle/TechOnTheNet vocabulary selection, contract/database rights open. vocabulary-rights. |
| prisma | Apache-2.0 | — | Historical Apache grant; original convert.json unavailable, section 4(b) modified-file notices open. review-scoped. |
| prolog | — | Yes | Roller source unavailable; official TextMate grant not authority for distinctive SWI fields. source-acquisition. |
| rust | MIT; MIT | Yes | Vim 30/42 and Patterson adaptation only; Ellis/JS inherited and unmapped material open. nested-rights. |
| scrypt | — | Yes | Original submitted grammar removed before squash; simpler rewrite and Ace Java reuse, external authority unresolved. author-clarification. |
| smarty | LicenseRef-TextMate-Bundle | Yes | Original 21/6/17 groups scoped; four and two independent Sublime additions excluded from grant scope, not removed. nested-rights. |
| smithy | Apache-2.0 | — | Historical Apache LICENSE/NOTICE; grammar only, not extension; modified-file duties review. review-scoped. |
| soy_template | — | Yes | Original Robin/anvie, Slatkin and Molendyke rewrite grants unresolved; downstream Apache not curative. author-clarification. |
| sparql | — | Yes | Coates grammar in licensed tree; short Apache notice names Typesafe, original holder authority unresolved. author-clarification. |
| turtle | — | Yes | Same original file before/after short Apache notice; Typesafe authority and notice provenance open. author-clarification. |
| typescript | — | Yes | Exact 2012 Microsoft sample; no specific distribution license, conditional MS-LPL lead only. source-acquisition. |
| vala | LicenseRef-TextMate-Bundle; MIT | Yes | Three Java and three Butcher adaptation witnesses scoped; Lucraft and unmapped/later rights open. nested-rights. |
| vbscript | LicenseRef-TextMate-Bundle | Yes | Four ASP groups scoped; inherited PHP numeric/variable rules, REM adaptation and unmapped material open. nested-rights. |

## Batch clarification plan — proposals only

Do not send requests before maintainer decision and independent review.
Verify current contact route, avoid duplicate requests and distinguish a
request for historical source from permission. A reply is evidence, not
an automatic clearance of third-party inputs. Ask for exact historical
file/revision, applicable grant, contributor authority and any exceptions
or inherited material; where needed request permission for modification,
redistribution and commercial use in generated/minified offline copies.

| Family | Proposed contact / acquisition route | If unresolved |
|---|---|---|
| abc | Jim Hawkridge; Bernhard Weichel / Ace CLA custodian | Low-priority mode: approved verified replacement or exclusion if unresolved. |
| alda | Jake Russo / abhi18av and relevant intermediate contributor | Map deltas; fulfill applicable source-form duties or approved removal. |
| autohotkey | SublimeAutoHotkey historical contributors; Ace importer | Keep approved overlay and negative gates; consider approved mode replacement/exclusion. |
| batchfile | Sublime Text Packages / ebundles lineage; Ace PR #1355 contributor | Recover exact input; approved replacement/exclusion if unavailable. |
| forth | Charles Turner / vze26m98 | Map later deltas or obtain specific grant; approved remediation if unresolved. |
| jade | Luke Gallagher; Micheil Smith; historical Jade bundle contributors; Garen Torikian / Ace | Prefer verified scope or replacement; Vue carrier dependency must be preserved. |
| logiql | Angie Merryweather; nightwing; original holder when identified | Approved verified replacement/exclusion if unresolved. |
| mel | hoolymama; Justin Israel; original bundle contributors as needed | Map intermediate deltas or approved remediation. |
| mips | Manuel Hoffmann; Jan Kasiak; Andrew Meyer | Approved verified replacement/exclusion if unresolved. |
| pig | Chris Longo; Tommy Chheng if specific gap remains | Recover intermediate and map additions; approved remediation if unresolved. |
| plsql | Ace PR #5037 contributor for acquisition; document publishers if needed | Assess functional/mechanical list and applicable terms; independently specified vocabulary replacement only with approval. |
| prolog | Stephen Roller; Matthew Schinckel | Approved verified replacement/exclusion if unresolved. |
| rust | Daniel Patterson; Tom Ellis; relevant Vim/JS contributors if specific gap remains | Trace residual changes, preserve mixed ancestry; approved remediation if unresolved. |
| scrypt | Ace PR #4563 contributor | Confirm rewrite/input scope; approved replacement/exclusion if unresolved. |
| smarty | amitsnyderman / historical Sublime contributors | Clarify additions or approve scoped remediation. |
| soy_template | Robin/anvie; Brett Slatkin; Kris Molendyke | Approved verified replacement/exclusion; shared HTML/XML separate. |
| sparql | Andrew Coates / abcoates; Typesafe rights successor if applicable | Joint with Turtle; verify holder/notice before scoped integration. |
| turtle | Andrew Coates / abcoates; Typesafe rights successor if applicable | Joint with SPARQL; verify holder/notice before scoped integration. |
| typescript | Microsoft Open Technologies rights successor / Olivier Bloch; Garen Torikian / Ace | High functional priority; recover sample terms or approve verified substitute; TSX/Vue shared dependencies. |
| vala | Daniel Lucraft; Matt Butcher and relevant later contributors if specific gap remains | Keep distinct snippet scope; trace residual deltas before any approved remediation. |
| vbscript | Historical PHP/ASP contributors; basiphobe / Sublime adapter contributors | Trace nested authority; approve scoped remediation if unresolved. |

SPARQL/Turtle should be one joint request. For TypeScript, distinguish
2012 sample terms from later compiler licensing; do not casually remove
TypeScript/TSX/Vue support. Jade also appears in Vue. For PLSQL, first
establish actual vocabulary acquisition and expression/selection rights
rather than seeking a blanket Oracle database license. AutoHotkey's
removed GeSHi vocabulary is historical only; no GPL assignment to
remaining mode. Confirm MPL-covered deltas in Alda before deciding
source-form compliance or remediation. For the other 16 scoped-only
families, targeted outreach is conditional on a specific residual
finding; no blanket author-contact requirement or risk acceptance.

## Review and remediation gates

1. Reviewer 1: independently trace historical evidence, grant chronology,
   contributor authority, retained mappings, exception scope and all
   residual dispositions. Distinguish exact from normalized/transformed
   fields; literal matches do not establish authorship or copyrightability.
2. Reviewer 2: independently reconcile all 37 rows, 26 partial records,
   actual NOTICE/notice bytes, inventory, BOM and OSV exclusions; verify
   no duplicate identity or inferred whole-mode clearance. Check Apache
   section 4 modified-file/NOTICE handling and Alda MPL conditional scope.
3. Both: inspect exact-HEAD CI and actual source/native artifacts; review
   source/carrier limits, shared Vue/TSX/HTML modules, snippet boundaries,
   prior AutoIt overlay and negative artifact/layer gates.
4. Any proposed exclusion/replacement requires explicit maintainer
   approval, dependency and modelist analysis, curated-profile and
   manifest updates, tokenizer/offline behavior, installed wheel/sdist
   and Docker layers, negative loads and no residual bytes. Do not remove
   a carrier solely because one nested module is unresolved.
5. Keep PR #36 and parent #32 Draft/HOLD. Remaining theme, workers,
   full NOTICE/inventory/SBOM reconciliation, YAML acceptance, installed
   artifacts and real HAOS warm-cache/upgrade/rollback gates are outside
   this consolidation. No new independent review request in this commit.

Local full suite not run (GitHub DNS unavailable). New exact-HEAD CI and
actual artifacts pending. This assessment is ready for independent
review only after technical verification; it is not release clearance.

R5.8a.1 live cross-check update: global embedded records/notices/BOM count fields in the machine grammar matrix advance to 96/108/91 (expected new CI), due solely to a non-grammar ESLint worker source-family record. Original baseline artifacts and all 37 grammar-family rows, 26 scoped grammar records and clearance dispositions unchanged.

R5.8a.2 live cross-check update: expected global 100 embedded records / 109 notices / 95 BOM components solely due to four non-grammar workspace source-family records and one new notice. All 37 grammar-family rows and 26 scoped grammar records unchanged; historical baseline artifacts unchanged.

R5.8a.3.1 live cross-check update: global 102 embedded records / 110 notices / 97 BOM components after two non-grammar MDN/BCD source-family CC0 records and one shared notice. Offline foundation #536 reported the stale global counts as its only Python test failure; the existing strict live inventory assertion is preserved. All 37 grammar-family rows, 26 scoped grammar records, historical baseline artifacts and clearance dispositions unchanged. New exact-HEAD CI pending.

R5.8a.3.4 live cross-check: Offline foundation #542 failed the stale global census (102/110/97 vs 105/113/99). Updated expected global census to 105 embedded records / 115 notices / 99 BOM components after two historical parser notices (no new library identity). Strict assertion unchanged; all grammar rows, scoped grammar records and historical artifact pins unchanged. New exact-HEAD CI pending.


## R5.9a.5.4 — Inventory projection only

The imported grammar scope is unchanged. Removal of the unrelated Dracula active component reduces the live counts to 104 embedded records, 114 notices and 98 source BOM components; historical artifacts and grammar mappings unchanged.

## R5.9b.2 — shared Vue residual-scope update

[Research evidence](ACE_SHARED_VUE_GRAMMAR_RIGHTS.md) expands Jade / TypeScript only: live historical pin occurrences 338 (formerly 316), Jade 43, TypeScript 19. Exact module and tokenizer evidence constrains any future remediation across mode-jade.js, mode-typescript.js, mode-tsx.js and mode-vue.js. Earlier baseline counts above remain historical. Both rows remain review-open with unresolved original authority; later Microsoft grammar grants are distinct comparative inputs, not assigned to the 2012 sample. All active scoped records, component identities, counts and proposed approval boundaries unchanged.
