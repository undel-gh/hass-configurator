# R5.9a.4 — BCP47 independent syntax parser feasibility and behavioral specification

Status: research-only candidate; D3 request outstanding; runtime replacement not authorized; clearance NOT GRANTED; PR #36/#32 Draft/HOLD. Observation: 2026-12-08.

## Baseline and exact evidence

Baseline checkout 836a1d8c0940270a5e22b20bc12a0468f5364491. Offline foundation #553, migration rehearsal #210 and retained research #195 completed successfully. Offline routing/inventory log confirms 412 tests OK. Actual source ZIP 16089946568 SHA-256 c0fcfb9c8d3cf0d4c5938293bfff059eb125aac8bfe124374631d79e6bbad620 CRC 14/14; actual E2E ZIP 16088314002 SHA-256 fca8825e890b5c718cf6fcec933fd5ad64c6e12eb02b350f9af757bbe90e5772 CRC 14/14. Digests match GitHub metadata. Source SBOM 99 components, 1778 properties, zero identical duplicate pairs, SHA-256 4142632bb19c5a96501d75295d95f87ba58b3c6cdc2fa112f175754ba3c8e07f. Playwright report gitCommit.hash matches the baseline (CI metadata commitHash separately identifies the synthetic merge). Both expected Ambiance direct/Ingress results attach data/f1a03c454feee837c0f93852b4479a4e255c0486.png; one deduplicated image, visually inspected, shows the YAML editor rather than startup spinner. Qualitative folding/contrast and real HAOS acceptance remain separate. No claim of independent rebuild. Other current ZIPs not inspected in this increment.

