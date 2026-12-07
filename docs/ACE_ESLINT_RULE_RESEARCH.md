# R5.8a.1 — ESLint rule adaptation provenance and scoped attribution

**Scoped MIT attribution / review-open / HOLD.** Exact baseline 7a2bfe231cee9f3f2c5152994b138de10bbdd1ff.
Last independently reviewed checkpoint 11c2bbb4920b91a0cf23628c76a028684c23261e.
No runtime/lock/worker changes, exclusions, outreach or license clearance.

## Baseline verification

R5.8a research/rehearsal workflows 47682236616 and 47682236599 succeeded.
Offline 47682236676 routing/inventory job 146185723044 failed at immutable
evidence retrieval HTTP 429; this remains a full CI blocker. Actual
[rebuild ZIP 16001477064](https://github.com/undel-gh/hass-configurator/actions/runs/47682236616/artifacts/16001477064)
17647 bytes, SHA-256 9766a770dabb432510557a2388f4731e837ee25d4afdab76b6e4d71b7dc8ca24,
one CRC-clean member; [native ZIP 16000404730](https://github.com/undel-gh/hass-configurator/actions/runs/47682236616/artifacts/16000404730)
344355 bytes, SHA-256 0044be806aa44f5c1b68c610d0d9039dcdc18d263b3261fa2f83b820109f39a5,
seven CRC-clean members. Both metadata SHA and source_checkout match.
JavaScript minified 411448 bytes, exact rebuilt/published/retained SHA
d14cd1905179ab98dcc37e47023352421617f10a081899c29f17fb1e3fc53535. Rebuild report directly lists no-unused-vars.js
9712 bytesInOutput, ast-utils.js 1256, no-undef.js 502, scopes-analyzer.ts
5174. These are esbuild contributing input counters, not exact final
minified bytes or protected-expression fractions. No ESLint npm package
in rebuilt dependency paths.

## Historical source authority

[ESLint v9.39.1 snapshot](https://github.com/eslint/eslint/tree/e2772811a8595d161870835ff04822b25a2cdf45),
2025-11-03, nontruncated tree 85a1e366e9301e89be635354fe7e2905c581d730
(2818 entries), root MIT LICENSE b607bb36e96c33fd8ef50897db0336c585b6137a.
Inspected lib subtree for LICENSE/COPYING/NOTICE filenames, no separate
matching file. Rule file credits Ilya Volodin (no-unused-vars) and
Gyandeep Singh (ast-utils); root copyright OpenJS Foundation and other
contributors. Same LICENSE blob at 6aa1afe6694f3fd7f82116109a5ef2ad18ece074 (2026-02-21, latest
no-unused-vars path commit before import in inspected history) and
1f42bd7876ae4192cf7f7f4faf73b4ef3d2563cb (2026-03-20, latest ast-utils path commit before import).
These are contemporaneous grant-bearing comparison witnesses, not
asserted exact copied version or exclusive ownership of all functions.
First local import [2d353eb4](https://github.com/mkslanc/ace-linters/commit/2d353eb49b29d9258067d37fa8c42470882ff579)
2026-04-03 11:10:08 UTC, no-undef added in
[5d33cc8e](https://github.com/mkslanc/ace-linters/commit/5d33cc8ede9062aa3f77f7647a6463e1ce82b0e6)
14:44:44 UTC. Local no-unused-vars explicitly references ESLint issue
14324. Both first and final local snapshots have the mapped functions.
[Machine evidence](ace-eslint-rule-lineage.json) lists 16 immutable
pins, including exact upstream plain/minified published worker blobs.

## Mapped retained material

Compare named declarations by closing brace at original indentation,
strip complete line comments/block comments, leading export and ASCII
layout characters only. These are pinned, bounded lexical comparisons,
not a parser, semantic equivalence or copyrightability finding.
19/21 local no-unused-vars function names overlap, 10 normalized bodies
equal across historical v9.39.1, later pre-import witness, initial local
and final local. ast-utils 5/6 function names overlap, all five
normalized bodies equal at the same four boundaries. Published
unminified source section explicitly labeled per file; 11 of the 15
functions match normalized bodies, four match only after exactly the
named syntax transformation below. No general normalization of arbitrary
code. Each named function has a retained minified witness; two small
utility functions share one literal marker. Three constants share an
additional unique marker. Total 15 distinct minified markers; all
present exactly once, within exact minified byte-rebuild boundary.
The report and tests enforce pin identity, function relations and live
record/notice/BOM boundaries; no inference from a generic token alone.

| Function | Source family | Published relation |
| --- | --- | --- |
| isFunction | utils | exact |
| isLoop | utils | exact |
| isInLoop | utils | exact |
| getUpperFunction | utils | exact |
| isLogicalAssignmentOperator | utils | exact |
| isForInOfRef | unused | exact |
| isReadRef | unused | exact |
| isSelfReference | unused | exact |
| isUnusedExpression | unused | exact |
| isStorableFunction | unused | exact |
| isExported | unused | exact |
| getFunctionDefinitions | unused | arrow-parameter-parentheses |
| getRhsNode | unused | namespace-removal |
| isInside | unused | return-parentheses-removal |
| isInsideOfStorableFunction | unused | namespace-and-return-parentheses-removal |

Constants anyFunctionPattern, anyLoopPattern, LOGICAL_ASSIGNMENT_OPERATORS
have identical normalized initializer expressions in both historical,
both local and published sections; var/const declaration spelling
is treated separately. No-undef exact initial/current local file,
same short diagnostic and similar globalScope.through traversal as
historical ESLint no-undef, but materially distinct Ace annotation
wrapper, no complete function-body relation established. Keep
comparison-only and do not assign separate license scope for that file.
Remaining nine non-equal shared no-unused-vars functions and two
local-only functions, interpolate, scopes-analyzer, exact upstream
revision/other inherited expressions remain open. No claim that small
functional expressions individually qualify for copyright; preserve
license/credits conservatively for the mapped source-family material.

## Scoped integration

New partial library record ace-worker-eslint-rule-adaptations, MIT, carrier worker-javascript.js
only, 15 distinct exact markers, no ecosystem/version/PURL or OSV
query. Preserve original full historical LICENSE verbatim
(1094 bytes, Git blob b607bb36e96c33fd8ef50897db0336c585b6137a, SHA-256 3b6be04f862a077a4b97929dbf247299360824d9365f8603c263769303ace18c)
as third_party/licenses/embedded/eslint-openjs-rule-source-mit.txt; retain Ilya Volodin and Gyandeep Singh credits in NOTICE.
This is not a new installed ESLint package, not the independently
identified eslint-scope 9.1.2, not blanket MIT for the worker.
16 identified worker npm records plus one scoped source-family and
one native review (18), 22 associated notices, 29 record-worker pairs.
Expected 96 embedded records, 108 notices, 91 CycloneDX components,
unchanged version-bound OSV query set. Grammar families and scoped
grammar records unchanged; grammar matrix live global count fields
advanced to match added non-grammar record, historical grammar ZIP
baseline unchanged. All six worker clearance not-granted. New CI
and independent review pending; full local suite not run. R5.8a.2
workspace document/bootstrap/generated-data lineage remains next.
PR #36/#32 Draft/HOLD.
