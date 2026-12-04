# Vim ABAP historical licensing and retained expression assessment

R5.7d.5d — baseline 268862e3e3bb183740dfe9c732fbd2a8bebbe73a.
Exact baseline workflows 46908171477, 46908171399, 46908171580 all
SUCCESS. PR #36/#32 remain Draft/HOLD.

## Scope and evidence

The target is the retained Ace 1.45.2 module `ace/mode/abap_highlight_rules`
in `vendor/ace/mode-abap.js`, not CodeMirror Vim keybindings, a Vim
executable, SAP software, or an independently installed Vim package.
The mode wrapper uses Ace TextMode and Coffee folding; those unrelated
modules are not attributed to the Vim syntax script. The ABAP snippet
asset is an empty loader wrapper (no ace.define/snippetText payload);
do not conflate it with the retained highlighter.

The author's [script 1068 publication](https://www.vim.org/scripts/script.php?script_id=1068)
lists Marius Piedallu van Wyk as creator and gives versions 0.5
(2004-08-25), 0.6 (2004-08-26), 2.0 (2012-10-13), 2.1 (2012-10-23).
It identifies this as the default ABAP syntax in Vim. A separate
script 359 is not the selected source. The vim-scripts mirror of
1068 only contains the older 0.5/0.6 history (imported 2010); it is
not the 2.1 download. The exact publication download endpoint
https://www.vim.org/scripts/download_script.php?src_id=18866 could
not be acquired (web download unsupported; local DNS failed).
No hash or equality asserted for that download.

