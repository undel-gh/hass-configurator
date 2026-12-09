# R5.5c.2 — Zorba and W3C grammar attribution

Date: 2026-11-30. Baseline `e2842de6f439cf8415eded536ebe8cafa74e2d9c`. Status: research/attribution increment; both modes retained/review-open; Draft/HOLD. No source or runtime changes.

## Author evidence

[William Candillon's reply](https://github.com/wcandillon/xqlint/issues/131#issuecomment-7277922671) identifies W3C XQuery 3.0 and related Update Facility, Full Text and Scripting Extension grammar sources, and the Apache-2.0 Zorba grammar for JSONiq additions. Specifically names the March 2014 JSONChar, JSONCharRef, JSONPredefinedCharRef and QuotString adaptations; grants Apache-2.0 use, modification and redistribution for his own material including generated/minified forms; no known additional third-party obligations. This does not grant rights on behalf of W3C or Zorba. REx author permission remains separate. No Meier or DxCx reply at inspection. [Initial author response record](https://github.com/undel-gh/hass-configurator/pull/36#issuecomment-7278094243).

## Zorba corroboration

Snapshot [860e0a58](https://github.com/28msec/zorba/tree/860e0a5804647787bd0052d0ab8fe82fe1b16313), dated 2014-03-20, predates XQLint March 23 delta. Scanner path history API returns 2014-03-12 b35bfeb3a0e20be6c4a4996551c4b34f9b0620f8 as latest before delta; requests for 2012/early 2013 return empty history at that path (not proof no earlier source). Tree API has no .ebnf/.bnf/grammar-named file in inspected snapshot; exact historical EBNF copy revision not found.

| Source | Git blob |
|---|---|
| [scanner.l](https://github.com/28msec/zorba/blob/860e0a5804647787bd0052d0ab8fe82fe1b16313/src/compiler/parser/scanner.l) | `82d0d96d6b8d55d593d1a4048b670a424664805e` |
| [parser.y](https://github.com/28msec/zorba/blob/860e0a5804647787bd0052d0ab8fe82fe1b16313/src/compiler/parser/parser.y) | `8b66091a26c899173f1e1fb543a0ead4b84ca07a` |
| [LICENSE.txt](https://github.com/28msec/zorba/blob/860e0a5804647787bd0052d0ab8fe82fe1b16313/LICENSE.txt) | `d645695673349e3947e8e5ae42332d0ac3164cd7` |
| [NOTICE.txt](https://github.com/28msec/zorba/blob/860e0a5804647787bd0052d0ab8fe82fe1b16313/NOTICE.txt) | `50cb1e898b46ac3dde498945bfdeb8fe3b27c669` |
| [NOTICE.xml](https://github.com/28msec/zorba/blob/860e0a5804647787bd0052d0ab8fe82fe1b16313/NOTICE.xml) | `2f25517ea9472a0e1c2d89ffa874fc4abdd5f14b` |
| [July XQLint JSONiqTokenizer.ebnf](https://github.com/wcandillon/xqlint/blob/1778846ed8e707780d791fd3ffb41feccdf9de04/lib/lexers/JSONiqTokenizer.ebnf) | `eff1da00eda14040b50cb2891ea2bcd0f9ba4385` |

Read scanner.l lines 121–124 and 156–171; compare exact pinned July EBNF. Four bounded correspondences:

| XQLint rule | Zorba Flex source | Observation |
|---|---|---|
| JSONChar | StringLiteral / UnterminatedStringLiteral character class | Excludes double quote and backslash in both notations |
| JSONCharRef | `JsoniqCharRef` | Backslash-u followed by exactly four hexadecimal digits, same character class |
| JSONPredefinedCharRef | PredefinedCharRef | Same ordered nine alternatives: backslash, slash, double quote, apostrophe, b/f/n/r/t. Apostrophe is particularly corroborative; not a claim of RFC-compliant JSON. |
| QuotString | StringLiteral / UnterminatedStringLiteral | Same character/ref alternatives; Flex consumes whole quoted string; XQLint uses state-specific alternatives including closing quote and EOF, not an identical expression. |

Source rule spelling is JsoniqCharRef. No claim of whole-language equivalence, exact transformation or specific copied historical revision. The author statement plus concrete matching rules supports partial source-specific attribution; prior CC BY-SA spec comparison remains historical evidence but no direct specification-copy finding. Scanner and parser headers are Apache-2.0, copyright 2006–2008 The FLWOR Foundation. NOTICE.xml master license reproduces FLWOR 2006–2011 and ETH Zurich attribution; no scanner.l/parser.y-specific foreign-files entry located in inspected NOTICE.xml. Unrelated Zorba third-party notices not attributed to the four rules. Preserve original root license, source header and exact master notice excerpt. Apache-2.0 section 4 requires license copy, relevant notices, and modification disclosure as applicable; source-specific NOTICE describes adaptation in XQLint. No Zorba executable/package/version/PURL inferred.

| Added notice | SHA-256 |
|---|---|
| third_party/licenses/embedded/zorba-jsoniq-apache-2.0.txt | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` |
| third_party/licenses/embedded/zorba-jsoniq-scanner-header.txt | `048f38b1a570890557e3dabb860c55b4ad78737e4ee2957d2f199d814d975972` |
| third_party/licenses/embedded/zorba-master-notice.txt | `d1e3655eb5b7ff81f26bfa20e1c9331cf8d1bbd061581ab7e93f8217c428dc36` |

New partial embedded record `ace-zorba-jsoniq-grammar-material` maps only mode-jsoniq.js; not a second whole Zorba runtime. Git blob and marker checks + whole-file/excerpt checks via existing upstream evidence gate; four-rule comparison remains documentary. No new transformed comparator. Expected 48 embedded records, 72 notices, 56 SBOM components, 577 installed resources, 4+48 relations; actual CI pending. No new external package OSV query.

## W3C licensing

Historical dated documents: XQuery 3.0 WD 2011-12-13, Update Facility 1.0 REC 2011-03-17 and 3.0 WD 2011-12-13, Full Text 1.0 REC 2011-03-17, Scripting Extension WD 2010-04-08 (links in shipped NOTICE.md). Each inspected historical copyright line links document-use rules. Later [XQuery CR 2013-01-08](https://www.w3.org/TR/2013/CR-xquery-30-20130108/) and [REC 2014-04-08](https://www.w3.org/TR/2014/REC-xquery-30-20140408/), [Full Text 3.0 WD 2013-01-08](https://www.w3.org/TR/2013/WD-xpath-full-text-30-20130108/) postdate the earliest November 2012 parser. Not asserted as original input revisions. Update 3.0 WD 2013-01-08 fetch blocked by robots check. [2011 Update 3 WD](https://www.w3.org/TR/2011/WD-xquery-update-30-20111213/) expressly states no substantive difference from Update 1.0 at publication. [Scripting publication history](https://www.w3.org/standards/history/xquery-sx-10/) confirms 2010 WD precedes September 2014 Note.

Important new legal evidence: [W3C announcement 2015-02-05](https://www.w3.org/news/2015/w3c-updates-general-document-license/) and [contemporaneous newsletter](https://lists.w3.org/Archives/Public/w3c-announce/2015JanMar/0005.html) expressly make existing publications available under the new general document license. [2002 Document License](https://www.w3.org/copyright/document-license-2002/) generally did not grant derivative-document rights. [2015 Document License](https://www.w3.org/copyright/document-license-2015/) permits implementation-related derivatives/portions in software and supporting materials subject to the stated notice, not derivative specifications. [2023 successor](https://www.w3.org/copyright/document-license-2023/) retains this exception and changes copyright-holder identification. Historical XQuery 2011 document-use link now resolves to 2023 license. Thus positive present-distribution basis exists without assuming retrospective permission for every 2012–2014 act. Use 2015 election as explicitly extended to existing publications. Do not equate W3C Document License with Apache-2.0 or assume EBNF appendix qualifies as clearly marked Code Components under W3C Software License. W3C [2013 grammar test page](https://www.w3.org/2013/01/qt-applets/xquery30-fulltext/) offers machine-readable grammar/software resources generated from the same representation, but no exact input identity established.

Earlier 2012 XQLint parser includes named update and FT productions; July retained tokenizer grammar includes update/scripting/full-text keyword leads (copy, insert, delete, modify, rename, replace, exit, while, score, text). These are lexical vocabulary, not proof of full parser inclusion or exact W3C source mapping. Existing R5.4 production-occurrence counts remain heuristic. No new complete production-matrix or W3C byte pins in this increment. A human-readable source-family attribution with dated witnesses, original copyright and status, 2015 derivative notice and license links is added to shipped NOTICE.md; provisional, not verified per-document exact notice closure. Full license text/source revision mapping and independent rights/attribution review remain to be finalized; current Git pin validator is not widened to arbitrary web URLs. If necessary request narrow confirmation from site-policy@w3.org (not sent). Do not rely on W3C software license alone for normative EBNF. Existing public policy significantly reduces the need for direct outreach; seek clarification only for unresolved application/specific source coverage after review.

## Disposition

Prefer retain both original modes while evaluating new evidence; previous both-mode exclusion is fallback, not authorized. Zorba scoped notice added, W3C attribution provisional, Candillon own rights confirmed, REx output grant separate. eXide permission and final W3C notice review remain open; GraphQLSchema separate. Source/NOTICE/test increment only, no vendor/profile/lock/runtime change or additional outreach. Prior R5.5c exact HEAD all three CI workflows 7/7 SUCCESS; Python 224 tests in 13.282s (job 141793475099); prior ZIP inspection not performed in this increment. New CI, artifacts and Round 11 pending. No license clearance, risk acceptance, merge, issue closure, P1/AT-12, public release or real HAOS signoff.

## R5.7b — document-specific attribution integration (2026-12-02)

### Zorba exact notice reconciliation

Rechecked pinned 860e0a58 scanner.l, LICENSE.txt, NOTICE.txt and NOTICE.xml.
Shipped LICENSE content and Git blob d645695673349e3947e8e5ae42332d0ac3164cd7
equal upstream; scanner header (606 characters, local blob
9ba73c52228ed477eba0430c25717c5444c6811b) and master notice (388 characters,
local blob 0131cef7fa7dd2341db7448fc42e4a39b337511d) are exact substrings
of respective pinned source files (82d0d96d / 50cb1e89). Comparison
performed on connector-returned text plus Git blob metadata; SHA-256
whole/excerpt pins unchanged and prior exact-HEAD CI verified all 77
notices. NOTICE.xml master license retains both FLWOR and ETH Zurich
credits. Its foreign-files entry for src/compiler/parser/FlexLexer.h
is separate from the mapped grammar rules; no scanner.l/parser.y or
directory-wide src/compiler/parser entry identified in inspected XML.
No inference of use of FlexLexer or other Zorba dependencies. Re-read
scanner lines 121–124 and 156–171 and July JSONiq EBNF: same four
bounded correspondences recorded above; no new semantic or byte-level
Flex-to-EBNF equivalence claim. NOTICE now explicitly describes all four
adaptations and downstream generation/minification. Existing three notices
and Apache-2.0 partial record remain; no new engine/package/version,
PURL, vulnerability query or original-source revision assertion.

### Five W3C documents verified individually

On 2026-12-02 opened each dated official W3C publication and its
document-use link. All five are publicly available and have the
original copyright line for their publication year; all document-use
links lead to the 2023 Document License. Verified these exact
title/status/date/URI and Appendix A witnesses:

| Document | Publication status / date | Original copyright year | Grammar section |
| --- | --- | ---: | --- |
| [XQuery 3.0: An XML Query Language](https://www.w3.org/TR/2011/WD-xquery-30-20111213/) | W3C Working Draft, 2011-12-13 | 2011 | A XQuery 3.0 Grammar |
| [XQuery Update Facility 1.0](https://www.w3.org/TR/2011/REC-xquery-update-10-20110317/) | W3C Recommendation, 2011-03-17 | 2011 | A EBNF for XQuery 1.0 Grammar with Update extensions |
| [XQuery Update Facility 3.0](https://www.w3.org/TR/2011/WD-xquery-update-30-20111213/) | W3C First Public Working Draft, 2011-12-13 | 2011 | A EBNF for XQuery 3.0 Grammar with Update extensions |
| [XQuery and XPath Full Text 1.0](https://www.w3.org/TR/2011/REC-xpath-full-text-10-20110317/) | W3C Recommendation, 2011-03-17 | 2011 | A EBNF for XQuery 1.0 Grammar with Full Text extensions |
| [XQuery Scripting Extension 1.0](https://www.w3.org/TR/2010/WD-xquery-sx-10-20100408/) | W3C Working Draft, 2010-04-08 | 2010 | A EBNF for XQuery 1.0 Grammar with Scripting Extensions |

Each original notice identifies W3C (MIT, ERCIM, Keio) and the existing
copyright notice is preserved in shipped NOTICE.md. Update 3.0 explicitly
states no substantive differences from Update 1.0 at the First Public
Working Draft's publication. Full Text also has an XPath grammar in
Appendix B; no separate XPath payload is inferred. Scripting WD is
not the later 2014 Note. The later 2013/2014 candidates remain chronological
witnesses in the earlier research, not asserted original inputs.

Reconfirmed the [2015 Document License](https://www.w3.org/copyright/document-license-2015/) and
[2015-02-05 announcement](https://www.w3.org/news/2015/w3c-updates-general-document-license/) explicitly covering existing
publications; [2023 successor](https://www.w3.org/copyright/document-license-2023/) changes holder identification
but preserves implementation-related derivative permission. 2015 election
retained for present redistribution. The scope includes implementation
material in software/supporting materials/documentation, not publication
of altered specifications. Document-copy notice identifies URI, existing
copyright, status; implementation-derivative notice additionally specifies
title and URI with 2015 holder list. Shipped NOTICE now carries each
complete required derivative formula with placeholders filled, and each
original copyright/status/date, not one generic group statement. Do not
substitute W3C-20150513 (Software and Document License) or infer that
normative EBNF is a clearly marked Code Component.

Author-confirmed families remain the principal provenance evidence.
Reopened 2012 parser d189eeeb and 2014 tokenizer EBNFs d6514598 / eff1da00:
historical parser contains InsertExpr, DeleteExpr, ReplaceExpr, RenameExpr,
TransformExpr, FTContainsExpr, FTSelection, FTScoreVar, ApplyStatement,
AssignStatement, WhileStatement, ExitStatement and BlockExpr. The two
retained tokenizer grammars include shared lexical productions and
update/scripting/full-text keyword leads (copy, insert, delete, modify,
rename, replace, exit, while, score). These findings corroborate family
scope, not exact historical document use or a shipped full parser.
Existing CC BY-SA JSONiq historical comparison remains separate.

New ace-w3c-grammar-lineage-review is kind review, status partial,
license/version/ecosystem null, both mode tokenizer module markers,
five pinned XQLint/Ace evidence records. The Git evidence is not a
W3C document byte pin; public W3C witnesses are dated web observations.
No arbitrary web URL allowed in Git pin validation. The required complete
per-document notices are embedded in already shipped NOTICE.md, no new
license file or library SBOM entry. Full license text is linked at its
authoritative dated URL; raw HTML retrieval to local environment failed
(DNS resolution / direct download unavailable), so no standalone full
offline license-text copy or raw-byte digest is claimed. This is a
remaining evidence/packaging improvement, not omission of the mandatory
implementation-derivative notices. Independent reviewers should capture
the full official license and exact document witnesses if needed, review
the conservative edition selection, and assess if any more specific
input identification or additional notice is required. No fabricated
SPDX identifier, full-mode license classification, legal clearance,
or new author outreach.

### Exact prior HEAD and checks

R5.7a HEAD `11fee8fca0c7852180264384ce3a3e34df95e544`: all three workflows SUCCESS, 7/7 jobs:
[offline](https://github.com/undel-gh/hass-configurator/actions/runs/46856871068),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46856871235),
[native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46856871622).
Routing/inventory job 143375584723 log: 255 Python tests in 15.787s, OK,
including Slate and XQLint/REx regression tests. Downloaded exact-HEAD
supply-chain-source artifact 15590693684, SHA-256
a085f49b56ea2d742b531df0f78757655f932d366d960b84bc82e0d5172af260
matches GitHub metadata, ZIP CRC clean. Parsed embedded-upstream-evidence:
54 records, 77 notices, 4 literal/48 transformed relations; parsed
source.cdx.json: 60 components, scoped XQLint/REx/Zorba Apache-2.0
and Slate MIT, no versions/PURLs for those records, no eXide BOM entry.
This supersedes prior HTTP 429 as a successful later exact-HEAD gate;
not a rerun of the older Slate HEAD. Other four artifacts not inspected
here. New expected 55 records / 77 notices / 60 BOM, one review record,
no new notice resource or package. Added regression test checks all five
exact document-specific notice blocks, scope and non-package record;
expanded Zorba checks. No runtime, lock, profile, source-relation or
release disposition change. New HEAD CI and independent cumulative
Round 15 pending. R5.7b attribution-integrated-review-pending; eXide
gate open, both modes retained-review-open, PR #36/#32 Draft/HOLD.
