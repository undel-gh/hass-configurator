# R5.7d.1 — Residual census inspection and lead classification

Date: 2026-12-02. Exact inspected HEAD `7e6446f419df6ed81c6450ef194af26eee3f655f`. Initial census triage, not complete historical research or license clearance. Both PRs Draft/HOLD.

## Evidence custody and counts

Downloaded [native artifact 15593558463](https://github.com/undel-gh/hass-configurator/actions/runs/46864298215/artifacts/15593558463).
ZIP SHA-256 ece0fc09c9271c5164e21753c4334cae9dce7500c465e9113b5203fbc2bf2d46 matches GitHub metadata; ZIP CRC clean. Two members:
- residual-attribution.json (886014 bytes), SHA-256 008acd18fee8b3a2cf5f8cfc90f46b219ca9cb9f1fe92ab40e4aa329a5f43118; parsed and inspected.
- native-payloads.json (982475); SHA-256 e97d69f4e1cd88a788f89dcc51cda92ddb66d1747391206213398e5683e7587b. Actual length 982475 bytes; hashed, not fully re-reviewed here.

Residual report source_checkout equals exact HEAD; Ace source 68d7fd1c0f5ac50cdb610bf06b86074eab3be652, npm SHA-256 5260354a14533fa8e94572597b1ff53025b1bb0a9b2e25d50ecf2a01e57aa9e0. 202 modes, 27 extensions, 4 keybindings in both forms; 233/233 same lexical module ID lists. 492 unique module IDs, 492 one-path candidates, zero ambiguous/unmapped, 512 tracked source files (492 mapped candidates, 20 extra). These are lexical mappings, not AST or source-rebuild results. No code executed by inspection. Source 1182 marker rows across 169 files (historical libraries 323, URL/reference 307, provenance 231, rights 201, editor lineage 120). Of these 672 rows in 162 mapped-candidate files, 510 in 7 extra files. Plain 769 rows /114 assets, delivered 64/55. First match per class/line, bounded excerpts, false positives; not a count of components. Read grouped excerpts and classified concrete source-family leads below; remaining generic hits and silent sources not individually cleared. No blanket absence conclusion.

## Prior markers and extra source paths

Only XQuery and JSONiq hit old literal marker groups in either published form of the 233 targets. Source-only hits: CoffeeScript compiler 2.2.1 and full XQLint including Lodash and REx v5.33 in extra source files lib/ace/mode/coffee/coffee.js and lib/ace/mode/xquery/xqlint.js; coffee_worker.js, xquery_worker.js and xquery/Readme.md extra. Retained lexer modules are separately mapped (REx v5.30). Extra source files are not proof of shipping; core helpers among 20 extra may occur in ace.js outside this target census. The other 15 extra paths: src/ext/error_marker.js; src/keyboard/{gutter_handler,hash_handler,keybinding,textarea,textinput}.js; src/mode/{behaviour,behaviour/cstyle,behaviour/liquid,folding/fold_mode,js_regex_highlight_rules,jsx_highlight_rules,text,text_highlight_rules,tsx_highlight_rules}.js. The two mapped historical-library *broad* hits are AQL keyword json_parse and SJS comment "disable jshint", not embedded parser/linter evidence. All 14 historical notice references stay until whole-family reconciliation. No VEX or full absence claim.

Only external require candidates in both target forms are ext-emmet.js actions, resources, tabStops, utils; in adapter source these are emmet.require calls, not proof of bundling npm packages. Dynamic loading policy and actual dependency closure remain separate.

## Research queue: program code and substantive documentation

| Lead | Evidence / retained container | Disposition |
| --- | --- | --- |
| CodeMirror Vim | existing scoped MIT record | R5.7d.2 initial import/update chronology |
| VS Code diff | existing scoped MIT record, generated 2362-line prefix | R5.7d.3 original revision, npm archive, nested notice scope and CI mismatch |
| Emmet Sublime | existing review-only record | R5.7d.4 historical grant and core loading |
| RStudio | eight mapped src/mode sources r, r_highlight_rules, rdoc, rdoc_highlight_rules, rhtml, rhtml_highlight_rules, tex, tex_highlight_rules; four containers mode-r, mode-rdoc, mode-rhtml, mode-tex | R5.7d.5a source headers, copyright/terms, history and notice closure |
| Indent_Finder | src/ext/whitespace.js a0b08dbaac76c3afbc5a9b39ae91cba1296dee88 line 20, $detectIndentation, explicit http://www.freehackers.org/Indent_Finder | R5.7d.5b upstream history, algorithm vs copied expression; app use / remediation assessment |
| PHP completions | src/mode/php_completions.js 675f0d079ca3a86f289442fbb2ec173bd4f1411f, descriptive prose and function signatures; mode-php.js and mode-php_laravel_blade.js | R5.7d.5c original data/doc source, terms and comparison; not equate with old php-parser |
| ABAP | src/mode/abap_highlight_rules.js 26a40aa72abdaaebae2f158dab0549604cf9352c quotes Vim ABAP syntax revision 2.1, maintainer Marius Piedallu van Wyk, 2012 Oct 23 | R5.7d.5d exact Vim source and license scope |
| XML/HTML spec references | src/mode/xml_highlight_rules.js c8d733b4c2488050d9e8b31dbb7affc298190291 quotes W3C NameStartChar/NameChar in comments; lexical module candidate in 33 containers; implementation regex is simplified, not identical production. html.js/nunjucks.js cite HTML5 void elements | R5.7d.5e compare actual retained expression and applicable W3C terms, distinct from XQuery notices |

Reopened exact source headers for RStudio r.js (63e1b71f933835d3550e4faa98a81a5275313174), r_highlight_rules.js (f4c6df854095001939a45e5d57595584600c6855) and rdoc_highlight_rules.js (0236e734d53495c1dd0d32398186bf28bcc0b850). RStudio copyright 2009-11 and BSD terms; observed disclaimer ends in incomplete sentence ("... ARISING IN ANY WAY OUT OF THE USE OF") before closing comment, so preserve historical source as evidence, find complete upstream notice rather than inventing missing text. No definitive new license assigned here. Indent_Finder actual body uses counts/scoring of indentation widths, not just a link in documentation. PHP completions starts with Ajax.org BSD but substantial natural-language descriptions require separate provenance. These priority leads are not new confirmed violations.

## Generated grammar source-family queue (R5.7d.6)

35 mapped mode source files with non-generic "autogenerated from/by" indicators in first 35 lines; 11 explicit external URLs, 24 local/unnamed references. This is a conservative header-derived queue, not proof of exact original input. Exclude generic mode.tmpl.js / mode_highlight_rules.tmpl.js markers from this count. All listed names correspond to src/mode/<name>_highlight_rules.js. Some modules can appear in more than one runtime container, so don't assume one-file removal clears shared expression.

| External URL witness (11) | Original candidate |
| --- | --- |
| abc | jimhawkridge/SublimeABC |
| apache_conf | colinta/ApacheConf.tmLanguage |
| elixir | elixir-lang/elixir-tmbundle |
| forth | vze26m98/Forth.tmbundle |
| julia | JuliaLang/julia contrib/Julia.tmbundle |
| nasal | BobDotCom/Nasal.tmbundle, explicit 95113f60db7cb7ac7b6c3d854683773879407a48 |
| prolog | stephenroller/prolog-tmbundle |
| rust | dbp/sublime-rust |
| smarty | amitsnyderman/sublime-smarty |
| smithy | awslabs/smithy-vscode |
| vala | technosophos/Vala-TMBundle |

24 local/unnamed input witnesses: actionscript, alda, assembly_x86, autohotkey, batchfile, clue, erlang, haskell, hjson, ini, io, jssm, lisp, logiql, mel, mips, pig, plsql, prisma, scrypt, soy_template, sparql, stylus, turtle. Some provide UUIDs or historical paths; PLSQL input blank. Investigate TextMate official vs user bundles and Sublime source license separately; snippet research is a lead only (ABC, IO, Vala etc.), not a grant for grammars. Generic template-marked dart, jade, typescript, vbscript warrant converter-input review rather than automatic external assignment. Ion and PartiQL mode/highlight files explicitly generated by ligand; checked highlight source ed9026805a98eab52757c43ca9c7cb044d12ae56 and 250d0a534b404338dd2f61ad0357cd6c20a91236; tool and input provenance unresolved. Fortran says derived from Python rules; confirm internal Ace ancestry. Additional spec/data leads: Csound source/description references, Java/Wollok Oracle keywords and JLS, PowerShell and SQL Server Microsoft lists, JavaScript/QML MDN globals, ARM instruction names, Haskell Cabal, LuaPage documentation; distinguish factual vocabulary from expressive text/regex/data selection. Elm TODO link is not evidence of copying. Other generic editor/URL/keyword hits require individual triage if material; no clearance based on silence.

## Exact-head CI blocker

Native/rebuild 46864298215 and migration rehearsal 46864298179 SUCCESS; Offline foundation 46864298169 FAILURE. Routing/inventory job 143401457074, step Verify notices and generate source SBOM / legacy provenance evidence, failed before Python suite: Embedded upstream Git blob mismatch for pinned src-min-noconflict/ext-diff.js. Other three offline jobs success. This is not established network transient or a runtime defect; actual raw bytes/hash not logged. Two untruncated Git trees (upstream c9ea63c0 and project exact HEAD) both independently report ext-diff.js blob 5f80e4a9b4251a8dbe322e2d85e211fa81df4ac2, size 95455. Census independently confirms delivered SHA-256 b973805f4f2037a856a0aefb4fb3fa0089e240cc1da7d26e18cff4e3cee819fa matches pinned archive member via successful gate. Git trees also match pins for keybinding-vim and ext-emmet. Git blob API direct fetch for the diff blob returned 404 via connector; could not obtain exact failed raw response at that checkpoint; see correction below. Do not change evidence pin, suppress check or accept metadata in lieu of bytes. Add diagnostic expected/observed Git blob, byte length and SHA-256 in existing fail-closed exception; regression checks diagnostics. New CI needed to reproduce or pass. No further source mapping or notice changes. Partial source artifact 15595576102 not inspected here. No local full suite. R5.7d.1 census inspected and priority leads classified, individual source rights and residual generic-hit disposition still open. Keep R5.8a/b after remaining material work; cumulative Round 15 and release gates HOLD.

## R5.7d.2 correction — Diff evidence pin (2026-12-02)

Exact HEAD c420c366 diagnostic, Offline run 46865851266, Routing/inventory job 143406900335: expected `5f80e4a9b4251a8dbe322e2d85e211fa41df4ac2`, actual `5f80e4a9b4251a8dbe322e2d85e211fa81df4ac2`, 95455 bytes, SHA-256 b973805f4f2037a856a0aefb4fb3fa0089e240cc1da7d26e18cff4e3cee819fa. The actual blob matches both upstream/project Git trees and successful native archive census. The prior assertion that the expected pin matched the trees was incorrect: the integration introduced a one-character transcription error (4 instead of 8). Not a raw network mismatch. Correct the pin and test constant, and cross-check minified evidence pins against actual delivered Git blobs in regression tests. No validation bypass, raw/manifest/runtime change, or new license decision. New exact-HEAD CI required; earlier failed runs remain failed.

R5.7d.5c initial assessment: PHP completion descriptions are mixed
PHP source/Zend source/Manual material, not a single documentation
license. Exact samples and current corpus cardinality established,
four residual C-like strings and 90 URL-bearing descriptions identified.
See [ACE_PHP_COMPLETIONS_RESEARCH.md](ACE_PHP_COMPLETIONS_RESEARCH.md).
Full name-bound corpus comparison and disposition pending; W3C reference
leads also feed R5.7d.5e, not a blanket W3C license assertion.

R5.7d.5c.1: successful nine-snapshot corpus artifact inspected;
2399 nonempty matched, 79 unmatched. Other header candidates narrowed
to PHP-3.0 Enchant/Fileinfo and one skeleton template. Four C-body
strings mapped to PHP DOM source. Bounded Manual display transform
pending rerun. W3C reference scope remains separate R5.7d.5e.

Refined R5.7d.5c.1 report 15612382382 inspected: 2447/2478 nonempty
candidate matches, 31 unmatched; four direct DOM C mappings and eleven
historical edited-row candidates outside current matches. One matched
skeleton template lacks explicit header. Scoped successor license
election recorded for confirmed PHP/Zend expression; Manual remains
CC BY 3.0. No automatic closure of candidate, signature or W3C leads.