Ace first import [4a095c2b](https://github.com/ajaxorg/ace/commit/4a095c2b7e449cbda6375c7532ef92b901c2b5db)
(2012-11-24 21:52:14 UTC) explicitly credits Vim ABAP revision 2.1,
maintainer Marius Piedallu van Wyk, 2012 Oct 23, under the Ace
BSD boilerplate. The current source still credits that input.

Vim 7.3.720 is commit
[7c5f1204](https://github.com/vim/vim/commit/7c5f1204101683f90214582f71e8c7ce54000487)
dated 2012-11-20 15:56:54 UTC, four days before Ace import. Its
syntax file has the exact credited version/date, names the same
maintainer and acknowledges EPI-USE Labs for assistance. The file
has no separate license statement. Vim 7.3.712 has revision 2.0
(2012 Oct 12, different blob); Vim v7.4 has the later June 2013
2.1 revision (different blob). This distinguishes a contemporaneous
source witness from later snapshots; the exact unique file acquired
by the Ace porter remains unproven.

| Witness | Immutable Git blob |
| --- | --- |
| [Vim 2012 ABAP syntax](https://github.com/vim/vim/blob/7c5f1204101683f90214582f71e8c7ce54000487/runtime/syntax/abap.vim) | fd4b48003455ac7454c29b3040a04bb8ebd81d83 |
| [2012 Vim license](https://github.com/vim/vim/blob/7c5f1204101683f90214582f71e8c7ce54000487/runtime/doc/uganda.txt) | 82481dc27bb8b9ba5f8390fd2b931133efc8abdd |
| [2012 runtime README](https://github.com/vim/vim/blob/7c5f1204101683f90214582f71e8c7ce54000487/README.txt) | cf462db1ca5fe123eadb51b8a2b55ba29843c267 |
| [2025 license clarification](https://github.com/vim/vim/blob/69c3493adc4db162447893ca5b7f224f9432a19a/runtime/doc/uganda.txt) | 7f7a6660dab1ac2b9ea4a64e87243d72e8c5085c |
| [Ace first import rules](https://github.com/ajaxorg/ace/blob/4a095c2b7e449cbda6375c7532ef92b901c2b5db/lib/ace/mode/abap_highlight_rules.js) | a74d5541dac961147fcb848822a3b45cef75130a |
| [Ace current rules](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/abap_highlight_rules.js) | 26a40aa72abdaaebae2f158dab0549604cf9352c |
| [Ace published plain build](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-noconflict/mode-abap.js) | 3318daf3bb48b9bda3449397ae79fdff15ca7019 |
| [Ace published minified build](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/mode-abap.js) | 8dcd2c2a57d0b6137c9e145b9727bade6f85d6cf |
| [Historical 0.6 mirror](https://github.com/vim-scripts/abap.vim--Piedallu-van-Wyk/blob/8d921f03df56997fa56c3fff278cbd05ee7e085b/syntax/abap.vim) | 80b8f245096a6ad19abd13015fc04e42f583df01 |

## Retained expression assessment

The initial source, current source and published plain build were
compared in the review session using inert string-literal extraction.
The current minified carrier has the same Git blob as the committed
vendor file. The dedicated research script additionally checks
current/initial/plain/minified static strings and exact npm-to-Git-to-
vendor bytes, SRI, manifest and both ABAP files. Its CI output is
pending at this implementation checkpoint, not a local full rebuild.

| Mapper group | Initial positions | Current positions | Current positions present in Vim vocabulary |
| --- | ---: | ---: | ---: |
| keyword | 221 | 224 | 215 |
| constant.language | 4 | 4 | 4 |
| support.type | 12 | 12 | 12 |
| keyword.operator | 26 | 26 | 24 |
| Total | 263 | 266 | 255 |

Counts are positions (duplicates retained), not unique ABAP words.
Membership uses the union of four historical Vim groups, exact case
as observed. Ordered LCS of the current keyword list and the 207
Vim abapStatement positions is 181. Constants and types preserve
the exact ordered source lists. Arithmetic operators preserve the
source order, but the Ace list also includes the apparent stray
identifier abapOperator and lines; do not infer those two from the
2012 Vim keyword groups. Nine keyword positions have no exact
membership in the selected Vim vocabulary; some are present in
Vim compound rules. Language vocabulary alone is weak rights
evidence; the arrangement and regex expression are stronger.

The current compoundKeywords string is exactly the same as the
initial Ace import, and is equal in the current source/plain build.
54 historical Vim abapComplexStatement patterns and 55 Ace top-level
alternatives were compared. Only boundary spelling, noncapturing
group spelling, alternation and escaped +/? syntax are normalized,
not a semantic equivalence test. 45 of 55 Ace positions match a
normalized Vim rule, including the duplicate LINE-COUNT. 10 are
nonexact: WITH and EXIT omit the standalone alternatives, BEGIN/END
each split a group into two alternatives, USING/WHERE remove optional
parts, DELETING joins the ALL OCCURRENCES part, and FIRST/LAST drops
an outer group. The source also has a separate UP TO pattern not
present as an exact current compound alternative. The order and
specific selection of many hyphenated statements survive. These
are substantial port-lineage witnesses, not a copyright percentage.

Other distinctive correspondences: special ABAP table pattern
(sy, p/pa with four digits, t with three digits, innnn) and the
paired string escape rules. The Ace version adapts regex framing,
token categories, comment handling and operator grouping. The
Vim file's script initialization, HiLink commands and version checks
are not asserted as delivered. No literal complete Vim source file
or executable is present. No claim of exhaustive source reconstruction.

## Historical license and disposition

The contemporaneous runtime README covers syntax files in the runtime
archive and points to uganda.txt for the Vim License. The 2012 file
contains the complete four-part license: I allows unmodified parts
with the license text; II imposes conditions for modified versions,
including preservation of the license, one of the source/contact/
distribution alternatives in II(2), marking modifications and retaining
applicable contact information. III encourages sending changes to the
maintainer; IV prohibits removal of the license and permits use of a
later Vim license for earlier releases. Charityware donations are
encouraged, not a mandatory fee. The license of the documentation
surrounding the text is distinct. The 2025 clarification commit
69c3493 explicitly distinguishes Vim source license from file-specific
runtime-file terms declared in headers. This corroborates the need
for a file-specific check; it is not a new historical permission.

The selected historical ABAP script has no different license header.
The runtime distribution and matching README establish a strong Vim
License candidate for the included file. Neither the standalone
publication page nor the 0.6 mirror supplies an explicit alternative
grant. The Ace BSD boilerplate is not evidence that the author or
other rightsholders granted BSD terms for the adapted expression.
The acknowledgment of EPI-USE Labs alone does not identify a
copyright owner or employer grant. No separate author permission,
contribution agreement, or unique import input established.

Preserve the complete 2012 Vim License section, literally extracted
from the pinned uganda.txt, in
`third_party/licenses/embedded/vim-abap-2012-license-reference.txt`.
SHA-256 2674c3970a446cea03ea7fb82c2960dc02c3dccfdbf4d1ac47d1a79613409281
(4738 bytes). Preserve the author/date and EPI-USE acknowledgment
in NOTICE, not as invented copyright text. Keep Ace BSD notice.
This is conservative attribution, not an election of a modified-port
route or proof of its obligations being met. In particular, do not
assume a public repository link substitutes for all-source distribution
under II(2)(c), or that Vim License can be silently replaced by BSD or GPL.
Applicability of the modified-Vim terms to the language port and the
scope of the original author/other rights require independent review.

Add one review-only record ace-vim-abap-lineage-review:
kind review, status partial, license/version/ecosystem null.
No standalone Vim, SAP or other package identity, PURL or OSV query.
No source_relationships entry since the existing relation enum does
not represent this bounded lexical comparison; dedicated research
artifact and exact pins preserve the evidence instead.

## Recommended follow-up (maintainer decision required)

ABAP syntax is outside the core Home Assistant YAML/JSON/JS/CSS/HTML
use case. The empty snippet wrapper has no grammar content. Do not
silently remove the mode or replace its regexes at this stage.
Preferred options: seek a narrowly scoped grant from the historical
syntax author/rightsholders covering the actual port expression and
downstream distribution under compatible terms; alternatively,
separately approve deterministic physical exclusion of the ABAP
mode and associated advertised metadata/loader paths. If retaining
under the Vim License, explicitly assess and satisfy the applicable
modified-port requirements for source, notices and modification
marking in wheel/sdist/Docker, not just GitHub. Clean-room replacement
is a larger effort and not proposed as the default. No outreach sent.

## Implementation and gates

New `scripts/research_vim_abap.py` obtains nine exact source pins,
checks the historical license excerpt, archive and delivered bytes,
compares keyword and compound expression payloads without executing
Vim/JS, and emits structured JSON. Add bounded parser/pin tests
and run in native payload research workflow. No changes to runtime
JS, manifest, upstream lock, worker/snippet profile, or build assets.
Expected 64 embedded records (+1), 88 notices (+1), 63 SBOM
components (unchanged), 472 retained Ace resources / 492 vendor
resources, no new OSV identity. Exact HEAD CI and actual artifact
inspection pending. No local full suite (GitHub DNS unavailable).
Scoped attribution integrated / retained expression established /
historical license candidate established / modified-port rights open.
License clearance NOT GRANTED. PR #36/#32 Draft/HOLD.
