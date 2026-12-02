# XML/HTML specification material provenance and licensing

R5.7d.5e baseline 85c14b34e1ed45645b4ae85a66544b542c3d8084.
Exact baseline runs 46912690636 / 46912690270 / 46912690267 SUCCESS.
Actual baseline artifact 15623986315 downloaded; ZIP 272078 bytes,
SHA-256 6511537d4c9d9032d3f27465d18d4118dfb6227c0848fae03c20d8f4166398e0,
CRC clean; residual-attribution.json has exact baseline source_checkout.
PR #36/#32 remain Draft/HOLD.

## Scope and separation

The retained mode payloads contain Ace XML/HTML highlighter,
folding/behaviour and completion metadata. These are not the
excluded XML worker/parser and are not an independently installed
W3C/WHATWG/ISO package. Existing HTMLHint worker source/rebuild
records remain a separate nested review scope (R5.8a).
Current residual module census: XML highlighter 33 carriers,
HTML highlighter 31, HTML completions 25, HTML mode 25, XML mode 4,
Nunjucks mode 1. HTML mode and completion carrier sets coincide at
this baseline. These counts overlap; not unique component counts.
Enumerate every XML highlighter, every HTML completion and Nunjucks
own duplicate arrays in embedded.json. Dedicated bounded comparison
checks the matching HTML mode arrays too, and all plain/delivered
copies. The exact upstream npm lock and prior PHP overlays stay
unchanged.

## XML name productions

