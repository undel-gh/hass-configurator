# R5.6b — TextMate, Cobalt and Dreamweaver lineage

Date: 2026-11-30. Baseline `32f5e16c361df3602d6d5681aa26b256d0fa98b2`. Status: research, proposed dispositions, independent review pending. All three themes remain retained-review-open; no final clearance or removal.

## TextMate / Mac Classic: separate Ace CSS from upstream input

The actual [renderer](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/virtual_renderer.js#L2425) initializes its theme to ./theme/textmate (blob 2e09a83968685d035d29fad348ee9ec199fd1977). Baseline native payload report explicitly locates ace/theme/textmate-css in ace.js; source/minified/unminified static equality true. theme-textmate.js contains wrapper, not the CSS. Removing only wrapper would not remove material. All three themes manually selectable in dev.html; no telemetry. TextMate is architectural dependency (not the app's Chrome/Monokai light/dark policy).

| Source | Git blob |
|---|---|
| [Early Ace CSS 2010-09-30](https://github.com/ajaxorg/ace/blob/140d80a15ea8bf28b605fed68d77acfa48a6acd9/src/ace/theme/tm.css) | 0bfb0beeeffdd258166f0d5cc5d20e7364c9ef5b |
| [2010-10-25](https://github.com/ajaxorg/ace/blob/242cfb76eb3eb68d3ad8806c98b1e79428eac336/src/ace/theme/tm.css) | 0310bcf1df54dbcea679a8cbfe045fb1bee3145c |
| [2010-11-09 renamed CSS](https://github.com/ajaxorg/ace/blob/2c0368ff6c914734fb27d9b7fce603bd059a10fc/lib/ace/theme/tm.css) | 4e999fa15cc7bffd4248c862ac7e9bca79c74f0c |
| [Tri-license wrapper 2010-11-18](https://github.com/ajaxorg/ace/blob/bb6854aeeb62efd0a5bf084175c170b100bcaa3c/lib/ace/theme/textmate.js) | 30689c8397d9a88a82da47a29da2bc1eb041cf04 |
| [BSD wrapper 2012-09-06](https://github.com/ajaxorg/ace/blob/8b971619b73f23df37c8ef915bd76d656b711943/lib/ace/theme/textmate.js) | 47bbae0b57a75e31a0dc22773e519e56e79b7afc |
| [TextMate Mac Classic 2007-06-11](https://github.com/textmate/themes.tmbundle/blob/c2fcd871773e33529fecd77fd484f8aa9b66fe8b/Themes/Mac%20Classic.tmTheme) | 4b789dfea34e1328a9b4a6fa4c7172aeb023310f |
| [Ace input 2010-11-05](https://github.com/ajaxorg/ace/blob/cba64d86be96864665b26e109603f021e1141e67/tool/tmthemes/Mac%20Classic.tmTheme) | same 4b789dfea34e1328a9b4a6fa4c7172aeb023310f |
| [2012-09-12 rename](https://github.com/ajaxorg/ace/commit/ecfdc5fbc4691b7d3933416b65da340768111f04) | same blob, zero input changes |
| [Current input](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/tool/tmthemes/Textmate%20%28Mac%20Classic%29.tmTheme) | same 4b789dfea34e1328a9b4a6fa4c7172aeb023310f |
| [Current CSS](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/textmate-css.js) | f9954255941a3f10c5a7d9e70b9de5edd836ffe7 |

Chronology: current name appeared in 2012, original imported under Mac Classic.tmTheme in cba64d86 (2010-11-05), same commit adding permissive tool/tmthemes/LICENSE (08f1380f3a9bce3135253bc69f5861dec3dcae17). Existing license reference and TextMate repository README 2011-11-12 (32d8f85a4c5f41b1fd636664c7a4ca776f511b9f) grant use/modification/distribution subject to file-specific exceptions. No own license markers found in inspected Mac Classic plist. No companion Mac Classic license in inspected 2011 tree. This supports repository-level terms but not proof of every pre-import permission or source origin. TextMate README postdates import. Not a claim that TextMate editor GPL covers these separately licensed themes.

[Historical discussion, 2006–2007](https://lists.macromates.com/hyperkitty/list/textmate@lists.macromates.com/thread/VN4JIEXY6NA57YWQ5LHGPDH5FOTTHKHE/): Odgaard attributes name and majority of colors to Chris Thomas; Thomas confirms inspiration from classic Mac editors, participates in color change; Jacob Rus describes selection adaptation, corroborating b2ca97e9 (2007-03-16, 7f4cd12d16993159ed68a31db3b208d3ba989673). Chris Thomas discussion is authorship/permission to contribute changes, not separate downstream BSD grant. 2011 Mac Classic snapshot 15108eaa8dd38e24e2a41c2ff493564b02415ebf differs from Ace's exact 2007 input.

CSS existed before imported reference; early Ace strings rgb(3,106,7), comments rgb(76,136,107), selection rgb(181,213,255) are present in Sept 2010 and current. Imported Mac Classic comment #0066FF italic, selection #4D97FF54: different values (alpha not composited by our comparison). At parent 021d169f and rename ecfdc5fb textmate.css Git blob identical c328b3aa6e152693af967b31f1c6e2e956b98a40; converter at ecfdc5fb comments out TextMate and Dreamweaver, still disabled current. No exact replay of all earlier sources, no proof Mac Classic had no influence. Recommend retain and keep elevated review priority. If needed, address Ace/TextMate maintainers and original contributors about early CSS inspiration/permissions, not demand blanket relicensing. Spaced-path Mac Classic evidence is documentary only; no new encoded URL exceptions in validator or embedded evidence. Existing native research and source pins unaffected.

## Dreamweaver: prior Ace contribution, reference added later

[Initial commit 4e2764df](https://github.com/ajaxorg/ace/commit/4e2764dfdd4029f7c71f603809db9ff5e3afb0cd) 2011-12-12, Adam Jimenez, inline CSS `727910f3f9a710408cdd0b7a7d878cefbdae4f20`. Header credits Jimenez as contributor and declares MPL 1.1/GPL 2.0/LGPL 2.1 for file. Initial prefix .ace-tm, later .ace-dreamweaver. Many identical rules to TextMate, with targeted PHP/HTML color differences. [BSD wrapper 2012-09-06](https://github.com/ajaxorg/ace/blob/8b971619b73f23df37c8ef915bd76d656b711943/lib/ace/theme/dreamweaver.js) 25a7fcba3157c7004746b1d128d9077b3523b48e. No individual CLA receipt or separately executed BSD grant established.
[Jim Isaacs plist added 2012-09-12](https://github.com/ajaxorg/ace/blob/ecfdc5fbc4691b7d3933416b65da340768111f04/tool/tmthemes/Dreamweaver.tmTheme) 466863af2208c84a2ee4b54f378f9945331ba85a, unchanged current, no explicit license in inspected plist. Parent 021d169f and addition ecfdc5fb dreamweaver.css identical blob de6056fc008e442657da9d36ff3e924253226997. Converter entry commented out at ecfdc5fb and current. Current CSS blob 0b85ca4dc189f8f5e707e4486c28d9eef0b40677. The contemporaneous addition of reference plist did not change CSS. No evidence that this input was the actual source for Jimenez's earlier implementation; cannot rule out earlier use without independent lineage evidence.

### Bounded comparative checks (documentary, not CI comparators)

Palette extraction: strip CSS comments and url(...) values; extract case-insensitive HEX 3–8 digits, rgb/rgba and named white/black/red/blue. Lowercase, strip spaces, expand short HEX, map names and integer rgb to 6-digit HEX; keep rgba normalized as text. For plist remove XML comments, extract HEX strings only, same HEX normalization. No alpha compositing, rule mapping or semantic CSS parse. Results:

| Comparison (first / second) | Distinct first / second | Shared |
|---|---:|---:|
| Ace TextMate 2010-11-09 / current | 26 / 36 | 22 |
| Ace TextMate 2012-09-12 / current | 38 / 36 | 36 |
| Mac Classic imported input / current TextMate | 31 / 36 | 18 |
| Jimenez initial / current Dreamweaver | 34 / 34 | 32 |
| Ace Dreamweaver 2012-09-12 / current | 35 / 34 | 33 |
| Isaacs plist / current Dreamweaver | 30 / 34 | 3 |
| Current TextMate / current Dreamweaver | 36 / 34 | 27 |

Declaration probe: extract inline literal by removing line-continuation backslash/newline; current template literal by stripping wrapper; strip comments, replace url(...) with URL and omit URL-bearing rules. Regex simple non-nested rule blocks; expand comma selectors, replace .ace-tm and .ace-dreamweaver prefix with .THEME, remove descendant .ace_line; normalize whitespace and known old underscore spelling in active_line/gutter_active_line/xml_pe/print_margin/indent_guide/text_layer/marker_layer/selected_word tokens to hyphen spelling (retain ace_ prefix); sort nonempty declarations after lowercase and whitespace removal. Last occurrence per selector wins. No CSS grammar, cascade or color semantic normalization.

| Comparison | Unique selectors first / second | Shared | Equal normalized declarations |
|---|---:|---:|---:|
| Jimenez initial / current Dreamweaver | 46 / 43 | 37 | 35 |
| 2012 TextMate / current | 41 / 38 | 34 | 33 |
| Current TextMate / Dreamweaver | 38 / 43 | 36 | 27 |
| TextMate 3b7871ce (2011-12-20, after Jimenez addition) / initial Dreamweaver | 38 / 46 | 37 | 30 |

Last comparison is structural similarity, not causal pre-Jimenez evidence. Seven current Dreamweaver-only selectors vs current TextMate are PHP tag and six HTML tag subcategories (anchor/form/image/script/style/table); all seven in initial Jimenez source. Other initial/current shared selector differences gutter/cursor; current-only six include root/fold/storage/heading/list/gutter-active-line. Evidence supports early Ace implementation rather than later Isaacs reference as the direct current source. Palette counts alone do not prove absence of all copyrighted expression. Recommend retain; downgrade Dreamweaver to standard priority subject to independent review; defer contacting Isaacs unless retained material identified. If necessary seek narrow clarification from original Ace contributor Jimenez or Ace maintainers. Do not equate visual similarity with copying Adobe code.

## Cobalt and Slate: actual external lineage remains open

[Jacob Rus original contribution](https://github.com/textmate/themes.tmbundle/blob/1460c67affd930b7ee5d75346719eca10f38e304/Themes/Cobalt.tmTheme) 2006-07-03 (21aea24e85732c2d588db8de8d32190a73c6c1d2) explicitly credits Wilson Miner Slate as basis. Later Rus edits 2006-10-29, 2007-10-02; author key restored 16c607bf. [2009 snapshot](https://github.com/textmate/themes.tmbundle/blob/0635502e6a3c8ca63c05cb80cdcb372a9c1340ce/Themes/Cobalt.tmTheme) 3c685f253c723122c55800f7ce7ee7374963c428 matches Ace 2010 import and current input byte-for-byte; converter active. Baseline native report confirms source-to-bundle static equality (not entire input regeneration). Current CSS c03a84d41aec8e661a6729bd394e24366343267f. Original 2006 background #001B33, caret #B8CBE7, selection #805740BF; later #002240, #FFFFFF, #B36539BF, retained in adapted current CSS (selection rgba(179,101,57,0.75)). Scope/color changes documented; do not infer Slate residual percentage without original.

[Wilson Miner announcement](https://lists.macromates.com/hyperkitty/list/textmate@lists.macromates.com/latest?count=100&page=87), subject tmTheme: Slate, says shared a personal theme. [Contemporaneous May 2006 discussion](https://lists.macromates.com/hyperkitty/list/textmate@lists.macromates.com/thread/6GKJDEZ7FM3G2DFIH5ZMW2QYQW23XOIP/?sort=date) identifies Cobalt as a modified Slate. BSD statement in that thread concerns separate Code Styler tool, not a Slate license. Original attachment/terms not retrieved; later unrelated Slate schemes not treated as original. Positive TextMate directory/repository grant evidence for Cobalt as contributed, but no established specific Miner permission. Public contact at [Wilson Miner's official website](https://wilsonminer.com/); Jacob Rus GitHub identity jrus linked by historical commit author metadata. One bounded clarification attempt to Rus and Miner if authorized: original Slate source/terms, scope of modifications, own-material downstream permission and notices. No author outreach sent, no assumption of current activity. Cobalt optional dark theme, prefer preserve if adequate evidence, otherwise consider separately authorized exclusion. Do not contact unrelated modern Cobalt/Cobalt2 authors.

## Evidence and baseline verification

14 new immutable unencoded URL/marker pins in existing theme review record from retrieved files. Mac Classic spaced filenames recorded here with exact blobs; no allowlist change or new transformed relation. Matrix and readable counterpart updated for exactly three rows; Dreamweaver elevated -> standard only. No added notices, records, version/PURL, runtime/vendor/profile/lock change. Independent review of comparison method, original rights and attribution remains open.

Exact previous HEAD `32f5e16c361df3602d6d5681aa26b256d0fa98b2`: Offline 46426222781 4/4, rehearsal 46426221365 1/1, research 46426221276 2/2 SUCCESS. Python job 141873750013: 226 tests in 13.583s. Actual five archives downloaded, CRC and SHA-256 verified; JSON and embedded Playwright reports read:

| Artifact | ID | SHA-256 |
|---|---:|---|
| source | 15381412011 | c31c262f69c67b1995d063c7b016da579fbc5802936278ac450e0a96b78a190e |
| installed/E2E | 15381577019 | e7d05cdb3ef9f5d578e3fe0275e6784d1807801e8494d5d3b9987f4019e0c814 |
| rehearsal | 15382630344 | fda7d3c772954154813faf85652d0090ad7283edc3cd95c18c143659512d588e |
| native | 15382690055 | fe99473d277f3f79c9cd3f8a3b685d71e2757a737fe61ef3095b415acff8f872 |
| rebuild | 15382625048 | 609ca909b0e599aaea6580d238398875f74649d02d67bf40d475125c9bbdd2d0 |

Actual 56 SBOM components, 48 records, 72 notices, 463 upstream source files, 4 literal +48 transformed relations, 473 curated Ace assets; wheel/sdist/Docker each 577 app resources and 5 first-party, curated closure true. Docker lock true, 10 layers /481 JS /zero hits, runtime attempts empty. Browser 14/14 and 24/24 expected, no unexpected/flaky/skipped. Native 47 theme static equality; TextMate CSS container ace.js confirmed. Worker rebuild exact 5/16 paths, no missing/unexpected. Author-side report checks, not independent review or real HAOS. New exact HEAD CI/artifacts pending. PR #36/#32 Draft/HOLD; #9/#24/#33/#34/#35/#37 remain open.

## R5.6c / R5.6c.2 — Legacy GitHub and GitHub Dark

Baseline c9921e780e1afbb368994fd3af221ff16e437443; research and bounded attribution, not final rights clearance. [Ace PR #799](https://github.com/ajaxorg/ace/pull/799), June 2012, bootstraponline, explicitly describes GitHub Pygments CSS for Gollum live preview. Initial CSS commit 426de684 names GitHub default Pygments template and Ace TextMate cursor/selection. Current CSS retains this comment. Gollum v2.0.0 (2012-05-06) template.css and root MIT LICENSE retrieved at d817a4fd; copyright Tom Preston-Werner, Rick Olson. Representative token declarations match (strings #d14, numbers #099, comments #998 italic, builtins #0086B3, regex #009926, variable teal/#008080, bold keywords). Not an exact-source proof. The Gollum CSS explicitly credits [PR #191](https://github.com/gollum/gollum/pull/191) and commit 5df09477; contributor eboto describes importing Smeagol selectors. PR closed without formal merge, but referenced declarations are present in release. Exact immediate source, Smeagol source/rights and possible earlier GitHub inputs remain open; Gollum root MIT is positive evidence but not blanket clearance. No new Gollum component or notice asserted until retained material and rights scope are reviewed.

[GitHub Dark PR #5154](https://github.com/ajaxorg/ace/pull/5154), bhagyajkumar, merged 2023-05-12 at 3f29428f, explicit contribution grant. Original CSS and current CSS identical blob 116ab49a9449e6b59f46b868ed7a5050a6467a1a. Pre-PR base c6ec82cb Tomorrow Night Blue CSS blob b801bf5da7d80179fc2ffb39a1571c155b940775 equals current Tomorrow Night Blue. Comparison strips comments and JS template delimiters, extracts simple non-nested CSS blocks, expands comma selectors, replaces initial theme prefix with .THEME, normalizes whitespace, lowercases declarations, sorts semicolon-separated declarations; last occurrence per selector wins. 42/42 Tomorrow selectors shared with 44 GitHub Dark selectors, 29 equal normalized declaration sets, both indent PNG data URIs identical. Legacy GitHub initial/current 18/30 selectors, 10 shared, 9 equal by same method. Not a full CSS semantic comparison. GitHub Dark changes include background #24292e, keyword #ff7b72, operator #79c0ff, string #9fcef6. These palette values do not establish exact Primer source or license; residual provenance review open. Extend existing Tomorrow MIT notice to retained Tomorrow-derived material in GitHub Dark, not entire theme. No new version, PURL or license for residual material. Both themes retained-review-open/elevated.

Seven evidence pins verified against retrieved Git blobs and markers:
- [Source](https://github.com/ajaxorg/ace/blob/426de684c4c1a75d65acb1d2fc4567c7e60ce86b/lib/ace/theme/github.css) — `5f1ab474126109aca81bbe4df17dbb84061b50ea`, marker `github's default pygments highlighter template`
- [Source](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/github-css.js) — `ecc574d0f45d3c2ed2c9317726a567e61bb72ca7`, marker `github's default pygments highlighter template`
- [Source](https://github.com/gollum/gollum/blob/d817a4fdb6de156c937c1a449be15af9ead1915d/lib/gollum/frontend/public/gollum/css/template.css) — `398546f2fa9699e132590991cf26fb9c3cdcb248`, marker `Highlight rules from pull req 191`
- [Source](https://github.com/gollum/gollum/blob/d817a4fdb6de156c937c1a449be15af9ead1915d/LICENSE) — `54f55516adc9099ad9699e2ad6b1fbbca5759a11`, marker `Tom Preston-Werner, Rick Olson`
- [Source](https://github.com/ajaxorg/ace/blob/c6ec82cbc0d5dce01cc8fa236cb27fb1fc9d159d/src/theme/tomorrow_night_blue.css.js) — `b801bf5da7d80179fc2ffb39a1571c155b940775`, marker `#002451`
- [Source](https://github.com/ajaxorg/ace/blob/3f29428f1d9e6c1c16d1d37be8e54e6b435a6a05/src/theme/github_dark.css.js) — `116ab49a9449e6b59f46b868ed7a5050a6467a1a`, marker `#24292e`
- [Source](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/github_dark-css.js) — `116ab49a9449e6b59f46b868ed7a5050a6467a1a`, marker `#24292e`

No runtime/vendor/profile change, no author outreach or release clearance. Baseline workflow success previously confirmed; archive contents not inspected in this increment. New CI pending. PR #36/#32 Draft/HOLD; existing issue gates unchanged.

## R5.6c.3 — Smeagol provenance and residual GitHub Dark palette

Baseline 8669a8b805c83b8cabb58357ed7b4f38a8fa00fb. [Gollum #191 comment](https://github.com/gollum/gollum/pull/191#issuecomment-5058380) by bootstraponline (same account ID 1173057 as Ace PR #799) on 2012-04-10 identifies actual inclusion commit 0bc883ee (2011-11-22, production Gollum CSS). Its diff credits #191. [Gollum #190 comment](https://github.com/gollum/gollum/issues/190#issuecomment-1927168) by eboto explicitly describes adaptation from Smeagol HEAD. Rubyworks/smeagol historical README describes read-only Gollum server; page.mustache references /smeagol/pygment.css. Actual file at 2fcbf222 (2011-04-15), blob e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034. Extract simple CSS rule blocks matching .highlight from Smeagol and #template .highlight from Gollum v2.0.0; remove #template prefix, whitespace, lowercase. All 60 Smeagol normalized blocks present in 61 Gollum blocks (extra pre formatting rule); no unmatched Smeagol blocks. This is strong lineage evidence, not proof of exact August HEAD or ownership of original GitHub colors. README at b1f51f0e (2012-06-13) declares copyright 2009 Ben Johnson, Rubyworks and BSD-2-Clause; CSS at that commit is the identical blob. Declaration predates Ace merge by one day, but postdates Gollum import and Ace PR creation. Earlier root LICENSE/README/gemspec probes did not establish express terms. Earlier CSS origin and grant scope remain open. No new Smeagol/Gollum notice asserted yet; independent review of retained expression and notice requirements needed.

GitHub VS Code Theme v6.3.4 (2023-03-28) MIT, package.json pins Primer Primitives 7.10.0. Generated themes/*.json absent at source ref; src/index.js generates them. Classic colors.json gray[9] = #24292e (before reversal for dark); Primer Primitives v7.10.0 (2022-10-17) MIT dark scale red[3] = #ff7b72, blue[2] = #79c0ff. #9fcef6 not present in the two inspected base palettes; no full theme generation or exhaustive variant search. Three of four novel hex values match pre-existing MIT palette values; not evidence of exact source or copying beyond color values. PR #5154 review discussion confirms author had duplicate ace-github selectors removed, but gives no external palette source. Preserve existing Tomorrow attribution; do not extend Primer component on palette matches alone. Both dispositions remain elevated/retained-review-open.

Nine documentary evidence pins verified against retrieved Git blobs and markers:
- [Source](https://github.com/gollum/gollum/blob/0bc883ee295cb4cf07f546bbb86d45227cbd1e27/lib/gollum/frontend/public/css/template.css) — `b02e367d37f191cb90ff895888c84164c1d7744b`, marker `Highlight rules from pull req 191`
- [Source](https://github.com/rubyworks/smeagol/blob/2fcbf2221ed55617093e71d694f2c93ec41efb5d/lib/smeagol/public/smeagol/pygment.css) — `e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034`, marker `#009926`
- [Source](https://github.com/rubyworks/smeagol/blob/b1f51f0ebd164faac32d40a89c96b2a963ce3125/lib/smeagol/public/smeagol/pygment.css) — `e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034`, marker `#009926`
- [Source](https://github.com/rubyworks/smeagol/blob/b1f51f0ebd164faac32d40a89c96b2a963ce3125/README.md) — `0f0527c3240757d8c81d0ed5a8275db95ca01f9b`, marker `BSD-2-Clause`
- [Source](https://github.com/primer/github-vscode-theme/blob/38b50d41bdc6b190b7351e220956af043221d763/src/classic/colors.json) — `56b4c173dbb931fea43ca95f7deada58a543a998`, marker `#24292e`
- [Source](https://github.com/primer/github-vscode-theme/blob/38b50d41bdc6b190b7351e220956af043221d763/LICENSE) — `fcc8ec1341626589ac053947aea5279928966bc3`, marker `2020 Primer`
- [Source](https://github.com/primer/github-vscode-theme/blob/38b50d41bdc6b190b7351e220956af043221d763/package.json) — `9ba47ac5951a4b5e8b89729090a788ad73778d85`, marker `7.10.0`
- [Source](https://github.com/primer/primitives/blob/f82864eb33c37f8624704bd996bc21b97d3c311b/data/colors/themes/dark.ts) — `06235c0c900f13126ee2e8b921ba8600a6d55e30`, marker `#ff7b72`
- [Source](https://github.com/primer/primitives/blob/f82864eb33c37f8624704bd996bc21b97d3c311b/LICENSE) — `71fbac5e246c19f450ff5e19d191906e5ddba3cd`, marker `2018 GitHub Inc.`

No new runtime locations, notices, component IDs or payload modifications. Baseline research/rehearsal workflows success, Offline foundation in progress at last query; no archive inspection or local suite run. No final clearance, no author outreach, PR #36/#32 Draft/HOLD.

## R5.6c closeout — scoped attribution and proposed dispositions

Baseline e17f22f61a170eb99d85063dd8a882511fc1463b, three workflows completed SUCCESS (46435754579, 46435754601, 46435754720); archive contents not inspected. Path-filtered Smeagol commit history at April 2011 ref identifies initial [028da939](https://github.com/rubyworks/smeagol/commit/028da939b1c5699f806ce8280dc40150440c5631), 2010-09-17, Ben Johnson (benbjohnson), Basic functionality working. Adds all 60 lines at once. Exact blob e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034 matches April 2011 and June 2012 declaration snapshot. No separate license in initial tree identified; no direct upstream CSS grant in initial patch. Add conservative Gollum MIT whole-file notice and Smeagol exact copyright/license declaration excerpt plus unmodified SPDX BSD-2-Clause template; see NOTICE and embedded inventory. This is partial attribution to retained highlighting declarations, not an assertion of precise direct input or blanket rights. Do not infer retrospective permission at 2011 import. Keep Legacy GitHub elevated pending bounded clarification from bootstraponline or Ben Johnson and independent review. GitHub Dark proposed standard priority, retained-review-open: Tomorrow-derived notice already mapped; contribution grant and historical MIT palette matches support retention. #9fcef6 remains unresolved; isolated RGB value not treated as standalone blocker absent evidence of additional retained expression. No new Primer component mapping or outreach. Independent reviewer must assess this recommendation, not treated as final clearance. Both themes retained; no runtime, vendor, profile, dependency or lock changes. Two partial source-family records, three notice files, one regression test. PR #36/#32 Draft/HOLD; existing issue gates unchanged.

## R5.6d.1 — Kuroir exclusion and outreach record (2026-11-30)

Maintainer decision: physically exclude optional Kuroir, given unresolved Stanley Rost source/Ricalde adaptation rights and low expected utility of further contact attempts. No finding of infringement. Historical pins retained in inventory evidence and docs/history/ace-theme-exclusions.json; active location removed. Full upstream lock unchanged. Curated runtime 472 Ace assets, 492 vendor resources, 46 themes. Saved Kuroir preference maps to Chrome; krTheme continues to map to Monokai. No restoration without independent rights reassessment and explicit approval. Five other public author requests verified on 2026-11-30 (no replies at verification):

- Monokai: https://github.com/Monokai/monokai/issues/2
- Cobalt / Jacob Rus: https://github.com/textmate/themes.tmbundle/issues/16
- Legacy GitHub: https://github.com/ajaxorg/ace/pull/799#issuecomment-7282129784
- Smeagol: https://github.com/rubyworks/smeagol/issues/55
- Xcode: https://github.com/crmne/jekyll-vitepress-theme/issues/49
- Slate / Wilson Miner: email sent as reported by maintainer; not independently inspected, no private address or correspondence stored.

Silence is neither consent nor refusal. GitHub Dark remains standard/review-open; all prior gates remain. Baseline 22d24c4d workflows 46438752482, 46438752938, 46438752315 completed SUCCESS; archives not inspected. New CI pending; no local checkout/network test executed. PR #36/#32 Draft/HOLD.

## R5.6d.3 — Upstream comparison and proportional review policy

[Comparative baseline and policy](ACE_THEME_PROPORTIONAL_REVIEW.md) records immutable official File Editor, original HASS Configurator and Ace Builds references, bounded evidence thresholds and R5.6e grouped work queue. No disposition, license, inventory, runtime or release-gate change.

## R5.6e.1 — Cloud9 and Cloud Editor family assessment

See [ACE_CLOUD_THEME_RESEARCH.md](ACE_CLOUD_THEME_RESEARCH.md). Historical 2016/2021 c9 SDK copies and nested BSD license recovered; Cloud9 Day linked to TextMate elevated review; scoped Tomorrow MIT attribution extended to both night variants. Cloud Editor initial and later changes, historical Cloudscape palette and downstream adoption examined without inferring an Apache code import. Five payloads match exact Ace build and static source CSS. No exclusion, new outreach or release clearance.

## R5.6e.2 — Historical TextMate family assessment

See [ACE_TEXTMATE_FAMILY_RESEARCH.md](ACE_TEXTMATE_FAMILY_RESEARCH.md). Twelve exact source/build/vendor payload checks, author and collection histories, scoped directory-license analysis and manual iPlastic port traced. Nine proposed elevated, three standard; no exclusion or new grant. Existing review-only component extended; no new notice file or library mapping.

## R5.6e.2a — Clouds / idleFingers historical publications

See [ACE_CLOUDS_IDLEFINGERS_RESEARCH.md](ACE_CLOUDS_IDLEFINGERS_RESEARCH.md). Direct 2014 Fred LeBlanc contextual permission for Atom port and requested credit recovered; actual MIT-declared port verified, not a general grant. Exact idleFingers author input evolution reproduced; original grant unresolved. No new outreach/exclusion or clearance.

## R5.6e.2b / R5.6e.2b.1 — iPlastic and ICC inventory

See [ACE_IPLASTIC_ICC_RESEARCH.md](ACE_IPLASTIC_ICC_RESEARCH.md). Official Sublime legacy input equals historical TextMate input; historical CLA policy pinned, executed agreement and exact personal modification open. Three PNGs traced to 2015/2022. Exact HP sRGB profile identified and inventoried as a review record; 46 themes inspected, one iCCP occurrence. Local candidate strips only iCCP; no runtime change. Source scan CI and remediation gates pending.

## R5.6e.2f.2 — Slate historical source recovered

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) pins supplied
raw Slate (a659888c42b451f36e981bdea7e815894397ec37), 35 settings,
no explicit grant. The 2006 Cobalt input shares 32 scope identifiers
and 14 equal full settings; current input shares 28/10. Current CSS
retains #EB939A support.constant and #9EFFFF meta.tag corresponding
to Slate, with renamed tag scope. No exact original attachment
date or scope-specific permission proven. Retain/elevated/review-open;
earlier correspondence remains open, no new outreach.

## R5.6c.4 — Smeagol maintainer clarification and historical Gollum MIT attribution reconciliation

2026-12-09, exact baseline `cf414c96ec28b97a7fa0353898c7fad659313db4`. Research/attribution refinement only; no clearance, runtime, license identity or distribution change; PR #36/#32 Draft/HOLD. Existing [Smeagol #55 reply](https://github.com/rubyunworks/smeagol/issues/55#issuecomment-7545196565), author @trans (CONTRIBUTOR, GitHub user ID 23423), 2026-12-09 08:32:55Z created/updated, comment 7545196565. The issue is open and locked, one comment. The original issue asked about source, terms, BSD scope and notices; repository transferred/renamed to rubyunworks/smeagol. The reply does not remember actual source acquisition, says Ben Johnson added file 2010-09-17, identifies 59/60 matching GitHub-style rules, says copying from github.com is a guess, knows no separate production CSS license, recommends Gollum MIT and explains Smeagol BSD meant project-wide only within held rights. This is an informed historical clarification, not a new rights grant. @trans is independently the author/account of [2012 BSD declaration commit](https://github.com/rubyunworks/smeagol/commit/b1f51f0ebd164faac32d40a89c96b2a963ce3125). Do not attribute Ben Johnson's actual acquisition or third-party authority to this reply. No new request sent; existing [Ace #799 inquiry](https://github.com/ajaxorg/ace/pull/799#issuecomment-7282129784) remains unanswered at observation.

### Earlier original-publication and MIT authority evidence

| Source / commit | Git blob | Observation |
| --- | --- | --- |
| [mojombo 2008-12-14](https://github.com/mojombo/mojombo.github.io/commit/79eb90d386ce1b66f8ec54fa4ac5099bd4f545dd), css/syntax.css | 2774b7649263d005cb3f20fe10433b2b4a38331c | Commit author/account Tom Preston-Werner / mojombo, adds CSS |
| [Gollum 2010-07-08](https://github.com/gollum/gollum/commit/3ceae59524d01b9673079c2fba54d170893a00fd), lib/gollum/frontend/public/css/syntax.css | 2774b7649263d005cb3f20fe10433b2b4a38331c | Same author/account, identical bytes |
| [Gollum 2010-07-13](https://github.com/gollum/gollum/commit/eff6ee1323f8df74ed3cc4136673984df3ad2bbd), LICENSE | 54f55516adc9099ad9699e2ad6b1fbbca5759a11 | Same author/account adds MIT, copyright Tom Preston-Werner, Rick Olson; stylesheet at same commit still identical |
| [Gollum v2.0.0 LICENSE](https://github.com/gollum/gollum/blob/d817a4fdb6de156c937c1a449be15af9ead1915d/LICENSE) | 54f55516adc9099ad9699e2ad6b1fbbca5759a11 | Exact same notice and exact shipped gollum-theme-mit.txt |
| [Smeagol 2010-09-17](https://github.com/rubyunworks/smeagol/blob/028da939b1c5699f806ce8280dc40150440c5631/lib/smeagol/public/smeagol/pygment.css) and [2012-06-13](https://github.com/rubyunworks/smeagol/blob/b1f51f0ebd164faac32d40a89c96b2a963ce3125/lib/smeagol/public/smeagol/pygment.css) | e24ea3ec6adaccc4a3cb54fea3067a0f4fee8034 | Identical file, first added after Gollum MIT declaration |

Path-filtered histories observed 2026-12-09: original CSS addition 2008-12-14, Gollum CSS 2010-07-08 and 2010-08-04 compare-view addition (.gc), LICENSE addition 2010-07-13, no LICENSE.txt history in bounded interval. Earlier Gollum tree at 2010-07-08 lacked root LICENSE; no assertion earlier public posting was itself permissively licensed. The same account publishes identical material and adds MIT before Smeagol/Ace imports; strong positive authority evidence for the published Gollum copy, not proof of all prior production GitHub sources or copyright ownership. The 2012 BSD declaration is not the first available permissive route. Canonical moved Smeagol repository URLs updated in embedded evidence and notice source locator; notice bytes unchanged.

### Retained rule census

Reproduced exact early CSS identity and 59/60 Smeagol equality by stripping comments, normalizing selector whitespace, declaration order, hex case/shortening; only .highlight .gu differs (#aaa vs #800080 + bold). All 60 Smeagol rules appear in Gollum v2.0.0 (61 total including pre rule). Initial Ace 2012 has 18 expanded selectors; current 30. Current CSS is decoded from pinned delivered b76a63993fd1f370f6f3db280623cc387e7db01a, full pinned source comparison in new CLI (CI pending). Mapped all 13 current syntax selectors and root background to 16 role/property occurrences; 13 equal both early MIT and Smeagol, three not equal: class teal vs #458; support function #0086B3 vs #900; regex explicit normal vs unspecified. Semantic analogues, especially parentheses/operator and builtin roles, not exact input proof. Root foreground and 16 UI selectors (cursor, gutter, selection, active line, bracket, guides etc.) separately classified, not inferred from Pygments. The .gu-specific purple/bold rule has no heading selector or exact purple value in initial/current Ace CSS; #aaa in gutter is a different role. This is bounded absence of a witness, not arbitrary semantic absence. No independently retained Smeagol-specific rule established by this comparison. The port source credits TextMate selection/cursor and GitHub Pygments; bootstraponline said CLA sent on [2012-06-11](https://github.com/ajaxorg/ace/pull/799#issuecomment-6250229), maintainer indicated CLA issues solved when merging. No inspected signed document or third-party grant inferred.

### Disposition and reproducible validation

Gollum MIT becomes primary scoped attribution for common retained highlighting roles. Preserve exact Gollum MIT notice and both Smeagol BSD reference files unchanged; Smeagol partial library record remains conservative historical attribution until independent reviewer accepts reclassification/removal, not proof of separate rights over upstream GitHub CSS. Update two embedded notes and add three exact early evidence pins to Gollum; no new component, license, ecosystem, version, PURL or OSV identity, no generated NOTICE index field change. Legacy GitHub proposed standard retention review, retained-review-open; preserve existing Ace port and Smeagol contact IDs, no new outreach. Exact immediate port source and earlier production CSS source not established; no material distinct Smeagol expression found, no adverse specific grant evidence in this bounded investigation. Independent assessment of authority/scope, UI origin, record classification and actual notice/BOM acceptance remains necessary. No whole-theme MIT clearance and no change to GitHub Dark/Light Default.

New `scripts/research_legacy_github_mit.py` pins 11 upstream occurrences, checks exact shipped MIT and Smeagol declaration excerpt, initial/current role census, decoded carrier equality and bounded .gu negative witnesses; regression tests cover normalization and duplicate rejection. Isolated connector-source comparisons confirmed historical counts and 13/16 role values, new Python CLI/full CI not yet executed at new HEAD. R5.9a.5.3 baseline #564 source ZIP 16189835117 verified 315329 bytes, SHA-256 3f66ad0f056d38b0930f3e3d0263e0bd424ca7ff72fda831cc011307390ea0cb, 19/19 CRC; actual lineage and combined migration JSON exact cf414c96, 27 color role rows and 211 combined model checks; Python failed only at stale R5.9 themes pin (410 tests, one setUpClass error), other jobs and rehearsal #221/retained #206 success. Rebind three changed register pins, synchronize linked Dracula and current Smeagol observation, update combined research embedded pin; preserve all gates. No local full checkout or new exact CI/ZIP yet.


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
