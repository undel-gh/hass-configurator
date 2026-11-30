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
