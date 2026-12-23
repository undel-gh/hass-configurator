# R5.7d.5b — Indent Finder provenance and attribution

Date 2026-12-02. Baseline 8d7fd2e368bb1a70393e8e1dc74db840c4e859ac. Exact baseline CI
46890484148, 46890484410, 46890484070 SUCCESS (metadata, no fresh ZIP
inspection for this baseline). PR #36/#32 Draft/HOLD.

## Author and historical evidence

[Ace original source](https://github.com/ajaxorg/ace/blob/84b130acdb589cc497230ed56ed1a312090c6fb0/lib/ace/ext/whitespace.js)
a6f316cff7bd612c438d4f09430e13c923b1f12a added by nightwing on
2013-03-17 (add whitespace addon). BSD Ace header and explicit Indent_Finder
URL before $detectIndentation already present. Subsequent March 18/19
commits cc7c023e and 4b3d5fd5 refine comparison and unchecked for-in;
current source a0b08dbaac76c3afbc5a9b39ae91cba1296dee88 retains credit.

[Philippe Fremy's own archived project page](https://github.com/bluebird75/whoiam/blob/46529e6543c03ab466abc0826451e46f43a43079/archives/Indent_Finder.md)
34dfeca0510dcacf0b98e03e79b0c21e49541d1a (archive addition 187b2bcf,
2024-05-05) identifies author, BSD release intent, Python implementation,
encourages editor integration and describes versions 1.0 (2002-11-22),
1.1 (2005-07-10, indentation steps), 1.2 (2007-11-16),
1.3 (2008-07-20, mixed indentation), 1.31 (2008-09-07),
1.4 (2010-09-16, heuristic improvements). Later author archive, not
contemporaneous preserved original web page.
[Author's Vim publication](https://www.vim.org/scripts/script.php?script_id=513)
independently lists 2002-12-17 initial upload and 2008-09-07 1.31.
[Original release mirror](https://github.com/vim-scripts/Indent-Finder/tree/0038b65f1f4e97f1e8bf453dd9445c1b99faac89)
version-labelled 1.0 (2002-12-17 author date, mirror repo created 2010)
contains Python source 00bdac442b2c5c9074a66c85564a7f3920ed4d8c,
CVS Id 2002-12-01, and complete LICENSE 0343095b2492f59091f2d645c0f02a98b242be61.
The mirror is not an authenticated original archive.
The mirror's 1.31 commit 9994178e8b00c2b0b10fef62c2ce9f737b797009
contains doc/LICENSE.txt dfb23a2e7033934a3b32253ccc03ca23eab34250.
[Imported source history](https://github.com/myint/indent-finder/tree/72ff37fd3d31f0de2d4220818ad27ef062fc4bde)
dated 2010-09-14, author Bluebird, source 6b8e7526b7867560a30f3c62116744311c11be73,
VERSION 1.4, copyright 2002-2008 and explicit BSD header. Its LICENSE
is the same Git blob as the 1.31 mirror. Imported 2002 history 9b428c19
and 03afde92 also shows BSD header and modulo counts.
[Pre-Ace fork witness](https://github.com/myint/indent-finder/tree/da8b53d9f23070a13ef7249cff3bbd69b7087f03)
2013-02-11, Python source e161717f62f5086c641068721e3355c5b1088a41,
version 1.4, same historical header and LICENSE eda0fc9f14950c0d183a9b9d65b446f3d6e9efb0.
Independent ldx/vim-indentfinder 2011 mirror also inspected for mixed
indentation source; not an exact source import claim.
Historical freehackers page and author 1.4 ZIP URL inaccessible through
web retrieval; no original ZIP bytes, SRI or archival hash established.

## License comparison

Historical release mirror LF license 1266 bytes, 2010/1.31 CRLF license
1291 bytes; exact equality after CRLF-to-LF normalization, including final
blank line. 2013 fork LF license 1265 bytes differs by final blank line.
All preserve two BSD conditions, Philippe Fremy 2002 copyright and
historical FREEBSD PROJECT OR CONTRIBUTORS disclaimer. Do not silently
rewrite disclaimer to a standard modern template. Preserve exact earliest
LF witness as third_party/licenses/embedded/indent-finder-bsd-reference.txt; SHA-256 20d8460b036ea3e23c581efd2c42202036910894d4edb6760dda8b278a6626ad.
Source headers extend author period to 2002-2008; NOTICE records both.
Author's own statement supports BSD permission and intended reuse. Exact
version used by Ace remains unknown; not a new grant for unrelated code.

## Algorithm relation, not package identity

| Feature | Early Python 1.0 | Python 1.4 | Ace 2013/current |
| --- | --- | --- | --- |
| Candidate sizes | 2–8 | 2–8 | 1–11 |
| Counts | multiples via modulo | typed adjacent-line increments | raw length histogram plus divisible positive increments |
| Continuation | skip next line | skip next line flag | skip loop on backslash ending |
| Mixed | rejected by regex | explicit type and mixed counters | no separate mixed classification |
| Decision | max tab vs counts, descending 10% preference | compare max mixed/space/tab and 10% | normalized counts plus change ratio, score thresholds |
| Result | Python tuple | Python tuple with default | JS object or undefined |

Early modulo-multiple scoring and later adjacent-line hints both resemble
Ace; implementation is structurally different and no unique source version
or copied expressive block established. Original Ace and current function
each 61 trimmed nonempty lines; ordered LCS 40 (includes common syntax).
Not legal originality measurement. Current Ace uses 1000-line cap,
getScore, changesTotal, score 0.9/0.8 for indent 1, threshold 1.4 and tab
decision thresholds. No translation equivalence or original Python code
execution. Attribution conservative because explicit source credit survives.

## Delivered payload

Current unminified Ace-builds ext-whitespace.js
e04dc56238cd6b69cd1594a90f544f851c7ef41c, one ace/ext/whitespace module.
Reviewed $detectIndentation against current source: emitted formatting,
two ordinary comments removed, function and scoring structure retained.
Minified upstream and delivered ext-whitespace.js connector text exactly
equal, Git blob c68c6f9d99254df85418501a53380a239775e585; 3246 connector
characters. Same module and detector; source credit comment absent from both
built forms. No byte rebuild or complete AST equivalence claim.
Other extension commands trimTrailingSpace/convertIndentation/setIndentation
not attributed to Indent Finder merely by file association. No Python
package, Vim plugin or test corpus imported into runtime.

## Disposition

New review-only partial record ace-indent-finder-lineage-review,
license:null/version:null/ecosystem:null; historical BSD reference not
an assertion of whole-extension licensing. Complete pinned notice and
supplemental NOTICE, 11 evidence pins, one regression test (exact
notice and delivered blob, no package identity or BOM component).
Generic online whole-file/evidence verification unchanged. Expected
60 embedded records, 83 embedded notices, 63 BOM components, 4 literal/58
transformed relations. No runtime, curated profile, archive lock or worker
changes. Exact new HEAD CI, independent review and any further author
clarification remain open. No author outreach sent; original archive not
obtained and full local suite not run. PR #36/#32 Draft/HOLD.
