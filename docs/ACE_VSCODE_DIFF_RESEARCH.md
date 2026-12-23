# R5.7d.3 — VS Code diff original revision, npm archive and nested attribution

Date: 2026-12-02. Baseline `2e2d71c04069bf7233dc2e75b3ab2c4dc565e1e7`.
Partial research checkpoint; original download revision, npm archive identity and
complete nested notice disposition remain open. PR #36/#32 Draft/HOLD.

## Exact baseline and custody

PR #36 REST metadata returned draft=true and exact baseline HEAD.
All three baseline workflow runs completed successfully:
[Offline foundation 46867588969](https://github.com/undel-gh/hass-configurator/actions/runs/46867588969),
[migration rehearsal 46867588914](https://github.com/undel-gh/hass-configurator/actions/runs/46867588914),
[retained worker research 46867588853](https://github.com/undel-gh/hass-configurator/actions/runs/46867588853).
The workflow query was scoped to the exact commit. No ZIP contents independently
reviewed here. The corrected Diff pin passed CI; earlier failed runs remain
failed. No local full suite. Container DNS cannot resolve GitHub or npm registry;
connector reads used for source evidence. Later GitHub read returned HTTP 429.

## Bundle chronology and transformation

- [2026-09-03 10:21:06Z](https://github.com/mkslanc/vscode-diff-bundle/commit/a9bd713a243f554fa9c4b95625be465ad392b47d):
  update vscode diff to last version. Changes across base/common and editor/common,
  including all main diff algorithms and path/URI helpers; dist/index.js changes.
- [2026-09-22 10:23:36Z](https://github.com/mkslanc/vscode-diff-bundle/commit/e73a15d96c77c9dde7fd242466b2b439845a6cf7):
  version 1.1.1, fixes to dist, optimizer, entry point and abstractText;
  version stamp. Exact tree inspected.
- [download.js](https://github.com/mkslanc/vscode-diff-bundle/blob/e73a15d96c77c9dde7fd242466b2b439845a6cf7/download.js)
  blob 4a2ff8263720187c2e4a6e916bae9f98e7188ba2 starts with Microsoft moving main,
  recursively follows TypeScript imports starting from DefaultLinesDiffComputer,
  writes downloaded text. No original commit pin or single atomic download.
- [optimize.js](https://github.com/mkslanc/vscode-diff-bundle/blob/e73a15d96c77c9dde7fd242466b2b439845a6cf7/optimize.js)
  blob 62dee946cb2a168eaa2ce9446a044de40f869fb3 substitutes CharCode,
  simplifies assertions and declarations, modifies Rollup tree-shaking and
  calls cleanup. These explain why some file blobs differ from Microsoft.
  [src/index.ts](https://github.com/mkslanc/vscode-diff-bundle/blob/e73a15d96c77c9dde7fd242466b2b439845a6cf7/src/index.ts)
  blob 8397bf026c067c70a277eec30fda77117d19a16c adds separate refinement logic.
  [stamp-bundle.js](https://github.com/mkslanc/vscode-diff-bundle/blob/e73a15d96c77c9dde7fd242466b2b439845a6cf7/stamp-bundle.js)
  blob 52901465ec6abcc02e2e251809bc8480890d4dd3 stamps package name/version,
  not original source revision.
- package.json blob 654a6353f7c6d77d50f1dc87bfa6e477264d7b3f:
  MIT, version 1.1.1, no declared runtime dependencies; nyc, pkgroll and
  typescript are devDependencies. This is Git source metadata, not proof
  of archive content or complete generated dependency closure.
- dist/index.js blob ffea1f36e2fad3c537145341732d95b24c5264be, tree size
  87769 bytes; connector text 2387 split lines including final empty line.
  Stamp and exports.computeDiff inspected. Prior R5.7d comparator establishes
  the Ace leading generated block's 2362 trimmed nonempty lines; not rerun
  here due to API limit. No claim of byte-identical entire Ace provider.

## Dated Microsoft witness

GitHub commits API query for microsoft/vscode until 2026-09-03T10:21:06Z
returned [f13577c8148d0e687623f6dea9868d9d57411393](https://github.com/microsoft/vscode/commit/f13577c8148d0e687623f6dea9868d9d57411393),
committer date 2026-09-03T10:15:30Z (5 min 36 s before bundle update).
This is a dated candidate, not an assertion that the downloader saw that
commit or that unchanged blobs uniquely identify it.

Compared file contents and Git blob metadata at this exact Microsoft SHA
against the exact bundle 1.1.1 tree. Seven of nine targeted paths have identical
Git blob IDs (and identical trimmed nonempty line counts and matches).

| Path relative to src/vs/ | Identical Git blob |
| --- | --- |
| editor/common/diff/defaultLinesDiffComputer/defaultLinesDiffComputer.ts | 0da7983fc6c43b4fddd5a7aac4f2fef38583e759 |
| editor/common/diff/defaultLinesDiffComputer/algorithms/myersDiffAlgorithm.ts | 9cdbdb8549fdfd9e218beecb8102ffe8b751f353 |
| editor/common/diff/defaultLinesDiffComputer/algorithms/dynamicProgrammingDiffing.ts | ff9306210b9fd1eeed23947ff41cfa5a9770eed3 |
| editor/common/diff/defaultLinesDiffComputer/heuristicSequenceOptimizations.ts | aaf411d7998bef4bb56c8e4c0c41504c46f284b9 |
| editor/common/diff/defaultLinesDiffComputer/computeMovedLines.ts | 20e1550aca18698a38976b2511f7043e539004f5 |
| base/common/path.ts | c61fa5831cfe837e4934298c01b594567dbeecf8 |
| base/common/charCode.ts | de0a25badecd2a7694c303feddcfa555f8a46dab |

Two transformed candidates:
- arrays.ts: bundle 9349ecf9155f0c8d10aa5fe5af293e0efe6595cc,
  Microsoft 9e12edbab2a0ce7c0ee88f2d35e11b9896272072;
  121/121 nonempty trimmed bundle lines found in set of 820 upstream lines.
- uri.ts: bundle b88c38b4b7b7baf3929e21a4678165224ca7ac0d,
  Microsoft d148dc10f26bf8a19615e052df3dde23c481099c;
  481/519 nonempty trimmed bundle lines found in set of 676 upstream lines.
  Set membership counts repetitions; not ordered or transformation proof.

All nine Microsoft source headers state Microsoft copyright and MIT.
Existing full MIT notice from bundle src/LICENSE.txt remains in distribution.
A fresh Microsoft root license comparison was attempted but rate limited;
do not infer fresh byte equality. Do not assign VS Code product version,
Microsoft whole-package identity, exact original download revision or PURL
from these witnesses.

## Nested notice lead: Node.js path

The actual pinned [path.ts](https://github.com/mkslanc/vscode-diff-bundle/blob/e73a15d96c77c9dde7fd242466b2b439845a6cf7/src/vs/base/common/path.ts)
has a separate Joyent / Node contributors MIT copyright and permission block
and cites Node v22.15.0 lib/path.js and subsequent modifications.
It is byte-identified with the Microsoft witness by Git blob metadata.
That proves inclusion in source tree, not in generated runtime.

Inspected dist/index.js directly. Top-level named class/function census contains
diff algorithms, ranges, array utilities, text classes and wrapper. No top-level
path.ts functions (normalizeString, validateString, isPathSeparator,
isPosixPathSeparator, isWindowsDeviceRoot, formatExt, _format) or URI classes;
targeted lexical search did not find normalizeString, win32, posix, basename,
dirname, URI, Uri, encodeURIComponent or require calls. Source has path and
URI helper code; generated payload appears narrower due to tree shaking.
This is a preliminary source-only lead; anonymous/inlined code not ruled out.
Do not declare Node runtime dependency, create PURL/OSV identity, or add a
runtime notice based solely on a source-tree hit. If retained expression is
established, preserve the complete scoped Joyent/Node notice. CharCode source
has ASCII/Unicode references; URI cites RFC3986; strings.ts cites surrogate
pairs and terminal documentation. These are leads, not evidence that prose
or tables survive in runtime. No completed full nested census.

## Published npm archive gate

The package/version stamp and Git tree do not establish publication.
Direct registry lookup failed in container (DNS) and browser retrieval of
registry metadata, npm version page, unpkg and jsDelivr metadata was inaccessible.
Public npm publisher profile lists vscode-diff-bundle but the indexed entry is
1.0.3; not an authoritative version list and not evidence 1.1.1 is absent.
No tarball retrieved; no observed dist.integrity, shasum, gitHead, archive
members, dist byte match or LICENSE presence/absence. In particular
package.json files lists dist and README; do not conclude the archive lacks a
license from this field alone.

Remaining acquisition: GET registry version metadata; preserve HTTP response
status and metadata; if available download its dist.tarball as inert bytes,
check declared SRI/shasum, record SHA-256, list safe regular members and compare
package.json, dist/index.js and notices to exact Git witnesses. No npm install,
lifecycle scripts or execution of downloaded JS. If 1.1.1 not published,
document registry evidence and retain source-derived identity only.
Then complete nested source-to-dist mapping and historical notice disposition;
use scoped comparators/negative controls as appropriate. Do not change
inventory identity or loosen existing validation in advance of this evidence.

## Disposition

R5.7d.3 partial: source chronology and dated Microsoft witness established;
original revision not uniquely established; archive and nested notice closure
pending. Existing ace-vscode-diff-bundle partial MIT record retained without
license/identity changes. No runtime, notice, inventory, SBOM, profile, lock,
or audit code changes. No new external author contact. This checkpoint is
not license clearance, independent approval or merge authorization.

## R5.7d.3a — inert npm acquisition and nested payload evidence

New research-only job in ace-retained-rebuild.yml. The script
scripts/research_vscode_diff.py uses standard-library HTTP with explicit URLs,
no redirects, bounded download and decompression, exact pinned Git source,
sha512 SRI and sha1 shasum verification, archive member inventory without
extraction, and exact published dist-to-Git bytes plus bounded Ace source
prefix comparison. Archive license/notice candidates are recorded without
equating missing filename candidates to a legal conclusion. The actual
delivered ext-diff.js and existing Microsoft notice retain their exact pins.
No npm install, lifecycle scripts, or evaluation of package code.

Nested census scans tracked TypeScript files under src/vs, verifies each
Git blob and records rights/provenance lines, shared top-level declaration
names and exact 16-token window intersections against dist. The method is
lexical and not a source map or AST/rebuild proof; matches and nonmatches
need manual review. Inlined/transformed material is not ruled out.
No new license disposition from report generation. Only JSON evidence
is uploaded; no raw third-party archive or source added to distribution.
Registry failures or mismatches fail the research job and preserve any
report generated before failure; HTTP 404 is not a blanket absence finding.

Baseline a440a6b65d4666bbc9e08677b78931d327519d56 passed all three
workflows (46870625897, 46870625536, 46870625548); artifacts not inspected
in this increment. New CI, report inspection, nested attribution, and
any additional notice disposition remain pending. PR #36/#32 Draft/HOLD.

## R5.7d.3a follow-up — observed registry 404 (2026-12-02)

Exact HEAD 1c6f83e961f18a35cc9cd9e18266f4e31d8216e5, run 46873535959:
retained rebuild and native payload jobs SUCCESS, new Diff job 143433683944
FAILURE at version metadata GET, HTTP 404. Five tests passed; pinned
checkout and provider verification passed. Downloaded and inspected
[artifact 15599767108](https://github.com/undel-gh/hass-configurator/actions/runs/46873535959/artifacts/15599767108),
ZIP SHA-256 2c43e84260ee42e20d76c0404f5459a80863f97f2f271c1897aba963568dec3e
(matches upload log), CRC clean, one vscode-diff.json, source_checkout exact.
Report confirms dist SHA-256 3f378520ba888e790fd0212264309c545d95d969fdc09b23c61d0a7a58b26fcb,
existing MIT notice byte-equal, delivered ext-diff SHA-256
b973805f4f2037a856a0aefb4fb3fa0089e240cc1da7d26e18cff4e3cee819fa,
2362 normalized generated lines and 50 wrapper lines. No npm tarball acquired.
Nested census: 96 tracked TS paths, 85 dist declaration names; path.ts and
uri.ts each zero shared declaration names and zero qualifying 16-token
windows. This strengthens the source-only hypothesis but does not establish
absence of transformed expression. Other leads include C# port in
base/common/diff/diff.ts (zero shared names/windows); no new clearance.

The version endpoint 404 alone is not a script defect, nor proof of
nonpublication. Add a bounded package metadata (packument) and exact
tarball URL probe. Only if packument is valid, target version unlisted
and tarball responds 404 may the research job complete with explicit
registry-version-not-listed-tarball-404-nested-review-open status.
Other errors, conflicting metadata or accessible unverified tarball remain
fail-closed. Existing positive archive integrity checks unchanged.
A successful research run in this branch records current unavailability,
not archive verification or historical proof that a version never existed.
No inventory, NOTICE, runtime, SBOM or license disposition change. New CI
and artifact inspection pending.

## R5.7d.3a — corroborated registry outcome and nested review (2026-12-02)

Exact HEAD 9b2cd716cac0cea05c5f452fca7cf4d2cfe87dbc: all three workflows
SUCCESS (Offline foundation 46876483540, migration rehearsal 46876483464,
retained research 46876483500). All three research jobs success; new Diff
job 143443918994 test and acquisition steps success. Downloaded
[artifact 15601190762](https://github.com/undel-gh/hass-configurator/actions/runs/46876483500/artifacts/15601190762),
16082 bytes, ZIP SHA-256
478015293007e569645dcdeab23b8e775335e4e2ff8dc5988e4317701bb8f230,
matches GitHub metadata, CRC clean. Single vscode-diff.json, 76552 bytes,
SHA-256 3104f775f4d5fa976bf276633d8ad05449cf8a6cc28db263304246c9d2fb7c22;
source_checkout exact. Other ZIP artifacts not inspected in this round.

Observed registry version HTTP 404, packument HTTP 200 (SHA-256
99977260aca4023f626ad6aaa04cc09c50e2735feb1a67fa380e6cc85be37c12),
versions 1.0.1, 1.0.2, 1.0.3, latest 1.0.3, target unlisted/time null,
exact tarball HTTP 404. Report status
registry-version-not-listed-tarball-404-nested-review-open.
No archive/SRI verification; corroborated current unavailability, not proof
of historical nonpublication. Retain source-derived Git attribution only.
No version/ecosystem/PURL/OSV identity change.

Pinned dist SHA-256 3f378520ba888e790fd0212264309c545d95d969fdc09b23c61d0a7a58b26fcb,
MIT notice SHA-256 4fe276ba2102717f0a69604efcd28b7f1ae1fe39a4481d9ac676b76c8d4190f9,
delivered SHA-256 b973805f4f2037a856a0aefb4fb3fa0089e240cc1da7d26e18cff4e3cee819fa,
notice byte-equal to bundle LICENSE; 2362 normalized generated lines and
50 wrapper lines. No minifier reconstruction claimed.

### Nested triage

96 tracked TS paths; 85 distinct dist declaration names; 81 have one or
more src/vs name candidates, 24 source paths share names, 20 share
qualifying 16-token windows. The remaining four names appear in pinned
src/index.ts 8397bf026c067c70a277eec30fda77117d19a16c:
DefaultLinesDiffComputerWithSeparateRefinement, computeDiff,
rangeMappingToCharChange, toDetailedLineRangeMapping.
This is name-level coverage, not complete AST or expression mapping.
Only ambiguous name equals has three source candidates:
arrays.ts (190 shared windows), equals.ts and strings.ts (zero each).
Direct inspection of dist line 18 and arrays.ts confirms array comparison
signature/body and distinguishes it from strings.ts string comparison.
Short definitions BugIndicatingError (errors.ts 90e3f6568d702fe1e039a5523754901f177c5d7ab)
and TextLength (textLength.ts 47f89d2ac0e40880f74c42f0862033f6426f7a14)
have no qualifying windows; direct source/dist comparison confirms class
structure and constructor (dist lines 76 and 2026), TypeScript annotation
removal and emitted static initialization. V8 Stack Trace API reference in
errors.ts is in unrelated error serialization material, not the retained
short class. No separate V8 dependency inferred.

CharCode.ts is a const enum; direct dist isSpace/isWordChar/isUpperCase/
getCategory shows numeric ASCII values, consistent with optimization.
Zero name/window hits do not mean no numeric constants; references to
character naming and Unicode in source comments not found as retained prose.
strings.ts references surrogate pairs and terminal sequences; its shared
equals name is disambiguated above. No substantive copied documentation
established in the inspected generated payload.

Node path.ts and uri.ts both zero shared names and windows, supported by
earlier direct dist inspection. Legacy C# port lead diff.ts contains only
TS interfaces and a residual historical comment after cleanup, no remaining
implementation in that file. No shared names/windows for that row.
Other marker rows: async/buffer/event/extpath/hash/platform/uint/nls and
observable derived have zero shared names/windows; references alone do not
establish included code. Retain source-only candidates as scoped research
evidence; no demonstrated need for additional nested runtime notices.
This is a proportional retention recommendation, not proof of absence,
complete source reconstruction, or legal clearance.

### Microsoft license witness

Reopened exact Microsoft [LICENSE.txt](https://github.com/microsoft/vscode/blob/f13577c8148d0e687623f6dea9868d9d57411393/LICENSE.txt)
blob 0ac28ee234d232ac0691f39cebf95bf6b2a763a5 (1088 UTF-8 characters).
Compared connector text with bundle src/LICENSE.txt blob
e405d570cb5a2d3349af9de28b2c2a371df04316 (1109 characters).
The latter adds "All rights reserved." and omits the final newline;
copyright holder, permission, condition and disclaimer text otherwise
identical. Not byte equality between these two files. Existing shipped
full bundle notice remains exact and sufficient for this scoped Microsoft
notice comparison; no duplicate notice needed. Add dated root license
evidence pin and update existing partial record and NOTICE wording.
Exact original download revision not uniquely established; independent
Round 15 and overall licensing gates remain open.

Disposition: registry acquisition exhausted for current published version,
nested lead triage and scoped attribution reconciliation complete for
independent review; no new component or runtime change. Keep partial
record, no legal clearance, no merge. PR #36/#32 Draft/HOLD.