[Porges/Fastre #2](https://github.com/Porges/Fastre/issues/2) issue comments fetched: zero at observation. No new grant, no duplicate outreach. See [D3 decision and original-author history](ACE_PRIORITY_REMEDIATION_DECISIONS.md) and [HTMLHint nested rules](ACE_HTMLHINT_NESTED_RULE_RESEARCH.md).

| Witness | Pin |
| --- | --- |
| HTMLHint 1.9.2 TypeScript rule | [source at 2f60ba4c](https://github.com/htmlhint/HTMLHint/blob/2f60ba4c2e5a93feab8880cbc22d915b46954271/src/core/rules/html-lang-require.ts), Git blob dfb20a9237418180fede7fe2360f9c18ac85962c |
| Delivered minified HTML worker | hass_configurator/vendor/ace/worker-html.js, Git blob 63e2c21f5fbe7987bae23da5abacb78bf9f4131b |
| Original published expression | prior [Porges answer](https://stackoverflow.com/a/7036171); historical authority unresolved |
| Candidate + bounded fixtures and replay | [scripts/research_bcp47_syntax.cjs](../scripts/research_bcp47_syntax.cjs), candidate/replay checkpoint 8957fb0c9eca499479e85e47609399ffd4d0ef54, blob 1868da90d119847e936a7e0d25c5b4e9431c463f |

The source literals were reconstructed in memory using restricted literal/template substitution, not by executing the TypeScript module. The exact 590-character expression equals the string literal extracted from the actual retained worker's identified rule module. Neither legacy expression nor upstream module is copied into the research script or emitted in the report. The research replay checks the complete pinned worker Git blob, isolates the rule module and decodes the single JSON string argument with the actual 'g' flag. No arbitrary source evaluation, package execution or network dependency.

## Functional requirements and rights boundary

Normative source: [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646.html), September 2009, §§2.1, 2.1.1, 2.2.5–2.2.9, 4.4 and informative Appendix A. RFC 5646 §2.2.9 distinguishes well-formedness (ABNF) from validity (including registry contents and uniqueness). The candidate returns separate booleans **wellFormed** and **unique**; unique is meaningful only if wellFormed is true. Proposed linter acceptance is the conjunction, not an assertion of full BCP 47 registry validity. No language/subtag registration lookup, extension-specific semantic validation, preferred-value replacement, case canonicalization, or matching per RFC 4647. Private use and unknown but structurally possible subtags are not rejected for lack of registry entries.

The new algorithm implements functional constraints independently as sequential token classification and sets. It uses standard tag identifiers, not Porges's composition, alternation order, named groups or generated expression. No ABNF text, RFC prose or third-party source is included in the candidate. The fixed grandfathered names and Appendix A example tags are factual interoperability identifiers. See [IETF Trust legal provisions](https://trustee.ietf.org/documents/trust-legal-provisions/) and [RFC 5646 copyright notice](https://www.rfc-editor.org/rfc/rfc5646.html#page-1); do not infer a blanket grant for copied pre-2008 materials or RFC source text. Independent functional implementation is the intended route; this is not a blind clean-room exercise (historical expression was known from the audit), a legal opinion, or evidence of exclusive copyright ownership. If implementation is approved, reviewer should check the independent code/functional data boundary and applicable project MIT distribution terms. No separate library, package identity, PURL, OSV query, or IETF license election is created by this research. Separate RFC errata endpoint access was unsuccessful during this observation; recheck official errata before production approval.

## Parser specification

1. Input is a string, without coercion or trimming; reject empty, non-ASCII, non-alphanumeric subtag characters, leading/trailing separators, empty subtags and subtags longer than eight characters. Validate ASCII before lowercase; no Unicode folding, normalization or locale dependency.
2. Normalize only for internal comparison. Accept the fixed 26 grandfathered identifiers as whole tags case-insensitively. A grandfathered prefix is not a special parsing shortcut: any longer tag must qualify independently under the ordinary structural grammar.
3. Private-use-only starts with x in either case and needs at least one following subtag. All following tokens of 1–8 ASCII alphanumerics are opaque; duplicates there are allowed.
4. Ordinary primary language: 2–8 ASCII letters. Only 2–3 letter primaries permit up to three subsequent three-letter extended language tokens (two additional positions reserved in the standard; structural, not registry validation).
5. Consume optional four-letter script, then optional two-letter or three-digit region. No repeated or reordered script/region.
6. Consume zero or more variants (5–8 alphanumerics or exactly 4 beginning with a digit); detect repeated normalized variant tokens.
7. Consume zero or more extensions, keyed by single ASCII alphanumeric other than x. Each needs one or more following tokens of length 2–8. Detect repeated normalized extension keys, including numeric keys. Repetition of extension payloads is not itself prohibited by this structural layer. Extension-specific semantics are out of scope.
8. Optional terminal private-use sequence follows x and needs at least one token. Consume the entire input; no search, prefix matching, backtracking over multiple grammar interpretations, or partial success.
9. Reject on incomplete or unconsumed input. No arbitrary 35/255-character limit (RFC §4.4); complexity expected O(n) time and O(n) allocated tokens for n input length, not measured production resource bounds. A future document-size/performance budget must be explicit, not disguised as RFC syntax.

The candidate uses only bounded token character tests after the ASCII scan, not a composed language-tag regex. Standard fixed grandfathered identifiers are case-normalized and independently enumerated in sorted order. The current research candidate runs in Node, but the pure inspector requires no Node builtins, DOM, Intl or registry. Node 22.16.0 local probe: Intl.getCanonicalLocales rejected i-klingon, en-GB-oed, zh-cmn-Hans-CN, x-private, X-a and en-abc-def-ghi, so it is not a drop-in syntax validator. It also canonicalizes accepted values; avoid runtime ICU/version dependence.

## Behavioral contract for a possible future rule patch

Keep HTMLHint id, registration, listener, parser.getMapAttrs, tag-name normalization, current option semantics, warning severity and reported line/column/raw source unchanged. The rule only observes tagstart events for html; it does not become an all-element lang or xml:lang validator. No silent changes to parser treatment of quotes, duplicate attributes, uppercase attribute names, raw entities, or unquoted values. Use the same attribute value the existing rule receives; assess these boundary cases via actual HTMLHint parser tests, not by assuming browser DOM decoding. Preserve missing and empty warnings and distinguish them from malformed nonempty values. [HTML Standard lang semantics](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes) allow an empty lang to indicate unknown language; keeping the existing warning is a specific linter policy rather than an HTML conformance claim.

For nonempty lang, propose replacing only the expression test with wellFormed && unique. Warning severity/location and current wording remain unchanged by default; wording currently refers to a valid BCP47 tag and therefore overstates full registry validation. Prefer an explicitly approved wording clarification describing malformed syntax/repeated variants or extension keys; not a silent API/diagnostic change. Keep no auto-enable; this rule is absent from Ace's 15 default validation options but reachable via explicitly configured rules or inline directives. Verify enabled, disabled and inline paths, tag-pair and all unrelated diagnostics. Scope D4 SVG unchanged; D3 alone does not authorize removal of any other HTMLHint code.

## Results: exact candidate and retained expression

Candidate execution in isolated JavaScript (same functions and fixtures fetched/verified by blob, not a repository Node CLI run): 552 unique string fixtures; 143 accepted, 402 malformed, 7 well-formed but non-unique. Six non-string negatives also pass. All 26 grandfathered identifiers and uppercase variants, all Appendix A tag examples (33 positive and three negative, including one uniqueness violation), subtag lengths, separator/control/Unicode negatives, variant/extension duplicates, generated prefix/suffix mutations and private-use stress inputs covered. 36,868-character valid tag accepted; identical tag plus invalid suffix rejected. Corpus is deterministic, bounded and intentionally enriched in malformed inputs; not a frequency estimate for real HA documents.

Legacy expression replay: for each string case, construct a fresh RegExp with the pinned actual flag as the existing listener does, compare its Boolean test with the proposed policy. Exclude both long stress cases from old-expression replay. This is expression-level comparison, not actual HTML document event/diagnostic comparison. Empty input is included as a pure expression fixture, not a replacement for the existing empty-attribute branch. Source and carrier equality verified separately.

| Proposed vs retained | Cases |
| --- | ---: |
| Both accept | 141 |
| Both reject | 11 |
| Retained accepts, candidate rejects | 397 |
| Retained rejects, candidate accepts | 1 |
| Total compared | 550 |
| Excluded long stress cases | 2 |

Newly accepted: X-a, an uppercase private-use prefix. The old expression is unanchored and case-sensitive for certain literal alternatives; it accepts substrings of malformed input, for example en-, en_US, !en!, trailing whitespace, extra separators and duplicate variants/singletons. Case-insensitive ASCII tag processing and full-input consumption explain the intentional differences. All outcomes were checked against explicit expected fixtures, not defined by the historical regex. No claim of exhaustive semantic correctness. Three out-of-band extraction negative controls (absent module marker, repeated marker, changed flag) rejected. The old regex replay is not a performance or security benchmark.

## Reproducible research

From this checkout, run:

```sh
HC_RESEARCH_HEAD="$(git rev-parse HEAD)" node scripts/research_bcp47_syntax.cjs \
  --legacy-worker hass_configurator/vendor/ace/worker-html.js
```

With no arguments, only the candidate self-tests run. Offline foundation now runs the same exact-worker comparison and retains bcp47-syntax-research.json in supply-chain-source. No new network calls or dependencies. The exact worker pin intentionally fails closed if the carrier changes; update the research gate with an explicit historical reference when a future replacement is authorized. Node CLI execution and new artifact inspection still pending at commit time; raw GitHub DNS was unavailable in the local container, so no complete checkout or full repository suite run. Existing source pin and output comparison tested using exact connector data in isolated JavaScript. New CI report should contain exact checkout and nodeVersion, 552 cases/6 non-string checks, pinned worker blob and delta counts above.

## Required gates before any delivered replacement

- Maintainer approves deliberate behavior deltas, message policy, chosen remediation scope and whether to proceed if original-author grant arrives. Review the RFC errata, candidate provenance, all boundaries and performance. If a grant suffices, retention is a separate rights decision; behavior improvement is still optional.
- Obtain and verify immutable Ace/ace-linters/HTMLHint source/archive pins and contributing input identities; preserve original archives as research-only. Add deterministic source-level overlay in disposable rebuild pipeline (no manual minified edits). Reproduce both old and new plain/minified outputs; record precise changed inputs and hashes; preserve unrelated rules and all other workers. Verify reproducibility and fail closed on upstream drift.
- Exercise actual HTMLHint rule and Ace HtmlWorker end-to-end before/after: all three diagnostics, raw attributes, case, malformed tags, duplicate attrs, multiple tagstart events, enabled/default/false/inline options, warning positions, no unrelated regressions; Direct/Ingress and no external network or CSP violations. Stress tests should measure candidate on large documents without executing the old expression on unbounded hostile inputs.
- Physical absence of the historical expression, its exact compiled/known encoded representations and obsolete source module expression in source delivery, wheel, sdist, installed app and every Docker layer including lower whiteout-hidden layers. Retained comparison artifacts and pinned upstream acquisition stay outside application distribution; absence claims bounded to examined representations. Check no original expression or legacy fixtures inadvertently included via packaging. Prove the rebuilt rule remains present/functional and the replacement worker is loaded.
- Reconcile derived carrier identity, inventory/NOTICE/SBOM, scoped rights and historical review-only evidence; do not erase original provenance or claim overall HTMLHint clearance. Separate independent review, installed/Docker and real HAOS upgrade/rollback acceptance.

No runtime, delivered vendor asset, inventory, notice, lock, SBOM, rule registration or license change in R5.9a.4. No outreach or issue closure. PR #36/#32 remain Draft/HOLD; D1, D2, D4, D5 and other release gates unchanged.
