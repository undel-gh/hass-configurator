# R5.5c — XQuery/JSONiq mode disposition proposal

Date: 2026-11-30. Baseline: `3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe` (R5.5b).
Status: **proposal for Round 11 / maintainer decision pending / Draft-HOLD**.
This is not a removal authorization, finding of infringement, legal clearance, or change to the existing retention decision. Both modes remain physically retained/review-open. XQuery worker and both snippet modules remain excluded under prior decisions. Scope is the two mode assets, not JSON, XML, YAML, the complete Ace library, or the XQLint package as a whole.

## 1. Bounded rights assessment

Evidence: [R5.4a–c research and independent review corrections](ACE_XQLINT_GRAMMAR_RESEARCH.md), [Round 10](https://github.com/undel-gh/hass-configurator/pull/36#issuecomment-7275254191), [worker attribution](ACE_WORKER_ATTRIBUTION.md). The following is a decision assessment, not a new legal opinion or general historical replay.

| Area | Positive evidence | Residual issue / recommendation |
| --- | --- | --- |
| checkOutdent | Earlier Ace helper; 2/3 nonblank lines identical, closing-parenthesis regex adaptation | Original eXide GPL notice; specific delta/authority unresolved. Low incremental expression, not categorical noncopyrightability. |
| autoOutdent | Earlier Ace helper; 7/8 lines identical, one regex adaptation | Same residual question. |
| toggleCommentLines | Earlier Ace OCaml mode, 15/17 identical lines; two delimiter substitutions | Same residual question; do not classify the whole method as independently authored by Meier. |
| getNextLineIndent | Earlier generic Ace indentation algorithm; five-line current body follows eXide | No exact earlier body/regex or separate Meier grant found. Highest residual uncertainty among these four methods. |
| XQueryBehaviour | Original eXide-specific callbacks disabled/removed, modern token-iterator handler added by Candillon after acknowledged CLA | Replacement strongly supported; shared scaffolding and dependencies not comprehensively cleared. Do not count removed callbacks as shipped material. |
| XQLint own material | Historical BSD headers; later Apache-2.0 license; pinned grammar body continuity and lexical delta | Grants for independently owned grammar inputs not established; not equivalent to package-wide clearance. |
| REx generated portions | [Direct author confirmation](https://github.com/GuntherRademacher/rex-parser-generator/issues/80#issuecomment-7224280132) re-read: v5.30 generated JS redistribution including modified/minified, two specific generated portions under Apache-2.0/permissive terms, no additional requirements | Sufficient within confirmed generator-output scope; does not grant rights in third-party grammar inputs. Keep historical evidence. |
| XQueryTokenizer | 2013->2014 grammar body pinned; common language grammar patterns, documented W3C/REx leads | Exact external input and applicable W3C document/software grant unresolved. No categorical license inference from normalized overlap. |
| JSONiqTokenizer | 2013->2014 exact lexical delta; 0/16 JSONiq Grammar Summary names in retained lexical grammar | Does not establish absence of copied expression; historic full parser has 16/16 names, 9/16 normalized RHS under the research heuristic; CC BY-SA question distinct from lexical rules. No automatic CC BY-SA assignment to mode. |

Three methods have 24/28 earlier Ace matching lines and four syntax-specific changed lines; remaining five indentation lines have generic antecedents only. Candillon CLA receipt is not Meier's grant. Separate unresolved areas: eXide residual adaptations and input grammar rights; replacing only editing methods cannot resolve grammar rights. Existing release gate (grant or other authorized license basis, or approved scoped removal/replacement after compatibility analysis) remains in force.

## 2. Product relevance — actual application, not generic Ace

Pinned [dev.html](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/dev.html): manual select lines 1416/1491 lists jsoniq/xquery; app modemapping lines 1897–1913 has neither, loadfile lines 2241–2277 selects text for unmapped extensions except raw-open media paths. [ui-handlers.js](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/ui-handlers.js) hc-58 calls editor.setOption('mode', this.value). Saved editor options restored at dev.html 2989–2999; no excluded-mode migration today. [ace-bootstrap.js](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/ace-bootstrap.js) denies unknown workers and both already excluded snippet modules; no mode exclusion policy. Generic Ace ext-modelist maps JSONiq to jq and XQuery to xq, but this is not the app file-open table.

Therefore both modes provide optional manual highlighting/editing behavior, not default app detection, background diagnostics or language-specific snippets. YAML/JSON/Python/HTML/JS/XML/SQL remain useful and distinct. Configurator does not execute the query languages. No usage telemetry or survey; low utility is a product judgement, not evidence nobody uses them. Existing manually selected/saved mode preferences and possible Ace extension entry points must be handled.

## 3. Bounded dependency and distribution analysis

Actual shipped vendor files at baseline, full Git blob metadata and original byte lengths from base64 response:

| File | Git blob | Bytes |
| --- | --- | ---: |
| [mode-xquery.js](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/vendor/ace/mode-xquery.js) | `4d2b8f6870eab5e565d059a78c3758b97124f5c2` | 231079 |
| [mode-jsoniq.js](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/vendor/ace/mode-jsoniq.js) | `afb8381588080c01ba4566cbaf7427075447bed8` | 233696 |

Total 464775 raw JS bytes (not predicted compressed package savings). Each bundle defines its own lexer, shared XML behaviour, XQuery behaviour, cstyle folding, and its language mode. XQuery/JSONiq bundles have the same extracted XQuery behaviour module; neither of the two lexer module IDs occurs in the inspected other modules. AMD dependency arrays include worker client, text mode/rules, range, anchor and folding/behaviour helpers. Shared XML behaviour and cstyle folding definitions were compared as bounded text chunks delimited by ace.define, with trailing export boilerplate/semicolon removed. XML behaviour matches in mode-xml/html/svg/javascript; cstyle folding matches in mode-html/svg/javascript. This supports retaining those helpers independently, not removing or declaring them cleared merely because two bundles are removed.

Targeted scans of shipped ace.js, mode-yaml/json/json5/xml/html/svg/php/javascript/python, worker-html and ext-language_tools found no XQuery/JSONiq/XQLint literal references. Inspected ext-modelist, ext-options, ext-settings_menu and ext-prompt all embed ace/ext/modelist and advertise both modes. ext-textarea, ext-static_highlight, ext-command_bar and ext-keybinding_menu inspected without these literal references. A further attempted all-extension batch exceeded the tool call limit; no exhaustive reverse dependency or complete marker scan of every source file was performed in this step. Container DNS prevented independent git/npm retrieval. The existing source marker artifact covers 489 scanned runtime files and only the two mode assets report XQLint marker hits. Its markers do not prove absence of all related code, dynamic loads or derived expression. Full retained-family dependency/marker audit and fresh browser/package verification are prerequisites for implementing/accepting exclusion.

[embedded inventory](https://github.com/undel-gh/hass-configurator/blob/3da8d0e81e6df2a92ef8377e69f20446b0cd0dfe/hass_configurator/third_party/embedded.json): three records have locations exclusively in the two mode assets: ace-xqlint, ace-browser-pack-prelude, ace-exide-mode-lineage-review (review-only). Five notices are referenced only by these records: xqlint-reference, both rex-2014 generator notices, rex-current-license-reference, browser-pack-prelude-reference. Eleven existing relations involve these sources (four literal, seven transformed: two wrapper, two prelude, three grammar). These are candidates to move to a historical evidence archive **only after confirmed absence and maintainer approval**. Do not delete research or author permission; do not remove notices required by other retained code. Current source SBOM contains two associated component entries, not a third library for eXide. Projected if closure confirmed: 473->471 Ace files, 493->491 overlay, 47->44 active embedded records, 69->64 active notices, 55->53 SBOM components; 4+48->0+41 active source relations. These are arithmetic consequences of the inspected inventory, not measured post-remediation results. Installed resource counts need recomputation including any archived notice movement. Full upstream archive lock remains 495. Existing physical exclusion of worker/snippet assets remains independent.

## 4. Alternatives and proposed decision

| Alternative | Rights impact | Engineering/product cost |
| --- | --- | --- |
| Retain both original modes | Preserve current uncertainty for eXide and grammar inputs until authorized basis | Lowest engineering change, continued research/possible outreach and explicit disposition; manual syntax highlighting preserved |
| Replace only four editing methods | May address bounded residual eXide expression if independently implemented; not grammar input risk | New first-party provenance, different build/runtime and regression coverage; does not solve both gates |
| Replace both tokenizers and relevant editing methods | Could establish a new rights basis if genuinely independently implemented from appropriate sources | High complexity and regression burden, including lexical states, XML constructors, JSONiq differences and build integration; low assessed benefit |
| Remove only one mode | Other mode retains common eXide/XQLint/browser-pack issues | Similar compatibility work, incomplete remediation |
| Remove both mode bundles | Removes the specifically mapped material if full absence/dependency closure verified; not blanket Ace clearance | Loss of optional manual highlighting; compatibility/fallback/profile/archive work, bounded relative to replacement |

**Recommendation for Round 11: approve the product proposal to physically exclude both modes after independent review and explicit maintainer authorization.** This is a cost/benefit and uncertainty-management decision, not a claim the existing distribution is infringing. Do not seek broad new rights grants or create replacement tokenizers before the maintainer decides. Retention is still an alternative if reviewers establish sufficiently strong rights evidence or a product requirement justifies the cost. No changes to the actual mode distribution at this stage. No unilateral risk acceptance, outreach or removal.

## 5. Proposed implementation/acceptance contract if authorized

- Extend exact curated profile with separate excluded_modes (schema version bump), validate two pinned paths and preserve upstream lock and retained Ace byte identities. Adjust required-file policy where necessary without weakening complete upstream archive validation. Build/overlay/fixture counts derive from selected profile. Explicitly remove the two mode files, not only hide UI. Preserve existing five worker, one theme, sixteen snippet exclusions.
- Remove both manual options from first-party UI. Resolve old saved mode IDs and manual/programmatic session/option entry points to ace/mode/text before loading. Preserve content, dirty/undo behavior, worker preference, other settings. Test completion callbacks and mode events; no silent hang or synthetic upstream vendor stub. Filter modelist modes/modesByName/path selection and extension UI routes in first-party policy (four observed embedded copies); audit all retained entry points and initialization order. Do not patch official ext bundle bytes silently. Direct module config loader for canonical string and typed-array IDs must have a coherent absent/fallback contract; do not claim it is a sandbox for arbitrary page JS.
- Audit reverse AMD dependencies, runtime module/string references, dynamic modelist consumers, stored settings, core and all retained extensions/modes/workers/snippets. Verify retained XML/HTML/SVG/JS helpers and YAML/JSON remain functional in cold and warm load orders. Treat legitimate names in unmodified modelist metadata as distinct from forbidden executable payload markers. No broad text-marker denial that breaks unrelated content.
- Move only exclusive mappings/relations/notices into historical archive with exact SHA/locations, update active NOTICE/inventory/SBOM, native/worker research gate boundaries, docs and risk disposition. Preserve source provenance and reviewer trail. Confirm references before moving notice files; no false positive classification of historical evidence as runtime or of generic license text as prohibited code. Update validators and regression tests without hiding previously mapped material. Do not close #9/#33/#37 by count alone.
- Source/wheel/sdist/Docker and every layer: explicit mode path 404, excluded module not in installed closure, marker/hash absence, no retained-path drift, test tampered overlay/layer and clean control. New E2E direct/simulated Ingress: .xq/.jq file open/edit/save text, restored preferences, manual selector absent, extension options/prompt/settings menu, programmatic setMode and config.loadModule, no excluded asset/worker/snippet requests, no external requests or CSP errors; repeated switching, cache upgrade/rollback, existing YAML diagnostics and SQL/Robot/GraphQL snippets. Update current tests that intentionally assert XQuery mode remains available (offline-dynamic and release-matrix) to explicitly assert fallback and keep all other exclusions' coverage. Separate real HAOS warm-cache upgrade/rollback from fixture; do not waive existing release gates.
- New exact-HEAD CI and actual artifact review; independent technical review and separate maintainer decision. Rollback must restore entire prior version (including profile, inventory, notices and cache identity); not mix incompatible assets.

## 6. R5.5b exact-HEAD verification (author-side)

[Offline 46400719473](https://github.com/undel-gh/hass-configurator/actions/runs/46400719473) 4/4, [rehearsal 46400719710](https://github.com/undel-gh/hass-configurator/actions/runs/46400719710) 1/1, [research 46400719284](https://github.com/undel-gh/hass-configurator/actions/runs/46400719284) 2/2 SUCCESS; Python log 141786176204: 224 tests in 14.517s, OK. Five actual archives downloaded and read, CRC clean, hashes matched published digests; decoded both Playwright report JSONs.

| Artifact | ID | SHA-256 |
| --- | --- | --- |
| source | 15368764501 | 71fbec5c057e293282f87c9bfeb0f4c7f07182f68c2be834f5ba62b899af39aa |
| installed/E2E | 15370205590 | ca608958694f58c4e308f105ffe9b49f2bcb915766664f8a406383cc6bbbf818 |
| rehearsal | 15369614042 | 6093bf4e53d1e120fdda9d0ea88af2e6b5128ee73997285af4fb6c8d7df06713 |
| native | 15369199256 | ecc345c96ec317f04f3c600d3f4f112e99d937c053e7b2c9f8987be9a995fdc8 |
| retained rebuild | 15369827917 | 7a6211c10619df455ddcdc26cca1007d48240325b69d300103a4ed8540e52b65 |

Actual reports: 55 SBOM components, 47 embedded records, 69 verified notices, 443 source files, 4 literal + 48 transformed relations; 473 curated Ace assets, 16 snippet exclusions, 5 worker exclusions, 1 theme exclusion. 574 installed app resources each (wheel/sdist/Docker), curated closure true; Docker lock_matches true, 10 layers/481 JS/no prohibited hits, runtime attempts empty. Browser installed 14/14, rehearsal 24/24, zero unexpected/flaky/skipped each. Rebuild exact-runtime-rebuild-match, five workers/16 contributing paths, no missing/unexpected paths. These are actual report checks, not a fresh local build, independent archive review or real Supervisor acceptance. No new-HEAD CI inherited.

## 7. Round 11 decision questions

Independently confirm bounded provenance and license scope, relative merits of retention vs both-mode exclusion, app mappings and module/metadata references, exclusive mappings and forecast counts; flag missing dependencies or user compatibility risks. Review R5.5a–c together with separate technical verdict and component-specific rights/disposition recommendations. A proposal endorsement is not implementation authorization. PR #36/#32 remain Draft/HOLD; issues #9/#24/#33/#34/#35/#37 remain open. No merge, P1/AT-12, full clearance, real HAOS or release signoff.

## R5.5c.2 update (2026-11-30)

See [Zorba and W3C grammar attribution](ACE_ZORBA_W3C_GRAMMAR_ATTRIBUTION.md). New Candillon evidence, Zorba corroboration and W3C 2015 announcement strengthen the retain option. Both-mode exclusion remains a fallback pending independent review and maintainer decision; do not implement it now. All gates remain open.

## R5.7c addendum — revised preferred proposal (2026-12-02)

See [ACE_EXIDE_REMEDIATION_ASSESSMENT.md](ACE_EXIDE_REMEDIATION_ASSESSMENT.md). Subsequent scoped XQLint/REx grants and Zorba/W3C attribution materially change the engineering tradeoff in section 4. Prefer retaining both language modes through scoped Meier permission or an explicitly approved physical removal/replacement of the four editing overrides, using separately established Ace APIs where sufficient. Full two-mode exclusion remains a fallback, not the current preferred proposal. This addendum does not authorize implementation, establish legal clearance, change existing retention, or remove any earlier evidence. The historical proposal's counts are not current. Exact W3C sources/notice capture, eXide rights and independent cumulative review remain gates.
