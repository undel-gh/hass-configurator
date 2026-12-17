# R5.7d.5c — PHP completion metadata provenance and licensing

Date 2026-12-02. Baseline 16959ff3c01b5b9941a3444e5c8808eac518005e. Exact baseline all
three workflows SUCCESS (46892853413, 46892853435, 46892853418).
No fresh ZIP inspection at this baseline. PR #36/#32 Draft/HOLD.

## Scope and history

[Original 2014 import](https://github.com/ajaxorg/ace/commit/daaa34d3150f8160a6fde04ce94c32a621260c8c)
Adam Jimenez, 2014-10-27, PR [#2213](https://github.com/ajaxorg/ace/pull/2213)
adds php_completions.js (9401 lines). PR discussion does not identify a
data extraction source. 2016 useless escapes, 2017 spelling, 2018 keyword
completions and sorting, 2019 spelling, [2020 update](https://github.com/ajaxorg/ace/commit/ae250395060e97b38a9372c761adf259236e6212)
PHP 7.3 additions and removal of incorrectly parsed C material.
[2022 additions](https://github.com/ajaxorg/ace/pull/4726), commit
7d5f4b83f3ecc854e70f1508e9247e39ca9de30a, 2022-05-30, contributor
permission checkbox checked. Contributor grant is not authority over
third-party data. The two eras have distinct provenance.

Strict JSON parse of functionMap (no execution), original 2306 unique
keys (2254 nonempty descriptions), pre-2022 2311 keys, current 2564
unique keys (2478 nonempty descriptions, 86 empty/null, one explicit
null locale_accept_from_http). Original keys all retained, 258 added
(5 before 2022, 253 in 2022), 303 original rows modified in one or both
fields; source does not establish exact extraction script. Current
docHTML receives second array field. Signatures are retained data
even though getFunctionCompletions does not display that field.

## Primary source witnesses

PHP 5.3.29 exact commit babeca356b657f2fe14a8be21d31eadadc5a971a, 2014-08-13.
- ext/standard/array.c d1397a5f0f06b0086d8b104c63596b5774f20d7f:
  array_change_key_case retains historical typo Retuns and bracket wording;
  array_diff and array_diff_assoc signature/description match.
- ext/standard/string.c 907301dfdfd2b81fd07bc0c0dedf16845c58acc2:
  addcslashes (including escaped control sequences), addslashes.
- ext/standard/math.c ab9d4e4bc3f521e20ef3190cf86646204dbc5058:
  abs, acos, acosh exact signature/description.
- ext/zip/php_zip.c b1a1a3628c4ed0ad78fb0cc4a99b06a56aa281c4:
  addGlob and addPattern class qualifier ZipArchive:: removed in Ace,
  distinctive description and old signature retained.
These all carry PHP License 3.01 and copyright 1997-2013 The PHP Group.
Not proof of PHP 5.3.29 as uniquely original extraction version.

Zend/zend_builtin_functions.c c60cff522c24da2c706f60c99b0f9c25acdd946e:
47 same-name normalized nonempty description matches in current map
using proto first-line signature/name and collapsed whitespace,
including func_get_args exact signature/description. Source header
Zend License 2.00, copyright 1998-2013 Zend Technologies Ltd. Separate
license from PHP root. No entire engine included.

PHP Manual 2022 witness 9fc8bcc0836f56a98cf432c8f933e0d96c8d680a, 2022-05-30 13:16:44Z
(before addition). reference/array/functions/array-column.xml
efe17ae346cd1151a3248743665e7c68396be4df and
reference/curl/functions/curl-multi-setopt.xml
cf2c3214ee7c137239a8ce64d2fd32cd91e2967a: exact refpurpose and names;
modern signature format matches methodsynopsis fields. Not proof of
exact extraction route. bookinfo.xml d673cdb42f205e98bacbdb8d685bb740268900e0
identifies PHP Documentation Group, CC BY 3.0 or later. Exact complete
appendices/license.xml 6800d01adfce9dfb797c0b8a6047f297a55415fa retained.
2020 is_countable Manual witness 991ae97a differs from Ace wording;
PHP 7.3.20 array_key_first/last comments also differ. Do not assign
all 2020 additions by date alone.

## Residual risk

Original parser apparently swallowed C function body text in descriptions
(debug_print_backtrace, DOM XPath, mysqli, quoted_printable_encode, etc.);
2020 patch explicitly removes some. Current map still has four nonempty
strings with C markers: dom_document_relaxNG_validate_file,
dom_document_relaxNG_validate_xml, dom_document_schema_validate,
dom_document_schema_validate_file. 90 descriptions contain HTTP(S) URL
markers; W3C DOM references are leads, not proof of copied specification
prose. Five descriptions exceed 300 characters (array_intersect_ukey,
enchant_broker_set_ordering, php_snmpv3, str_word_count,
stream_socket_shutdown). Other PHP extensions, external PECL, legacy
PHP revisions, aliases, manually added material and escaped fragments
may remain unmatched. No blanket root-license assumption.
R5.7d.5e will assess actual W3C document expression separately.

## Licensing path

Historical root PHP LICENSE 3.01 blob 3cc8b777b77259046155b82f23e189d4c5c56d6e;
Zend/LICENSE 2.00 blob 8acb9af4f8a589076f305c31501565a2cfe0f6ff.
Historical acknowledgments reproduced in NOTICE with scope qualification.
PHP Manual attribution: PHP Documentation Group, dated 1997-2022 witness,
title/source/license URI, extracted/reformatted descriptions. Full
original DocBook legal appendix preserved, not re-rendered or rewritten.
Current PHP official [license page](https://www.php.net/license/) and
[accepted RFC](https://wiki.php.net/rfc/php_license_update) establish
2026 successor versions. [Immutable PHP policy](https://github.com/php/policies/blob/67fbca9739e3de9823c297cdb9a938e3b532be93/php-license.rst)
blob 57c38af70bdbf4ceb9ae21439a8fa3e0853f80e0, adopted 2026-04-04:
PHP Group exercises clause 5 of PHP-3.01 for version 4, Zend exercises
clause 4 of Zend 2.00 for version 3. Both based on BSD-3-Clause.
[New exact root text](https://github.com/php/php-src/blob/e4394946c2feeab74e79ae5c289a4c0120967dd1/LICENSE)
blob ee42a57fffbbbbb7c7dcfa81dbf6981ec9a00770 retained as successor
reference. Upgrade route supported for covered historical PHP/Zend
material, not automatic for third-party inputs or Manual. No downstream
license election or blanket BSD-3-Clause assignment in this increment;
recommend scoped election after full file census and maintainer review.
No new author outreach.

## Delivered payload

Two retained containers, both upstream minified and delivered Git blob
equal, directly inspected for module marker and historical/2022 prose:
mode-php.js 033aecf9179c1c55cca9fbc5d4883ed54792f4ce and
mode-php_laravel_blade.js e0c1cdee806abd82bf280fdd034f398931b27591.
Unminified witnesses 5dc3073f81b74c10fd2fbda3718d89d9a7ad527f and
cd08a2c10fdb66dccd58712d5a8dab09c0362a63. No minifier reconstruction
or full map extraction from built containers asserted. PHP worker
exclusion unaffected. No runtime/profile/lock change.

## Inert corpus research (execution pending)

scripts/research_php_completions.py and isolated research job compare
three Ace map snapshots against these pinned candidate source corpora:
- php-src 5.2.17: dabfd7727f5496ebd913488f6a996117f8597686
- php-src 5.3.29: babeca356b657f2fe14a8be21d31eadadc5a971a
- php-src 5.4.34: 68e556fc008f46d43716a53bce58d62d0f8b8f5a
- php-src 5.5.18: a856d8cc4f18ebd63c112a55f3de20602e7d12a3
- php-src 5.6.2: f94c1df85fb004bb35091da5cebe730589a409b8
- php-src 7.3.20: f1a84334be96b4b440fa9726ae8bb116e509455a
- doc-en 2014: d7a244ba75f1e8c7a5be8ec229b02190c4c68f58
- doc-en 2020: 087a636933ab1797a0f3ef2955b5f01fc7afdaab
- doc-en 2022: 9fc8bcc0836f56a98cf432c8f933e0d96c8d680a

No checkout of third-party trees; Git regular blobs read by exact hash,
bounded per member/total/file count, strict JSON map parsing, no JS/PHP
execution, no XML parser or external entity expansion. Same basename
(casefold/class suffix) plus normalized description matches, raw
signature relation for proto comments, refpurpose-only for Manual.
No arbitrary substring classification or guessing from name alone.
Header labels are hints, not legal verdicts; preserve all alternative
witnesses (including ambiguous names and both historical/current maps),
file paths, Git blobs, line numbers and hash of delivered description.
Unknown/short/common text and no matches require manual review; no
negative absence proof. Report includes residual code/URL markers,
not copied prose or third-party archives. Five targeted tests, new
CI/artifact pending. Git sources may omit extensions or prior versions;
broader corpus and exact import reconstruction not claimed.

## Disposition

Three partial review-only records (PHP, Zend, Manual), four complete
historical/successor reference notices, no package identity or new
SBOM component. Expected 63 embedded records, 87 embedded notices,
63 BOM components, 4 literal/58 transformed relationships. Actual new
CI and evidence artifact pending. Next R5.7d.5c.1 corpus inspection and
license disposition, including possible bounded physical remediation
of malformed descriptions if required and approved. No runtime
modifications, no full local suite, no license clearance. PR #36/#32
remain Draft/HOLD.

## R5.7d.5c.1 — first corpus run failure and bounded correction

Exact HEAD bf022b48a7ff9bcd6f6d76a7f6f10c6595e28527: Offline foundation 46895898758 and migration
rehearsal 46895898836 SUCCESS; retained research 46895898813 FAILURE,
three existing jobs SUCCESS. PHP job 143512066133 passed all five
tests and all Git fetches, failed in source_blobs size guard.
Actually downloaded [artifact 15612115666](https://github.com/undel-gh/hass-configurator/actions/runs/46895898813/artifacts/15612115666):
561 bytes, SHA-256 077ca2cc5f69f1aac958d375e7f70395f02091f01372f08e35382d0c5920adb0
matches metadata, CRC clean; exact source_checkout, incomplete status.
Only PHP 5.2.17 completed: 1363 files, 24702363 bytes, 2991 candidates,
6227 match relations across three Ace maps, 41 files with non-UTF8 bytes.
No row results emitted before failure; no coverage percentage inferred.

Untruncated Git tree metadata for all five remaining php-src and three
doc-en snapshots inspected. The only selected files above 8 MiB are
ext/fileinfo/data_file.c:
- 5.3.29: fed2728e9f3c6619ca02c03e5598e2c059f18b37, 13820441 bytes.
- 5.4.34 and 5.5.18: 15e0fa6a8aedbfd2bd979f9bbad264b7e8412138, 15801957 bytes.
- 5.6.2: 5b24670a729f93451fb08ff6812c3fba6b256878, 16998743 bytes.
- 7.3.20: fb48cbdb35c02ffb031f6d692d68437558488b9d, 32171095 bytes.

Metadata total selected source size per remaining PHP snapshot
44989493 / 47535282 / 49655415 / 51632064 / 77931069 bytes.
Manual XML snapshots 37246561 / 44250024 / 33336697 bytes, no oversized
members. The original MAX_TOTAL is 512 MiB per snapshot; failure is
consistent with the single-member 8 MiB limit, not cumulative volume.
Keep original limits, allow only four exact path/hash/size tuples
under a separate 32 MiB absolute cap, verify actual bytes against Git
blob as before. No skipping the file, no general increase. Diagnostic
includes path/hash/size/total; sixth regression test checks wrong
path/hash/length, aggregate bound and ordinary file negative.
New CI and full corpus artifact pending. No license election,
runtime or inventory changes. PR #36/#32 Draft/HOLD.

## R5.7d.5c.1 — successful corpus artifact inspection

Exact corrected HEAD fc9df0d0cb03a0704cd54f663feba9d999e354c9, PHP job
143516772217 in run 46897213421 SUCCESS, six research tests passed.
Actual [artifact 15612186677](https://github.com/undel-gh/hass-configurator/actions/runs/46897213421/artifacts/15612186677)
704823 bytes, ZIP SHA-256
227ca0f21330f21a3069ad68845149ed14c81af2e0fb244f4357d197951d498a,
matches metadata; CRC clean, one php-completions.json, 23083541 bytes,
SHA-256 6f0fe31c12b52cb957b392f10e51cb559b47121e248a9ac3eec7f52c14470428.
Exact source_checkout, status corpus-matches-generated-review-open.
All nine snapshots processed. Across snapshots (not unique files):
47926 file observations, 411278968 bytes, 50677 candidates,
43212 match relations across three maps, 179 invalid-UTF8 file
observations (replacement decoding used; evidence limitation).
No ZIP or raw prose copied into repository.

| Current description candidate combination | Rows |
| --- | ---: |
| PHP-3.01 | 1699 |
| PHP-3.01 + Manual | 449 |
| Zend-2.0 | 38 |
| Zend-2.0 + Manual | 12 |
| Manual only | 173 |
| Other only | 21 |
| Manual + other | 6 |
| PHP-3.01 + other | 1 |
| None, nonempty | 79 |
| Empty/null | 86 |

2399/2478 nonempty matched (96.81%); not copyright coverage or proof of
unique source. 2149 have PHP-3.01 candidates, 50 Zend-2.0, 640 Manual
(sets overlap). Current witness relations include 10655 exact normalized
signatures, 10 class-prefix-removal, 2270 different/transformed signatures
and 1783 Manual refpurpose-only (not unique rows).

| Cohort | Nonempty | Matched | Unmatched |
| --- | ---: | ---: | ---: |
| 2014 | 2243 | 2220 | 23 |
| 2018–2020 additions | 3 | 0 | 3 |
| 2022 additions | 232 | 179 | 53 |

Cohort counts derived from rows; 2014 original map itself had 2254
nonempty. In 2022 all 179 matched rows have Manual candidate;
11 also PHP/Zend source. 2022 Manual-only 168.
Do not assign ambiguous rows solely from chronology.

### Resolve nonstandard file headers

28 rows have other-or-unclassified-header candidates. Source paths
are exactly ext/enchant/enchant.c, ext/fileinfo/fileinfo.c and
ext/skeleton/skeleton.c. Reopened all seven distinct Enchant/Fileinfo
blobs (three Enchant, four Fileinfo); explicitly PHP License 3.0,
copyright The PHP Group 1997-2013/2014/2018. 21 Enchant and six
Fileinfo rows (including mime_content_type which also matches PHP-3.01).
Not external Enchant or libmagic implementation provenance.
Official historical PHP-3.0 text pinned at
https://github.com/php/web-php/blob/b24d3106d45cc39e34ae0055386a1ae387019a20/public/license/3_0.txt
blob a567f335d3b3cb8c01460bfd82f7db7256fed754, section 5 upgrade clause.
Its introductory description says old PHP versions, but explicit
actual 2014/2020 file headers establish the witness terms. Root
PHP-3.01 and historic 3.0 both provide upgrade; official current
https://www.php.net/license/ confirms earlier-version election.
Header classifier now recognizes exact PHP-3.0 marker separately;
conflicting markers remain unclassified.
One template confirm_extname_compiled remains (skeleton.c placeholder
header __header_here__, no file-specific license established).
Recommend removal as non-real API completion only after approval.

### Unmatched 79 and bounded next-pass normalization

44 of 53 unmatched 2022 rows start with Alias of and end in a call,
one additional mysqli_execute says Alias for. Exact 2022
language-defs.ent 2dc065058f83b8a97792a47b2a7609798d36f553 declares
Alias as "Alias of". Opened chop, is_double, date_create_immutable and
socket_setopt XML: refpurpose Alias entity plus function/methodname
markup; direct transformed text corresponds to rendered Ace wording.
SQLSRV commit/execute XML adds inline function parentheses in rendered
Manual, not evidence that Microsoft SQLSRV binary is included.
New candidate pass ONLY for pinned 2022 snapshot: verify exact
language-defs.ent blob and declaration; replace literal Alias entity
and render simple function/methodname as name(), preserving unknown
entities. Existing literal-normalized candidates retained, additional
display_relation explicitly recorded, no XML parser or arbitrary
entity resolution. Two new regression tests. New full report pending;
do not count the 44 as all verified.

Other 2022 unmatched: delete, imagecreatefrombmp, imagecreatefromwebp,
mysql_db_name, mysql_xdevapi_expression, mysql_xdevapi_getsession,
mysqli_execute, sqlsrv_commit, sqlsrv_execute. SQLSRV two exact XML
witnesses after bounded inline render; remaining require further review.
Older unmatched include 2020 additions/edited wording, language
constructs, aliases and malformed historical extraction. No complete
disposition by date or blanket public-domain claim.

### Four malformed C descriptions: direct origin established

Reopened PHP 5.3.29 ext/dom/document.c
ff3c8ed3cba29618b0bfaf743333d8ae0e238b76 (PHP-3.01, 1997-2013
The PHP Group; Christian Stocker and Rob Richards credited as authors).
Bounded comparison of four proto line + following function body +
end comment:
dom_document_schema_validate_file line 2044;
dom_document_schema_validate line 2051;
dom_document_relaxNG_validate_file line 2133;
dom_document_relaxNG_validate_xml line 2140.
All four current description strings equal the following C body
and partial end comment after whitespace collapse, and all four
signature strings equal proto line including stray */ after boolean
to bool change. Confirms erroneous extraction rather than documentation.
The PHP 5.2.17 witness b730c2841186ab97647bf2fd93ed07a3eb4d5395 also
contains those four source blocks. Not executed C code; docHTML consumes
description as display data. Recommend deterministic bounded overlay
of the four rows (empty description and strip trailing */ from
signature, retain completion keys), separately approved; update both
runtime copies, exact upstream/delivered hashes, source/wheel/sdist/all
Docker layers and browser tests as applicable. No runtime removal
performed. Template removal considered separately; no blanket
exclusion of PHP modes.

### License disposition recommendation and limits

Preserve current three review-only records, 87 notices, no additional
BOM/PURL/OSV identity. Additional immutable source pins in existing
records. Recommend explicit PHP v4 / Zend v3 BSD-3-Clause election
for positively established covered expressions, not whole PHP map;
historical PHP-3.0/3.01 and Zend-2.0 terms and source copyrights
preserved as evidence. Manual CC BY 3.0 remains independently attributed.
Do not convert header hints into blanket license claims; exact per-row
scope, rendered alias results, remaining unmatched and ambiguous
material, signature-only material, additional file-specific notices and
independent review remain open. No election implemented yet.
No local complete suite or runtime change. New CI pending.
PR #36/#32 Draft/HOLD.

## R5.7d.5c.1 — refined report inspection and scoped downstream disposition

Exact report HEAD 9ce3ff89d11eb44c5d9b61021e83c55f9ff84bd9; PHP job
143521051106 in run 46898420584 SUCCESS, eight targeted tests.
Downloaded [artifact 15612382382](https://github.com/undel-gh/hass-configurator/actions/runs/46898420584/artifacts/15612382382),
719354 bytes, ZIP SHA-256
c0bb53963c180f70f1b15167c227958325ba773a1b2d16413b51499384deebdc,
matches metadata, CRC clean. Single php-completions.json 25442949
bytes SHA-256 3b9ebebe7bcb94d0333b7d994998cda05f51a8022557673493062768045413cf,
source_checkout exact, corpus-matches-generated-review-open.
Nine snapshots, 47926 file observations, 411278968 bytes, 50894
candidates (including rendered variants), 43263 match relations.
179 invalid UTF-8 observations unchanged; replacement decoding is a
limitation. Actual result 2447/2478 (98.75%) nonempty descriptions with
candidates, 31 unmatched, 86 empty/null. Not a percentage of licensed
code. No raw third-party source or ZIP committed.

| Current candidate combination | Rows |
| --- | ---: |
| PHP-3.01 | 1698 |
| PHP-3.01 + Manual | 450 |
| PHP-3.0 | 20 |
| PHP-3.0 + Manual | 6 |
| PHP-3.0 + PHP-3.01 | 1 |
| Zend-2.0 | 38 |
| Zend-2.0 + Manual | 12 |
| Manual only | 221 |
| Other (skeleton) | 1 |
| Unmatched nonempty | 31 |
| Empty/null | 86 |

2149 rows PHP-3.01, 27 PHP-3.0 (one overlaps), 50 Zend, 689 Manual
(sets overlap). 49 current rows have a docbook-inline-call witness;
48 are newly matched 2022 rows, one strptime was previously matched.
2022 cohort 227/232 nonempty with Manual candidate (216 Manual-only,
11 also source), five unmatched. No blanket assignment by cohort.

### Residual 31 (exact keys)

Four directly mapped C-body strings (already established outside the
normal description comparator): dom_document_relaxNG_validate_file,
dom_document_relaxNG_validate_xml, dom_document_schema_validate,
dom_document_schema_validate_file.

Eleven edited 2014 rows have historical original-map candidates:
create_function (Zend), debug_zval_dump, getKeywords, imagepsextendfont,
join, locale_get_keywords, pg_delete, pg_insert, pg_select, pg_update,
xmlwriter_write_element_ns (PHP-3.01). This is historical lineage
evidence; current edited wording not automatically matched or cleared.

Remaining 16 have no current/historical description match in this
census: array_key_first, array_key_last, is_countable (2020);
debug_print_backtrace, die, include, include_once, isset, require,
require_once, ucfirst (2014); delete, imagecreatefrombmp,
imagecreatefromwebp, mysql_xdevapi_expression, mysql_xdevapi_getsession
(2022). Some are language constructs or short factual text; no
automatic public-domain finding. In particular ucfirst wording is
suspect and delete is not an actual PHP function (dated Manual
delete.xml says so). Treat accuracy/remediation separately.
Skeleton confirm_extname_compiled is matched but unclassified,
additional to the 31. Signature-only material not covered by this
description metric; 86 empty/null descriptions do not establish that
their signatures are license-free.

### Scoped election implemented, not whole-map clearance

The prior recommendations above are superseded only for positively
established covered expressions. Effective downstream choice in NOTICE:
PHP License v4 (BSD-3-Clause) via section 5 of PHP-3.0/3.01 for
positively established PHP-source expression in the manually examined
pinned witnesses (array.c, string.c, math.c, php_zip.c, DOM document.c,
Enchant and Fileinfo witnesses), and Zend Engine License v3
(BSD-3-Clause) via section 4 of Zend 2.00 for positively established
expression from the manually examined pinned zend_builtin_functions.c.
Existing complete 2026 successor LICENSE, historical copyrights,
historical acknowledgments and references retained. No relicense of
independent contributors outside the upgrade clauses. The official
https://www.php.net/license/ and accepted
https://wiki.php.net/rfc/php_license_update explicitly support the
upgrade route and separate file-specific terms. This is a bounded
downstream election, not an assertion that all 2175 PHP or 50 Zend
candidate rows are proved covered. Manual CC BY 3.0 is maintained
separately for confirmed Manual-derived expression. Candidate-only,
ambiguous, unknown, signature-only and independent third-party material
remain open; inventory review records license:null/partial unchanged.
No new component identity, notice file, OSV query, runtime change,
or independent legal/release clearance.

Recommended next bounded remediation decision: retain both PHP modes;
remove four erroneous display descriptions and trailing signature
delimiters, consider removal of invalid skeleton template entry and
delete entry only after maintainer approval; preserve valid completion
keys; no wholesale data removal. Need separate implementation with
exact upstream/delivered identity and browser/source/wheel/sdist/all
Docker layers verification. Remaining historical/alias/Manual/source
provenance and W3C reference scope continue as targeted residuals.
No author contact or full local suite. New documentation/inventory
HEAD CI pending; PR #36/#32 Draft/HOLD.


## R5.7d.5c.2 — bounded physical remediation checkpoint

Baseline 75b29da3160c8add849bd3b3afc229245d571296; three exact-HEAD workflows successful
(46899169198, 46899169164, 46899169178). Both delivered minified
containers inspected; the four malformed rows have identical exact row
hashes in both. The maintainer requested this remediation increment.
Only their C-body descriptions are replaced by empty strings, and the
literal trailing space and comment delimiter are removed from signatures.
The preceding semicolon and completion keys remain. No other bytes
change. The original npm lock is unchanged.

| Member | Upstream SHA-256 | Delivered SHA-256 |
| --- | --- | --- |
| mode-php.js | 86f8ab514746c51ab83bc5eb7d7e51fb72d6f5743eec2c69de1ba635815ecd07 | 093329320651ac0650335c7578f8c056d04c88f354daa5e6ca160eed8aea54fc |
| mode-php_laravel_blade.js | ade0216ba1b8723bbf22b34193b4fff2dd55253c22032247a9d4039e6508098e | 811e660d800527b656a905488d72e825da244a9fcbc4d90ddb55e937157c751d |

Exact row digests (original minified key and array, no leading comma):

- dom_document_schema_validate_file: b2597b18244d0684f00a1bbf2d7a41a5a1c2e94955c642996fa440dfe6985676
- dom_document_schema_validate: f1dd432eed2472f994b0a7e78f2bcb1406c8d6b81dc6f769502de997be3f88c8
- dom_document_relaxNG_validate_file: 55b856396d726375f63fb62d83ea9fdb447f6903e7f9dcc5c4625136eace5c8e
- dom_document_relaxNG_validate_xml: 81f4ba17889ae89cbfcc894ecfe9e5b4d08d611c0383786a582fa8399c22ffb3

The common overlay fails closed on upstream, row inventory and output
hash mismatches. Manifest and residual census distinguish upstream
from delivered. Wheel/sdist and all Docker layer negative checks
recognize exact old full carriers and exact malformed rows (including
renamed carriers and bounded overlapping windows); no arbitrary
encoding/rewriting absence claim. No removed C-body test fixture
checked in. Browser checks cover fresh PHP and Blade mode contexts,
completion cardinality, unchanged snippets and empty descriptions.
CI pending; full local suite unavailable (network/DNS).

Residual observations from exact minified data: ucfirst describes
lowercasing rather than uppercasing; getKeywords and locale_get_keywords
also have malformed extraction markers in signatures/descriptions.
confirm_extname_compiled is a skeleton template; delete is a
documentation alias/pseudo-entry rather than actual function.
Keep these additional rows unchanged pending separately scoped
maintainer disposition; no automatic deletion or rewritten licensing.
The other 27 unmatched descriptions and all independent signature
provenance remain under review. Existing 63 embedded records, 87
notices and partial review-only records are not promoted; no new
identity or license clearance. PR #36/#32 Draft/HOLD.


### R5.7d.5c.2 — CI correction and targeted residual inspection

The remediation commit 70f6c3dc4e343534a189337a996cf4ca5af69a68 passed
retained-worker research run 46903407819; Offline foundation run
46903407584 failed source and installed inventory checks because the
inventory's vendor_manifest_sha256 still held the pre-overlay value.
The vendor verification step itself passed all 492 files. Correct only
the inventory pin, from
cf46143b1377e89089acb14dfbbbf866fa3839e1c4878de9036171a92535e85f
to 19498df356ca55db6add36de9c3530b0d5de82e8f097ccf98aff5f8d37f5c924,
computed from exact committed manifest; reconstructing the previous
two digests reproduces the old pin. No validation relaxation.

Reopened all three pinned Ace maps (2306/2311/2564 keys). Ten of
the eleven previously unmatched edited 2014 descriptions have unchanged
signatures: create_function removed parenthetical aside; debug_zval_dump
capitalization/punctuation; getKeywords and locale_get_keywords remove
parenthetical aside but retain malformed formatting; imagepsextendfont
changes parentheses; four pg_* rows add spacing around arrows;
xmlwriter_write_element_ns corrects spelling. The source lineage is
strong, but exact current text comparison is not the previous census.
join changes both signature and prose and needs a separate alias witness.
The 2020 debug_print_backtrace correction removed malformed C material,
replacing both fields; don't attribute new prose solely to the old C block.

Additional exact doc-en source witnesses (read, not inferred from names).
2014 commit d7a244ba75f1e8c7a5be8ec229b02190c4c68f58:
- reference/errorfunc/functions/debug-print-backtrace.xml
  2010904a71a5bb51a2ae8b14d6da2a1aaebebca2: description para contains
  exact delivered short phrase following function markup; signature differs.
- reference/misc/functions/die.xml
  bc607a11166cc9ed299110651d7c699f4af73f07 and exit.xml
  9bd7afc9f1b9b84b222454420b2405ba4f88689e: explicit alias relation;
  exit refpurpose exactly equals die's delivered description.
- language/control-structures/include.xml
  17075e6bf7292905ba944a75ce9800b11afb710d and include-once.xml
  b6fe04cde461cc67c0293911a9a9377f7a95abca: initial prose closely
  corresponds to both descriptions; not exact refpurpose extraction.
- language/control-structures/require.xml
  f29c3f693777585787fb2f1be4c319966dc69cce and require-once.xml
  eccd7400bbcab36503b3b50f0fa95f549d403fee: related construct definitions,
  not exact delivered expression. reference/var/functions/isset.xml
  67e156c4f4231b0e76200cef188b6154db3b29b1: shorter delivered wording
  differs and omits the non-null condition; signature only structurally similar.
- reference/strings/functions/ucfirst.xml
  0db1df7a326af8c435998d76a419276cd06b9d1a and lcfirst.xml
  a54514411a8a89863131a758e9b683acf70f1a7c: delivered ucfirst description
  exactly matches lcfirst refpurpose instead of ucfirst; incorrect API
  documentation, not proof of a specific extraction route.
- reference/strings/functions/join.xml
  6a5043d505c1267dc417ed1d1af193b3710d5c68 and implode.xml
  d339489694916263e691c31c2652cc51e57ea43e: explicit alias;
  implode returnvalues paragraph matches current join description
  after joining array/elements across linebreak and omitting final period.
  Strong distinct Manual witness; signature not uniquely attributable.

2020 commit 087a636933ab1797a0f3ef2955b5f01fc7afdaab:
- reference/array/functions/array-key-first.xml
  3095e6b85c16fdd4449a7f5ab502a77953ccebc4 and array-key-last.xml
  e6ab8d099d0c7965e1469318e313a57b3be35c14: returnvalues paragraphs
  closely match delivered descriptions after array to arr, null entity
  to NULL, terminal punctuation removal. No generic entity expansion.
- reference/var/functions/is-countable.xml
  991ae97ab2d618f33d306657478448132cc44f1c: returnvalues paragraph
  matches after simple true/false entity display and punctuation change;
  methodsynopsis type/name/parameter agree. Not refpurpose matches.

2022 commit 9fc8bcc0836f56a98cf432c8f933e0d96c8d680a:
- reference/filesystem/functions/delete.xml
  06ca9dc4e3d99c474bc24232719b82b7a6bfddc2: explicit non-function
  documentation page, delivered shortened refpurpose, recommend remove
  invalid completion only after separate approval.
- reference/image/functions/imagecreatefrombmp.xml
  41d3063257a17e0120177f504ad4443f05f0ace8 and imagecreatefromwebp.xml
  cbcee8232a0707dbe331062a308b194b4b4ced32: both reference exactly
  gd.image.new; language-snippets.ent f7f7c0782ee437907b00a23132720fba9447dcff
  defines that entity as the exact delivered description. Both
  methodsynopsis fields correspond to the retained modern signatures.
  No inference that GD C code is in runtime.
- mysql_xdevapi_expression / mysql_xdevapi_getsession: current official
  Manual corroborates descriptions and names; exact 2022 paths not
  acquired (HTTP 404 on candidate paths), historical disposition open.

These are separately inspected targeted witnesses, not a recalculation
of the 98.75% strict census or a blanket grant. No additional inventory
identity, component or notice file; existing Manual CC BY attribution
and scoped PHP/Zend election remain. The remaining malformed locale rows,
ucfirst, skeleton placeholder and delete are not silently changed.

Independent C proto signature census now indexes all 2564 upstream map
signatures independently of nonempty descriptions. It permits exact
whitespace normalization and explicit class-prefix removal only,
records all candidate witnesses with header/path/blob/line, bounds the
signature match count separately, and reports empty-description and
unmatched-description coverage. This is an upstream-map provenance
pass; the four approved delivered signature edits are separately pinned
by the overlay. Manual methodsynopsis-wide census and full independent
review remain open. No result count until new artifact inspection.


## R5.7d.5c.3 — signature evidence and remaining metadata remediation

Baseline 045e9f1638b15722b6e660cecba8950afd873b72. Research run 46904343826 and rehearsal
46904343875 SUCCESS; Offline foundation 46904343881 FAILURE only in
Routing / inventory (Python), tests
test_main_calls_overlay_verification_and_records_result and
test_main_propagates_overlay_verification_failure. Both synthetic
rehearsal families omit real PHP files, so production delivered_family
correctly rejects the missing upstream PHP pin. Scope substitution of
PHP_PINS to the synthetic test context only; add explicit production
negative tests for each missing/wrong PHP lock digest. No guard relaxed.
Docker, HAOS fixture and Chromium jobs at this baseline SUCCESS.

### Inspected independent C signature report

Actually downloaded artifact 15616891517 from run 46904343826:
861558 bytes, ZIP SHA-256
0e565fd4c8b0d6602a62fcfed7118b954ea34aeb37a4f28b5c1c55537fb1ea1c
matches GitHub metadata; CRC clean, one php-completions.json member,
29887409 bytes SHA-256
8f47d55ca950da5787c02d0566004a586b81c16df173f6c86005ea6c46bec888.
Exact source_checkout, corpus-matches-generated-review-open, all nine
snapshots complete. Strict upstream description metric unchanged:
2447/2478. Independent C signature candidate coverage 2068/2564
(80.66%), 11056 witness relations; 57/86 empty/null-description rows
and 12/31 unmatched-description rows have a C signature witness.

| Exclusive candidate header set | Rows |
| --- | ---: |
| PHP-3.01 | 2004 |
| Zend-2.0 | 36 |
| PHP-3.0 | 26 |
| PHP-3.0 + PHP-3.01 | 1 |
| Other/unclassified (skeleton) | 1 |
| None | 496 |

The 12 unmatched-description keys with C signatures are create_function,
debug_zval_dump, getKeywords, imagepsextendfont, is_countable,
locale_get_keywords, pg_delete, pg_insert, pg_select, pg_update,
ucfirst, xmlwriter_write_element_ns. Candidate headers are not legal
determinations. Report pertains to the upstream map, not the overlaid
delivered map, and does not change the scoped license election.

### Exact historical X DevAPI and GD evidence

Recovered exact 2022 doc-en source paths; the filenames contain a dot
between mysql-xdevapi and the function name, not a hyphen or bare name.
At revision 9fc8bcc0836f56a98cf432c8f933e0d96c8d680a:
- reference/mysql_xdevapi/functions/mysql-xdevapi.expression.xml
  4806da7886bd5d51cd68555aaf021683ebb4d8ea;
- reference/mysql_xdevapi/functions/mysql-xdevapi.getsession.xml
  d22628cc6d9c740213fbdbf0d714587944786d31.
Both refpurpose strings equal the upstream descriptions. The
methodsynopsis has the exact qualified name, type, parameter and return
type used by the upstream modern signature. Refname is unqualified
while the Ace key uses the namespace with underscore substitution.
This explains the previous same-basename comparator miss. Both GD
descriptions were separately traced to the exact gd.image.new entity
in the preceding increment. Map all four and the entity witness in
the existing PHP Manual review record; add delete/ucfirst/lcfirst
historical evidence for remediation provenance. Preserve existing
Manual CC BY 3.0 attribution, no inference of inclusion of MySQL or GD
implementation. Source pins are not proof of the unique import route.

### Independent Manual signature census

Schema 2 report adds bounded methodsynopsis lexical rendering across
all three dated doc-en snapshots independently of description matches.
Accept simple literal types and explicit type unions, fully recognized
required parameters and simple explicitly initialized optional
parameters. Render modern and required-only legacy forms, compare
exact whitespace-normalized signatures with explicit qualified or
unqualified key mapping. Mask comments/CDATA; no XML parser, DTD/entity
resolution or generic name/markup inference. Complex modifiers,
variadic/reference/optional syntax or unsupported initializers remain
unmatched rather than guessed. Keep C and Manual counts separately,
plus combined unique coverage and Manual-only counts. New artifact
required before a coverage percentage is asserted. This is not a
full grammar or complete reconstruction of the original extractor.

### Second physical overlay stage

Maintainer requested the R5.7d.5c.3 increment. Apply the previously
proposed five metadata dispositions, identical in both containers:
- remove confirm_extname_compiled (skeleton template) and delete
  (the Manual explicitly states it is not a PHP function);
- replace the incorrect ucfirst description with newly written
  factual wording "Uppercase the first character of a string.";
- retain getKeywords and locale_get_keywords keys and signature
  content except a stray opening brace; clear both malformed
  descriptions rather than preserve broken comment markup.
The last choice deliberately omits low-quality descriptions without
removing usable completion keys. No PHP runtime API implementation is
changed. Total nine upstream rows touched, seven retained, two removed;
expected delivered map cardinality 2562 (browser check pending).
Second stage removes 402 bytes from each intermediate container,
1124 bytes total per file vs upstream. Original lock unchanged.

| Member | Intermediate SHA-256 | Final SHA-256 |
| --- | --- | --- |
| mode-php.js | 093329320651ac0650335c7578f8c056d04c88f354daa5e6ca160eed8aea54fc | ff69c89ea870eee2e076c8aeba2133622175a2d7aed8a44a1a9fd60365f7a242 |
| mode-php_laravel_blade.js | 811e660d800527b656a905488d72e825da244a9fcbc4d90ddb55e937157c751d | a47828d6e593818abd4f89fc4c441660aff34d215d0507d785b3c3d537faa3e1 |

Each original row hash, both intermediate digests and both final
digests are pinned in ace_asset_overlay.py. Apply only from original
upstream, validate intermediate, then final. Distribution gate rejects
exact original and intermediate carriers and exact obsolete rows in
bounded scans; this does not prove absence of arbitrary encodings.
Manifest and inventory pin updated together:
6a9ff31dbbedc8b9a0673c3f339f62873059796f3f8d2f6f87314e620dfc8db9.
Browser tests updated for both mode containers, cardinality, removed
keys, cleared descriptions and corrected ucfirst. Tests cover strict
upstream pin and intermediate hash. Existing 63 embedded records, 87
notices and 492 vendor resources unchanged; no new OSV identity.
No full local suite: DNS to GitHub unavailable. CI/artifact inspection
pending. All three PHP/Zend/Manual records remain partial/review-only;
historical notices preserved. No blanket clearance, PR #36/#32 HOLD.
