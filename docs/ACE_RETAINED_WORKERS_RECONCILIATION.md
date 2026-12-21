# R5.8a — Retained workers reconciliation

**Reconciled mapping / review-open / HOLD.** Baseline 3f64df8258097eb33ccd4e5fb000877244e8e2f7.
Last independently reviewed checkpoint 11c2bbb4920b91a0cf23628c76a028684c23261e.
Scope six actually shipped workers; no new legal assignment, runtime change,
new exclusion, outreach or release clearance. See [machine register](ace-retained-workers-reconciliation.json)
and [historical evidence](ACE_WORKER_ATTRIBUTION.md).

## Exact baseline and artifact custody

Rehearsal 47681006350 and native/rebuild 47681006434 succeeded.
Offline 47681006356 Routing/inventory job 146181788897 failed at
embedded_upstream_evidence with HTTP 429; failed-job retry 146183370230
failed identically. Not a license mismatch or clean gate; no retry policy
or evidence check weakened. Three other offline jobs succeeded.
Authenticated downloaded actual ZIPs, CRC and published SHA-256 match:

| Artifact | Bytes | Members | SHA-256 |
|---|---:|---:|---|
| rebuild [16000863041](https://github.com/undel-gh/hass-configurator/actions/runs/47681006434/artifacts/16000863041) | 17651 | 1 | d0310fffcc6120ed7613f1bc292cdebb1fec43123f11baf81e127cc24dd1bdb8 |
| native [16000539940](https://github.com/undel-gh/hass-configurator/actions/runs/47681006434/artifacts/16000539940) | 344357 | 7 | 89246d1a8a7baa6d74960ca95fd54ac8adf66e6882cc4cb5e4a34d78af04224e |
| partial_source [16001175696](https://github.com/undel-gh/hass-configurator/actions/runs/47681006356/artifacts/16001175696) | 79894 | 5 | 105ed3e6d0979fe4a82b5a55272bd978bfae5262111685a8fefa9c00ddb7e42c |
| prior_full_source [15859954302](https://github.com/undel-gh/hass-configurator/actions/runs/47375309711/artifacts/15859954302) | 218618 | 9 | de1964f5092d08cbeeceaa5d7be86cbe2b0ad3d7fc7fd8d9d73fdce07381caed |

Both new research reports identify exact baseline source_checkout.
Native status native-source-mapped-payload-review-open; also confirms
iPlastic catalog, three PNG hashes and existing overlay exact replay.
Rebuild status exact-runtime-rebuild-match. Partial source contains five
members including source.cdx.json (90 components, all 16 worker-related
npm components present with version/PURL). It lacks embedded-upstream
and worker attribution reports; do NOT assert current full upstream
verification, OSV completion or installed acceptance. Prior full source
at 11c2bbb4 contains nine members, six worker mappings, 16 scoped
candidate OSV results (zero matched at that historical scan), 95
embedded records / 107 notices / 62 relationships. Prior marker report
has 472 retained family and five excluded worker names. Compared both
nontruncated Git trees: all 6 worker and 21 associated embedded notice
blobs unchanged, 27/27. Current exact source SHA pins match rebuild
and native reports; no inheritance of previous CI approval.

## Worker matrix

| Worker | Evidence | Records | Minified bytes | Input occurrences / archive-verified |
|---|---|---:|---:|---:|
| worker-base.js | native-source-ast-and-published-minified | 1 | — | — |
| worker-css.js | exact-replacement-minified-rebuild | 6 | 196661 | 37 / 30 |
| worker-html.js | exact-replacement-minified-rebuild | 3 | 65665 | 57 / 54 |
| worker-javascript.js | exact-replacement-minified-rebuild | 7 | 411448 | 29 / 22 |
| worker-json.js | exact-replacement-minified-rebuild | 8 | 123527 | 30 / 24 |
| worker-yaml.js | exact-replacement-minified-rebuild | 3 | 121625 | 78 / 75 |

Six retained, five excluded (coffee, lua, php, xml, xquery).
Five linter workers match 918926 minified bytes exactly, each unminified
published hash has exact 216 CRLF-to-LF relation to rebuilt hash.
Native base uses independent parent Ace 1.45.2 exact archive and
bootstrap prefix, exact nine-module closure, nine AST relations
after pinned TypeScript 5.9.2 transform. No raw native minified
rebuild claimed. No additional npm version/PURL for native review.

| Record | Version | License expression | Worker scope |
|---|---|---|---|
| ace-legacy-linters | 1.0.2 | MIT | worker-javascript.js, worker-yaml.js, worker-css.js, worker-html.js, worker-json.js |
| @babel/parser | 7.29.2 | MIT | worker-javascript.js |
| yaml | 2.8.3 | ISC | worker-yaml.js |
| esrecurse | 4.3.0 | BSD-2-Clause | worker-javascript.js |
| @vscode/l10n | 0.0.18 | MIT | worker-css.js, worker-json.js |
| ace-code | 1.43.6 | BSD-3-Clause | worker-javascript.js, worker-yaml.js, worker-html.js, worker-css.js, worker-json.js |
| eslint-scope | 9.1.2 | BSD-2-Clause | worker-javascript.js |
| estraverse | 5.3.0 | BSD-2-Clause AND MIT | worker-javascript.js |
| globals | 14.0.0 | MIT | worker-javascript.js |
| htmlhint | 1.9.2 | MIT | worker-html.js |
| jsonc-parser | 3.3.1 | MIT | worker-json.js |
| vscode-css-languageservice | 6.3.10 | MIT | worker-css.js |
| vscode-json-languageservice | 5.7.2 | MIT AND BSD-2-Clause | worker-json.js |
| vscode-languageserver-textdocument | 1.0.12 | MIT | worker-css.js, worker-json.js |
| vscode-languageserver-types | 3.17.5 | MIT | worker-css.js, worker-json.js |
| vscode-uri | 3.1.0 | MIT | worker-json.js |
| Native Ace 1.45.2 base worker source mapping | — | BSD-3-Clause | worker-base.js |

16 identified npm records = ace-legacy-linters 1.0.2 + 15 dependency
versions. Sixteen contributing lock paths, estraverse twice, same
archive/version; 31 total materialized paths, 15 build-only/alias.
231 input occurrences, 205 archive verified, 26 workspace source
occurrences (16 distinct workspace metafile paths); no unmapped or
unverified dependency inputs. Extra bootstrap and CSS generator
inputs reported separately; do not confuse them with metafile count.
Build-only means no reported contribution in these five outputs,
not universal absence from every payload. 21 associated embedded
notices, 28 unique record-worker pairs. Native parent BSD is
separate from ace-code 1.43.6 in replacement workers. npm yaml
2.8.3 is separate from standalone js-yaml 4.3.2.
All 16 npm records in main scan_queries, native review excluded.
Prior full report linter archive SHA-256 3b816b72064cbe56412885b2a22703ac2dbdc13784ece24bed46b5ee9c0a435f,
LICENSE CRLF->LF exact (21 CRLF), not arbitrary normalization.
esrecurse and l10n root notice absences handled by pinned source
header/tagged full MIT notice. Estraverse source header and historical
libc++ dual MIT/UIUC LICENSE and CREDITS preserved (MIT elected for
mapped algorithm, not exact libc++ package). JSON language service
notice includes BSD-2-Clause glob-to-regexp; Microsoft two third-party
notices preserved, generic LGPL clause not an identified LGPL component.
No additional legal clearance or notice bytes changed.

## Newly isolated residual leads

The reproducible dependency graph does NOT exhaust authorship of
workspace sources. The rebuild report confirms the source-member
hashes listed in the matrix and their actual contributing workers.

* **R5.8a.1 — ESLint rule adaptation provenance.** At linter source
  e0d223c5, local no-unused-vars.js (524c92a8) and ast-utils.js
  (9e99ddb7) share 19 and five named function declarations respectively
  with [ESLint historical v9.39.1](https://github.com/eslint/eslint/tree/e2772811a8595d161870835ff04822b25a2cdf45).
  Local no-unused-vars explicitly references eslint issue 14324.
  Local import first appears 2026-04-03 in 2d353eb49b29d9258067d37fa8c42470882ff579;
  follow-up 5d33cc8ede9062aa3f77f7647a6463e1ce82b0e6 adds no-undef.
  Upstream comparison LICENSE is MIT OpenJS Foundation and contributors,
  blob b607bb36e96c33fd8ef50897db0336c585b6137a. A function-name
  overlap is not proof of exact conversion input, copyrightability,
  source-expression correspondence or notice scope. Recover exact
  historical input, compare retained expressions, identify applicable
  scoped license/notice without pretending ESLint itself is installed.
  eslint-scope identity is separate. No new assignment now.
* **R5.8a.2 — Workspace document/bootstrap/data lineage.** Local
  vscode-text-document-min.ts introduced in f1ecfc02f1dc42751e315e29ef3f15c1960570a8
  (2026-03-23); MinTextDocument names and shape are source leads for
  VS Code ancestry, not completed comparison. Attempted upstream
  textdocument/1.0.12 tag returned 404; recover original source using
  exact npm member and correct historical Git revision. MinDocument
  imports Ace and references historical gist; mirror source also
  requires source-level boundary assessment. Include generated CSS
  data from exact webCustomData member, source/data license scope,
  HTMLHint source-level nested terms, and native bootstrap lineage.
  Existing exact packages and notices are not automatically proof
  of every workspace source's authority.

## Exclusion and scope gates

Excluded filenames absent from exact tree/manifest; existing runtime
profile, archive/layer/negative-loader tests not changed. Historical
XML worker lodash 4.17.21/Chevrotain 7.1.1 records are not resurrected.
Physical container exclusion is not proof of all possible fragments
absent from every other payload; whole-runtime attribution and any
remaining Lodash disposition remain R5.8b gates. No build-only
package or hypothetical source version added to source SBOM or OSV.
The new reconciliation checks live manifest, file/notice bytes,
exact record locations and main SBOM/OSV identities, and consumes
fresh rebuild and native reports in their research jobs. Source
report and installed/layer/real HAOS acceptance remain separate.
All six clearance not-granted, all worker_review statuses
component-mapping (not clearance). New CI pending; full local
suite not run. Recommend address the two scoped source leads before
R5.8b final reconciliation; no independent review requested yet.
PR #36 and parent #32 remain Draft/HOLD.

## R5.8a.1 — scoped ESLint rule source-family attribution

[Research](ACE_ESLINT_RULE_RESEARCH.md): 15 functions and three constants positively mapped, MIT historical full notice integrated; 16 identified npm records unchanged, one new partial non-package record, one native review, 22 notices and 29 record-worker pairs. Residual no-undef, exact revision and unmapped expression remain open. Prior baseline counts above historical; current matrix updated. No runtime or OSV identity change. New CI pending.

## R5.8a.2 — workspace source and generated data

[Research](ACE_WORKER_WORKSPACE_LINEAGE.md): four partial source-family records, 22 worker records, 23 notices, 38 record-worker pairs. Reuse three historical exact notices; one new Microsoft web-data MIT notice. Exact source/projection relations, no new package identity or whole-worker clearance. R5.8a.1 full CI and actual ZIP verified; new CI pending. Remaining nested data, HTMLHint and whole-runtime review open.

## R5.8a.3.1 — exact nested CSS data replay

[Research](ACE_WORKER_NESTED_DATA_RESEARCH.md): exact lock-integrity MDN and BCD archives and shared CC0 text, complete 888/25 field replay, 34 BCD overrides. Two scoped partial records; 24 worker records, 24 distinct notices, 40 record-worker pairs, 7 scoped records and 97 expected SBOM components. The 16 identified npm records remain unchanged. No runtime or whole-worker clearance. HTMLHint original authority remains elevated review-open. Independent review and new exact-HEAD CI pending.


## R5.9a.5.4 — Inventory projection only

No worker bytes, worker attribution or package identities changed. The unrelated Dracula theme exclusion reduces current source BOM projection to 98 components, 104 embedded records and 114 embedded notices.
