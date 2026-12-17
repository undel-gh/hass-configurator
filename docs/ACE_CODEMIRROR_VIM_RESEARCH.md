# R5.7d.2 — CodeMirror Vim historical licensing and import lineage

2026-12-02. Baseline `c420c366b1be4b7e8396038a006af4fdcf3786a2`. Scoped attribution integration, independent review pending. Retain Vim; PR #36/#32 Draft/HOLD.

## Original import and historical licensing

Old Ace Vim existed before the CodeMirror import. [2014-10-11 f47c3ea8](https://github.com/ajaxorg/ace/commit/f47c3ea8bd80abab2c010733f7cbff27ec099799)
adds CodeMirror Vim as lib/ace/keyboard/vim2.js (blob 27f18c6e).
[2014-10-28 8daf190b](https://github.com/ajaxorg/ace/commit/8daf190b2ecc88ce35840cb98f25dac51dd25499)
adds CodeMirror API proxy. November 4 multiple selections, November 11
ctrl-c/mac repeat handling from old Ace handler; [2014-11-11 a185414f](https://github.com/ajaxorg/ace/commit/a185414f6487ee37dcae953074f6b10ecb86cfba)
removes old vim.js implementation and replaces it with previous vim2.js
blob 0e860db1901191a802bbad90989a836dc3e8e5b6 (commit file metadata,
same blob at renamed destination). Previous old-handler module files
removed; no claim that no prior code survived. Ace adapter/reused Ace
material separate from CodeMirror scope.

Pinned [update_deps.js](https://github.com/ajaxorg/ace/blob/f47c3ea8bd80abab2c010733f7cbff27ec099799/tool/update_deps.js)
d230fde6afe5dced210d3037fffe727411bf1cdc explicitly fetches keymap/vim.js
and test/vim_test.js from moving CodeMirror master, adapts wrapper and
vimApi. November rename updates destination. No exact input commit in
this recipe. October 9/10 CodeMirror witnesses both precede import and
carry the MIT header and same full root LICENSE blob
d21bbea5a6338dde8895b5293d8bc125ac2fb6c4 (2014 copyright).
Untruncated October 9 source tree contains only root LICENSE among
license/copying/notice filename candidates. Not a post-import license.
Later [2015 sync](https://github.com/ajaxorg/ace/commit/a50833cfea3b81f08c03c66c01b961cf843e3647)
explicitly references CodeMirror change 1e5ae06b; subsequent updates
2015/16/18/19/20/21 from path history. 2021-11-28 Ace update and 2021-10-28
CodeMirror witness already recorded in R5.7d.

## Successor repository and 2024 update

[CodeMirror 5 commit c651c21f](https://github.com/codemirror/codemirror5/commit/c651c21fb62ec0bdd70927fb8062f7a2da21d7b1)
2022-07-19 removes in-tree keymap/vim.js and tests, adds cm5-vim ^0.0.5
dev dependency and copies its vim.js during build. A fetch of the removed
path at that commit returns 404, as expected. [Replit 2023-12-18
snapshot](https://github.com/replit/codemirror-vim/tree/22f620c4665dbad2cb69cf5426846596ebee6a34)
package.json 66f69b6ccd443d88373152d5bd6024fbcc89a6ca identifies source
package @replit/codemirror-vim 6.1.0, MIT. Root LICENSE
3af12e62d9b6de4259803e6afabae22ccd35ad7c (2018–2021 copyright)
only license/copying/notice filename in untruncated source tree.
Do not infer exact cm5-vim published package content or installation
of @replit/codemirror-vim. December 18 commit message explicitly adds
Langmap; [Ace September 2022 witness](https://github.com/ajaxorg/ace/blob/3b89ed06069cb45edb59b7442b5cc6c15b33cfa4/src/keyboard/vim.js)
328c661ad4c611ef23509f72d773d14ef700a7a5 lacks parseLangmap.
[January 5 2024 update](https://github.com/ajaxorg/ace/commit/5becebf25c5c7d0b7bf4dd954ac2ca6a8dc45630)
and January 14 update d4a340c6 have it. Compare current source with
Replit src/vim.js (9d243cc702e198ff40046960a43b00c98606fc83).
This establishes successor-source family with retained related
expression, not an exact download revision or build recipe.

## Bounded comparisons

Normalize connector-returned text by trimming each line and dropping
empty lines. Compare Ace lines against set of upstream lines (counts
repeats and common syntax). The method is deliberately not an ordered
whole-file identity test or measure of copyrightable expression.

| Ace / source witness | Ace lines | Upstream lines | Ace lines found |
| --- | ---: | ---: | ---: |
| 2014-10-11 / 2014-10-09 6d042267 | 4703 | 4756 | 4594 |
| 2014-10-11 / 2014-10-10 5432702a | 4703 | 4719 | 4556 |
| 2014-11-20 2f32304c / 2014-11-09 c78d76c8 | 5784 | 4693 | 4915 |
| Current / 2021-10-28 475069f8 | 7298 | as previously recorded | 5655 |
| January 5 2024 / Replit 22f620c4 | 7372 | 6161 | 6375 |
| Current / Replit 22f620c4 | 7298 | 6161 | 6235 |

Distinctive parseLangmap block: both Replit and current Ace have 31
nonempty trimmed lines, 28 equal at corresponding positions. Exactly
three changed lines (function signature removes remapCtrl, empty-input
return changes condition and removes remapCtrl property, final return
removes remapCtrl property). New bounded source relation checks both
unique named function headers, same-indent closing delimiter, exact
31-line count, three explicit substitutions and equality of all other
lines. Positional comparison performed on connector-returned pinned
source text before commit; new Python comparator pending CI. Not a
full AST or minified rebuild. Current minified keybinding-vim.js
c7be3e30bf8ecbd0fac7ad74216d760d73fc775d contains langmap and remapCtrl
(lexical evidence only). No runtime change.

## Integration and remaining scope

Extend existing ace-codemirror-vim scoped partial MIT record, not
another package or duplicate BOM component: source lineage overlaps,
single delivered handler. Preserve existing 2021 MIT file and add
two exact full license witnesses:
- third_party/licenses/embedded/codemirror-vim-2014-mit.txt: SHA-256 `c7bae4ff453a099c61e5906014d3644319181834a47db839696dca0a85a76378`
- third_party/licenses/embedded/codemirror-vim-replit-mit.txt: SHA-256 `aa8f65819a471c1a25fb3c0816c5a75e45f009b7899d292ee3cc70d9dbdd8f7e`
Expected 58 embedded records, 82 notices, 4 literal/50 transformed,
62 BOM components. No new package/version/PURL/OSV query, runtime,
lock, profile or disposition changes. Exact upstream revisions of every
sync, scope of all later contributors, third-party reference closure and
accumulated independent review remain open. No author outreach needed on
current evidence; no blanket clearance. New tests for notice hashes,
markers, scope, bounded relation negative controls and cross-check
minified evidence pins against actual delivered Git blobs. Full local
suite not run.


## R5.7d.2 correction — Diff evidence pin (2026-12-02)

Exact HEAD c420c366 diagnostic, Offline run 46865851266, Routing/inventory job 143406900335: expected `5f80e4a9b4251a8dbe322e2d85e211fa41df4ac2`, actual `5f80e4a9b4251a8dbe322e2d85e211fa81df4ac2`, 95455 bytes, SHA-256 b973805f4f2037a856a0aefb4fb3fa0089e240cc1da7d26e18cff4e3cee819fa. The actual blob matches both upstream/project Git trees and successful native archive census. The prior assertion that the expected pin matched the trees was incorrect: the integration introduced a one-character transcription error (4 instead of 8). Not a raw network mismatch. Correct the pin and test constant, and cross-check minified evidence pins against actual delivered Git blobs in regression tests. No validation bypass, raw/manifest/runtime change, or new license decision. New exact-HEAD CI required; earlier failed runs remain failed.

