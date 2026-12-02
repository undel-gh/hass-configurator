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
