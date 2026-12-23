# R5.8a.2 — Workspace document, bootstrap and generated-data lineage

**Scoped attribution / review-open / HOLD.** Exact baseline 6639390c60a6ed5c9da7d37db5b2b76443e96944.
R5.8a.1 exact-HEAD all three workflows SUCCESS (47804214132,
47804214165, 47804214180). Actual authenticated ZIPs: source 16052487437
220704 bytes SHA-256 7106e7ae7e3d886eeb8983f51a1730174ab770b4ca8ef217246851dd2b8bb848
(9 members); native 16052885981 344354 bytes SHA-256
d5b4e5bbe8be5dc50c47e2c19e5b52dcf9f94febcf824d68c009bc07c8dc249c
(7 members); rebuild 16051598972 19907 bytes SHA-256
507aca667a9193e16c67c52ea9463820051a2d221d055be5f5ec977689a74b61
(2 members). CRC and metadata digests match; source 96 records, 108 notices,
91 BOM components, ESLint replay 15 functions and three constants; no
version/PURL. Prior HTTP 429 gate passed at baseline. Last independently
reviewed checkpoint 11c2bbb4 unchanged.

[Machine register](ace-worker-workspace-lineage.json) pins 35
source occurrences and ten published worker blob identities. Research only:
no runtime, lock, exclusion, outreach or full license clearance.

## Ace workspace adaptations