Source [current XML highlighter](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/mode/xml_highlight_rules.js),
blob c8d733b4c2488050d9e8b31dbb7affc298190291, lines 7–10, gives
the W3C REC-xml NameChar URL and the NameStartChar/NameChar
productions in comments. These correspond to productions 4/4a of
[XML 1.0 Fifth Edition, W3C Recommendation, 26 November 2008](https://www.w3.org/TR/2008/REC-xml-20081126/#sec-common-syn).
The original copyright is © 2008 W3C (MIT, ERCIM, Keio).
Exact original Ace commit introducing the comments and unique
input edition remain unresolved. The 2013 commit ae6fa808
("Fixes unicode ranges from xml names") affects the old
XQuery highlighter, not this XML highlighter; do not misattribute it.

Published plain mode-xml.js (blob fb1c1619a6e45c36b4654ddf0bc8adb963dce5ed)
and minified mode-xml.js (blob 9b7f9c8880e70987ab9b17c52beea71115cc775b)
at Ace-builds c9ea63c0a0a436fbb477c918d6736644f77cab9f do not
carry those production comments. The simplified retained regex
does not reproduce the exact normative character ranges. Compare
only the Basic Multilingual Plane (BMP) character classes, not
full UTF-16/supplementary sequence behavior or XML conformance:

| Class | W3C BMP count | Ace BMP count | Ace only | W3C only |
| --- | ---: | ---: | ---: | ---: |
| NameStartChar | 54002 | 65398 | 11396 | 0 |
| NameChar | 54129 | 65410 | 11282 | 1 |

The one W3C-only BMP code point for continuation is U+00B7.
Ace uses a broad U+00C0–U+FFFF class including surrogates and
other out-of-spec code units. This is an editor highlighting
heuristic, not a normative parser or validation guarantee. No
runtime correction requested or made; do not turn a licensing
research increment into a syntax behavior change. Conservative
document-specific attribution for the known source reference, not
a claim that the entire regex or mode is protected W3C expression.

## HTML void and optional end tag history

[285afeb4](https://github.com/ajaxorg/ace/commit/285afeb4f2969596d0ebae7f50ce8b6731a50583),
2011-12-01, first voidElements in lib/ace/edit_session/folding.js,
blob 170a82e45c2bb05f2dc79ca17d9847f60ae6ee46. Contains 16 names
including command, ordered identically to section 8.1.2 in
[HTML5 WD 25 May 2011](https://www.w3.org/TR/2011/WD-html5-20110525/syntax.html#void-elements),
copyright © 2011 W3C (MIT, ERCIM, Keio). The same commit explicitly
references the then-moving W3C optional-tags draft. The commented
list has 18 elements, same historical set/order as the optional
tag sections of the dated WD. Current active optionalEndTags retains
11 of those names; it does not encode the specification's context
conditions. No claim of full optional-tag algorithm copying.

[121835be](https://github.com/ajaxorg/ace/commit/121835bed8f09571c1ab8364fc9cd5225c4e0849),
2014-09-20, adds menuitem to prior 15-name list. Historical
lib/ace/mode/html.js blob a74ee3ded0fd1188f62356efd1d45e5e2cc04caa.
The current 16-name set equals section 8.1.2 in
[HTML 5.1 WD 17 June 2014](https://www.w3.org/TR/2014/WD-html51-20140617/syntax.html#void-elements)
(copyright © 2014 W3C, MIT, ERCIM, Keio, Beihang), with meta/menuitem
order swapped. The contemporaneous [HTML5 CR 31 July 2014](https://www.w3.org/TR/2014/CR-html5-20140731/syntax.html#void-elements)
has 15, not menuitem. This differentiates the two historical branches;
it does not establish a unique original downloaded edition.
Current html.js blob 3dce105650e15424d964b6e2e14421109cfa3ac8,
nunjucks.js d2b4531232377b29680f6f967e63906976c5e4bd both have
the W3C URL and identical arrays. Source and built copies use only
element names, not prose describing optional contexts.
Preserve existing behavior, including legacy names; separate any
standards accuracy issue from licensing.

## HTML completions lineage

[e1c86f45](https://github.com/ajaxorg/ace/commit/e1c86f453fd82fa84f3ef49eb2719c8a779e82e9)
2013-07-01 introduces map in lib/ace/mode/html.js, blob
0eaf0c1cf36fbb734e415e08b0c542855c4dfccd.
[98d6fac8](https://github.com/ajaxorg/ace/commit/98d6fac8fac0cb763c609777ffae22447a2ae5eb)
moves the logic into html_completions.js. [4cb699c9](https://github.com/ajaxorg/ace/commit/4cb699c9d0de54161fab7aa37a229c18b0acf4f0)
2014-11-03 introduces attribute values, blob 77c3a98a360578941c19c3b3b014e9f522f448e3.
Current src/mode/html_completions.js blob a8d47e2039851539abae4c7d68098a159a5b963b.

| Map | Elements | Element/attribute pairs |
| --- | ---: | ---: |
| 2013 | 112 | 226 |
| 2014 | 112 | 232 |
| current | 112 | 233 |

All initial 226 pairs retained. Current-only pairs audio/muted,
audio/preload, input/autofocus, input/name, select/readonly,
video/muted, video/preload. Only input/name is added relative to
the 2014 map by pair membership. Current 21 common attributes,
55 event attributes, 49 enum maps with 115 values. Counts are
positions in literal maps, not claims about validity of HTML.
The dated [HTML5 CR 17 December 2012 index](https://www.w3.org/TR/2012/CR-html5-20121217/index.html#elements-1)
is a plausible contemporary standards reference, not a demonstrated
source for the whole Ace table. The Ace representation includes
editor-specific numerical weights and suggestions, including
historical/inaccurate names. Do not equate name matching or
implementation of a standard with copying its expressive prose.
No unique upstream dataset or independent exact creation route
established. Do not assign WHATWG/W3C terms to whole Ace map.

## HTML4 entities and ISO notice

[f972ecf8](https://github.com/ajaxorg/ace/commit/f972ecf85b34d676c8e8136bd24dcad827296b25)
2014-11-03 introduces list (blob 8bddf57a1f24e8fe4b73abd2f5dc706ba298524c).
[dae68f0d](https://github.com/ajaxorg/ace/commit/dae68f0d395cbde42d823fd6dc0d47c8e040c2b8)
2015-11-21 removes leading ampersands (blob df5d4fda1979f1989a80d6694f1c70dd9944b7f8).
All 252 distinct names and order match current map after this
bounded transformation. Compare with [HTML 4.01 Specification,
W3C Recommendation 24 December 1999, section 24](https://www.w3.org/TR/1999/REC-html401-19991224/sgml/entities.html)
(copyright © 1997–1999 W3C, MIT, INRIA, Keio).
The exact entity sets are retained in the W3C markup-validator
repository at immutable commit 724a15b0dd40841b03a7a8bc4abde8bdb16c0385
(2025-12-18; a later repository witness, not the original Ace input).
Path prefix htdocs/sgml-lib/REC-html401-19991224/:

| File | Git blob | Names |
| --- | --- | ---: |
| HTMLlat1.ent | c6444860477c043b037294ac40566c753124e4d5 | 96 |
| HTMLsymbol.ent | 524bfe11bc4ff64229939c4f2ed7ee003848f2d1 | 124 |
| HTMLspecial.ent | 5ce5c6ad01f0e8c861559e619491d39b8feb677d | 32 |

Union 252, no duplicate, no extra/missing Ace names. Not identical
DTD order. Ace contains names only, not character values, DTD
declarations, ISO code-point comments or definitions. All three
source DTDs carry a notice crediting portions to the International
Organization for Standardization (1986), with a copying permission
tied to conforming SGML systems/applications. Preserve the exact
historical notice from HTMLlat1.ent as a source-excerpt (257 bytes,
SHA-256 1c4081ca6bfb1eeb8d34debfb6db33a72fb114eb2a41ddc993b4464324a664e3)
in third_party/licenses/embedded/html4-iso-entity-notice-reference.txt.
This is conservative attribution; no claim that the SGML-specific
permission applies to a JavaScript editor list, or that ISO owns
all names. No DTD/expression copy proven, no additional package.
Unique original list source and rights in selection/arrangement
remain open. Current WHATWG HTML includes a much broader set;
do not infer CC BY 4.0 as historical grant to Ace.

## Related residual leads (not new runtime components)

The previous PHP artifact 15617543812 (schema 2) has 90 dom_ rows
with url_marker, all 90 with PHP-3.01 source-header candidates.
Re-opened exact current PHP map: all 90 descriptions are URL plus
Since metadata only, referencing three W3C DOM Core/Load-Save
document routes; no quoted DOM specification prose in these 90
descriptions. Example attr.c 5.3.29 blob
322738763cf15e6e78a4463e4c77c10b6ecbebf8, line 256. Do not convert
PHP source-derived prose into a new W3C package or assume URL
references are copied specifications. PHP record remains partial.
The older lib/ace/mode/xquery/xqlint.js (source candidate) has
W3C namespaces and XPath/structured-clone references, but the
delivered xquery/jsoniq mode module census contains the retained
lexers, not that whole historic XQLint parser module. Keep existing
R5.7b review scope and no claim of complete marker absence.

## Licensing disposition

Historical W3C document-use terms (2002) allow copying with
notice and attribution, not general derivative-specification
permission. [W3C 2015 update](https://www.w3.org/news/2015/w3c-updates-general-document-license/)
expressly extends the new general document license to existing
publications. [Document License 2015](https://www.w3.org/copyright/document-license-2015/)
allows implementation-related derivatives in software/supporting
materials with its prescribed document-specific notice, not
publication of derivative technical specifications. Separately
defined Code Components have the W3C Software License; do not
treat every grammar/table or document as one. The
[2023 successor](https://www.w3.org/copyright/document-license-2023/)
has the corresponding updated notice. Use the same explicit 2015
route as R5.7b; preserve original dates, status and copyrights.
The historical 2011 HTML5 page also identifies overlapping WHATWG
text under a reuse license. Current WHATWG terms do not prove
which grant applied to original Ace acquisition. The exact
historical WHATWG input/grant is not established; no election.
Individual names, syntax identifiers and technical constraints
are distinguished from potentially protected selection/arrangement
and prose. This is a conservative engineering disposition, not
legal opinion or final rights clearance.

Add original-document and implementation-derivative notices
to shipped NOTICE for XML 2008, HTML5 2011, HTML 5.1 2014, HTML4.01
1999. Dates, publication status and copyright verified on dated
W3C pages. These are dated public web witnesses, not immutable
Git files; full original input document bytes and offline complete
authoritative W3C Document License text remain open (also R5.7b).
Do not conflate W3C Document License with SPDX W3C-20150513
(software and document permissive license). No new SPDX
expression, version, PURL or OSV identity. Do not relabel core Ace.

## Implementation and gates

Two new review-only records, one ISO notice source excerpt, 18
Git evidence entries, 33 XML locations and 26 HTML/Nunjucks
locations. Add bounded inert comparison script using existing
exact npm/residual verification, static object/list parsing,
literal DTD names, explicit BMP range facts, historic pins and
all retained plain/delivered carrier checks. No untrusted source
execution, DTD parsing/expansion or network entity resolution.
Dated W3C page facts are manually observed, not claims of byte-
verified downloads. Test negative controls for duplicate keys,
nonliteral values, duplicate modules, mismatched pins, DTD
parameter entity exclusion, XML comparison. Dedicated CI artifact
pending. No full local suite: DNS to GitHub/W3C unavailable.
Expected 66 embedded records (+2), 89 notices (+1), 63 SBOM
components (unchanged), 472 retained Ace / 492 vendor resources,
no new OSV identity. No runtime, manifest or lock change.
Review-open, no blanket clearance; PR #36/#32 remain Draft/HOLD.

## R5.7d.5e addendum — contemporaneous DTD publication witnesses

The earlier 2025 validator source pin has now been traced back to
[original validator import b16964a9](https://github.com/w3c/markup-validator/commit/b16964a98f53785ef9d19800f42f627aa0b1e303),
2000-01-26 15:44:04 UTC. Commit message explicitly records copying
from http://www.w3.org/TR/1999/REC-html401-19991224/.
All three entity files were fetched from the exact 2000 commit:
HTMLlat1.ent c6444860477c043b037294ac40566c753124e4d5,
HTMLsymbol.ent 524bfe11bc4ff64229939c4f2ed7ee003848f2d1,
HTMLspecial.ent 5ce5c6ad01f0e8c861559e619491d39b8feb677d.
Each matches the corresponding 2025 Git blob exactly. This
establishes a strong historical publication-to-validator chain
before the 2014 Ace import, not a reconstruction of the unique
Ace acquisition. Pin all three 2000 files in embedded evidence
and research script; no additional notice or package identity.

Actual implementation artifact inspection:
HEAD 592d7e90acb4b90683f8e4f2604763b76a396c4e,
research run 46918842459 SUCCESS, both new XML/HTML steps PASS.
Downloaded artifact 15627480291, ZIP 274813 bytes SHA-256
d1fcb65a33671e2069c3cfc18a18561fe181c189ba3ae9a333b8456b4a93554b,
CRC clean, four members. xml-html-specification.json 8411 bytes,
SHA-256 c7371d59c03b53063deb6ee0ab368b7afa1b52fc3033b3562f5fa87e48047ea9.
Exact HEAD, status specification-payloads-compared-review-open.
All 13 source pins and 33 XML highlighter, 25 HTML completion,
25 HTML mode and one Nunjucks module copy verified in plain
and delivered forms; exact ISO notice; 252/252 entity set,
unchanged Ace entity order since 2014, 112/112/112 element
counts, 226/232/233 pair counts, all 226 initial pairs retained,
21 common attributes / 55 event attributes / 49 enums / 115 values;
both BMP counts and differences verified. XML production
comments absent in all 33 target plain and minified copies.
No full local suite; current addendum CI pending. No new runtime
changes; 66 review/library records, 89 notices expected,
three additional historical source pins (21 total in the two
new review records). No new OSV identity, no clearance.
