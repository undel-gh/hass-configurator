# R5.7c — eXide residual rights and remediation assessment

Date: 2026-12-02. Baseline `46ef30599ddd5298be452e2a3799f56bcd50e557`. Decision proposal, not implementation authorization or legal clearance. XQuery and JSONiq remain retained/review-open; PR #36/#32 Draft/HOLD.

## 1. Rights status and fresh public evidence

[eXide #939](https://github.com/eXist-db/eXide/issues/939) is open, zero comments at check. It requests a scoped BSD-3-Clause permission from Wolfgang Meier for his own adaptations in four methods, including minified downstream distribution. No refusal or grant inferred from silence. [Ace #6038](https://github.com/ajaxorg/ace/issues/6038) also has zero comments at check. [Ace PR #645](https://github.com/ajaxorg/ace/pull/645#issuecomment-4857466) records Candillon sending a CLA; [maintainer reply](https://github.com/ajaxorg/ace/pull/645#issuecomment-4951252) acknowledges receipt, not its terms or Meier authorization. Candillon's XQLint #131 and Rademacher's REx #80 grants are already integrated, but neither establishes rights in Meier's independent adaptations. Preserve historical GPL-3.0-or-later evidence; do not infer whole-mode GPL classification or satisfaction of GPL obligations by adding a notice.

Two current-source links in #939 use src/mode/xquery.js and src/mode/jsoniq.js at Ace 68d7fd1c; both returned 404 via GitHub contents API. Actual pinned sources are lib/ace/mode/xquery.js and lib/ace/mode/jsoniq.js (below). The inquiry's historical sources and four method names are valid. Maintainer may correct those links in the existing request; no additional outreach or external issue edit performed here.

## 2. Bounded source replay

Re-read ten exact source files via GitHub connector, verify returned blob identities. Extract first named method body by its assignment and closing indented function delimiter in the inspected source; exclude signature and outer closure, trim leading/trailing whitespace per line, discard empty lines; compare ordered nonempty lines at same position. This is a bounded textual comparison, not a JS AST equivalence proof, exhaustive history search, or measure of copyrightable expression.

| Source | Git blob |
| --- | --- |
| [eXide initial 2011-07-14](https://github.com/eXist-db/eXide/blob/66a5071dc4c8337fc0c77ddff1b8cb6bc9746e8f/src/ace-modes.js) | 48e36d916b128c31f371a45cd77a1f9c060791a2 |
| [eXide November 2011](https://github.com/eXist-db/eXide/blob/3c626bd46978efb8494294675f3393e965b14352/src/ace-modes.js) | 88c72fb88345276ef46306e6404552c98c6c8d42 |
| [eXide pre-import snapshot](https://github.com/eXist-db/eXide/blob/e2aaec73a45892b358ded79dbc9ae8f19433a677/src/ace-modes.js) | 88546dc2f58165814391871b940536b571965689 |
| [Ace April 2011 MatchingBraceOutdent](https://github.com/ajaxorg/ace/blob/4dff32b2d7ec73bb94e9bd2ff9aee2cc13765c46/lib/ace/mode/matching_brace_outdent.js) | 3ca68c047a8357af4c52966ffba15ffee1277fc2 |
| [Ace April 2011 OCaml](https://github.com/ajaxorg/ace/blob/60f8f1b6a2df7f8d437402b1001b6983fa5c4522/lib/ace/mode/ocaml.js) | cb6f5f34b1c945fb87d2115e5eee4139c54e9b52 |
| [Ace current XQuery](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/lib/ace/mode/xquery.js) | 840a4c31d2186d2d7d68be901d22e551eca4496b |
| [Ace current JSONiq](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/lib/ace/mode/jsoniq.js) | a02ee1608c352d35ee7d5ce4b7253e445ff43af8 |
| [Ace current MatchingBraceOutdent](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/matching_brace_outdent.js) | e4819debc3ef1678ddc6f1b15bbbc9991d95a591 |
| [Ace current OCaml](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/ocaml.js) | 8a02353af84cb7f39e015791ac6ef8a1f29d9e63 |
| [Ace current TextMode](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/text.js) | 7bdc201a8ee79ea181292a718db74cf278d70fb3 |

| Method | Pre-import eXide vs earlier Ace | vs current XQuery | vs current JSONiq | Residual |
| --- | ---: | ---: | ---: | --- |
| checkOutdent | 2/3 | 2/3 | 3/3 | Earlier brace helper; parenthesis extension; current XQuery regex parenthesized without changing meaning |
| autoOutdent | 7/8 | 8/8 | 8/8 | Same earlier helper, one closing-delimiter adaptation |
| toggleCommentLines | 15/17 | 17/17 | 17/17 | Earlier OCaml body, two delimiter changes; absent July eXide, present November |
| getNextLineIndent | no exact antecedent established | 5/5 | 5/5 | General Ace indentation pattern, eXide-specific expression remains most uncertain |

24/28 earlier Ace matching lines for three bodies, four syntax-specific differences. July eXide already contains the other three methods; indentation 5/5 through November and current modes. Current modes inherit $getIndent rather than defining an additional eXide-specific copy. Earlier source is under historical tri-license; current Ace's BSD license and its current helper lineage support a reuse route, not a grant for all eXide-derived expression. Existing R5.4b behaviour-replacement evidence remains bounded; no new finding of surviving original callbacks or exhaustive proof that only these four methods exist in all Ace assets.

Actual delivered mode blobs: XQuery 4d2b8f6870eab5e565d059a78c3758b97124f5c2; JSONiq afb8381588080c01ba4566cbaf7427075447bed8. In connector-returned minified text extract from the last this.getNextLineIndent=function( through immediately before next this.createWorker=function(. Both extracted strings are exactly equal, 738 characters, all four named assignments occur once within that span. This is a bounded textual witness, not a safe production patch algorithm, AST closure or actual browser execution. No new executable code, no source changes or rebuild.

## 3. Product and compatibility assessment

The previous R5.5c proposal predates the author grants and document-specific Zorba/W3C attribution. Both language modes are optional manual editor modes, not default app extension mapping or query execution. Worker and language snippets were already excluded and remain excluded; do not restore them. Preserve syntax highlighting, existing mode IDs, lexer modules, folding and current behaviour unless a separately approved change requires otherwise. Existing saved preferences and manual selection matter even without usage telemetry.

Both modes inherit TextMode. Current [editor.js](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/editor.js) calls checkOutdent/getNextLineIndent/autoOutdent during insert/paste and toggleCommentLines with the current EditSession. TextMode already has default indentation (preserve leading whitespace), checkOutdent false, autoOutdent no-op and a generic comment method driven by lineCommentStart or blockComment. Current MatchingBraceOutdent supports braces but not parentheses. Generic comment method consumes session.doc, session.getTokens and selection rows; using block delimiters is a candidate, not behavioural equivalence. In particular it skips certain blank/already-commented lines and recognizes comment tokens; old per-line implementation wraps whole lines and treats a leading comment match as a reason to unwrap all selected rows. Static reading reveals risks for trailing code after a comment, mixed selection and indentation; no runtime reproduction claimed. Do not copy these quirks into the specification as mandatory behaviour.

| Alternative | Rights effect | Engineering and functional impact |
| --- | --- | --- |
| Scoped Meier permission | Resolve his own adaptations if scope/authority/notice confirmed; separate third-party rights still reviewed | Preserve existing bytes and functionality; lowest cost |
| Remove four overrides, inherit TextMode | Eliminates the identified method bodies from delivered modes if physical absence and dependency closure proven | Preserve highlighting and modes; basic indentation, no automatic matching outdent; comment toggling must be deliberately supported via proven safe generic API or explicitly documented unavailable |
| Replace with independently specified helpers | Can remove identified inherited expression if implementation/provenance independently reviewed; not a legal conclusion from code similarity | Preserve useful smart indentation/outdent/comment behaviour, moderate complexity; test token context, nested comments, mixed lines |
| Exclude both modes | Removes mapped mode payloads if full physical/dependency closure verified | Loss of manual highlighting, saved preference fallback, extension/modelist and packaging changes; previous proposal remains fallback |
| Reimplement tokenizers | Does not address the four methods unless also removed; grammar rights separate | High cost and unnecessary for this bounded issue alone |

Recommendation for maintainer decision: keep request open, prefer scoped permission if available; prepare a minimal no-copy retention candidate if permission remains unavailable. First evaluate physical removal of four overrides and inherited TextMode; add generic comment delimiter metadata only if safe behavior demonstrated. Reuse an existing separately established Ace helper for brace outdent if justified, but do not transplant eXide's parenthesis adaptation. Preserve advanced functionality only if desired via an independent functional specification and separately authored implementation. No urgency-driven blanket risk acceptance. Prior exclusion recommendation superseded as preferred proposal, not an actual change in dispositions. Removing these methods does not clear W3C exact-input questions, other historical sources or wider Ace review.

## 4. Proposed behavioral contract for an authorized remediation

The following is a requirements/test plan, not an implementation. Derive advanced editing requirements from language syntax, Ace API and user expectations, not source-level translation of the disputed code. If independent implementation is selected, keep source-exposed research separate from implementation, record inputs/author and provenance of every reused helper, review against historical material for copying. Do not label same-author rewrites or an AI-generated variation of viewed source as clean-room. No new source license assigned here.

| Area | Acceptance cases |
| --- | --- |
| Baseline indentation | Existing tabs/spaces preserved, empty line, mixed indentation, Enter and multiline paste |
| Optional smart indent | Keyword/token boundary and expression opener; avoid strings/comments/identifier suffix; document intentional differences from legacy behavior |
| Optional matching outdent | Matching braces and, if selected, parentheses; no match, same-line match, non-whitespace prefix, mixed tabs/spaces, preserve closer and surrounding text; use actual EditSession API |
| Comment action | Single/multiple lines, empty/whitespace lines, mixed already-commented and uncommented rows, nested XQuery comments, trailing code, delimiters inside strings, partial selection, multi-cursor, undo/redo; must not delete user text or silently strip unrelated delimiters; explicit no-op policy if disabled |
| Editor integration | Both manual and saved mode IDs, reopen and switch modes, async load callback, session mode events, dirty state, content and undo history; lexer tokens/folding/XML constructors remain intact; no unavailable worker/snippet load or external network |
| Other modes | YAML/JSON/JS/XML/HTML/OCaml and existing generic TextMode behavior unchanged |

Acceptance must include actual browser/editor actions, not just direct method invocation or mock tests. Characterize before/after differences; do not claim parity until tested. No browser probes run in this assessment.

## 5. Proposed physical transformation and release gate

Do not merely override prototypes at runtime or hide UI: original disputed bytes would still ship. Prefer deterministic source-level removal at pinned Ace source followed by reproducible build if exact tooling can be established. Alternatively a narrowly reviewed pinned AST/module transformation of the two exact minified members may be feasible; preserve all other module bytes, ensure exact module identities and exactly four target assignments each, reject missing/extra/tampered/already-transformed input, verify output syntax and pinned hashes. The 738-character observation is evidence only, not a general regex patch contract. Preserve upstream 495-member archive lock; extend current iPlastic-only overlay / delivered_family model with separately pinned original and delivered hashes for both modes if approved. Reconcile vendoring, source inventory, fixture/rehearsal, package and Docker checks; update documentation of existing assumption that only iPlastic is transformed. No current implementation authorized.

Prove removal in final wheel, sdist and Docker layers (including intermediate/lower layers and upstream archive containment; no original disputed bundle copied into shipped layer). Check negative controls including renamed originals, stale hashes, extra matching method copies, partial transformation, and one unmodified mode. Review the complete retained family for relevant additional surviving expression, shared dependencies and runtime module identifiers; markers alone are not absence proof. Keep historical evidence under docs/history or research, not in application resources; do not ship the original eXide code merely to demonstrate absence. Retain all independent XQLint, REx, browser-pack, Zorba, W3C and Ace notices; no changes to attribution on removal unless verified affected scope and approved disposition. Scoped review-only eXide record stays open until actual remediation/permission, exact-HEAD CI/artifacts and independent acceptance; no GPL SBOM assignment or issue closure.

## 6. Exact baseline verification

R5.7b HEAD `46ef30599ddd5298be452e2a3799f56bcd50e557` all three workflows SUCCESS:
[offline](https://github.com/undel-gh/hass-configurator/actions/runs/46858388138),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46858388055),
[native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46858388031).
Offline Routing/inventory job 143380836926 log: 256 tests in 14.808s, including W3C and Zorba checks OK. Downloaded exact-HEAD source artifact 15590619746; locally SHA-256 9293fd5bd6f51b1952b5e935bb7053896e44ce0a4d2dd473180447bdaec768ba matches metadata, CRC clean. Parsed embedded-upstream-evidence.json: 55 records, 77 notices, 602 source-file entries, 4 literal/48 transformed relations. Parsed source.cdx.json: 60 components; XQLint/REx/Zorba Apache-2.0 and Slate MIT scoped records, no version/PURL; W3C/eXide review-only absent from BOM. Other artifacts not inspected in this increment. No local full suite. R5.7c research/decision proposal only; new HEAD CI pending, cumulative Round 15 and release gates remain. No runtime, notice file, lock, profile, source-relation or component-count changes.

### Issue link correction follow-up (2026-12-02)

Maintainer reports correcting #939 links. Re-read issue: both now use lib/ace/mode/, but both point to jsoniq.js. Correct XQuery link is https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/lib/ace/mode/xquery.js. Issue remains open without comments; no new grant, no external edit.
