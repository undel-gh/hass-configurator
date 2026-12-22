# R5.9b.3 — PL/SQL vocabulary provenance and proportional rights assessment

Date: 2026-12-22. Research only; **no original-author license clearance, outreach,
runtime change or merge authorization**. Baseline `39d5e7fb4a5b4ea4274db16b5558425fbc30aeb9`,
tree `7d6b56ce8969cdee4434907f1f7e2f3a4202cf4f`. Continue the
[R5.7d.6e.3 witness](ACE_IMPORTED_GRAMMAR_RESEARCH.md) and review all evidence
in the cumulative attribution round. This is not a request to approve PR #36.

## 1. Acquisition and exact change points

Ace [PR #5037](https://github.com/ajaxorg/ace/pull/5037) explicitly permits
downstream use of the contribution on terms of the recipient's choice.
The observed three discussion entries (coverage bot, empty review, maintainer
thanks) contain no identification of the vocabulary acquisition source or
confirmation of upstream document permission. This supports the author's own
contribution, not a grant by Oracle or TechOnTheNet.

The pinned source path in each PL/SQL revision below is
`src/mode/plsql_highlight_rules.js`. Parent SQL path is
`src/mode/sql_highlight_rules.js`.

| Revision (immutable) | Git blob | Bytes |
|---|---|---:|
| [Parent SQL](https://github.com/ajaxorg/ace/blob/95e9664a28096606c77cc0569260550b705623e0/src/mode/sql_highlight_rules.js) | `25abee028d2566f1bf826821cf3e7395c6ef17ec` | 2352 |
| [First PL/SQL](https://github.com/ajaxorg/ace/blob/159aa70d551530f2866fb0006fad37bd75e60dda/src/mode/plsql_highlight_rules.js) | `e411fcde024d6661a3629d9148fbee507d0d547e` | 5800 |
| [2025-11-10 delimiter](https://github.com/ajaxorg/ace/commit/7c35a89a9a7418a4a7e0315d00952db7018a1170) | `132e8e25f93051c5a65d82f31c52ffd161625efa` | 5801 |
| [2025-11-11 QUALIFY/ROW_NUMBER](https://github.com/ajaxorg/ace/commit/0ff33c16aeab40db02bfbb68aaf2a459c09ec52f) | `591a820473e379db963ba57cba55e889941cc3ed` | 5820 |
| [Pinned Ace 1.45.2](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/plsql_highlight_rules.js) | same as previous row | 5820 |

The first change replaces one comma with a pipe and appends the missing final
LF, otherwise byte-exact. The second inserts one keyword (`qualify`) and one
function name (`row_number`); the entire resulting file equals the linked
1.45.2 source. The nine inherited ordered SQL regex fields and retained four
dictionary strings continue to pass the earlier source/carrier comparison.

Oracle's [10g R2 Table D-1](https://docs.oracle.com/cd/B19306_01/appdev.102/b14261/reservewords.htm)
and [XE Table B-2](https://docs.oracle.com/cd/B25329_01/doc/appdev.102/b25108/xedev_reswords.htm)
remain strong lineage evidence: the prior 92/93 displayed-position finding,
nonlexical order and original comma boundary are not explained by independent
alphabetical sorting. Twelve added keyword names occur in the pinned Ace SQL
parent. The earlier bounded TechOnTheNet
[alphabetical index](https://www.techonthenet.com/oracle/functions/index_alpha.php)
witness remains 136/136 under its previously documented normalization, not
an archived exact pre-2023 index or proof of the actual acquisition. The
publisher's current [copyright notice](https://www.techonthenet.com/copyright.php)
states restrictive use and distribution terms; it is not an open grant.
No new index content or document table is downloaded into the project or
redistributed here. Oracle's [documentation legal notice](https://docs.oracle.com/en/dcommon/html/cpyr.htm)
likewise does not provide blanket document redistribution permission.

The later two additions have separate functional support: Oracle's 26
[SELECT reference](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SELECT.html)
documents the clause, and its [ROW_NUMBER reference](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROW_NUMBER.html)
identifies the analytic function. [ROWNUM](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROWNUM-Pseudocolumn.html)
is a pseudocolumn, not that analytic function. This reinforces the distinction
between a functional spelling and the highlighter's chosen display category;
no assertion that every keyword is reserved or every function entry is a
function in every Oracle version.

## 2. New comparative source evidence (not original acquisition)

The separately published [ANTLR grammars-v4 PL/SQL lexer](https://github.com/antlr/grammars-v4/tree/c59afdbe12c110f709a8e3bc7969a20abe874413/sql/plsql)
was already available before PR #5037. Both pinned lexer headers expressly
identify Apache-2.0 and named authors Alexandre Porcelli, Ivan Kochurkin and
Mark Adams; they are source-specific notices, not an Oracle grant. The
historical and current README are separately pinned. Current README cites
Oracle documentation; therefore independent publication of the lexer is
**not** proof that every part has independent original authority. Do not
import the lexer, rely on its license to clear the original Ace dictionary,
or identify it as a distributed component. A future source-specific review
would need to examine derived inputs and license obligations before any reuse.

| Snapshot | Lexer git blob | README git blob |
|---|---|---|
| [2023-01-07](https://github.com/antlr/grammars-v4/blob/c59afdbe12c110f709a8e3bc7969a20abe874413/sql/plsql/PlSqlLexer.g4) | `3d04d23516b74fb17674900bb8dc5e99051eb30d` | `4183ba36c8c99b8d4299c069f2b2f15325d8505f` |
| [2026-12-22](https://github.com/antlr/grammars-v4/blob/5afe5908bb98b635d7bd9db6f2fc7a5f4e41e602/sql/plsql/PlSqlLexer.g4) | `faa8707cdb0e663fa02e6ce8deb013d579060924` | `18ee352ef9324ba077414b2931beb4af93d2417c` |

Exact lexer bytes: 103577 / 119419; SHA-256
`c0d67f27f8656393cf6f1a0227d88bb67ab99bbbd0f524d04d6cf91f2ddc4eca` /
`c05adabcb4514b2836b08e270f1712dd9bbb2c818c35a62b7c196d5d3ddfca78`.
The inert line-form scan matches only anchored simple uppercase token-name /
single uppercase ASCII literal rules ending with a semicolon. It uses
literal values, not the rule names, and verifies uniqueness. It deliberately
does not parse/execute ANTLR, infer semantic tokens, match substrings in
comments, or expand compound rules. As a bounded lexical scan it is not a
full active-rule census. Historical/current counts 2198 / 2414 distinct
literal values. Both references yield the same overlap:

| Ace dictionary | 2023 initial | 1.45.2 retained |
|---|---:|---:|
| Keywords | 97/104 | 99/106 |
| Constants | 2/2 | 2/2 |
| Functions | 136/136 | 137/137 |
| Types | 28/28 | 28/28 |

Initial seven unmatched positions: the six retained historical spellings
`arrow`, `clusters`, `colauth`, `form`, `tabauth`, `views` and the
comma-joined position. Current seven: the same six plus `qualify`.
These are observations about the **existing Ace dictionaries**, not new
entries copied from that external source. The six old names are visible in
the historical Oracle table; contemporary Oracle documentation corroborates
the later clause. No claim that these seven names are invalid, absent from
all other syntax rules or safe to remove. A common subset of a much larger
lexer vocabulary supports factual spelling, not the specific four Ace lists'
selection and organization or original acquisition.

## 3. Delivered behavior and proportionality

The current 273 positions have 272 distinct names, with only `case` in
two categories (function and keyword; keyword wins). Actual Node tokenizer
uses the delivered pinned `ace.js`, modelist, SQL and PL/SQL modes. The
research scans all retained JS for highlighter definitions: exactly one
PL/SQL highlighter definition, in `mode-plsql.js`. All 272 names in lower
and uppercase replay in both SQL/PLSQL mixed load orders (1088 word checks),
plus eight PL/SQL fixture lines and six SQL controls per order; eight
file-extension checks per order. It verifies case, mapper precedence,
block/line comments, quoted-string handling, identifier boundary and prior
comma fix. `.sql` selects SQL, `.plsql` PL/SQL (case-insensitive);
`.pls`, `.pks`, `.pkb`, `.ora` select text on this baseline. No
extension expansion or intentional syntax correction here.

Recommended **proportional retention candidate**, not final clearance:
the small dictionary names express functional syntax, the constants/types
have mechanically factual character and the function list is sorted
mechanically. A distinct nonalphabetic historical keyword selection and
the near-exact index selection nevertheless justify keeping the original
document scope explicitly open. Unlike prose, these are short functional
names and a display mapper; standalone origin evidence for all names is now
substantially stronger. Do not conflate this with a database-rights analysis
or blanket rights over the works. CJEU
[SAS Institute C-406/10](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62010CJ0406)
distinguishes program functionality/language from protected program
expression, and recognizes possible protection for original manual
expression. [Football Dataco C-604/10](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62010CJ0604)
distinguishes creative database selection/arrangement from mere effort;
[Directive 96/9/EC](https://eur-lex.europa.eu/eli/dir/1996/9/oj/eng) separately
addresses substantial investment/extraction. None automatically settles
this particular factual list, applicable jurisdiction, database status,
contract or publisher-specific rights. No legal opinion or grant is issued.

Options for cumulative decision:

- Preserve exact behavior and existing Ace attribution if the maintainer's
  scoped risk assessment (and legal advice where needed) accepts this
  distinction; retain historical source references, not an invented notice
  implying permission.
- If source-specific authority remains necessary, first seek acquisition
  clarification from the PR contributor, followed by source-specific
  publishers if needed. No communication authorized or sent here.
- If retaining the exact selection is not accepted, approve a separate
  independent vocabulary specification. The separately published ANTLR
  vocabulary is a comparative candidate after source lineage/authority
  review, not a drop-in replacement. Oracle's documented
  [V$RESERVED_WORDS](https://docs.oracle.com/en/database/oracle/oracle-database/26/refrn/V-RESERVED_WORDS.html)
  and [V$SQLFN_METADATA](https://docs.oracle.com/en/database/oracle/oracle-database/26/refrn/V-SQLFN_METADATA.html)
  are possible factual acquisition paths, requiring version/access/terms,
  category and reproducibility assessment. No database access/query,
  license evaluation of an installed Oracle database or new vocabulary
  generation performed. Mechanical rearrangement of the old list is not
  independent acquisition.
- Only if separate approved replacement is necessary: deterministic
  source/overlay rebuild, category/state and extension tests, SQL isolation,
  browser smoke and exact distribution/absence gates. Removal would
  sacrifice dedicated PL/SQL highlighting and needs explicit approval.

## 4. Replay and boundaries

`research_imported_grammars.py` now requires six additional immutable
historical reference pins and verifies the exact two Ace change-point
transitions, both lexer/README pairs, category census and both overlap
matrices. Unit negative controls reject drifted transitions, changed
membership, duplicate literal/rule names and wrong scope; real Git blob
validation is also required by the existing pinned fetch. No external
source body or new dependency is delivered. New Node report:
`node scripts/research_plsql_vocabulary.cjs /tmp/plsql-tokenizer.json`.
Both reports are emitted by retained-worker research CI. Local comparison
replayed the exact six historical pins and existing three source blobs
against delivered minified carrier; the upstream plain archive carrier is
checked in CI, not falsely claimed as reproduced locally.

Historical pin occurrences: 338 -> 344 (PL/SQL 2 -> 8); 37 families, 40
carriers, 41 module-carrier occurrences unchanged. The live consolidated
source pin is reconciled; original residual decisions, attribution and rights
status retained. 104 embedded records, 114 notices and 98 components
unchanged. Prior R5.9b.2 exact-parent CI 9/9 successful; actual native ZIP
17535280293 SHA-256
`a3d3a3db9255710716d646220de8354101711b8e5d298db984873248f625af83`,
CRC 8/8, both reports declare parent checkout, 338 grammar pins and
31 Vue tokenizer lines per load order corroborated by inspecting contents.

Local Python suite: 429 discovered, 414 passed, 15 archive-gated skips,
0 failures; 41 imported-grammar unit tests all passed. Node v24.24.0,
470 JS files scanned, both load orders and all checks passed. Residual
register verifier passed. Exact-HEAD CI and cumulative independent review
remain separate.

No new wheel/sdist/Docker rebuild, real HAOS, current artifact inspection,
permission or public-release signoff. Prior scoped technical verdicts and
D2/D3/D4/D5 gates remain separate. PR #36 and #32 Draft/HOLD; issues #9,
#24, #33–35 and #37 remain open.
