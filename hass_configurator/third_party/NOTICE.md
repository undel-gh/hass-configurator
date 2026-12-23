# Third-party notices — HASS Configurator

This package includes offline third-party resources. Their upstream license
texts are distributed unmodified in `../vendor/licenses/` and `licenses/`.
See `inventory.json` for component-to-file ownership, checksums and
immutable license-source references. Existing vendor manifest covers the
490 resources on the #37 curated branch; this separate inventory covers inherited JS/font
assets and notices without making notice files web routes.

- Ace 1.45.2: Ajax.org B.V., BSD-3-Clause; curated upstream build family with pinned iPlastic ICC-removal, PHP completion remediation and AutoIt vocabulary removal overlays.
- Materialize 0.100.2: Copyright 2014-2017 Materialize, MIT.
- Material Design Icons 3.4.93: Austin Andrews, reserved font name Material
  Design Icons (OFL-1.1); upstream notice also credits Google material icons
  (Apache-2.0). No modified font or standalone font sale.
- jQuery 3.6.0: OpenJS Foundation and other contributors, MIT.
- js-yaml 4.3.2: Vitaly Puzrin, MIT.
- Legacy Roboto fonts distributed by Materialize: Copyright 2011 Google Inc.
  All Rights Reserved. Name-table version 2.136 (2017); Apache-2.0 explicitly
  embedded in all ten font files; historical license included separately.
  Original separate font archive unresolved.
- Legacy Google Material Icons webfont: Copyright 2018 Google, Inc.
  All Rights Reserved. Name-table version 1.017; upstream Apache-2.0 license
  included. Exact original binary archive unresolved; no embedded license field.

The Python package depends on PyOTP, GitPython, legacy-cgi and their
transitive dependencies; their distributions carry their own license
notices. The hash-pinned Docker closure includes gitdb and smmap. Their
license identifiers are recorded in the inventory and actual installed
distribution metadata/notices are collected during CI. The project MIT
license does not relicense third-party files. This notice is not a legal
opinion or a claim that embedded subcomponent attribution is exhaustive.

## Embedded code attribution (not complete license clearance)

`embedded.json` distinguishes embedded libraries from unresolved review
records and links each to its containing file, exact upstream source
commit/blob, version evidence and available notices. Full texts and marked
source excerpts are in `licenses/embedded/`; source excerpts retain the
available copyright/conditions without implying a missing full license is
satisfied. Versioned libraries are included in the source BOM and scan when
a package ecosystem identity is supported. Parent file ownership remains
exclusive; no independent archive hash is invented for nested code.

Materialize embeds Hammer 2.0.4, Velocity (header 1.2.3/runtime 1.2.2),
Velocity jQuery Shim 1.0.1 (jQuery Foundation 2014), jQuery Easing 1.4.0
(George McGinley Smith and Robert Penner), Waves 0.6.4 (Alfiana E. Sibuea),
Pickadate 3.5.0 (Amsul), ClockPicker 0.0.7 (Wang Shenwei; further modified
2015 Ching Yaw Hao), jQuery ScrollSpy 0.1.2 (John Smart), jQuery Hammer
adapter, raf.js (Nicolas Gryman, original polyfill Erik Möller) and
Underscore fragments. Historical candidate notices do not establish exact
versions of copied fragments or the full original shim license.

Ace 1.45.2 retains 470 of the independently reviewed 495 upstream files.
The 25 physical exclusions are five workers, krTheme, Kuroir, Monokai, Dracula and 16 snippet
collections. All retained bytes are unchanged except for the pinned iPlastic
ICC-removal overlay (R5.6e.2b.2), the two PHP mode overlays (R5.7d.5c.2)
AutoIt vocabulary removal (R5.7d.6e.4.3), the independent Ambiance texture replacement (R5.9a.2), and four pinned catalog metadata-only overlays (R5.9a.5.4);
the original upstream lock is unchanged.
Current embedded attribution is partial. Source evidence for ace-legacy-linters
(1.0.2, five retained exact published worker pairs; MIT source notice retained), @babel/parser and yaml is recorded;
remaining exact nested versions, worker dependencies, theme/snippet licenses
and full attribution remain OPEN. The old JSHint module and historical JSON
license literal were not found in the verified new family; this marker check
is not exhaustive license clearance. Historical Ace 1.9.6 records and
notices are retained as references, not as assertions of active components.
The original restricted JSHint 2.11.0 license was not retroactively changed.
jQuery 3.6.0 still embeds Sizzle 2.3.6; its MIT text is included.
No public redistribution approval is implied.

The inherited Google Material Icons font exactly matches the 2019-12-29
HASS Configurator introduction commit 6e3611006c84cf103318a9c4bb5a661e5da73411;
the previous HTML used Google's online stylesheet. The original CDN archive
was not recorded. A historical official repository WOFF2 differs. Do not
claim the original binary origin is fully resolved.

Further historical Ace 1.9.6 reference notices (not current worker identities): HTML5 parser upstream (MIT, Aria Stewart),
XQLint (Apache-2.0; both generated lexer source files at the 2014-07-24
commit are literal subsets of tagged Ace source bundles), and xmldom 0.1.19
(MIT/LGPL choice links, historical parent only). These references do not
establish the entire historical fork license/version; retain partial status.

Historical full-family XML worker contained lodash 4.17.21 (MIT) and Chevrotain 7.1.1 (Apache-2.0); #37 excludes that container. Their notices are retained pending whole-runtime attribution. No claim of complete component absence or risk acceptance. Other source-lock candidates and their attribution remain open. See docs/ACE_WORKER_ATTRIBUTION.md. The ace-legacy-linters npm LICENSE differs from the retained exact Git source LICENSE solely by 21 CRLF-to-LF line endings, verified against exact archive and notice pins.

Retained worker notice recovery: esrecurse 4.3.0 (BSD-2-Clause, full tagged
source header; bundled package metadata/version export), and @vscode/l10n
(MIT, exact source-reference license from tag l10n/v0.0.18; runtime version
not established) are mapped in embedded.json. Both npm archive root-notice
gaps remain recorded as archive facts. Remaining nested review open.

Retained Ace worker reference notices: all 15 source-lock candidates are now
mapped. The 13 additional candidates retain their original npm root notices
(15 files, including two Microsoft third-party notice files). Candidate npm
archive/member SHA-256 and SRI are verified in the build-time evidence gate.
No inferred exact versions or active OSV queries. The estraverse source
copyright header is retained separately; LLVM-derived code remains open.
JSON language service includes the BSD-2-Clause glob matching notice in its
original LICENSE.md. Microsoft generic third-party notices are preserved
without assuming a specific LGPL dependency. See ACE_WORKER_ATTRIBUTION.md.

All 15 retained replacement-worker package versions are now identified by
byte-exact reconstruction of the shipped minified runtime from pinned
archives and original lock paths (research #1; reviewed CRLF-to-LF relation
for all five published unminified forms). This supersedes earlier candidate
version-only notes. Exact versions/PURLs and main OSV queries now reflect
these identities. Original notices remain, including source references for
esrecurse and @vscode/l10n; source-level nested terms and independent review
are not cleared by this reconstruction. Native base is separate.

Additional retained attribution: estraverse includes an MIT-attributed LLVM
libc++ algorithm adaptation; historical full dual MIT/UIUC notice and
CREDITS.TXT retained, MIT elected for that fragment (no exact libc++ package
version claim). Both 2014 REx v5.30 generator headers and modern Apache-2.0
reference retained for XQuery/JSONiq lexer modes. Historical generated output redistribution confirmed by the REx author
in issue #80; grammar provenance and exact browser-pack version remain open.
Historical Dracula theme carried its own MIT notice; R5.9a.5.4 excludes the theme and removes its active notice mapping. Exact prior notice and scoped evidence preserved in reviewed Git history.

