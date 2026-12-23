# R5.6e.2e — Mono Industrial historical lineage and licensing research

Baseline `4fe74e71585dcd64bcca003ed25cff5d0d11d04c`, 2026-12-01.
Previous Merbivore CI 46666196006 / 46666195975 / 46666196012 all SUCCESS
(workflow metadata; independent review and artifact inspection separate).
Research and scoped provenance credit only. No runtime, vendor, manifest,
upstream lock, new exclusion, author outreach or release approval.

## Earlier publication witnesses

- [GMate 7800175a, 2009-03-31](https://github.com/gmate/gmate/commit/7800175a9f685f92ea9e6a834fb2293968b6863d)
  adds styles/Mono Industrial.xml, blob a0bf3df880340ac668af2d468400ab5ccd07ff8f.
  Header identifies Alexandre da Silva's tm2gtksw2 converter and names the
  original TextMate scheme monoindustrial. Declares GNU Library GPL v2 or
  later for generated output; does not identify original author or grant.
  Seven named attribute witnesses agree with original palette: text
  background/foreground, cursor, comment foreground/background, decimal
  and keyword. Converted selection/current-line are opaque (#4e5753 /
  #1c2420), not the original alpha settings. No full conversion replay.
- [Notepad++ 5.6.3, 56a236af, 2009-12-17](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/56a236af40108b0c736797e4631ad513fb182110/PowerEditor/installer/themes/Mono%20Industrial.xml)
  contains original port blob 8063936338e1b6d7ebd9ff725038452c82a81f65.
  Original file declares Windows-1252, uses CRLF. MIT header copyright
  (c) 2008 Fabio Zendhi Nagao, credits original unnamed TextMate author,
  converter tmTheme2nppStyler and source user separately. Copyright year
  is not proof of first public availability in 2008. C lexer named
  DEFAULT fg/bg, COMMENT fg, NUMBER fg, OPERATOR fg, INSTRUCTION WORD fg
  and STRING fg match literal original palette or embedded string
  variant. This is a separate converted implementation, not evidence that
  its XML was used by Ace. No MIT or LGPL assignment to Ace from either port.

Earliest directly dated source witness retrieved: March 2009 GMate.
2008 Nagao copyright suggests earlier existence, not an independently
dated original publication. No original author field, author-controlled
source or explicit original grant located. Searches included exact theme
name, UUID, TextMate mailing-list terms, old converter and author names,
pre-2009 queries. Later gerane VS Code and Aurynn Shaw Nova ports explicitly
describe TextMate origin; Colorsublime metadata leaves author empty.
These are secondary leads, not original authority. Historical website
archives and all collection forks not exhaustively examined.

## Exact historical input relation

[Collection July 2010](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/monoindustrial.tmTheme)
blob 3596802a4ad5740fa2fd608ceddad35fba9d46f4 and
[Ace initial input 2010-11-05](https://github.com/ajaxorg/ace/blob/cba64d86be96864665b26e109603f021e1141e67/tool/tmthemes/monoindustrial.tmTheme)
blob 81f8eb701c1989e4e7257c3717a3deb05e5b6171 differ solely in DOCTYPE
public identifier: Apple vs Apple Computer. All other bytes equal.
34 settings dictionaries, same UUID EEA328BA-54E5-49DC-81F3-1F25BF8AF163,
same parsed plist. Ace input has never changed since addition and equals
current Ace 1.45.2 input. No direct copy path from collection proven.
No author field or separate original license identified. New deterministic
gate checks exact one substitution and parsed equality; negative tests
reject additional changes and unexpected row count.

## Ace port and retained values

[First Ace port 2010-10-25](https://github.com/ajaxorg/ace/blob/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec/src/ace/theme/MonoIndustrial.js)
by Fabian Jakobs, blob 964c14651d06fb13ed4647e9f66479be70f791c0.
The port predates checked-in original plist by eleven days, contains
inline CSS and no PNG. The 2010-11-05 converter maps MonoIndustrial to
monoindustrial (blob 934c49977c8d5f64f4585a58c15d7ec941cff70c), and
directory LICENSE 08f1380f3a9bce3135253bc69f5861dec3dcae17 is added.
This is positive evidence of intended permissive upstream distribution,
not proof of original authority. Initial 2010-11-18 tri-license header
d9ac5845baf8b2e5a6715dcf79fb1c8e13980b1e names Fabian Jakobs; existing
historic_license_research verifies exact header addition, pre-split
CSS extraction (2012-05-11) and subsequent 2012-09-06 BSD wrapper.
No new claim of individual relicensing consent or original grant.

Four alpha values in plist survive with rounded alpha in earliest
and current CSS in corresponding roles:

| Source setting | Original | Ace CSS |
| --- | --- | --- |
| selection | #91999466 | rgba(145,153,148,0.40) |
| invisibles | #666C6880 | rgba(102,108,104,0.50) |
| lineHighlight | #0C0D0C40 | rgba(12,13,12,0.25) |
| invalid background | #990000AD | rgba(153,0,0,0.68) |

The two-color comment block #666C68 / #151C19 also survives. Other
retained values include #A39E64 keyword, #E98800 numeric, #A8B3AB
operator/function, #588E60 support function, #648BD2 language variable,
#C23B00 storage, #5778B6 support type, #A65EFF tag, #909993 attribute,
#C87500 support constant, #222C28 editor and #FFFFFF foreground.
Some roles change (e.g. original scoped string colors #C23800 / #1A0700
do not survive as current string rule; current uses embedded-code palette
#FFFFFF / #151C19). Not a full source-to-CSS replay.

Bounded unique RGB-prefix comparison: 29 plist, 21 current CSS including
rgb()/rgba() integer RGB triples, 17 common. CSS-only: #1d2521, #c5c9c9,
#555651, #665200. The earlier hex-only 14/17 figure is a different metric
and remains historical. This is a palette check, not a count of protected
expression. No claim independent creation; original rights remain open.

## Embedded PNG history

| Boundary | Revision | CSS Git blob | PNG occurrences |
| --- | --- | --- | ---: |
| 2012-05-11 split | 8a3e7b0f00e7cf7e0f10e693f0502a3da6920576 | 3eaf1cae368bb0a6a02f2eaeef0ba09f7a556dd3 | 0 |
| 2012-07-15 first indent | 4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9 | 8f9056bb4dfaa3a3cd1e7478c77aa6a5e13cf852 | 1 |
| 2013-05-28 normal replacement | 0c1a22b3db602536878724f2a66963192f248ec7 | 83e8bd7b3bba40d03f8e5c9a2299ca363eb48735 | 1 |
| 2022-08-09 active added | f1f6517a30d6819d1c8ca045744cdeb2925ccf0a | 6e1cdfc9e4423797ad4c424206d135552eeaeeca | 2 |
| 2023-03-02 active replacement | 7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a | 507facfd00bbcdfe11ae9021cff0bffd9906f2d8 | 2 |

Last CSS matches current Ace source exactly. Normal image equals 2013
payload; active equals 2023 payload also in Merbivore family. Existing
delivered image audit finds zero ICC in retained theme PNGs. No graphics
remediation needed. Attribution lineage does not establish independent
graphic rights clearance. Current vendor JS expected unchanged blob
e9c244fb0bcd5fe6bd157308cd96833a1f048d13.

## Disposition

Retain/elevated/review-open; no new component, license text, license
assignment or SBOM identity. NOTICE records Fabian Jakobs as Ace port
contributor, no original author claimed. Both third-party port licenses
are documentary only. Include in consolidated clarification: ask Ace
maintainers/Jakobs for original source/terms and acquisition history;
if needed ask Nagao and da Silva for original theme author/source,
not permission over material they do not own. No new outreach or
exclusions authorized. Automated native research pins exact input,
early ports, converter, directory terms, current and historical CSS,
alpha roles, bounded RGB and PNG transitions. Local full tests not
run; new CI and independent review pending. PR #36/#32 Draft/HOLD,
issues #9/#24/#33/#34/#35/#37 remain open.

## R5.6e.2f.1 — Historical wiki addendum

[Wiki evidence](ACE_TEXTMATE_WIKI_RESEARCH.md) names Rob Rix (rbrtrx)
in the heading but explicitly describes mirroring when the author's
solace.homeip.net host was down. Do not equate mirror publisher with
original author. Historical mirror http://yeahnah.org/files/monoindustrial.tmTheme;
author-host lead http://solace.homeip.net/. Both remain unrecovered,
no original grant found. Rix is now a priority source-history contact
before unrelated converter authors. No license/priority change.

## R5.9b.11 — Mono Industrial original authority and historical upstream lineage (2026-12-23)

[Reassessment](ACE_MONO_INDUSTRIAL_AUTHORITY_REASSESSMENT.md):
26 commits, 83 trees, 36 file witnesses (24 unique) and six absent
paths. Notepad++ November 2009 first addition and unchanged December
rename; earlier complete December 2009 Garside plist exact except
DOCTYPE to Ace. Independent 2010 converter replay produces the
entire 2,897-byte first JS carrier; 12 equal nonempty current CSS
blocks. GMate alpha-composite roles and RGB-only interpolation
confirmed; both port notices remain documentary only. Rob Rix is
a mirror/source-history lead, not established original author;
original host/mirror, original grant and downstream authority remain
open. No new outreach, runtime, license designation, NOTICE,
component, exclusion, priority or clearance.
