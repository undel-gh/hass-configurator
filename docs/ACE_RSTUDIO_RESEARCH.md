# R5.7d.5a — RStudio attribution

Date 2026-12-02. Baseline 359df0e1d9a622e3ba71e6279a3eb58f20c245a8. Exact baseline all three workflows
SUCCESS: 46887998394, 46887998416, 46887998283. Scoped contribution
attribution, not RStudio product license or public-release clearance.

## Historical primary evidence

- [RStudio source witness](https://github.com/rstudio/rstudio/tree/e5745713e2c01980141e321f990a4bfeb2e75b20/src/gwt/acesupport/acemode)
  2012-11-09 20:28:46Z, untruncated tree 3201 entries, all eight files.
  Headers copyright 2009-12 RStudio and AGPLv3. This is the latest
  commit returned by the historical cutoff query before Ace import, not
  proof of the exact copied revision.
- [Ace import commit](https://github.com/ajaxorg/ace/commit/af70013668c265b03dba91ce3dc158649abe118c)
  2012-11-12, Garen Torikian, all eight files added. All original Ace
  headers copyright 2009-11 RStudio and AGPLv3.
- [Ace PR #1117](https://github.com/ajaxorg/ace/pull/1117), authored by
  jjallaire, merged 2012-11-26. PR body states licensing issues covered
  by corporate CLA. No private signed CLA obtained; do not infer its
  exact terms solely from this statement.
- [Ace PR #1622](https://github.com/ajaxorg/ace/pull/1622) expressly changes
  RStudio contribution to BSD. [Commit 18ae7215](https://github.com/ajaxorg/ace/commit/18ae721541307a5ff2b5f6e98419ad3a06051d4e)
  2013-09-23 replaces AGPL header in four mode files. Merged 2013-09-25
  f6bcd82c363d04fb1b11ced8d58670670ee601ff.
- [2013-09-25 permission record](https://github.com/ajaxorg/ace/pull/1622#issuecomment-25126340):
  gjtorikian publicly reproduces JJ Allaire email consenting to change
  the license on that submission. Publicly reproduced correspondence,
  not independently authenticated original email.
- [Will Norris question](https://github.com/ajaxorg/ace/pull/1622#issuecomment-33615454)
  2014-01-29 identifies r_highlight_rules, rdoc_highlight_rules,
  rhtml_highlight_rules, tex_highlight_rules as missed.
- [Direct jjallaire confirmation](https://github.com/ajaxorg/ace/pull/1622#issuecomment-33615974)
  2014-01-29: explicitly confirms those four covered by the email
  and removal of AGPLv3 license component. Same account as contribution
  PR author, explicit submission and file scope.
- [Commit b4418d2f](https://github.com/ajaxorg/ace/commit/b4418d2ffd44737faef49c01812d529a966c9004)
  2014-01-29 Will Norris changes all four remaining highlight-rule
  headers to BSD. Both historical change patches inspected.

This establishes positive submission-specific BSD relicensing evidence
for eight files, not a grant for unrelated RStudio code, all AGPL
software, or separate third-party inputs. No author outreach needed for
this bounded attribution unless independent review finds a new gap.

## Source lineage

Connector text comparison: trim surrounding whitespace and empty lines,
ordered longest common subsequence of whole-file lines including headers;
not source equivalence, percent copied or exact import revision.

| Source file | RStudio 2012 lines | Ace original lines | LCS |
| --- | ---: | ---: | ---: |
| r.js | 96 | 115 | 82 |
| r_highlight_rules.js | 179 | 179 | 176 |
| rdoc.js | 34 | 32 | 28 |
| rdoc_highlight_rules.js | 91 | 93 | 88 |
| rhtml.js | 53 | 57 | 48 |
| rhtml_highlight_rules.js | 42 | 43 | 37 |
| tex.js | 42 | 43 | 37 |
| tex_highlight_rules.js | 99 | 100 | 96 |

Exact Git blob evidence for RStudio witness, original Ace import,
relicensing revision, current Ace source is in embedded.json:

| File | RStudio witness | Ace import | BSD change | current Ace |
| --- | --- | --- | --- | --- |
| r.js | 50828b2cd7658f57c6cbc722229bc2f3cebe4e8c | 11cfe79c23e3e3318514d66eb691bda49c72bac1 | abfabd03c0d30c0d139375a5a5dacc9d80a9da08 | 63e1b71f933835d3550e4faa98a81a5275313174 |
| r_highlight_rules.js | bf6e9ead9603fa021159f1cb0b9ef92f0fd26b28 | f59be4e9a3f43b7a253aa5c11707961c29dc6ab8 | 27eaaf5d6fae1eca40b45cf9e74270978aa9693a | f4c6df854095001939a45e5d57595584600c6855 |
| rdoc.js | 7502569931b872814fa31d35e4603716ad25e102 | e095be081a49857bb28d10951c2e74fe982334a2 | bc580668a9f71df8ec769accb33bfa171619a509 | f1b082a4018f9cf1d997f23970644560e80914bb |
| rdoc_highlight_rules.js | dfd8409852687ce11773dc7661c2ecf8353feda0 | c5bbe145812548c7f669df568bc18108fe13ecf1 | 070332134be8cbf43edec595eadb8151271d0ea4 | 0236e734d53495c1dd0d32398186bf28bcc0b850 |
| rhtml.js | e55272a0f064d017f211a3ec82fa7a2263b1b752 | c999cf222fc054968fd2983b58e772c7f0d3bcc5 | 74aa843b9653b4775a4ba778fd970a8a4eb361f7 | e9f788af458c75398cdd50a81808c7f794f07df7 |
| rhtml_highlight_rules.js | 5ae04ffcae7cac9ec5dd589285b1cea9c61395d0 | 08d8a720a1e333e26ada9517bcae25e382b964c8 | 6dc2fc9004ed477b104e46b87aa6696c96a0a619 | f85220ebdfd9b7f62c99e24daf3a915eb66e75a2 |
| tex.js | 914046d00d8fae3d1f2fc6234ccb60b403a08f9e | 580f17e2c167a46eaf34fac9a8a588ff6d30f03a | f01be1d513f2ca31df48a452b3f4c59cdd74b54d | 768f1d4a5718ce2f52216958b6879b0a7d1a99c4 |
| tex_highlight_rules.js | 6bd5c6565442efb0d77761511646b564b07061d4 | 6c5e34a9d33184a2a1c2abd5dea13969e15766ad | 6ee3977bca6c66f802672fe46222845018757aa4 | 008bb7ac925729dfc3981cbd89e85c8b6a70f825 |

## Truncated disclaimer and complete historical BSD text

All eight current headers, and their eight respective relicensing
revision headers, terminate after "ARISING IN ANY WAY OUT OF THE USE OF".
The defect was introduced at relicensing; not caused by current minifier.
Seven current files include Initial Developer boilerplate, rdoc_highlight_rules
does not. All eight credit RStudio and Ajax.org and state BSD with three
conditions. No invented replacement grant or full original header.
Full [Ace LICENSE at 18ae7215](https://github.com/ajaxorg/ace/blob/18ae721541307a5ff2b5f6e98419ad3a06051d4e/LICENSE)
Git blob 4760be2a6220cf545129b233e20574f2a7bb630e equals current source
LICENSE and shipped vendor/licenses/ace.txt exactly. Missing suffix is
"THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE."
The existing complete text therefore supplies the applicable BSD
conditions/disclaimer, with explicit RStudio copyright and Ajax.org
initial-developer attribution in NOTICE. Preserve 2009-11 as credited in
the delivered source; 2009-12 is separately identified as the dated
RStudio source witness. No new duplicated license file or vendor overlay.
Eight bounded root-to-current-header relations compare the complete
normalized prefix, require copyright and BSD markers in leading comment,
and permit only the known missing suffix. Synthetic negative controls;
exact pins verified by existing online evidence gate. New tests pending.

## Runtime scope

Re-downloaded actual [artifact 15608491705](https://github.com/undel-gh/hass-configurator/actions/runs/46887998283/artifacts/15608491705).
ZIP SHA-256 f8fc3dbecc759586072d3660e0be0ecf5277b88bf75c9300392761e62730aedc,
matches GitHub metadata, CRC clean. residual-attribution.json 886014
bytes SHA-256 9419360b5fc6e01a9a2a4d1bf21b135e2999d233648955d1a921e096522afda2,
exact source_checkout. 233 mode/extension/keybinding containers and 492
lexical module IDs, eight source mappings, only these four containers
have target IDs in delivered scan:

| Container | Target module names (ace/mode/ prefix omitted) | Delivered Git blob |
| --- | --- | --- |
| mode-r.js | r, r_highlight_rules, tex_highlight_rules | 2802f4f9793932f0b91736c926cf697f4f5db956 |
| mode-rdoc.js | rdoc, rdoc_highlight_rules | ba4852eb638c4d236e3b4646aff706f204546b88 |
| mode-rhtml.js | rhtml, rhtml_highlight_rules, r_highlight_rules, tex_highlight_rules | 1ec2b1cedbe3f28c086691a37394c40ce785542d |
| mode-tex.js | tex, tex_highlight_rules | 50f84df7933b0234a41ffb992cbe860c27feeb4c |

Not AST/minifier reconstruction or universal absence claim outside
the target census. Current RStudio whole product, AGPL distribution,
separate runtime package and R interpreter not inferred. No runtime,
profile, archive lock or worker changes.

## Disposition

New source-derived scoped BSD-3-Clause record ace-rstudio-mode-contributions,
partial, library, no version/ecosystem/PURL/OSV identity. Reuse complete
parent Ace notice with explicit supplemental NOTICE attribution. Expected
59 embedded records, 82 embedded notices, 63 BOM components, 4 literal
and 58 transformed relations; no runtime change. Exact new HEAD CI,
independent Round 15 and overall license clearance remain open.
PR #36/#32 Draft/HOLD. No full local suite run.