XQuery/JSONiq loader: browser-pack MIT prelude fragment separately mapped,
with original notice; exact package version unspecified (shared blob across
multiple tags). XQLint common lexer and both language wrappers verified
against pinned source with two exact require renames. Historic REx output redistribution confirmed for the two generated
files, including modified/minified copies under Apache-2.0, with no
additional requirements (author response: https://github.com/GuntherRademacher/rex-parser-generator/issues/80#issuecomment-7224280132).
Existing notices retained; grammar provenance remains open. See R5.7a scoped attribution below.

Historical theme attribution: Tomorrow (Chris Kempson, MIT, five original themes plus retained
Tomorrow Night Blue-derived material in GitHub Dark and Tomorrow Night Bright-derived
material in Cloud9 Night, Cloud9 Night Low Color and Terminal, Ace PRs #432, #5154 and #4715; Terminal lineage R5.6e.3a), Solarized (Ethan Schoonover, MIT, two themes, initial import
69778adb; Ace wrapper BSD relicensing PR #917), and Gruvbox Hard port
(Brian Reilly, MIT, two themes, Ace PR #3673) now retain pinned original
whole-file notices. Nine historical TextMate inputs match current Ace Git
blobs. Original Gruvbox rights, ordinary Gruvbox CLA/reintroduction and
historical wrapper copyright remain OPEN. No external package version or
full historical license clearance asserted. See embedded.json.

Historical Gozalishvili 2011 theme wrapper notice retained for Ambiance,
Chaos and Gruvbox (MIT permission text labelled BSD in original header).
Bounded source relations recorded; original color scheme rights and Gruvbox
CLA history remain open.

Original Gruvbox color scheme: Pavel Pertsev (morhetz), declared MIT/X11 in
README at the initial implementation commit 317ca28 (2012-12-02), retained
at descendant ef8864bb. Attribution covers the original scheme behind the
three retained Gruvbox variants. `gruvbox-original-license-reference.txt`
is the exact historical declaration excerpt. The separate
`gruvbox-original-mit-standard-reference.txt` is an unmodified SPDX MIT
license template with placeholders, NOT an original Gruvbox copyright
notice or a license grant from SPDX. Earlier original-license uncertainty
is superseded; exact historical port lineage and ordinary Gruvbox CLA /
2017 contribution independence remain open. No license clearance implied.

Nord Dark (Sven Greb / Nord) and One Dark (GitHub / Atom One Dark Syntax)
original MIT whole-file references retained. Ace PR #4203 and #4415
explicitly grant permission for the respective contributions. Historical
BSD Ace wrappers and current source pins recorded; exact original revision
and any intermediate port lineage remain open. See embedded.json.

GitHub Light Default: PR #5597 identifies official GitHub VS Code theme.
Historical Primer MIT LICENSE (Copyright (c) 2020 Primer) retained verbatim
as github-vscode-theme-mit.txt. Exact variant/version open. Applies only to
this theme, not legacy GitHub or GitHub Dark. See docs/ace-theme-dispositions.json.

Legacy GitHub (Ace PR #799): conservative source-family attribution for
retained Pygments highlighting declarations, not the entire Ace theme.
Gollum v2.0.0 MIT LICENSE (Copyright (c) Tom Preston-Werner, Rick Olson)
is retained verbatim as gollum-theme-mit.txt. Smeagol copyright 2009 Ben
Johnson, Rubyworks and BSD-2-Clause declaration are retained as an exact
README excerpt (smeagol-theme-license-reference.txt), with the separate,
unmodified SPDX BSD-2-Clause standard text (smeagol-theme-bsd-2-clause-standard-reference.txt;
placeholder copyright, not an original historical LICENSE). Read the
actual Smeagol copyright declaration together with that standard text.
The initial 2010 Smeagol CSS and June 2012 licensed snapshot are identical;
all 60 normalized rules match Gollum v2.0.0. R5.6c.4: Tom Preston-Werner's
2008 CSS is byte-identical to his July 2010 Gollum CSS, present at his
2010-07-13 MIT LICENSE addition; that license is byte-identical to the
shipped Gollum notice. 59/60 Smeagol rules match the earlier MIT snapshot;
its sole .gu purple/bold difference is not found in initial/current Ace
Legacy GitHub. The author of the 2012 Smeagol BSD declaration (@trans,
issue #55, 2026-12-09) confirmed scope limited to held rights and recommended
Gollum MIT. Treat Gollum MIT as primary scoped attribution; preserve the
Smeagol BSD references conservatively pending independent disposition,
not as a proven separate upstream grant. Earlier production GitHub CSS
origin and exact immediate Ace input remain open. No blanket clearance
or risk acceptance.

SnipMate snippets collection (honza/vim-snippets): historical January 2013 MIT
LICENSE and its referenced AUTHORS file retained verbatim. The embedded
record maps historical MIT material in 31 retained Ace payloads: 22 exact
decoded matches (including cpp -> c_cpp and make -> makefile) and eight
modified descendants with reconstructed deltas and exact historical
endpoint-to-current relations, plus Liquid (historical HTML payload with a fixed additional prefix).
Historical EDIFACT and Wollok evidence remains in docs/history/ace-snippet-exclusions.json,
not active inventory. This is not a blanket MIT license for
Ace modifications, wrappers or other snippets; additional inputs and
contribution rights remain review-open. See docs/ACE_SNIPPET_RESEARCH.md.
No external version, PURL, full license clearance or risk acceptance is asserted.

TextMate Io snippets: repository-scope historical TextMate Bundle License
(including its file-specific exceptions) retained as textmate-io-bundle-license.txt.
All ten source dictionaries match the current Ace Io array. LicenseRef-TextMate-Bundle
is a source-specific custom identifier, not an MIT or BSD declaration.

Vala TextMate snippets: MIT LICENSE (Copyright (C) 2014 Matt Butcher) retained
verbatim as vala-tmbundle-mit.txt. All 31 source dictionaries match the current
Ace Vala array and the 2014-11-13 licensed tree is identical to the pre-import
2013 Snippets tree. The grant postdates Ace import. Daniel Lucraft's original
Redcar Bundles TextMate Bundle License is retained verbatim as
redcar-vala-bundle-license.txt, including its file-specific exceptions. Fourteen
inherited source files, seventeen additions and class/printf modifications are
scoped to the historical Vala snippet collection. Both mappings are partial and
limited to snippet payloads; no
version, PURL, grammar rights, full clearance or risk acceptance asserted.

Microsoft SSMS templates: original Microsoft Corporation MIT license retained
as microsoft-ssms-templates-mit.txt. Official 2018 samples/templates grant and
bounded shared blocks in Ace SQL Server createproc/createfn only (4+6 spans).
The grant is later than the 2015 Ace contribution; original revision, modified
content and remaining ten triggers are review-open. No blanket SQL Server MIT,
package version or PURL asserted. See docs/ACE_SNIPPET_RESEARCH.md.

ABC, EDIFACT, Gobstones and LSL snippet collections are excluded from the
curated distribution. EDIFACT removal is product-only; its historical MIT/BSD
evidence and LSL review evidence remain in docs/history/ace-snippet-exclusions.json.
All four language modes remain; this decision does not clear mode licensing.

R5.4a: 2013 BSD XQLint grammar bodies mapped to 2014 Apache-era inputs;
JSONiq string-rule delta pinned. Existing notices retained. Earlier grammar
ancestry and separate eXide-origin editing methods (historical GPL-3.0-or-later
header; later Ace header changes) in retained XQuery/JSONiq modes remain
review-open. PR #645 CLA receipt is not proof of the original rightsholder's
grant. No blanket license classification or risk acceptance asserted.
See docs/ACE_XQLINT_GRAMMAR_RESEARCH.md.

JSONiq grammar attribution (R5.5c.2): William Candillon identifies Zorba as the
source of JSONiq additions and four lexical adaptations
(https://github.com/wcandillon/xqlint/issues/131#issuecomment-7277922671).
The historical Zorba scanner.l (2014-03-20 snapshot) bears the FLWOR
Foundation copyright and Apache-2.0 header. The original LICENSE.txt,
scanner header and master NOTICE excerpt (including FLWOR Foundation and
ETH Zurich) are retained under third_party/licenses/embedded/zorba-*.txt.
This is source-specific partial attribution to lexical material in
mode-jsoniq.js, not inclusion of the Zorba engine or its full dependencies.
R5.7b rechecked all three notices against the pinned source. JSONChar,
JSONCharRef, JSONPredefinedCharRef and QuotString were adapted from the
Zorba JSONiq scanner grammar into XQLint EBNF and generated/minified in
Ace. The precise historical input revision remains unconfirmed. This
attribution excludes the unrelated FlexLexer.h notice entry; no claim
that other Zorba components or third-party files are shipped.

W3C document-specific attribution (R5.7b; review-open): William Candillon
identifies the XQuery 3.0, Update Facility, Full Text and Scripting
Extension grammar families as inputs (https://github.com/wcandillon/xqlint/issues/131#issuecomment-7277922671).
W3C made prior publications available under the 2015 Document License
on 2015-02-05: https://www.w3.org/news/2015/w3c-updates-general-document-license/
License: https://www.w3.org/copyright/document-license-2015/
Current document-use links resolve to the 2023 successor
https://www.w3.org/copyright/document-license-2023/, which retains the implementation permission.
The 2015 implementation-derivative permission is used here, not a license
to publish modified technical specifications or an Apache-2.0 grant.
The following notices are supplied conservatively for dated source-family
witnesses; exact historical source editions are not established.
They refer to material adapted into XQLint and then generated, bundled and
minified in the retained Ace XQuery/JSONiq modes, not a complete parser or
a normative specification. Original copyright and publication status are
retained separately for each document, together with the complete required
2015 derivative notice (title and URI filled in).

- **XQuery 3.0: An XML Query Language** — W3C Working Draft, 2011-12-13.
  https://www.w3.org/TR/2011/WD-xquery-30-20111213/
  Original copyright: Copyright © 2011 W3C® (MIT, ERCIM, Keio), All Rights Reserved. W3C liability, trademark and document use rules apply.
  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or document includes material copied from or derived from XQuery 3.0: An XML Query Language (https://www.w3.org/TR/2011/WD-xquery-30-20111213/).

- **XQuery Update Facility 1.0** — W3C Recommendation, 2011-03-17.
  https://www.w3.org/TR/2011/REC-xquery-update-10-20110317/
  Original copyright: Copyright © 2011 W3C® (MIT, ERCIM, Keio), All Rights Reserved. W3C liability, trademark and document use rules apply.
  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or document includes material copied from or derived from XQuery Update Facility 1.0 (https://www.w3.org/TR/2011/REC-xquery-update-10-20110317/).

- **XQuery Update Facility 3.0** — W3C First Public Working Draft, 2011-12-13.
  https://www.w3.org/TR/2011/WD-xquery-update-30-20111213/
  Original copyright: Copyright © 2011 W3C® (MIT, ERCIM, Keio), All Rights Reserved. W3C liability, trademark and document use rules apply.
  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or document includes material copied from or derived from XQuery Update Facility 3.0 (https://www.w3.org/TR/2011/WD-xquery-update-30-20111213/).

- **XQuery and XPath Full Text 1.0** — W3C Recommendation, 2011-03-17.
  https://www.w3.org/TR/2011/REC-xpath-full-text-10-20110317/
  Original copyright: Copyright © 2011 W3C® (MIT, ERCIM, Keio), All Rights Reserved. W3C liability, trademark and document use rules apply.
  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or document includes material copied from or derived from XQuery and XPath Full Text 1.0 (https://www.w3.org/TR/2011/REC-xpath-full-text-10-20110317/).

- **XQuery Scripting Extension 1.0** — W3C Working Draft, 2010-04-08.
  https://www.w3.org/TR/2010/WD-xquery-sx-10-20100408/
  Original copyright: Copyright © 2010 W3C® (MIT, ERCIM, Keio), All Rights Reserved. W3C liability, trademark and document use rules apply.
  Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or document includes material copied from or derived from XQuery Scripting Extension 1.0 (https://www.w3.org/TR/2010/WD-xquery-sx-10-20100408/).

No claim of conformance, endorsement or complete historical grammar
identity. W3C copyrights and applicable disclaimer/trademark conditions
remain as stated in the linked license. The complete authoritative license
is available at the dated URI above; this NOTICE carries the full
implementation-derivative notice for each document, not a byte-pinned
offline reproduction of the license page. See
docs/ACE_ZORBA_W3C_GRAMMAR_ATTRIBUTION.md and embedded record
ace-w3c-grammar-lineage-review. Independent attribution and exact-source
review remain open; no W3C package or whole-mode license assignment.


R5.6d.1: Kuroir is excluded from the curated runtime by maintainer decision
(optional theme, unresolved original-source rights and disproportionate
clarification effort). Historical source pins remain for audit only; no
active Kuroir payload location or infringement finding. See docs/history/ace-theme-exclusions.json.

R5.6e.1: Cloud9 Day shares retained CSS with TextMate and remains linked to
its elevated review. Cloud Editor themes remain standard review-open;
Cloudscape palette matches do not establish an Apache-2.0 code import.
Nested historical Cloud9 SDK Ace LICENSE is identical to the parent Ace
BSD-3-Clause notice; no SDK license applied to the shipped themes.
See docs/ACE_CLOUD_THEME_RESEARCH.md.

R5.6e.2: twelve historical TextMate-input theme locations mapped to the
existing review-only reference, not a blanket grant or new library
component. Original official-bundle and third-party rights are assessed
separately. See docs/ACE_TEXTMATE_FAMILY_RESEARCH.md; unresolved original
rights and manual iPlastic port remain open. No additional license
asserted by color similarity or collection membership.

Clouds and Clouds Midnight: based on Clouds by Fred LeBlanc
(https://github.com/fredleblanc/Clouds). Author issue #2 (2014) suggests
this credit and link in response to a particular Atom port request;
conservative credit here is not an assertion that the scoped consent
extends to our distribution or that the original has MIT/BSD licensing.
idleFingers original theme by Damien Timewell (https://github.com/idlefingers/idlefingers_textmate_theme);
original grant remains review-open. See docs/ACE_CLOUDS_IDLEFINGERS_RESEARCH.md.

R5.6e.2b/.1/.2: iPlastic original theme by Jeroen van der Ham; official
Sublime legacy input matches the historical TextMate source. The upstream
indent-guide PNG contained an sRGB IEC61966-2.1 profile, Copyright (c) 1998
Hewlett-Packard Company. The curated source removes only that iCCP chunk;
exact historical identity and deterministic overlay are documented in
docs/ACE_IPLASTIC_ICC_RESEARCH.md. Remaining theme and graphics rights,
artifact verification and independent review remain open. R5.6e.2b.3: mortalis13 public own-contribution use/include consent (2026-12-06, https://github.com/ajaxorg/ace/pull/2421#issuecomment-7458066447); qualified recollection of Colorsublime confirmed as historical catalog witness (original theme blob unchanged, pre-import four-clause advertising notice and later MIT catalog terms not assigned to original theme). First fold-widget already in parent Ace editor CSS, first indent in parent Monokai CSS and replaced before merge; final normal-indent origin uncertain, active-indent added in 2022 by a separate contributor. Original author/third-party and explicit license scope remain open. No new license assignment or claim of full clearance.

Katzenmilch: original theme by Eibbor Srednuas (https://github.com/eibbors/Bubububububad), a light adaptation of Bubububububad. Coal Graal by Bastien Dejean (https://github.com/baskerville/Coal-Graal.tmTheme) is a documented structural and palette predecessor; Text Ex Machina (historically attributed to Matthew Ratzloff in the TextMate Wiki) and Monokai are named influences. The retained invalid color pair and selection RGB are mapped in docs/ACE_KATZENMILCH_RESEARCH.md. This credit is not an assertion of a license grant, exact original editing sequence or rights clearance. Ace indent-guide PNGs were added separately in 2022; theme remains elevated review-open.

Merbivore and Merbivore Soft: Ace ports by Michael Schwartz (2011 historical contributor header); original TextMate themes historically attributed to Mig (Matthew Swasey), corroborated by the 2011 TextMate Wiki and public 2008–2009 Git history. Original theme grant remains unresolved. Both are documented in GMate-generated 2009 conversions. Swasey's 2009 author post identifies old Merbivore wiki colors as inspiration; the exact wiki source remains unresolved. The original Railscasts by Ryan Bates (Copyright (c) 2008 Ryan Bates, MIT, https://github.com/ryanb/textmate-themes) is a strongly related historical source-family witness. Preserve its original MIT text in third_party/licenses/embedded/railscasts-mit-reference.txt as conservative review-only attribution; no assertion that the whole themes or all intermediate adaptations are MIT. See docs/ACE_MERBIVORE_RESEARCH.md. Both retained/elevated review-open.

Mono Industrial: historical Ace port by Fabian Jakobs (2010), original TextMate authorship unresolved. The 2011 TextMate Wiki identifies Rob Rix as historical mirror publisher, not established original author. The 2009 GMate and Notepad++ conversions are independent historical witnesses, not established sources of Ace code; their port-specific licensing is not assigned to this theme. See docs/ACE_MONO_INDUSTRIAL_RESEARCH.md. Retained/elevated review-open.

Vibrant Ink: original TextMate color theme by Justin Palmer (historical 2006 publication), Ace port contributed by Michael Schwartz in 2011. Copyright (c) Justin Palmer (original Vibrant Ink material). MIT license confirmed directly by Palmer on 2026-12-02 in reply to the original-theme clarification. The full MIT permission, retention condition and warranty text is in third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt (shared, unmodified SPDX MIT template; read its holder placeholders with the preceding Vibrant Ink copyright notice). This credit and MIT text apply together to Palmer's original theme material to the extent of his rights, not the entire Ace theme, Schwartz's port/relicensing, later Ace additions, wrapper or graphics. The reply does not cover the separate Prototype/Script.aculo.us syntax resources; historical JS-addon consent remains separate. No original 2006 license document or specific copyright year inferred. Exact historical input and retained CSS relations: docs/ACE_VIBRANT_INK_RESEARCH.md; private EML custody and independent reviewer evidence: docs/ACE_AUTHOR_ARCHIVE_RESEARCH.md. Retained/elevated review-open.

Historical author archive review (R5.6e.2f.2): Wimer Hazenberg's 2006 Monokai publication captured in 2007 carries a site footer linking CC BY-NC-SA 1.0 Netherlands; whether that declaration applies to the downloaded theme, and any separate permissive grant, remain open. No CC license assignment to the Ace payload is made. Supplied Slate and Text Ex Machina sources strengthen documented Cobalt and Katzenmilch relationships. Slate now has a scoped author grant (see below); original Katzenmilch grant remains open. See docs/ACE_AUTHOR_ARCHIVE_RESEARCH.md. Priority Monokai public-release gate; all remain retained/elevated review-open.

Dawn, Pastel on Dark and Twilight: historical official TextMate themes by David Powers, Mats Persson (Pastels on Dark), and Michael Sheets (Twilight), respectively. Powers also contributed to Twilight; Twilight and Pastels include later official scope and settings contributions. Historical Ace Dawn/Twilight adaptations by Fabian Jakobs; Pastel on Dark by André Fiedler, with documented Twilight-family CSS relationships. Existing third_party/licenses/embedded/ace-tmthemes-reference.txt preserves the historical directory permission and exceptions. See docs/ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md for exact source identities and 2006 open-policy evidence. This credit is not an assertion of a separate original grant or complete license clearance. All three retained/standard review-open.

R5.6e.3a historical theme credits: Ambiance by Irakli Gozalishvili (Sky Edit and CodeMirror port, Ace PR #936); preserve exact historical CodeMirror MIT license in third_party/licenses/embedded/codemirror-ambiance-mit-reference.txt as scoped review-only reference, not a CodeMirror library. Exact noise texture lineage verified; pre-Sky authorship remains under review. Chaos originates in Chaos Collective's Space Editor, adapted by Matt Pardee with Matt Wolfe's express permission in Space Editor #9, and later Adam Kumpf contribution (Ace #1332); historical Gozalishvili wrapper does not establish palette authorship. Crimson Editor: iebuggy, Eclipse: Fabian Jakobs and Julian Viereck, Gob: William Totten, SQL Server: Morgan Yarbrough, Terminal: h3rb and retained Tomorrow Night Bright material by Chris Kempson. See docs/ACE_REMAINING_STANDARD_THEME_RESEARCH.md. No separate proprietary editor or external program license assigned. Standard retained-review-open, not clearance.

R5.6e.4b — Slate material retained in Ace Cobalt only: Slate theme by Wilson Miner. Copyright (c) Wilson Miner (original Slate material). MIT license, per new express author permission dated 2026-12-02, to the extent of his rights. The full MIT permission and warranty text is in third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt (shared, unmodified SPDX MIT template; read its holder placeholders with the preceding Slate copyright notice). This credit and MIT text apply together to the original Slate material, not the full Cobalt theme, Jacob Rus's additions, Ace implementation or graphical assets. Historical source credit, retained CSS roles and private grant evidence are documented in docs/ACE_AUTHOR_ARCHIVE_RESEARCH.md. Attribution integrated; independent review pending, Cobalt retained/elevated review-open.

R5.7a — XQLint and REx scoped author grants (2026-12-02). William Candillon, author of XQLint, confirms Apache-2.0 permission for his own grammar material and tokenizer code, including generated/minified versions embedded in Ace (https://github.com/wcandillon/xqlint/issues/131#issuecomment-7277922671). The exact XQLint source LICENSE is retained as third_party/licenses/embedded/xqlint-reference.txt; historical Ajax.org B.V. BSD copyright and terms are preserved in vendor/licenses/ace.txt. The retained common lexer and language wrappers derive from the 2014 XQLint source commit 1778846ed8e707780d791fd3ffb41feccdf9de04; Ace's upstream adaptation renames two require calls in each language wrapper to _dereq_ and bundles/minifies the source. No new local source modification. Only the retained XQLint material is attributed here, not the full package or all grammar inputs.

Gunther Rademacher confirms redistribution of REx v5.30 generated JavaScript, including modified/minified forms, and Apache-2.0 or permissive licensing for the generated portions of the specific July 24, 2014 XQueryTokenizer.js and JSONiqTokenizer.js (https://github.com/GuntherRademacher/rex-parser-generator/issues/80#issuecomment-7224280132). Apache-2.0 elected for these REx-generated portions. Preserve both original generator copyright/command headers in third_party/licenses/embedded/rex-2014-xquery-generator-notice.txt and rex-2014-jsoniq-generator-notice.txt in that directory, and the complete Apache-2.0 text in third_party/licenses/embedded/rex-current-license-reference.txt. The modern license text is used with the explicit historical-output permission, not as evidence of retroactive licensing. Generated portions are mixed with grammar/user material; no blanket Apache-2.0 assignment to the tokenizers, modes, W3C/Zorba inputs, browser-pack or eXide code. REx generator itself is not shipped. Scoped attribution integrated, accumulated independent review pending.

R5.7d — residual mode/extension/keybinding attribution (2026-12-02).
CodeMirror-derived Vim keybinding material: Marijn Haverbeke and others,
MIT as explicitly credited in the Ace Vim source. Preserve the full
CodeMirror MIT text at third_party/licenses/embedded/codemirror-vim-mit-reference.txt from the pinned 2021 witness,
separately from the historical Ambiance review reference. Scope is Vim-derived
material in keybinding-vim.js, not inclusion of the entire CodeMirror editor
or a claim of exact original import version.

VS Code diff algorithm in ext-diff.js: Microsoft Corporation, MIT;
upstream generated source via mkslanc/vscode-diff-bundle, declared source
version 1.1.1 and MIT. Preserve complete Microsoft MIT text at
third_party/licenses/embedded/vscode-diff-mit.txt. Generated block matches pinned source dist/index.js after
line whitespace normalization; Ace-specific provider wrapper follows it.
Public npm metadata currently lists 1.0.1–1.0.3 only; both the version 1.1.1
endpoint and tarball return HTTP 404. This is a source-derived bundle, not a
verified published npm archive. Dated Microsoft source witness and nested
payload census support scoped attribution; exact original revision and
independent review remain open. No full VS Code runtime or npm package
identity asserted.

Emmet Sublime historical adapter review: Ace $updateTabstops references
Sergey Chikuyonok's emmet-sublime pyPreprocessText. Later MIT text preserved
at third_party/licenses/embedded/emmet-sublime-mit-reference.txt as review evidence; April 2013 source predates the
December 2013 LICENSE addition by the same author; that exact tree still
contains the related tabstop expression and the preserved MIT text. This
supports prospective reuse, but does not establish a contemporaneous import
grant or blanket clearance of the adapter. The shipped Ace extension is
an adapter, not an established distribution of Emmet core; normal product
startup does not configure that core. Review scope remains open.
See docs/ACE_MODE_EXTENSION_KEYBINDING_ATTRIBUTION.md.

R5.7d.2 — CodeMirror Vim historical and successor attribution.
The original October 2014 CodeMirror import already carried MIT. Preserve
the complete contemporaneous 2014 MIT notice at third_party/licenses/embedded/codemirror-vim-2014-mit.txt,
in addition to the existing 2021 source witness. The later separate
replit/codemirror-vim source (December 2023) contains retained related
material, including the parseLangmap adaptation in Ace; preserve its
complete MIT notice at third_party/licenses/embedded/codemirror-vim-replit-mit.txt (Marijn Haverbeke and others,
2018–2021). The three notices apply to the overlapping CodeMirror Vim
source family in keybinding-vim.js; not three separate installed packages,
not the entire CodeMirror or Replit editor, and not a grant for unrelated
Ace code. Ace modifications remain separately covered by its own terms.
Exact synchronization revisions and complete attribution review remain open.

R5.7d.5a — RStudio contributions to R, RDoc, RHTML and TeX modes.
Copyright (C) 2009-11 by RStudio, Inc. (as credited in all eight Ace
source headers; the dated RStudio source witness credits 2009-12).
The Initial Developer of the Original Code is Ajax.org B.V.; portions
created by the Initial Developer are Copyright (C) 2010 the Initial
Developer. All Rights Reserved. Ajax.org BSD copyright and all three
conditions plus the complete disclaimer are in vendor/licenses/ace.txt,
the exact full Ace LICENSE from the relicensing period. The source headers
are truncated; this combined attribution preserves the complete applicable
BSD text without modifying upstream JavaScript or duplicating the license.
Original AGPLv3 submission specifically relicensed to BSD (Ace PR #1622,
2013-09-25 permission, 2014-01-29 direct confirmation of the four missed
highlight-rule files); not a relicensing of RStudio as a whole.
Retained material occurs in mode-r.js, mode-rdoc.js, mode-rhtml.js and
mode-tex.js. See docs/ACE_RSTUDIO_RESEARCH.md. Scoped attribution integrated,
independent review pending.

R5.7d.5b — Indent Finder reference in Ace whitespace extension.
Philippe Fremy, Copyright 2002 (historical source header 2002–2008).
The Ace $detectIndentation source explicitly credits Indent Finder;
its Python implementation is not established as a shipped component.
Preserve the complete historical two-condition BSD text, including its
original disclaimer wording, at third_party/licenses/embedded/indent-finder-bsd-reference.txt as conservative attribution.
Ace's JavaScript implementation has its own scoring and structure;
exact original version and copied expression are not established.
This reference is not a blanket license assignment for ext-whitespace.js,
a Python package identity or an independent clearance. See
 docs/ACE_INDENT_FINDER_RESEARCH.md.

R5.7d.5c — PHP completion metadata (source and documentation review).
The retained Ace PHP and PHP Laravel Blade modes contain a function map
with source-derived prose and later PHP Manual-derived descriptions.
Historical PHP 5.3.29 source comments: The PHP Group, Copyright (c)
1997-2013 in the sampled source files; full PHP License 3.01 (1999-2010
root copyright) at third_party/licenses/embedded/php-source-3.01-reference.txt.
Historical Zend source comments: Zend Technologies Ltd., Copyright (c)
1998-2013 in the sampled builtins; full Zend Engine License 2.00
(1999-2006 root copyright) at third_party/licenses/embedded/zend-engine-2.00-reference.txt.
Historical license acknowledgments for these source-derived excerpts:
"This product includes PHP software, freely available from
<http://www.php.net/software/>".
"This product includes the Zend Engine, freely available at
http://www.zend.com".
These are the prescribed historical acknowledgments, not assertions that
the PHP interpreter or Zend Engine is bundled. The 2026 successor BSD
text is preserved at third_party/licenses/embedded/php-zend-2026-bsd-reference.txt.
The scoped downstream election below governs positively established
covered PHP/Zend expressions; additional source-file terms remain review-open.
PHP Manual, copyright © 1997-2022 the PHP Documentation Group (dated
2022 witness; see https://www.php.net/manual/en/copyright.php),
CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/).
Descriptions extracted/reformatted in Ace; full original DocBook legal
appendix at third_party/licenses/embedded/php-manual-cc-by-3.0.xml.txt.
Manual source: https://www.php.net/manual/en/; exact dated witnesses
and source-derived provenance in docs/ACE_PHP_COMPLETIONS_RESEARCH.md.
These references cover the identified material, not the complete
function map, PHP parser, PECL packages, or language modes. Residual
corpus scope, additional file-specific notices and independent review
remain open.

R5.7d.5c.1 corpus refinement: ext/enchant/enchant.c and
ext/fileinfo/fileinfo.c historical headers explicitly name PHP License
3.0 (The PHP Group, 1997-2013/2014/2018 as credited in dated witnesses).
See the full historical 3.0 reference at
https://www.php.net/license/3_0.txt and the successor BSD reference above.
PHP License 3.0 section 5 also provides the upgrade route to version 4.
The matching text is PHP extension metadata, not an assertion of
distribution of Enchant, libmagic, Fileinfo or the generated data tables.
The skeleton template and other unmatched entries remain unresolved.
Scoped downstream license election (R5.7d.5c.1): for positively
established expressions derived from the manually examined, pinned
PHP source witnesses covered by PHP License 3.0 or 3.01, we elect PHP
License version 4 (BSD-3-Clause) under section 5 of those licenses.
For positively established expressions from the pinned Zend builtins
witness covered by Zend Engine License 2.00, we elect Zend Engine
License version 3 (BSD-3-Clause) under section 4.
The full successor text is in the 2026 BSD reference above. Preserve
historic copyright, author attribution and license references as
provenance; the historical acknowledgments above are retained for
conservative attribution. This election is confined to the positively
established covered expression, not all corpus candidate matches.
PHP Manual-derived expression remains CC BY 3.0 as credited above.
No election or blanket assignment for unresolved/ambiguous material,
unverified signature provenance, other third-party inputs or whole
Ace modes. See exact witnesses and residual scope in the research
document. No runtime changes or independent release clearance.

R5.7d.5c.2: both PHP mode containers have four malformed DOM completion
C-body display strings removed and stray signature comment delimiters
stripped. Completion keys are preserved. No other PHP data changed;
PHP/Zend/Manual historical notices and scoped election remain. See
`docs/ACE_PHP_COMPLETIONS_RESEARCH.md`. This is not whole-map clearance.

R5.7d.5c.3 supersedes the earlier "no other PHP data changed" boundary:
remove the skeleton template and non-function delete completion; correct
ucfirst with newly written factual wording; retain both locale keys but
clear malformed descriptions and remove stray opening signature braces.
Both PHP mode containers receive the same nine-row total overlay. The
first overlay digest is separately preserved as an intermediate check.
Exact 2022 PHP Manual X DevAPI and GD entity witnesses are now mapped;
existing CC BY 3.0 attribution applies to positively established Manual
material. No PHP/MySQL/GD package or new license election is asserted.
Historical PHP/Zend/Manual notices remain; residual review is not closed.

R5.7d.5d — Vim ABAP syntax-derived highlighting in Ace.
Marius Piedallu van Wyk, Vim ABAP syntax revision 2.1, 23 October 2012;
original syntax file acknowledges EPI-USE Labs for assistance. First
Ace import 24 November 2012, contemporaneous Vim 7.3.720 witness
20 November 2012. Current Ace rules retain adapted compound regular
expressions as well as ABAP vocabulary. Preserve the complete historical
Vim License text at third_party/licenses/embedded/vim-abap-2012-license-reference.txt (unmodified literal excerpt of the
2012 runtime/doc/uganda.txt). The separate Ace BSD notice remains.
This conservative reference does not establish a separate BSD grant,
modified-port compliance, or full license clearance. No Vim editor or
package is asserted. See docs/ACE_VIM_ABAP_RESEARCH.md.

R5.7d.5e — XML/HTML specification material in Ace modes.
Conservative document-specific attribution for the identified grammar
reference and HTML standard names/tables; no claim that entire Ace
modes are licensed by W3C. Historical specification notices:

Extensible Markup Language (XML) 1.0 (Fifth Edition), W3C Recommendation
26 November 2008, https://www.w3.org/TR/2008/REC-xml-20081126/
(section 2.3 productions 4 and 4a). Copyright © 2008 W3C® (MIT, ERCIM,
Keio), All Rights Reserved. The original Ace source quotes the name
productions; published builds retain a simplified regex, not the comments.
Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or
document includes material copied from or derived from Extensible
Markup Language (XML) 1.0 (Fifth Edition),
https://www.w3.org/TR/2008/REC-xml-20081126/.

HTML5, A vocabulary and associated APIs for HTML and XHTML,
W3C Working Draft 25 May 2011,
https://www.w3.org/TR/2011/WD-html5-20110525/.
Copyright © 2011 W3C® (MIT, ERCIM, Keio), All Rights Reserved.
Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or
document includes material copied from or derived from HTML5,
https://www.w3.org/TR/2011/WD-html5-20110525/.

HTML 5.1, A vocabulary and associated APIs for HTML and XHTML,
W3C Working Draft 17 June 2014,
https://www.w3.org/TR/2014/WD-html51-20140617/.
Copyright © 2014 W3C® (MIT, ERCIM, Keio, Beihang), All Rights Reserved.
Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or
document includes material copied from or derived from HTML 5.1,
https://www.w3.org/TR/2014/WD-html51-20140617/.
The HTML5 and HTML 5.1 dated witnesses corroborate the historical
void/optional tag metadata; exact original input edition not established.

HTML 4.01 Specification, W3C Recommendation 24 December 1999,
https://www.w3.org/TR/1999/REC-html401-19991224/ (section 24).
Copyright © 1997-1999 W3C® (MIT, INRIA, Keio), All Rights Reserved.
Copyright © 2015 W3C® (MIT, ERCIM, Keio, Beihang). This software or
document includes material copied from or derived from HTML 4.01
Specification, https://www.w3.org/TR/1999/REC-html401-19991224/.
252 retained entity names match the three historical HTML4 entity sets.
The DTD sources credit portions to International Organization for
Standardization 1986. Preserve the literal historical notice at
third_party/licenses/embedded/html4-iso-entity-notice-reference.txt.
Names only, no claim of inclusion of DTD code, comments or ISO standard.
No election of the ISO SGML-specific permission for the entire Ace map.

W3C Document License 2015:
https://www.w3.org/copyright/document-license-2015/
2015 update applies also to existing publications:
https://www.w3.org/news/2015/w3c-updates-general-document-license/
Historical 2002 terms:
https://www.w3.org/copyright/document-license-2002/
Current successor:
https://www.w3.org/copyright/document-license-2023/
Limited implementation derivatives are distinct from derivative
technical specifications and from the W3C Software License.
Original document copyright and status are kept above. Full offline
authoritative license text and exact original acquisition lineage
remain review-open (also for the existing XQuery grammar record).
No blanket license clearance; see docs/ACE_XML_HTML_SPECIFICATION_RESEARCH.md.

R5.7d.6a — Imported grammar source-family attribution (partial).

ApacheConf TextMate grammar: Copyright (c) 2012, Colin T.A. Gray.
Full contemporaneous license in
third_party/licenses/embedded/apache-conf-grammar-license.txt
(BSD-2-Clause-Views; both redistribution conditions, disclaimer,
and additional views/conclusions sentence retained verbatim).
The Ace highlighter is a converted/adapted grammar from the
historical ApacheConf.tmLanguage source, not Apache HTTP Server.
Scope limited to positively mapped retained grammar material.

Elixir TextMate bundle: Copyright 2012 Plataformatec.
Historical Apache-2.0 declaration retained verbatim in
third_party/licenses/embedded/elixir-tmbundle-license-reference.txt;
read with the complete Apache-2.0 text already retained at
third_party/licenses/embedded/rex-current-license-reference.txt.
Ace converted/adapted the historical TextMate grammar into
JavaScript highlighting rules, bundled/minified in mode-elixir.js
and mode-html_elixir.js. Only the original grammar-derived
material is attributed here, not the Elixir runtime or full bundle.

Julia TextMate grammar: historical Julia project MIT copyright
(c) 2009-2014: Jeff Bezanson, Stefan Karpinski, Viral B. Shah,
and other contributors, as specified by the exact MIT license
section in third_party/licenses/embedded/julia-textmate-mit-reference.txt.
The historical Julia TextMate definition was introduced by Stefan
Karpinski in 2011; retained Ace rules derive from the grammar.
Original MIT section preserved without external-library list;
no claim that Julia interpreter or any of its external libraries
are shipped. Exact original acquisition revision remains open.

Nasal TextMate bundle: Copyright (c) 2023 BobDotCom.
Full MIT license in third_party/licenses/embedded/nasal-tmbundle-mit.txt.
Exact 2023-10-12 input is identified by immutable source URL
in Ace; Ace converted/adapted it into the retained 2023-10-16
JavaScript highlighter. Not FlightGear or Nasal interpreter.

Smithy for VS Code: Copyright 2019 Amazon.com, Inc. or its affiliates.
All Rights Reserved. Apache-2.0 text and historical NOTICE reproduced
verbatim in third_party/licenses/embedded/smithy-vscode-apache-2.0.txt
and third_party/licenses/embedded/smithy-vscode-notice.txt.
Ace converted/adapted the TextMate grammar into JavaScript highlighting
rules, bundled/minified as mode-smithy.js. The historical VS Code
extension, its version, lodash and vscode-nls are not installed
or assigned as embedded package identities by this record.

The above five attributions preserve original notices and distinguish
Ace modifications/conversion from source grammar material. The Ace
BSD parent notice remains applicable to Ace contributions; no
whole-mode license substitution. Apache-2.0 modified-file notice
placement and remaining inherited material are independent-review
gates; no new edits to delivered JS in this increment.

Additional source credits / review-only:
ABC highlighter partially converted from Jim Hawkridge's SublimeABC;
Zupfnoter-specific adaptations separate. Forth from
Charles Turner's Forth.tmbundle (original 2008 groups separately
attributed below; later 2012 material remains review-open). Prolog source refers to stephenroller/prolog-tmbundle;
original input unavailable. Rust source declares dbp/sublime-rust,
whose historical README declares MIT and credits Daniel Patterson,
Felix Martini, Vim syntax maintainers Patrick Walton and Ben Blum,
and Tom Ellis's TextMate mode; nested terms remain review-open.
Smarty source refers to amitsnyderman/sublime-smarty, itself
credited as based on PHP Smarty TextMate bundle; original group
portions separately attributed below; independent Sublime rights open. Vala grammar traces technosophos/Vala-TMBundle,
Daniel Lucraft's original and Java TextMate grammar material;
later Butcher MIT notice retained for the separate Vala snippet scope;
three Java expressions and three Butcher adaptations separately scoped below.
Do not extend either disposition to unresolved inherited material. These six source families retain residual review; local/UUID
leads and subsequent scoped records are described below. See
docs/ACE_IMPORTED_GRAMMAR_RESEARCH.md and
docs/ace-imported-grammar-families.json. No license clearance,
outreach, runtime exclusion or new package identity.

R5.7d.6b — Historical TextMate bundle grammar material (partial).

The retained ActionScript, Erlang, Haskell, INI and Io highlighters
contain converted/adapted grammar material from the corresponding
historical repositories textmate/actionscript.tmbundle,
textmate/erlang.tmbundle, textmate/haskell.tmbundle,
textmate/ini.tmbundle and textmate/io.tmbundle. Credit the respective
bundle contributors. Historical bundle contacts recorded in pinned
info.plist files: Ale Muñoz, Mietek Bąk, Jamis Buck, Kumar McMillan
and Rob Rix, respectively (contact metadata, not exclusive copyright
ownership). Each historical README independently includes the
repository-scope permission and exceptions reproduced verbatim in
the existing shared notice
third_party/licenses/embedded/textmate-io-bundle-license.txt
(LicenseRef-TextMate-Bundle). That exact notice is a literal excerpt
of all five pinned README files. Selected historical grammar files
and their trees were inspected for inline rights statements and
adjacent license/exception files; no exception candidate identified
within the checked scope. See docs/ACE_IMPORTED_GRAMMAR_RESEARCH.md
and docs/ace-imported-grammar-families.json for exact trees, grammar
UUIDs, source/retained markers and CI artifact.
Only positively mapped grammar-derived material is attributed here;
not the complete TextMate bundles, language runtimes, later Ace
contributions or distinct Io snippet payload (previous separate
attribution remains). No inferred exclusive copyright holder/year,
new package version/PURL/OSV identity, or blanket whole-mode grant.

SoyTemplate: historical grammar from anvie/SoyTemplate with the
2012 rewritten language definition (Kris Molendyke contribution);
source/retained correspondence confirmed, but original grant
unresolved. Later Medium and sgammon forks, including the 2020
Apache-2.0 LICENSE addition, are chronology/lineage evidence,
not retroactive proof of original contributor permission.
LogiQL: original LogicBlox.tmbundle input not recovered; the
2015 Atom grammar in angie/language-logicblox shares the exact
grammar UUID and retained distinctive expression with the 2013
Ace import. The later Atom MIT metadata does not establish
original grammar authorization. Credit these as source leads,
not license assignments or installed packages.
Both remain review-only in the local-input review record.

R5.7d.6c.1 — Named/local grammar source-family attribution (partial).

Assembly x86 grammar (Nessphoro/sublimeassembly): Copyright (c)
2013, Nessphoro. BSD-3-Clause-style terms, full original README
(including the original disclaimer placeholder) reproduced verbatim in
third_party/licenses/embedded/assembly-x86-bsd-readme.txt.
The historical instruction expression was converted/adapted in Ace;
the source and retained expression have a specific lexical relationship.
No assembler or CPU runtime is shipped by this record.

Clue grammar (ClueLang/Clue-for-VSCode): Copyright (c) 2023
Felice D'Angelo. MIT license reproduced verbatim in
third_party/licenses/embedded/clue-vscode-mit.txt.

Hjson grammar (hjson/sublime-hjson): Copyright (c) 2014
Christian Zangl. MIT license reproduced verbatim in
third_party/licenses/embedded/hjson-sublime-mit.txt.

JSSM grammar (StoneCypher/sublime-jssm): Copyright (c) 2017
John Haugeland. MIT license reproduced verbatim in
third_party/licenses/embedded/jssm-sublime-mit.txt.

Prisma grammar (historical prisma/language-tools, then prisma/vscode):
credit the Prisma project and grammar contributors (historical manifest
publisher Prisma; no invented exclusive copyright statement).
Complete historical Apache-2.0 LICENSE reproduced verbatim in
third_party/licenses/embedded/prisma-vscode-apache-2.0.txt.
Ace converted/adapted the grammar into JavaScript highlighting rules,
bundled/minified in mode-prisma.js. No separate historical NOTICE found
in the checked tree; Apache-2.0 modified-file notice placement remains
review-open. No Prisma extension, compiler or dependencies asserted.

Only the positively mapped grammar-derived material is attributed.
The Ace BSD parent notice remains applicable to Ace contributions;
no whole-mode license substitution or package version/PURL/OSV identity.
Other named/local families remain review-only, including SPARQL/Turtle
(original Apache-2.0 grant scope), sCrypt (contribution authority),
Alda, AutoHotkey/AutoIt, Batchfile, MIPS, and residual MEL/Pig material (scoped original material below).
See docs/ACE_IMPORTED_GRAMMAR_RESEARCH.md and machine register.

R5.7d.6d.1 — Dart TextMate grammar material (partial).

Copyright 2012, the Dart project authors. All rights reserved.
Historical BSD-3-Clause license, including original Google Inc.
non-endorsement clause, reproduced byte-for-byte in
third_party/licenses/embedded/dart-tmbundle-bsd-3-clause.txt.
The 2012-10-31 Dart bundle published by Seth Ladd contains the same
grammar blob as the official Dart SVN-derived SDK source cited in
Ace PR #1094. Only positively mapped Dart grammar-derived material
is attributed here; not the external Javadoc include, separate Ace
DocCommentHighlightRules, complete Dart bundle, SDK, compiler or
runtime. No version, PURL or OSV identity. Ace parent BSD remains.

VBScript inherited-rights research only: credit Rich Barton (ASP),
Thomas Aylott (ASP vb.NET), original PHP Scripting Dictionary
contributors Justin French, Sune Foldager and Allan Odgaard, and
subsequent TextMate/Sublime/Ace contributors. Historical official
ASP and ASP vb.NET README grants and exceptions match the existing
shared TextMate notice. Two distinctive PHP-derived numeric/variable
rules are traced to the January 2005 PHP and ASP sources; original
rights and intermediate Sublime adaptation are not yet cleared.
No new VBScript license assignment or whole-mode grant in this
increment. See research report and machine register.

R5.7d.6e.1 — ASP-specific TextMate grammar material in VBScript (partial).

Credit Rich Barton (ASP Scripting Dictionary), Thomas Aylott
(ASP vb.NET) and subsequent TextMate bundle contributors.
Four positively mapped identifier groups only: ASP objects,
collections, properties and the original six event names.
The official historical ASP and ASP vb.NET repository grants and
exceptions are reproduced verbatim in the existing shared
third_party/licenses/embedded/textmate-io-bundle-license.txt
(LicenseRef-TextMate-Bundle); both README grants match this notice.
Ace adapted these groups into keywordMapper fields in mode-vbscript.js.
No complete bundle or language runtime is asserted, and the Ace BSD
parent remains. The later official ASP Class_Initialize/Class_Terminate
extension is not included in this attribution.
Separate residual review: two PHP-derived numeric/variable expressions,
Sublime REM adaptation and other unmapped material remain open.

Residual research supplement: credit the PHP Scripting Dictionary
contributors Justin French, Sune Foldager and Allan Odgaard, and
basiphobe for Sublime VBScript PR #1 (2012). Historical SVN-root
license corroborated by the 2009 Redcar mirror and later official
README grants; original 2005 rights authority not established.
No blanket VBScript license assignment, new PHP or Sublime component
identity, or conclusion that the short REM expression is protectable.

R5.7d.6e.2 — Jade and TypeScript provenance research only.

Jade: credit original Jade TextMate bundle contributors including
Micheil Smith and Luke Gallagher; historical maintainer TJ
Holowaychuk; Ace contributors Garen Torikian and Alexander
Hanhikoski. Original Ace PR branch and template/header history
reconciled; no new license assignment for external grammar.

TypeScript: credit Microsoft Open Technologies, Inc. for the
2012 Sublime syntax sample, corroborated by preserved original
sample README and byte-identical historical copies; credit
Garen Torikian for Ace conversion. Original sample-specific
license remains review-open; no Apache-2.0 assumption from
compiler, no new component or whole-mode license assignment.

R5.7d.6e.4.1 — Original MEL and Pig grammar material (partial).

MEL: credit Chandler McWilliams (historical bundle contact) and
TextMate MEL bundle contributors. Original 2007/2011 grammar material
is attributed under LicenseRef-TextMate-Bundle; exact repository grant
and file-specific exceptions reproduced in existing
third_party/licenses/embedded/textmate-io-bundle-license.txt.
Two distinctive long expression witnesses retained through MayaSublime
and Ace. No exclusive copyright claim for the contact, no grant for
hoolymama modifications, other unmapped material or the entire mode.

Pig: Copyright (c) 2014 Tommy Chheng. Complete historical MIT license
reproduced byte-for-byte in
third_party/licenses/embedded/pig-textmate-mit.txt.
Scoped original vocabulary fragments only: 26/28 ordered keyword
positions and six data-type positions. Chris Longo intermediate changes,
expanded selections and other material remain review-open.

Both retain Ace parent BSD; no whole-mode license substitution,
complete bundle, language runtime, version, PURL or OSV identity.
Alda original Atom material separately scoped below; later VS Code MPL-2.0
lineage remains residual review.
AutoHotkey original grammar remains review-open; GeSHi historical AutoIt
vocabulary removed as described below.

R5.7d.6e.4.3 — Alda original Atom grammar (partial).

MIT — Jake Russo et al (historical README attribution, not an exclusive
holder determination). Original historical LICENSE.md reproduced byte-for-byte
in third_party/licenses/embedded/alda-atom-mit.txt, including its unfilled
copyright placeholder. The explicit contemporary README attribution is
preserved separately in third_party/licenses/embedded/alda-atom-readme-credit.txt.
Scoped to mapped original Atom grammar material through VS Code and Ace.
No claim for later independently authored VS Code material, entire mode,
Clojure package, Atom runtime or full MPL source-form compliance.
Ace parent BSD attribution remains.

AutoHotkey mode is retained. The two GeSHi-derived AutoIt dictionary
declarations are removed by a deterministic hash-pinned overlay; both
mapper properties are replaced with text tokens, preserving the original
regex boundaries and remaining rules. Original upstream SHA-256
0057b52d2e742b5647486b80c620111fe00d6b1145847a86ef91f63e2ed9b523
and delivered SHA-256
5f07a9a090b55579704471102f7877c9a39a6e92f3bf6f91f009774f2a4f9e4a.
Historical GeSHi GPL-2.0-or-later source remains a provenance reference,
not a new shipped package or GPL assignment. AutoIt-specific dictionary
highlighting and mapper-derived keyword completion are no longer claimed.
The upstream mode caption is retained; no additional modelist overlay.
Other AutoHotkey grammar provenance
remains review-open. No full license clearance or release signoff.

R5.7d.6e.5.1 — Forth and PHP Smarty original TextMate grammar (partial).

Forth: credit Charles Turner (original bundle submission and contact,
not exclusive copyright ownership). Scope is two complete original
2008 ordered groups: nine constants and fourteen defining words.
The grammar is byte-identical at the 2016 official README grant;
the same two groups survive the expanded 2012 source and Ace
case/capture/boundary transformations. 2012-only additions and other
unmapped material remain review-open.

Smarty: credit the original PHP Smarty TextMate bundle contributors.
Scope is the 21 original modifier alternatives, six original control
alternatives and seventeen original builtin alternatives including
the html_ pattern. Sublime additions switch, case, break, default,
constant and block are not included. Historical 2006 and 2014
source and the 2014 official README grant precede the 2015 official
reimport from Sublime. Independent Sublime changes, other unmapped
material and Ace modifications remain review-open.

For each historical repository independently the exact grant and
exceptions match the existing offline notice
third_party/licenses/embedded/textmate-io-bundle-license.txt
(LicenseRef-TextMate-Bundle). No new notice bytes or whole-mode license
assignment; both residual review locations and Ace parent BSD remain.
No runtime package, new version/PURL/OSV identity, or release clearance.

R5.7d.6e.5.2.1 — Rust Vim historical vocabulary and Patterson adaptation (partial).

Rust Vim: Copyright (c) 2006-2012 Graydon Hoare; Copyright (c) 2009-2012
Mozilla Foundation. Credit Ben Blum (July 7 2012 addition) and Patrick
Walton (Vim syntax maintainer). MIT: exact historical LICENSE.txt
contributor policy and complete applicable remaining-code grant in
third_party/licenses/embedded/rust-vim-2012-mit.txt.
Scope is the 30 ordered libc type and 42 ordered libc constant
alternatives, not ownership of individual identifiers or libc code.
Other historical compiler third-party notices are outside this scope.

Patterson: credit Daniel Patterson (2012 rewrite and adaptation), Felix
Martini (early Sublime import), Patrick Walton and Ben Blum (Vim syntax),
and Tom Ellis (original TextMate grammar; historical copyright (c) 2012
Webmuse | Tom Ellis). Earlier license credit: Modified by Daniel Patterson.
The rewrite MIT permission text is reproduced unchanged in
third_party/licenses/embedded/rust-patterson-mit.txt;
its contemporaneous README credits and license declaration in
third_party/licenses/embedded/rust-patterson-readme-credit.txt.
No invented copyright line: the rewrite license itself has none.
Scope is the positively mapped Patterson adaptation combining inherited
Vim macro spelling with an attribute matcher, not the whole mixed expression.

Both records are partial; other/unmapped Rust material and inherited
Ellis/JavaScript rights remain review-open. No separate JavaScript TextMate
license assignment, no retrospective Apache-2.0 grant, compiler, libc,
Vim runtime, full Sublime package or package version/PURL/OSV identity.
Ace parent BSD remains. No runtime change or license clearance.

R5.7d.6e.5.3.1 — Vala Java TextMate and Butcher adaptations (partial).

Java TextMate bundle contributors: three exact inherited method/generic
expressions only, through the 2009 and 2011 Java grammar, 2010 Vala rewrite,
2013/2014 Vala grammar and first/current/plain/delivered Ace carriers.
Official 2011 Java README grant reproduced in the existing
third_party/licenses/embedded/textmate-io-bundle-license.txt
(LicenseRef-TextMate-Bundle). Other inherited expressions remain open.

Copyright (C) 2014 Matt Butcher. MIT: existing exact historical
third_party/licenses/embedded/vala-tmbundle-mit.txt reused for the
three positively mapped 2010 assertion, ownership and interpolated string
escape adaptations only. Butcher approved the MIT grant in Vala-TMBundle
PR #11 after the Ace import. No ownership claim over language keywords,
no MIT assignment to inherited Java/Lucraft material or the entire mode.
Credit Daniel Lucraft for the original Vala grammar, and retain the
historical provenance of Matt Farina, Janderholm and later Adam Roben changes.
No separate Lucraft license assignment or claim of derivative absence.
Separate Vala snippet attribution unchanged; other inherited/unmapped and
later grammar changes remain residual. Ace parent BSD remains. No package
version/PURL/OSV identity, runtime change, or release clearance.

R5.7d.6e.5.4 — four residual grammar dispositions (review-only).

ABC: Jim Hawkridge SublimeABC ancestry; Bernhard Weichel Ace/Zupfnoter
modifications separate. 2014 GuilhemN/Ener-Getick Atom conversion and
MIT template corroborate lineage, not original grant. Prolog: named
Stephen Roller source not recovered; Matthew Schinckel SWI candidate and
separate official TextMate grant-bearing grammar, no original authority
established. SoyTemplate: original Robin/anvie, Brett Slatkin and Kris
Molendyke rewrite provenance; no express original grant established by
later Apache metadata. LogiQL: original local LogicBlox.tmBundle not
recovered; Angie Merryweather Atom port and MIT manifest are descendant
lineage evidence only. All four remain review-open, no new license
assignment, full clearance, package identity or authorized exclusion.
See docs/ACE_IMPORTED_GRAMMAR_RESEARCH.md for exact scopes and routes.

R5.8a retained workers reconciliation: six retained worker mappings (five exact replacement builds and separate native base source/AST relation), 16 identified npm records and one native review, 21 associated embedded notices. Existing package/notice scopes unchanged. Workspace ESLint rule and MinTextDocument ancestry are explicit residual research leads, not new installed package identities or license grants. See docs/ACE_RETAINED_WORKERS_RECONCILIATION.md. Historical XML worker removal is not blanket nested material absence. All six review-open; no new license assignment or release clearance.

R5.8a.1 — Retained ESLint rule/AST utility adaptations in worker-javascript.js: copyright OpenJS Foundation and other contributors, historical no-unused-vars file credit Ilya Volodin and ast-utils file credit Gyandeep Singh. MIT (exact historical full LICENSE at https://github.com/eslint/eslint/blob/e2772811a8595d161870835ff04822b25a2cdf45/LICENSE; third_party/licenses/embedded/eslint-openjs-rule-source-mit.txt). Bounded source-family mapping of 15 functions and three constants; 15 unique minified witnesses, see docs/ACE_ESLINT_RULE_RESEARCH.md. Exact copied revision, no-undef and other/unmapped expression remain review-open; no whole ESLint package/version, PURL, OSV identity, or worker clearance. Separate from eslint-scope.

R5.8a.2 — Workspace inherited material: Ajax.org B.V. BSD-3-Clause (mapped Document/Mirror and exact worker bootstrap in five replacement workers; reuse npm-code-1.43.6 notice); Microsoft Corporation MIT (mapped MinTextDocument in CSS/JSON and CSS diagnostics data-manager in CSS, reuse exact TextDocument and CSS service notices); Microsoft Corporation curated CSS web-data projection, MIT historical web-data/LICENSE.md at https://github.com/microsoft/vscode-custom-data/blob/23b85b992e52a06bebee444bd788ccaa549ae5a1/web-data/LICENSE.md (full notice third_party/licenses/embedded/vscode-web-custom-data-mit.txt). Retained CSS projection has 888 property name/status records, 25 directive names, no descriptions, relevance, browser compatibility, descriptors or pseudos. Historical MDN documentation CC BY-SA 2.5 and Chrome Status relevance CC BY 2.5 not retained in this projection; MDN/BCD names/status and underlying data/database rights remain review-open. Four partial source-family records, no new npm version/PURL/OSV identities or whole-worker license. HTMLHint historical root notice exact, 48 contributing archive members, nested rule lineage open. See docs/ACE_WORKER_WORKSPACE_LINEAGE.md.

R5.8a.3.1 — MDN Data and MDN Browser Compatibility Data contributors: CC0-1.0, scoped to inherited property/descriptor and directive names and status inputs, and BCD-derived status information in the retained CSS projection. Historical grants: https://github.com/mdn/data/blob/8b1079528c02bd3eb6f180e47011cf2075849961/LICENSE and https://github.com/mdn/browser-compat-data/blob/4d8f7b5604bc54b565847cc0d367aaaa3b44ab20/LICENSE; identical full text in third_party/licenses/embedded/mdn-data-bcd-cc0.txt. Exact lock-pinned archives and complete field replay establish 34 BCD status override witnesses. These are source-family records, not additional installed npm packages. No descriptions, browser compatibility tables or full dataset claim; CC0 covers the affirmer's rights only. Microsoft collection MIT remains separate. HTMLHint BCP 47 original authority elevated review-open; no new grant assigned. See docs/ACE_WORKER_NESTED_DATA_RESEARCH.md.

R5.8a.3.3 — WHATWG (Apple, Google, Mozilla, Microsoft), BSD-3-Clause scoped only to the 28-name obsolete HTML vocabulary correspondence in HTMLHint tag-no-obsolete, historical https://github.com/whatwg/html/blob/c51fdd0eb76a60c2b9706a7017b4307b47b7bab6/LICENSE; full original dual-scope text in third_party/licenses/embedded/whatwg-html-2021-license.txt. Mark Otto, MIT, scoped only to the shared attribute-order convention in attr-sorted, historical https://github.com/mdo/code-guide/blob/16c13213f8556cf8535d7c6184f71fac8ea88ffb/LICENSE.md; full original notice in third_party/licenses/embedded/mark-otto-code-guide-mit.txt. JSON-js historical Public Domain declaration, https://github.com/douglascrockford/JSON-js/blob/11c7bdf47c3f21b014b1e984be52211142d8d8b7/json2.js; exact declaration and disclaimer excerpt in third_party/licenses/embedded/json-js-2010-public-domain-reference.txt, scoped historical character-class attribution, not CC0 or an assigned license expression. Direct import paths not proved, comparator/listener code and whole rule grants not asserted, HTMLHint MIT package unchanged. BCP 47, SVG selection, residual parser and independent review remain open. See docs/ACE_HTMLHINT_NESTED_RULE_RESEARCH.md.

R5.8a.3.4 — HTMLHint historical MIT copyright retention: exact original root license (2012 Yanis Wang) https://github.com/htmlhint/HTMLHint/blob/a4c1b11be6d8068bdc6499259408dec4c06f9164/LICENSE.md in third_party/licenses/embedded/htmlhint-2013-root-mit.txt, and original parser header (2013 Yanis Wang, MIT) https://github.com/htmlhint/HTMLHint/blob/a4c1b11be6d8068bdc6499259408dec4c06f9164/src/htmlparser.js in third_party/licenses/embedded/htmlhint-2013-parser-header.txt. Both supplement, do not replace, the existing exact HTMLHint 1.9.2 npm MIT notice. Scoped to historical retained parser lineage; no new library/package identity, no original-author or whole-worker clearance. See docs/ACE_HTMLHINT_NESTED_RULE_RESEARCH.md.

## R5.9a.2 — Ambiance texture replacement

The historical 17,742-byte noise PNG is not retained in the delivered Ambiance theme. A deterministic first-party procedural texture is distributed with the project under its existing MIT terms; the original carrier/texture hashes remain historical evidence. The two existing indent-guide PNGs and all other CSS/JS are unchanged. This is a texture-specific remediation, not clearance of Ambiance CSS or the historical source-family review. See `docs/ACE_AMBIANCE_TEXTURE_REPLACEMENT.md` for exact pins and pending acceptance gates.

R5.9a.5.4: Monokai and Dracula are physically excluded; Tomorrow Night is the retained dark default. Earlier retained-status statements are historical. See docs/history/ace-dark-theme-exclusions.json. No license clearance or restoration authorization.

<!-- BEGIN GENERATED SUPPLY CHAIN INDEX -->

## Current inventory-to-SBOM attribution index

Generated from `inventory.json` and `embedded.json`; regenerate with `python scripts/reconcile_supply_chain.py --refresh-notice-index` after an approved inventory change. This index is the current mapping; preceding dated research notes are historical checkpoints, not current package identities.

`review` records are not SBOM components; `partial` is not clearance. An indicated license is the inventory's bounded attribution, not an opinion on all original rights. A version without an ecosystem does not establish a package identity. Notice paths are relative to the installed `hass_configurator/` package. An em dash means no assigned value or separate notice; review evidence and parent notices remain in the inventory.

| Inventory record | Parent | Kind / status | Scoped license | Version | Ecosystem | SBOM ref | Notice paths |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ace` | — | asset | `BSD-3-Clause` | `1.45.2` | `npm` | `asset:ace` | `vendor/licenses/ace.txt` |
| `jquery` | — | asset | `MIT` | `3.6.0` | `npm` | `asset:jquery` | `third_party/licenses/jquery.txt` |
| `js-yaml` | — | asset | `MIT` | `4.3.2` | `npm` | `asset:js-yaml` | `third_party/licenses/js-yaml.txt` |
| `material-icons` | — | asset | `Apache-2.0` | `1.017` | — | `asset:material-icons` | `third_party/licenses/material-icons.txt` |
| `materialize` | — | asset | `MIT` | `0.100.2` | `npm` | `asset:materialize` | `vendor/licenses/materialize.txt` |
| `mdi` | — | asset | `OFL-1.1 AND Apache-2.0` | `3.4.93` | `npm` | `asset:mdi` | `vendor/licenses/mdi.txt`, `third_party/licenses/material-icons.txt` |
| `roboto` | — | asset | `Apache-2.0` | `2.136` | — | `asset:roboto` | `third_party/licenses/roboto.txt` |
| `ace-ambiance-codemirror-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/codemirror-ambiance-mit-reference.txt` |
| `ace-babel-parser` | `ace` | library / identified | `MIT` | `7.29.2` | `npm` | `embedded:ace-babel-parser` | `third_party/licenses/embedded/npm-babel-parser-7.29.2-license.txt` |
| `ace-browser-pack-prelude` | `ace` | library / identified | `MIT` | — | — | `embedded:ace-browser-pack-prelude` | `third_party/licenses/embedded/browser-pack-prelude-reference.txt` |
| `ace-code` | `ace` | library / identified | `BSD-3-Clause` | `1.43.6` | `npm` | `embedded:ace-code` | `third_party/licenses/embedded/npm-code-1.43.6-license.txt` |
| `ace-codemirror-vim` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-codemirror-vim` | `third_party/licenses/embedded/codemirror-vim-mit-reference.txt`, `third_party/licenses/embedded/codemirror-vim-2014-mit.txt`, `third_party/licenses/embedded/codemirror-vim-replit-mit.txt` |
| `ace-emmet-sublime-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/emmet-sublime-mit-reference.txt` |
| `ace-eslint-scope` | `ace` | library / identified | `BSD-2-Clause` | `9.1.2` | `npm` | `embedded:ace-eslint-scope` | `third_party/licenses/embedded/npm-eslint-scope-9.1.2-license.txt` |
| `ace-esrecurse` | `ace` | library / identified | `BSD-2-Clause` | `4.3.0` | `npm` | `embedded:ace-esrecurse` | `third_party/licenses/embedded/esrecurse-4.3.0.txt` |
| `ace-estraverse` | `ace` | library / identified | `BSD-2-Clause AND MIT` | `5.3.0` | `npm` | `embedded:ace-estraverse` | `third_party/licenses/embedded/npm-estraverse-5.3.0-license.bsd.txt`, `third_party/licenses/embedded/estraverse-5.3.0-source-reference.txt`, `third_party/licenses/embedded/llvm-libcxx-2012-reference.txt`, `third_party/licenses/embedded/llvm-libcxx-2012-credits.txt` |
| `ace-exide-mode-lineage-review` | `ace` | review / partial | — | — | — | — | — |
| `ace-generated-grammar-local-input-review` | `ace` | review / partial | — | — | — | — | — |
| `ace-globals` | `ace` | library / identified | `MIT` | `14.0.0` | `npm` | `embedded:ace-globals` | `third_party/licenses/embedded/npm-globals-14.0.0-license.txt` |
| `ace-grammar-alda-atom` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-alda-atom` | `third_party/licenses/embedded/alda-atom-mit.txt`, `third_party/licenses/embedded/alda-atom-readme-credit.txt` |
| `ace-grammar-apache-conf` | `ace` | library / partial | `BSD-2-Clause-Views` | — | — | `embedded:ace-grammar-apache-conf` | `third_party/licenses/embedded/apache-conf-grammar-license.txt` |
| `ace-grammar-assembly-x86` | `ace` | library / partial | `BSD-3-Clause` | — | — | `embedded:ace-grammar-assembly-x86` | `third_party/licenses/embedded/assembly-x86-bsd-readme.txt` |
| `ace-grammar-clue-vscode` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-clue-vscode` | `third_party/licenses/embedded/clue-vscode-mit.txt` |
| `ace-grammar-dart-tmbundle` | `ace` | library / partial | `BSD-3-Clause` | — | — | `embedded:ace-grammar-dart-tmbundle` | `third_party/licenses/embedded/dart-tmbundle-bsd-3-clause.txt` |
| `ace-grammar-elixir-tmbundle` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-grammar-elixir-tmbundle` | `third_party/licenses/embedded/elixir-tmbundle-license-reference.txt`, `third_party/licenses/embedded/rex-current-license-reference.txt` |
| `ace-grammar-forth-textmate` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-forth-textmate` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-hjson` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-hjson` | `third_party/licenses/embedded/hjson-sublime-mit.txt` |
| `ace-grammar-jssm` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-jssm` | `third_party/licenses/embedded/jssm-sublime-mit.txt` |
| `ace-grammar-julia-textmate` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-julia-textmate` | `third_party/licenses/embedded/julia-textmate-mit-reference.txt` |
| `ace-grammar-mel-textmate` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-mel-textmate` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-nasal-tmbundle` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-nasal-tmbundle` | `third_party/licenses/embedded/nasal-tmbundle-mit.txt` |
| `ace-grammar-pig-textmate` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-pig-textmate` | `third_party/licenses/embedded/pig-textmate-mit.txt` |
| `ace-grammar-prisma-vscode` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-grammar-prisma-vscode` | `third_party/licenses/embedded/prisma-vscode-apache-2.0.txt` |
| `ace-grammar-rust-patterson` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-rust-patterson` | `third_party/licenses/embedded/rust-patterson-mit.txt`, `third_party/licenses/embedded/rust-patterson-readme-credit.txt` |
| `ace-grammar-rust-vim` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-rust-vim` | `third_party/licenses/embedded/rust-vim-2012-mit.txt` |
| `ace-grammar-smarty-textmate` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-smarty-textmate` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-smithy-vscode` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-grammar-smithy-vscode` | `third_party/licenses/embedded/smithy-vscode-apache-2.0.txt`, `third_party/licenses/embedded/smithy-vscode-notice.txt` |
| `ace-grammar-textmate-actionscript` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-textmate-actionscript` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-textmate-erlang` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-textmate-erlang` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-textmate-haskell` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-textmate-haskell` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-textmate-ini` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-textmate-ini` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-textmate-io` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-textmate-io` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-vala-butcher` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-grammar-vala-butcher` | `third_party/licenses/embedded/vala-tmbundle-mit.txt` |
| `ace-grammar-vala-java-textmate` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-vala-java-textmate` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-grammar-vbscript-textmate-asp` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-grammar-vbscript-textmate-asp` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-historical-notice-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/chevrotain-7.1.1.txt`, `third_party/licenses/embedded/coffee.txt`, `third_party/licenses/embedded/csslint.txt`, `third_party/licenses/embedded/html5-reference.txt`, `third_party/licenses/embedded/jshint-json.txt`, `third_party/licenses/embedded/jshint.txt`, `third_party/licenses/embedded/json-parser-attribution.txt`, `third_party/licenses/embedded/lodash-4.17.21.txt`, `third_party/licenses/embedded/lodash-reference.txt`, `third_party/licenses/embedded/luaparse.txt`, `third_party/licenses/embedded/parserlib.txt`, `third_party/licenses/embedded/phpjs-attribution.txt`, `third_party/licenses/embedded/xmldom-reference.txt`, `third_party/licenses/embedded/yaml-lint-reference.txt` |
| `ace-html-specification-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/html4-iso-entity-notice-reference.txt` |
| `ace-htmlhint` | `ace` | library / identified | `MIT` | `1.9.2` | `npm` | `embedded:ace-htmlhint` | `third_party/licenses/embedded/npm-htmlhint-1.9.2-license.md.txt`, `third_party/licenses/embedded/htmlhint-2013-root-mit.txt`, `third_party/licenses/embedded/htmlhint-2013-parser-header.txt` |
| `ace-imported-grammar-unresolved-review` | `ace` | review / partial | — | — | — | — | — |
| `ace-indent-finder-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/indent-finder-bsd-reference.txt` |
| `ace-jsonc-parser` | `ace` | library / identified | `MIT` | `3.3.1` | `npm` | `embedded:ace-jsonc-parser` | `third_party/licenses/embedded/npm-jsonc-parser-3.3.1-license.md.txt` |
| `ace-legacy-linters` | `ace` | library / identified | `MIT` | `1.0.2` | `npm` | `embedded:ace-legacy-linters` | `third_party/licenses/embedded/ace-legacy-linters.txt` |
| `ace-merbivore-railscasts-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/railscasts-mit-reference.txt` |
| `ace-native-base-source-review` | `ace` | review / partial | `BSD-3-Clause` | — | — | — | — |
| `ace-php-manual-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/php-manual-cc-by-3.0.xml.txt` |
| `ace-php-proto-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/php-source-3.01-reference.txt`, `third_party/licenses/embedded/php-zend-2026-bsd-reference.txt` |
| `ace-rex-generated-tokenizers` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-rex-generated-tokenizers` | `third_party/licenses/embedded/rex-2014-xquery-generator-notice.txt`, `third_party/licenses/embedded/rex-2014-jsoniq-generator-notice.txt`, `third_party/licenses/embedded/rex-current-license-reference.txt` |
| `ace-rstudio-mode-contributions` | `ace` | library / partial | `BSD-3-Clause` | — | — | `embedded:ace-rstudio-mode-contributions` | `vendor/licenses/ace.txt` |
| `ace-snipmate-snippets` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-snipmate-snippets` | `third_party/licenses/embedded/snipmate-snippets-mit.txt`, `third_party/licenses/embedded/snipmate-snippets-authors.txt` |
| `ace-sqlserver-microsoft-template-material` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-sqlserver-microsoft-template-material` | `third_party/licenses/embedded/microsoft-ssms-templates-mit.txt` |
| `ace-textmate-io-snippets` | `ace` | library / partial | `LicenseRef-TextMate-Bundle` | — | — | `embedded:ace-textmate-io-snippets` | `third_party/licenses/embedded/textmate-io-bundle-license.txt` |
| `ace-textmate-vala-snippets` | `ace` | library / partial | `LicenseRef-TextMate-Bundle AND MIT` | — | — | `embedded:ace-textmate-vala-snippets` | `third_party/licenses/embedded/vala-tmbundle-mit.txt`, `third_party/licenses/embedded/redcar-vala-bundle-license.txt` |
| `ace-theme-github-gollum` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-github-gollum` | `third_party/licenses/embedded/gollum-theme-mit.txt` |
| `ace-theme-github-light-default` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-github-light-default` | `third_party/licenses/embedded/github-vscode-theme-mit.txt` |
| `ace-theme-github-smeagol` | `ace` | library / partial | `BSD-2-Clause` | — | — | `embedded:ace-theme-github-smeagol` | `third_party/licenses/embedded/smeagol-theme-license-reference.txt`, `third_party/licenses/embedded/smeagol-theme-bsd-2-clause-standard-reference.txt` |
| `ace-theme-gozalishvili-wrappers` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-gozalishvili-wrappers` | `third_party/licenses/embedded/gozalishvili-theme-wrapper-reference.txt` |
| `ace-theme-gruvbox-hard` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-gruvbox-hard` | `third_party/licenses/embedded/gruvbox-hard-theme-mit.txt` |
| `ace-theme-gruvbox-original` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-gruvbox-original` | `third_party/licenses/embedded/gruvbox-original-license-reference.txt`, `third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt` |
| `ace-theme-nord` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-nord` | `third_party/licenses/embedded/nord-theme-mit.txt` |
| `ace-theme-one-dark` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-one-dark` | `third_party/licenses/embedded/one-dark-theme-mit.txt` |
| `ace-theme-slate-original` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-slate-original` | `third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt` |
| `ace-theme-snippet-attribution` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/ace-tmthemes-reference.txt` |
| `ace-theme-solarized` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-solarized` | `third_party/licenses/embedded/solarized-theme-mit.txt` |
| `ace-theme-tomorrow` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-tomorrow` | `third_party/licenses/embedded/tomorrow-theme-mit.txt` |
| `ace-theme-vibrant-ink-original` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-theme-vibrant-ink-original` | `third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt` |
| `ace-vim-abap-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/vim-abap-2012-license-reference.txt` |
| `ace-vscode-css-languageservice` | `ace` | library / identified | `MIT` | `6.3.10` | `npm` | `embedded:ace-vscode-css-languageservice` | `third_party/licenses/embedded/npm-vscode-css-languageservice-6.3.10-license.md.txt` |
| `ace-vscode-diff-bundle` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-vscode-diff-bundle` | `third_party/licenses/embedded/vscode-diff-mit.txt` |
| `ace-vscode-json-languageservice` | `ace` | library / identified | `MIT AND BSD-2-Clause` | `5.7.2` | `npm` | `embedded:ace-vscode-json-languageservice` | `third_party/licenses/embedded/npm-vscode-json-languageservice-5.7.2-license.md.txt` |
| `ace-vscode-l10n` | `ace` | library / identified | `MIT` | `0.0.18` | `npm` | `embedded:ace-vscode-l10n` | `third_party/licenses/embedded/vscode-l10n-0.0.18-reference.txt` |
| `ace-vscode-languageserver-textdocument` | `ace` | library / identified | `MIT` | `1.0.12` | `npm` | `embedded:ace-vscode-languageserver-textdocument` | `third_party/licenses/embedded/npm-vscode-languageserver-textdocument-1.0.12-license.txt.txt`, `third_party/licenses/embedded/npm-vscode-languageserver-textdocument-1.0.12-thirdpartynotices.txt.txt` |
| `ace-vscode-languageserver-types` | `ace` | library / identified | `MIT` | `3.17.5` | `npm` | `embedded:ace-vscode-languageserver-types` | `third_party/licenses/embedded/npm-vscode-languageserver-types-3.17.5-license.txt.txt`, `third_party/licenses/embedded/npm-vscode-languageserver-types-3.17.5-thirdpartynotices.txt.txt` |
| `ace-vscode-uri` | `ace` | library / identified | `MIT` | `3.1.0` | `npm` | `embedded:ace-vscode-uri` | `third_party/licenses/embedded/npm-vscode-uri-3.1.0-license.md.txt` |
| `ace-w3c-grammar-lineage-review` | `ace` | review / partial | — | — | — | — | — |
| `ace-worker-css-bcd-data-source` | `ace` | library / partial | `CC0-1.0` | — | — | `embedded:ace-worker-css-bcd-data-source` | `third_party/licenses/embedded/mdn-data-bcd-cc0.txt` |
| `ace-worker-css-data-manager-source` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-worker-css-data-manager-source` | `third_party/licenses/embedded/npm-vscode-css-languageservice-6.3.10-license.md.txt` |
| `ace-worker-css-mdn-data-source` | `ace` | library / partial | `CC0-1.0` | — | — | `embedded:ace-worker-css-mdn-data-source` | `third_party/licenses/embedded/mdn-data-bcd-cc0.txt` |
| `ace-worker-css-web-data-source` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-worker-css-web-data-source` | `third_party/licenses/embedded/vscode-web-custom-data-mit.txt` |
| `ace-worker-document-bootstrap-source` | `ace` | library / partial | `BSD-3-Clause` | — | — | `embedded:ace-worker-document-bootstrap-source` | `third_party/licenses/embedded/npm-code-1.43.6-license.txt` |
| `ace-worker-eslint-rule-adaptations` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-worker-eslint-rule-adaptations` | `third_party/licenses/embedded/eslint-openjs-rule-source-mit.txt` |
| `ace-worker-html-code-guide-order-source` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-worker-html-code-guide-order-source` | `third_party/licenses/embedded/mark-otto-code-guide-mit.txt` |
| `ace-worker-html-json-js-unsafe-class-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/json-js-2010-public-domain-reference.txt` |
| `ace-worker-html-whatwg-obsolete-source` | `ace` | library / partial | `BSD-3-Clause` | — | — | `embedded:ace-worker-html-whatwg-obsolete-source` | `third_party/licenses/embedded/whatwg-html-2021-license.txt` |
| `ace-worker-min-textdocument-source` | `ace` | library / partial | `MIT` | — | — | `embedded:ace-worker-min-textdocument-source` | `third_party/licenses/embedded/npm-vscode-languageserver-textdocument-1.0.12-license.txt.txt` |
| `ace-xml-specification-lineage-review` | `ace` | review / partial | — | — | — | — | — |
| `ace-xqlint` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-xqlint` | `third_party/licenses/embedded/xqlint-reference.txt` |
| `ace-yaml-parser` | `ace` | library / identified | `ISC` | `2.8.3` | `npm` | `embedded:ace-yaml-parser` | `third_party/licenses/embedded/npm-yaml-parser-2.8.3-license.txt` |
| `ace-zend-proto-lineage-review` | `ace` | review / partial | — | — | — | — | `third_party/licenses/embedded/zend-engine-2.00-reference.txt`, `third_party/licenses/embedded/php-zend-2026-bsd-reference.txt` |
| `ace-zorba-jsoniq-grammar-material` | `ace` | library / partial | `Apache-2.0` | — | — | `embedded:ace-zorba-jsoniq-grammar-material` | `third_party/licenses/embedded/zorba-jsoniq-apache-2.0.txt`, `third_party/licenses/embedded/zorba-jsoniq-scanner-header.txt`, `third_party/licenses/embedded/zorba-master-notice.txt` |
| `jquery-sizzle` | `jquery` | library / identified | `MIT` | `2.3.6` | `npm` | `embedded:jquery-sizzle` | `third_party/licenses/embedded/sizzle.txt` |
| `mat-clockpicker` | `materialize` | library / identified | `MIT` | `0.0.7` | `npm` | `embedded:mat-clockpicker` | `third_party/licenses/embedded/clockpicker.txt` |
| `mat-easing` | `materialize` | library / identified | `BSD-3-Clause` | `1.4.0` | `npm` | `embedded:mat-easing` | `third_party/licenses/embedded/jquery-easing.txt` |
| `mat-hammer` | `materialize` | library / identified | `MIT` | `2.0.4` | `npm` | `embedded:mat-hammer` | `third_party/licenses/embedded/hammer.txt` |
| `mat-jquery-hammer` | `materialize` | library / partial | `MIT` | — | — | `embedded:mat-jquery-hammer` | `third_party/licenses/embedded/jquery-hammer.txt` |
| `mat-pickadate` | `materialize` | library / identified | `MIT` | `3.5.0` | `npm` | `embedded:mat-pickadate` | `third_party/licenses/embedded/pickadate.txt` |
| `mat-raf` | `materialize` | library / partial | `MIT` | — | — | `embedded:mat-raf` | `third_party/licenses/embedded/raf.txt` |
| `mat-scrollspy` | `materialize` | library / partial | `MIT` | `0.1.2` | — | `embedded:mat-scrollspy` | `third_party/licenses/embedded/scrollspy.txt` |
| `mat-underscore` | `materialize` | library / partial | `MIT` | — | — | `embedded:mat-underscore` | `third_party/licenses/embedded/underscore.txt` |
| `mat-velocity` | `materialize` | library / partial | `MIT` | — | — | `embedded:mat-velocity` | `third_party/licenses/embedded/velocity.txt` |
| `mat-velocity-shim` | `materialize` | library / partial | `MIT` | `1.0.1` | — | `embedded:mat-velocity-shim` | `third_party/licenses/embedded/velocity-shim-attribution.txt` |
| `mat-waves` | `materialize` | library / identified | `MIT` | `0.6.4` | — | `embedded:mat-waves` | `third_party/licenses/embedded/waves.txt` |

Locked Python runtime: declared license identifiers below; actual wheel/installed distribution notices are inspected separately.

| Distribution | Declared license | SBOM ref |
| --- | --- | --- |
| `gitdb` | `BSD-3-Clause` | `python:gitdb` |
| `gitpython` | `BSD-3-Clause` | `python:gitpython` |
| `legacy-cgi` | `PSF-2.0` | `python:legacy-cgi` |
| `pyotp` | `MIT` | `python:pyotp` |
| `smmap` | `BSD-3-Clause` | `python:smmap` |

<!-- END GENERATED SUPPLY CHAIN INDEX -->