Historical [Ace v1.43.6](https://github.com/ajaxorg/ace/tree/b8f7b909b64adfe13e5fa5a092b1986ef2dd3068)
2026-01-23, before linter import 2026-03-18. Root BSD notice Git blob
4760be2a6220cf545129b233e20574f2a7bb630e exactly equals retained
npm-code-1.43.6-license.txt. Document source blob 8501e1027f; initial
MinDocument 6e9764a5 bd721049 and current 11d13a09 have 35
matching normalized method bodies (method signatures not compared).
The misindented upstream getValue declaration is excluded from this
bounded count; no whole-file identity asserted. Normalization removes
whole-line/block comments and ASCII whitespace from selected bodies.
This is not a semantic or copyrightability test.

Mirror initial 84d45efc, current 3602c362; four method bodies unchanged
relative to historical Ace prototype methods. Entire change callback
from var _self through sender.on end matches after exactly two
doc.$lines to doc["$lines"] replacements and one trailing comma.
Initial uses Document, final MinDocument. Remaining constructor and
wrapper deltas open. The gist reference in Document is a historical
suggestion in a comment, not evidence that gist code was imported.
Bootstrap worker.js e243a6c5 is byte-identical across Ace 1.43.6, 1.45.2,
first and current linter input. All five rebuilt unminified outputs
have exact trimmed bootstrap prefix after pinned line-ending relation;
native base is separately mapped. Rebuild additional_inputs binds
bootstrap hash e8c77871 and Ace oop/event_emitter archive hashes.
New partial BSD source-family record covers only mapped adaptations
and bootstrap in five replacement workers, distinct from existing
ace-code npm component and native review. Reuse exact notice.

## MinTextDocument and CSS manager

[TextDocument release/textDocument/1.0.12](https://github.com/microsoft/vscode-languageserver-node/tree/b51c6d57975e84c688daeb84111578580a2cb147)
2024-07-31; source main.ts 8cc624c9; exact first local import
2026-03-23 f1ecfc02 and current e8f69b38. Ten retained class method
bodies and two helper bodies (computeLineOffsets, isEOL) normalized
exact. Removed update/static methods not attributed as part of this
adaptation. CSS/JSON contain both actual npm package and local copy.
Unique minified local class marker includes class closure and following
isEOL function, not the full class with static isIncremental.
Existing npm TextDocument license identical to historical source license
a07e3ae8. MIT source-family scope, no new version.

[CSS service v6.3.10](https://github.com/microsoft/vscode-css-languageservice/tree/3cc501502dd8af1e0b75d78895c795cbc5c6075a)
2026-02-23; dataManager.ts bec293ca; local initial/current CSS service
0bfa5e66 unchanged since 2840fbad (2026-03-23). Eight multiline
method bodies and four inline upstream getters map to local implementation.
Constructor/property declarations differ; facade/other service code not
assigned upstream rights by this mapping. MIT LICENSE 1c65de1d exactly
matches existing npm notice. CSS-only partial source-family record.

## Generated CSS dataset

[Web custom data v0.6.3](https://github.com/microsoft/vscode-custom-data/tree/23b85b992e52a06bebee444bd788ccaa549ae5a1)
2026-02-23: browsers.css-data.json 5c22045a; CSS language service
webCustomData.ts 8d6c5a71 contains equal JSON object including order.
CSS lock f3d492f6 selects @vscode/web-custom-data 0.6.3; its generation
script f0187acde directly reads browsers.css-data.json. Linter
generator 864a6297 reads exact archive member
node_modules/vscode-css-languageservice/lib/esm/data/webCustomData.js,
SHA-256 8718a91592e73458add706978586556b25dc7f7e0af1f4daaba92e0b539d3354
from baseline additional_inputs, and emits sorted name/status properties
and name-only at-directives, no pseudo entries. Generated member
1848be258045d49280580e1fd475f4e6fe71628190c5e1fe8090614ce2de0216
is recorded as contributing input (52392 esbuild bytes, not final
protected-expression count). The full published unminified JSON object
and unique minified object (26927 ASCII bytes) structurally equal
ordered projection: 888 properties, 25 directives, 0/0 pseudos
(original 111/90), no duplicate property names. Status census 750 absent,
95 nonstandard, 27 obsolete, 16 experimental. New replay checks exact
archive input, generated file, plain and minified object equality.

Microsoft web-data LICENSE exact Git blob 3d8b93bc7987d14c848448c089e2ae15311380d7,
1162 bytes, CRLF retained, SHA-256
9906940f61b1f0b533fa7d99baf55178b2808fbe113ea51dfbfad8572ccd5f2b.
Scoped MIT for positively mapped Microsoft curated collection layer;
not a new installed @vscode/web-custom-data package or license over
every constituent. README c9a2a2bd explicitly separates Chrome Status
relevance CC BY 2.5 and MDN documentation CC BY-SA 2.5. Projection
contains neither descriptions, relevance, browser compatibility,
baseline, descriptors, syntax, values, links nor pseudos. This is
field-level negative evidence for this projection only, not a
whole-runtime CC-content absence determination. MDN names and statuses
remain; historical lock f9d357f6 records mdn-data 2.27.1 and
@mdn/browser-compat-data 7.3.3 CC0-1.0, @webref/css 7.1.4 MIT,
compute-baseline 0.4.0 Apache-2.0, css-tree 3.1.0 MIT and nested mdn-data
2.12.2 CC0-1.0. Generator inputs and code are not automatically
retained package identities. Actual earliest source revision, individual
data input/rights and possible database rights remain review-open.
No direct CC0 or CC BY/SA assignment to output inferred solely from lock.

## HTMLHint boundary

Historical v1.9.2 2f60ba4c tree 362 entries, nontruncated, single
LICENSE.md 09b58e03, exactly matches existing npm notice.
48 actual htmlhint dist/core contributing archive members; none of
the separately declared CLI dependencies contributes to five rebuilds.
Parser source 5dcf18a5 has no own copyright/attribution header.
Full per-rule nested origin/rights audit remains open; no new
package identity or claim of all HTMLHint source clearance.

## Integration

Four partial source-family records, reuse three original notice files,
one new exact Microsoft notice. Existing npm identity/version and
OSV set unchanged. Expected global inventory 100 components, 109
notices, 95 BOM components; worker 16 identified npm + five partial
source-family + one native review, 23 associated notices, 38
record-worker pairs. All six workers clearance not-granted. Historical
grammar and ESLint witness data unchanged; live global count fields
updated. Research replay and new tests pending exact-HEAD CI; independent
review and full real HAOS/installed/release acceptance open. PR #36/#32
remain Draft/HOLD.
