# R5.6e.2 — Historical TextMate input family assessment

Baseline 44e2a5890a16ae500b813c54eaa4230f9e0119c9; 2026-11-30. Full research depth retained, no legal
clearance. Twelve retained themes, all prior runtime bytes unchanged.
Results distinguish actual original files, collection mirrors, converter
inputs, manually authored CSS, and shipped assets. Nine proposed elevated
dispositions; three remain standard. All remain retained-review-open.
No author contact or removal approved/performed in this increment.

## License evidence and boundaries

Ace [cba64d86](https://github.com/ajaxorg/ace/commit/cba64d86be96864665b26e109603f021e1141e67)
(Fabian Jakobs, 2010-11-05) adds tool/tmthemes/LICENSE (blob
08f1380f3a9bce3135253bc69f5861dec3dcae17) with broad permission and
file-specific license/companion exceptions. Same blob in non-truncated
historical trees abd7a158583ae06fa95d14716977f119d8b89d15 (2011-03-07) and ab6aa3be5c59b2202a737f90b78c488b419a241d (2014-10-05);
only LICENSE found in tool/tmthemes by license/readme/notice/copying
filename search. TextMate [9af14674](https://github.com/textmate/themes.tmbundle/commit/9af146748ca3f0d3935985b6c731ccc7781831d9)
(Michael Sheets, 2011-11-12) is first README.mdown history entry at that
ref; repository permission matches Ace directory terms apart from scope
wording/whitespace, as already checked by historical_textmate(). No
individual companion found in inspected 2011 TextMate tree. Current
12 Ace inputs contain no literal copyright/license/permission declarations
in inspected text markers; XML DOCTYPE is not a license. The 2007
TextMate author-key commit c2fcd871773e33529fecd77fd484f8aa9b66fe8b explicitly describes attribution as a
best guess from SVN history. Corroborate with actual contributions and
author statements; do not treat metadata alone as proof.

This is strong positive evidence for the official-bundle contributions,
not blanket authority over third-party inputs. No separate license
identified for additional source material in this pass. Existing
ace-tmthemes-reference remains a scoped review reference, not a new
library designation or blanket grant. No claim that every possible
historical exception has been excluded.

## Exact payload and bounded palette comparison

Source 68d7fd1c0f5ac50cdb610bf06b86074eab3be652; build c9ea63c0a0a436fbb477c918d6736644f77cab9f. All twelve vendor JS files match exact
upstream minified build blob AND fetched file text. Static extraction
of first .exports JS string; all escapes in the matched literals are
backslash-n; decode newlines and compare to literal source template
contents, exact equality in all 12. No execution of vendor JS.
CSS/input color counts: regex six/eight hex digits (case-insensitive),
normalize observed spaces within plist color strings, compare first six
RGB digits, deduplicate. Alpha discarded; short HEX, named colors and
rgb() excluded. Counts are color-value comparison only, not a complete
conversion, token mapping, CSS cascade, or copyright assessment.
Image count is number of url() expressions. Do not equate palette
overlap with proof of ownership.

| Theme | CSS source blob | Shipped/build blob | CSS chars | Input RGB | CSS RGB | Shared | URL count |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| clouds | 498f2422eaeb6a8add5d1ac97b935de91afdd41d | c4a7e19ff6551c4d04627c18d9eb577165153794 | 2348 | 17 | 19 | 16 | 2 |
| clouds_midnight | 59a9ed6821c95b4d6d5b9b6cf5302c921a558cea | 3af88e87739f0d5dce9e37f9ee55d8052dba543d | 2594 | 20 | 17 | 16 | 2 |
| dawn | a691c26bbbee1020423deb5a4fff20db667003bc | e83014c95f148924f7cc3088791ccb2f36ed9224 | 2542 | 25 | 19 | 17 | 2 |
| idle_fingers | bb371fb12dcff94870d5704a830fb4ce65ba1511 | 314d8916d9cd55f1879b1928c947e29bac886067 | 2417 | 26 | 16 | 15 | 2 |
| iplastic | b34f955fadfcbb3bc4013b7bfc04f5204b0c8515 | 3acd29655a2e7fcede83d6e42c72e4747d63f171 | 6797 | 19 | 24 | 6 | 3 |
| katzenmilch | 83322ad4dcd62c621613096595473e29ccf27963 | 5571532dfa8168f9c092d920780c9af72dccda8f | 3728 | 56 | 12 | 10 | 2 |
| merbivore | 2dba7da1391627c4a55f654bd4906851ad2f6ad3 | 2878a4a8e798d32addd56df12488a2d7003fce1a | 2399 | 19 | 17 | 15 | 2 |
| merbivore_soft | 14acf11e779e9c90067206b5f2f6fb35d2b91345 | 3a48eedf06f512405000a86ec1d4ada6b7865438 | 2607 | 19 | 16 | 15 | 2 |
| mono_industrial | 507facfd00bbcdfe11ae9021cff0bffd9906f2d8 | e9c244fb0bcd5fe6bd157308cd96833a1f048d13 | 2974 | 29 | 17 | 14 | 2 |
| pastel_on_dark | a7eb58a309b2202cbc619a47e615c40bd7055897 | 553a2e6c4577798b2dbbd686f9809e4d1a35069c | 2824 | 47 | 19 | 18 | 2 |
| twilight | bf76dda502d36d459c63bc43989775f0c12c5062 | d94e0cf40749e922aa008538266a475f439a78ec | 2664 | 37 | 17 | 15 | 2 |
| vibrant_ink | 87b296cb71029cb8ec6a134d2ad14fb76e0c8b96 | 0930e2718f1e2f7025b7d70bf4907582058e68df | 2367 | 24 | 16 | 14 | 2 |

## Per-theme source research

### Clouds and Clouds Midnight

Author [Fred LeBlanc repository](https://github.com/fredleblanc/clouds/tree/5483d693b4501a8ea637ed3076d758905ba13ecb)
README explicitly credits himself; author snapshot 2011-12-13 (after
Ace import) has exact inputs:
- [Clouds](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/Themes/Clouds.tmTheme)
  821476be783ba004772b44d5de72b66ae0b62efc.
- [Clouds Midnight](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/Themes/Clouds%20Midnight.tmTheme)
  1859deba9fb48277dd2527d32db121591cc33a72.
The same blobs existed in filmgirl/TextMate-Themes July 2010 collection
before Ace (see exact [tree](https://github.com/filmgirl/TextMate-Themes/tree/5f55dce00d448310305538795424ad352258ef47)),
and first recovered Ace input at cba64d86be96864665b26e109603f021e1141e67. Current inputs unchanged.
Clouds path history at author repo begins 813edfdc, 2011-12-13 update
for TextMate 2; no earlier author-hosted Git snapshot established. No
explicit license in inspected author tree/README or collection.
Old project-site link inaccessible in web lookup. Both Ace CSS had
historical tri-license header and exact 2012 CSS extraction in R5.2.
Current themes share all 33 normalized selectors, six equal blocks;
16/19 and 16/17 current RGB values match input. Author relationship
strong; grant scope open. Elevated pair, one focused clarification
candidate, not a finding of infringement.

### Dawn

David Powers added Dawn 2006-08-05
[2051f9e0](https://github.com/textmate/themes.tmbundle/commit/2051f9e0de00ba461cd6f64cac770bc6eb86f9ad).
Path history through 2008-02-28 includes repeated changes by Powers,
Allan Odgaard typo correction and Ciaran Walsh author metadata.
Exact official [2008 input](https://github.com/textmate/themes.tmbundle/blob/2746dd84db7e3ba0d6a40000c42278854cb73460/Themes/Dawn.tmTheme)
blob 12cff9b6e2e9d6e1255678e7af2a685116c5ac32 at first Ace import
242cfb76 (2010-10-25) and today. 17/19 CSS colors match. Prior
tri-licensed inline source and exact split are separate Ace evidence.
Positive official bundle lineage; standard independent review of
license timing/scope.

### idleFingers

Damien Timewell initial [094d026f](https://github.com/idlefingers/idlefingers_textmate_theme/commit/094d026fccf9639991ee3f04084da0710852c2f9)
2008-06-21 and 2008-07-17 2cb6e798: UUID
95BEF169-A2E5-4041-A84A-AAFC1DD61558, different blobs from Ace,
all 26 RGB prefixes shared with 2010 Ace. Later author snapshot
a059734d (2011-10-04) has 27 colors, 23 shared with current 26-color
Ace input. July 2010 collection exact 51666df3fc100fd15ed9156ee4224bcff5c31958,
Ace changed 0a28309d (2011-02-18 user styles). Author README installation
only; initial tree no separate license found. 15/16 current CSS colors
match. Original rights/precise intermediate source elevated; no grant
inferred from author licenses for unrelated projects.

### iPlastic

Author Jeroen van der Ham confirms original authorship and inspiration
from SEE/Vim/others in [2005 TextMate mailing list](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/NO4Y5GRCOOQGO2YC2PGPPFHWRF5WFJDE/).
Official 2007 input blob 7253df6a7516986b50acb280acb6d8d2959d8b7b
equals 2010 Ace and current input. Current converter has no iPlastic
mapping. Actual runtime came from [PR #2421](https://github.com/ajaxorg/ace/pull/2421):
2015-03-27 22f802a9 (mortalis13) new Sublime CSS; c458f96d edits;
2015-04-15 fb5f272f rename iPlastic; merge a555a532 2015-04-18.
Author [states copied styles from own modified Sublime theme](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91218253)
and [identifies iPlastic derivative](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91328248);
maintainer [requests CLA](https://github.com/ajaxorg/ace/pull/2421#issuecomment-91189482),
then confirms merge, no executed CLA evidence in thread. Initial
wrapper BSD. Intermediate exact personal Sublime input unknown. CSS 6/24
RGB values shared with current official TextMate input in the historical bounded comparison.
R5.6e.2b.3 (2026-12-06): [public contributor reply and Colorsublime/graphics replay](ACE_IPLASTIC_ICC_RESEARCH.md#r56e2b3--author-clarification-and-historical-colorsublime-lineage-2026-12-06)
now corroborate likely catalog source and own use/include consent, not
original grant, full BSD confirmation or independent graphics creation.
The exact first fold/indent PNGs already appear in parent editor/Monokai
CSS; final normal indent remains a separate origin question and active
indent was added in 2022. See that report for duplicate-preserving CSS
multiset comparison, distinct from the older selector-map counts below.

Simple CSS block comparison: remove template/comments, expand selector
lists, normalize first theme-class prefix, trim whitespace around
colon/semicolon/comma, preserve declaration order and case; last
occurrence wins. Not a semantic CSS parser. Original Sublime 40
selectors vs renamed 40, all shared/37 equal; renamed vs current
41: 40 shared/40 equal. Initial Sublime vs pre-import Monokai at
a2e05ac4: 38 shared/4 equal; six common literal six-digit colors
(#555651, #49483E, #F8F8F0, #F92672, #AE81FF, #F8F8F2). Initial
vs TextMate/Chrome/Tomorrow Night Bright: 29/28/35 shared, zero equal.
Monokai 100-character base64 indent-guide exactly present in initial
Sublime but replaced by rename and absent now. Current has original
148-character fold-widget, 3732-character indent-guide added before
rename, 196-character active indent-guide; origin of initial fold
widget and replacement indent-guide remains open. No surviving Monokai
image established; no new license mapping on colors alone. Elevated
separate manual-port review.

### Katzenmilch

Exact [author file](https://github.com/eibbors/Bubububububad/blob/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75/Katzenmilch.tmTheme)
3878ffe9c3b7911bc27d6cca60e24661bc496b03. Original path addition
[9eaa8a24](https://github.com/eibbors/Bubububububad/commit/9eaa8a2459c8a90658f9640193b7a22d936b862a)
2012-09-29 Eibbor Srednuas; README at 20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75 calls Katzen-Milch
a light-background modification of Bubububububad, whose palette was
inspired by Text Ex Machina, Coal Graal and Monokai. No license file
in inspected initial/current author trees, no express grant in README.
Ace CSS first 4d887704 (2013-10-30 converter fix/new themes), input
added 2014-10-05 ab6aa3be5c59b2202a737f90b78c488b419a241d. Current input exact author blob, 10/12 CSS
colors present; cannot assume author grant or all inspiration is copied
expression. Elevated; assess source rights and actual retained
predecessor material before outreach/exclusion decision.

### Merbivore / Merbivore Soft

Exact pre-import third-party collection copies in July 2010:
[Merbivore](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Merbivore.tmTheme)
ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96;
[Merbivore Soft](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Merbivore%20Soft.tmTheme)
0a4c97cea018e77e834e22c4e749cb9126274038. Same as 2011 Ace snapshot
abd7a158583ae06fa95d14716977f119d8b89d15 (move themes); both updated 9ef05262 2011-12-13. Current
input blobs 41afeb81f5d65e901ce3bfab8819e6e2649daa12 and
60c4cc94d138e03dbdd26fe4efc78ef5da00e287. UUIDs
2ABC646D-06F3-48A5-94E9-18EF34474C97 and
B3517E4B-5243-46CF-AB04-9AE7B41DE3F2. No author field. Collection
README empty in July 2010, current describes gathered themes, no
individual permission. Repository search finds similarly named
Merb blog/framework projects, not identified original theme files.
Do not infer original author or license from name or ports. Current
CSS shares 33 selectors, 7 equal declarations, palettes largely
different; 15/17 and 15/16 RGB values match respective inputs.
Elevated pair; original author/grant unresolved.

### Mono Industrial

July 2010 collection
[monoindustrial.tmTheme](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/monoindustrial.tmTheme)
3596802a4ad5740fa2fd608ceddad35fba9d46f4 vs Ace unchanged input
81f8eb701c1989e4e7257c3717a3deb05e5b6171 (2010-11-05):
same UUID EEA328BA-54E5-49DC-81F3-1F25BF8AF163 and all 29 RGB
prefixes, not byte-identical. Earlier Notepad++ port copyright Fabio
Zendhi Nagao 2008/MIT credits unnamed original author, not original
grant ([port source](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/master/PowerEditor/installer/themes/Mono%20Industrial.xml),
mutable reference used as lead only). No author field or exact author
source found. 14/17 current CSS colors match. Elevated.

### Pastels on Dark

Historical official TextMate input
[2007](https://github.com/textmate/themes.tmbundle/blob/c2fcd871773e33529fecd77fd484f8aa9b66fe8b/Themes/Pastels%20on%20Dark.tmTheme)
e3928606e60f437527a03eb5f96fda92cde95bf4 equals initial Ace
2010-11-05. History through 2005-11-10 rename
1ee069927f0ff7d6aea2254c13900debe4b073ce; author metadata Mats
Persson, corroborated by his [2006-05-16 mailing list message](https://lists.macromates.com/hyperkitty/list/textmate%40lists.macromates.com/thread/6GKJDEZ7FM3G2DFIH5ZMW2QYQW23XOIP/?sort=date)
permitting Soryu to add his theme to web CodeStyler, announced as
planned BSD release. Scoped consent for that project, not general
BSD or proof of Ace rights. Ace changed input 9ef05262 2011-12-13;
18/19 current CSS colors match. Standard independent review.

### Twilight

Michael Sheets historical [2005-09-18 rename](https://github.com/textmate/themes.tmbundle/commit/8e6e1a37dc3da566cf17e18a12b4b2925efb4cbb),
subsequent contributions Sheets, Powers, Ballard; metadata corroborated
by actual history. Official 2007 input a83f7ecbbe46792e321a1c823fb56d159bade152
equals first Ace 242cfb76; f5a5e705 2011-09-06 highlights function names.
Current 15/17 CSS colors match. Pastels/Twilight current CSS share
29 selectors/13 equal; not proof of direction or extra grant.
Standard independent review.

### Vibrant Ink

Historical attribution to Justin Palmer from downstream
[Vim port](https://www.vim.org/scripts/script.php?script_id=1794)
and [Notepad++ port](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/master/PowerEditor/installer/themes/Vibrant%20Ink.xml),
which cite original 2006 publication. Different downstream terms
are not evidence of original grant. Original author file/terms not
established. [2009 mirror](https://github.com/pluton1/vibrant-ink-textmate/blob/0ef01203b304de02afdc610d16a8d3c964aa5965/VibrantInk.tmTheme)
blob 1bc1b5fcd817144dcbf2b3e467101585d31db2d8, same UUID
4B7A9AA6-C472-4460-BA48-199E2624956B and 23/24 RGB values as
2011 Ace input 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1.
July 2010 collection
[Vibrant Ink](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Vibrant%20Ink.tmTheme)
c81a56f3f3aff7040bfbdbc6822c8df10e5a05bb, same UUID and 24/24 RGB,
different bytes; 22/24 vs current input. Ace changed 9ef05262
2011-12-13. 14/16 current CSS colors present in input. Elevated,
author grant and exact immediate source open.

## Evidence pins and scope

42 new immutable documentary evidence records in existing
ace-theme-snippet-attribution review component. Encoded-space URLs
remain documentary only; no expansion of immutable_raw_url allowlist.
The existing automated historical input references remain unchanged.
All current CSS/build identities and author references above were
retrieved or observed in exact non-truncated trees; post-write marker
validation and full CI remain separate.
- [ajaxorg/ace / src/theme/clouds-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/clouds-css.js) — `498f2422eaeb6a8add5d1ac97b935de91afdd41d`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-clouds.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-clouds.js) — `c4a7e19ff6551c4d04627c18d9eb577165153794`, marker `ace/theme/clouds`
- [ajaxorg/ace / src/theme/clouds_midnight-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/clouds_midnight-css.js) — `59a9ed6821c95b4d6d5b9b6cf5302c921a558cea`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-clouds_midnight.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-clouds_midnight.js) — `3af88e87739f0d5dce9e37f9ee55d8052dba543d`, marker `ace/theme/clouds_midnight`
- [ajaxorg/ace / src/theme/dawn-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/dawn-css.js) — `a691c26bbbee1020423deb5a4fff20db667003bc`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-dawn.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-dawn.js) — `e83014c95f148924f7cc3088791ccb2f36ed9224`, marker `ace/theme/dawn`
- [ajaxorg/ace / src/theme/idle_fingers-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/idle_fingers-css.js) — `bb371fb12dcff94870d5704a830fb4ce65ba1511`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-idle_fingers.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-idle_fingers.js) — `314d8916d9cd55f1879b1928c947e29bac886067`, marker `ace/theme/idle_fingers`
- [ajaxorg/ace / src/theme/iplastic-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/iplastic-css.js) — `b34f955fadfcbb3bc4013b7bfc04f5204b0c8515`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-iplastic.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-iplastic.js) — `3acd29655a2e7fcede83d6e42c72e4747d63f171`, marker `ace/theme/iplastic`
- [ajaxorg/ace / src/theme/katzenmilch-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/katzenmilch-css.js) — `83322ad4dcd62c621613096595473e29ccf27963`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-katzenmilch.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-katzenmilch.js) — `5571532dfa8168f9c092d920780c9af72dccda8f`, marker `ace/theme/katzenmilch`
- [ajaxorg/ace / src/theme/merbivore-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/merbivore-css.js) — `2dba7da1391627c4a55f654bd4906851ad2f6ad3`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-merbivore.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-merbivore.js) — `2878a4a8e798d32addd56df12488a2d7003fce1a`, marker `ace/theme/merbivore`
- [ajaxorg/ace / src/theme/merbivore_soft-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/merbivore_soft-css.js) — `14acf11e779e9c90067206b5f2f6fb35d2b91345`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-merbivore_soft.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-merbivore_soft.js) — `3a48eedf06f512405000a86ec1d4ada6b7865438`, marker `ace/theme/merbivore_soft`
- [ajaxorg/ace / src/theme/mono_industrial-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/mono_industrial-css.js) — `507facfd00bbcdfe11ae9021cff0bffd9906f2d8`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-mono_industrial.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-mono_industrial.js) — `e9c244fb0bcd5fe6bd157308cd96833a1f048d13`, marker `ace/theme/mono_industrial`
- [ajaxorg/ace / src/theme/pastel_on_dark-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/pastel_on_dark-css.js) — `a7eb58a309b2202cbc619a47e615c40bd7055897`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-pastel_on_dark.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-pastel_on_dark.js) — `553a2e6c4577798b2dbbd686f9809e4d1a35069c`, marker `ace/theme/pastel_on_dark`
- [ajaxorg/ace / src/theme/twilight-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/twilight-css.js) — `bf76dda502d36d459c63bc43989775f0c12c5062`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-twilight.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-twilight.js) — `d94e0cf40749e922aa008538266a475f439a78ec`, marker `ace/theme/twilight`
- [ajaxorg/ace / src/theme/vibrant_ink-css.js ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/vibrant_ink-css.js) — `87b296cb71029cb8ec6a134d2ad14fb76e0c8b96`, marker `module.exports`
- [ajaxorg/ace-builds / src-min-noconflict/theme-vibrant_ink.js ](https://github.com/ajaxorg/ace-builds/blob/c9ea63c0a0a436fbb477c918d6736644f77cab9f/src-min-noconflict/theme-vibrant_ink.js) — `0930e2718f1e2f7025b7d70bf4907582058e68df`, marker `ace/theme/vibrant_ink`
- [fredleblanc/clouds / README.markdown ](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/README.markdown) — `3258e669c36883186c18b2ccdf47796d2514dfec`, marker `created by Fred LeBlanc`
- [fredleblanc/clouds / Themes/Clouds.tmTheme ](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/Themes/Clouds.tmTheme) — `821476be783ba004772b44d5de72b66ae0b62efc`, marker `47536290-6FC1-4B09-A08F-B219909E1A69`
- [idlefingers/idlefingers_textmate_theme / idleFingers.tmTheme ](https://github.com/idlefingers/idlefingers_textmate_theme/blob/094d026fccf9639991ee3f04084da0710852c2f9/idleFingers.tmTheme) — `6f1797caac6c3680fe14839d127a627c821be067`, marker `95BEF169-A2E5-4041-A84A-AAFC1DD61558`
- [idlefingers/idlefingers_textmate_theme / idleFingers.tmTheme ](https://github.com/idlefingers/idlefingers_textmate_theme/blob/2cb6e798486acd547ab08103bb8bee20c95b1cd3/idleFingers.tmTheme) — `0c517a203ecf65153c8f9bf49e536956eb9ace4d`, marker `95BEF169-A2E5-4041-A84A-AAFC1DD61558`
- [idlefingers/idlefingers_textmate_theme / README ](https://github.com/idlefingers/idlefingers_textmate_theme/blob/a059734d666c9aa8a5e4c9da6967fabb0762a20b/README) — `861a840d6ac24b391e53a3a1c544162670e0391b`, marker `Theme for Textmate`
- [eibbors/Bubububububad / Katzenmilch.tmTheme ](https://github.com/eibbors/Bubububububad/blob/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75/Katzenmilch.tmTheme) — `3878ffe9c3b7911bc27d6cca60e24661bc496b03`, marker `Katzen-Milch`
- [eibbors/Bubububububad / README.md ](https://github.com/eibbors/Bubububububad/blob/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75/README.md) — `859fd09f1358b7a9e90b8e6c8dc1aef04a2709f0`, marker `Text Ex Machina`
- [filmgirl/TextMate-Themes / Clouds.tmTheme ](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Clouds.tmTheme) — `821476be783ba004772b44d5de72b66ae0b62efc`, marker `47536290-6FC1-4B09-A08F-B219909E1A69`
- [filmgirl/TextMate-Themes / Merbivore.tmTheme ](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Merbivore.tmTheme) — `ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96`, marker `2ABC646D-06F3-48A5-94E9-18EF34474C97`
- [filmgirl/TextMate-Themes / idleFingers.tmTheme ](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/idleFingers.tmTheme) — `51666df3fc100fd15ed9156ee4224bcff5c31958`, marker `95BEF169-A2E5-4041-A84A-AAFC1DD61558`
- [filmgirl/TextMate-Themes / monoindustrial.tmTheme ](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/monoindustrial.tmTheme) — `3596802a4ad5740fa2fd608ceddad35fba9d46f4`, marker `EEA328BA-54E5-49DC-81F3-1F25BF8AF163`
- [pluton1/vibrant-ink-textmate / VibrantInk.tmTheme ](https://github.com/pluton1/vibrant-ink-textmate/blob/0ef01203b304de02afdc610d16a8d3c964aa5965/VibrantInk.tmTheme) — `1bc1b5fcd817144dcbf2b3e467101585d31db2d8`, marker `4B7A9AA6-C472-4460-BA48-199E2624956B`
- [textmate/themes.tmbundle / Themes/Dawn.tmTheme ](https://github.com/textmate/themes.tmbundle/blob/2746dd84db7e3ba0d6a40000c42278854cb73460/Themes/Dawn.tmTheme) — `12cff9b6e2e9d6e1255678e7af2a685116c5ac32`, marker `David Powers`
- [textmate/themes.tmbundle / Themes/Twilight.tmTheme ](https://github.com/textmate/themes.tmbundle/blob/c2fcd871773e33529fecd77fd484f8aa9b66fe8b/Themes/Twilight.tmTheme) — `a83f7ecbbe46792e321a1c823fb56d159bade152`, marker `Michael Sheets`
- [textmate/themes.tmbundle / Themes/iPlastic.tmTheme ](https://github.com/textmate/themes.tmbundle/blob/c2fcd871773e33529fecd77fd484f8aa9b66fe8b/Themes/iPlastic.tmTheme) — `7253df6a7516986b50acb280acb6d8d2959d8b7b`, marker `Jeroen van der Ham`
- [ajaxorg/ace / lib/ace/theme/sublime.css ](https://github.com/ajaxorg/ace/blob/22f802a9ffe3acd91ffde1d235576c4de77134f8/lib/ace/theme/sublime.css) — `1999abf27a86791e29955ab964d855853bbdd9b2`, marker `.ace-sublime`
- [ajaxorg/ace / lib/ace/theme/iplastic.css ](https://github.com/ajaxorg/ace/blob/fb5f272f815d4ea44eb0e1279cf858137624f37a/lib/ace/theme/iplastic.css) — `b07dc8f926c47006c1e8d16eb11493170f3dcdff`, marker `.ace-iplastic`
- [ajaxorg/ace / lib/ace/theme/monokai.css ](https://github.com/ajaxorg/ace/blob/a2e05ac438e9021d0858f3dffb51fbc2b719d812/lib/ace/theme/monokai.css) — `a3a063dfdc728ea66c50ee5838a78f841ac783ca`, marker `.ace-monokai`

## Outcome and next work

Nine proposed elevated review priorities, not removals, not legal
findings; Dawn, Pastels on Dark, Twilight remain standard. Review-only
mapping of all twelve locations; no new library/license ID, notice file,
PURL, version, runtime, manifest or vendor change. Follow-up focused on
original author grants and predecessor material for the elevated group;
maintainer approval required before additional outreach or exclusion.
CI baseline all three workflows SUCCESS 46450818281, 46450817343,
46450817306. No local suite, published wheel/sdist/image inspection or
new independent review. PR #36/#32 Draft/HOLD; existing issue gates open.

## R5.6e.2a — Follow-up on Clouds and idleFingers

[Detailed research](ACE_CLOUDS_IDLEFINGERS_RESEARCH.md) supersedes the earlier lack of author permission evidence for Clouds: issue #2 records contextual consent for an Atom port, with suggested credit/link; no general grant or explicit Midnight scope. idleFingers July 2008 author input is identical to first Ace except XML DOCTYPE; current input adds only collab.user1. Reproducible checks added; all three retained/elevated. No new contact.

## R5.6e.2c — Katzenmilch

[Detailed research](ACE_KATZENMILCH_RESEARCH.md): exact author/2014 Ace/current input; all 27 Bubububububad and all 23 Coal Graal scope identifiers and names retain relative order, but only the invalid settings dictionary matches fully. The invalid palette pair and selection RGB survive in Ace CSS. Text Ex Machina and two historical Monokai witnesses have no identical complete settings dictionary. Two indent guide PNGs added separately by Ace in 2022. Original author and predecessor grants remain open; retained/elevated, no new outreach or exclusion.

## R5.6e.2d — Merbivore family

[Detailed research](ACE_MERBIVORE_RESEARCH.md): both themes existed by March 2009 (GMate generated ports); Schwartz added both Ace implementations on 2011-03-02 and exact original plist on 2011-03-03. Historic tri-license and exact 2012 CSS extraction; later BSD wrapper. Strong ordered scope and retained-value relation to Ryan Bates original 2008 MIT Railscasts; preserve exact MIT text as review-only reference, not a library or new license assignment. Both retained/elevated; original author/grants, individual relicensing scope and independent review remain open.

## R5.6e.2e — Mono Industrial

[Detailed research](ACE_MONO_INDUSTRIAL_RESEARCH.md): exact July 2010 collection and unchanged Ace input except one DOCTYPE identifier, 34 settings. Earliest dated witness GMate 2009-03-31; Notepad++ 2009 release preserves Nagao's 2008 MIT port header, not original grant. Fabian Jakobs Ace port 2010-10-25; four alpha roles survive, 17/21 RGB prefixes including RGB/RGBA triples, PNG history traced. Retain/elevated/review-open; original author and grant not established.

## R5.6e.2f — Vibrant Ink

[Detailed research](ACE_VIBRANT_INK_RESEARCH.md): original Justin Palmer attribution corroborated; 2006 Dupont consent pertains to JS syntax addon, not theme rights. Exact 2009 mirror except selection and 2010 collection except DOCTYPE; 34/37 original settings remain equal, Schwartz 2011 Ace port, exact CSS split and historical PNG transitions. Original publication bytes/terms and individual relicensing consent remain open; retained/elevated, no new outreach or port license assignment.

## R5.6e.2f.1 — Historical TextMate Wiki

[Documentary addendum](ACE_TEXTMATE_WIKI_RESEARCH.md) from maintainer-supplied
2011-11-14 MHTML: Merbivore pair attributed to Mig, strongly corroborated
as Matthew Swasey by public 2008–2009 history; earlier Railscasts clone
strengthens source-family evidence. Rob Rix is Mono Industrial mirror
publisher, original author-host lead recovered. Text Ex Machina credited
to Matthew Ratzloff; additional Dawn, Slate, Monokai, Clouds, idleFingers,
Tomorrow and Coal Graal links/attributions recorded. No blanket license
in supplied page; original downloads unrecovered. Earlier unknown-author
findings updated without changing license dispositions.

## R5.6e.2f.2 — Historical author archives

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md): Monokai
author download (22 settings) exactly matches LF-normalized 2009
mirror; CC BY-NC-SA 1.0 NL site footer is a priority unresolved
license-scope gate. Mig repository metadata documents 2008
Merbivore development and 2009 author post explicitly credits old
wiki colors. Slate 35-row raw source comparison and Text Ex Machina
exact historical ZIP input strengthen Cobalt/Katzenmilch research.
All dispositions remain open; no new outreach or runtime changes.

### Dawn supplied historical source addendum (R5.6e.2f.2)

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) pins
supplied Dawn raw blob 5c9d0c5955c77c003466576ec9bb8ea46c0e61b8.
Exact one string-scope substitution reconstructs official August 13
2006 blob 6f84d88977e02432b69696db17227c6638125053. Current Ace
input retains 29/31 complete settings. No explicit grant in raw
file; standard review-open unchanged, Twilight and license scope
remain for R5.6e.2g.

### Contemporary cosmix witness (R5.6e.2f.2)

[Author archive addendum](ACE_AUTHOR_ARCHIVE_RESEARCH.md): December
2006 article directly links original Vibrant Ink ZIP and Monokai
author article, describes Twilight as distributed with TextMate,
and preserves contemporaneous theme screenshots. Original Vibrant
Ink ZIP not retrieved; bundled distribution and rendered pixels
are not license clearance or exact source identity. Merb December
2007 homepage screenshot does not establish old Wiki token palette.

### Recovered Vibrant Ink archive (R5.6e.2f.2)

[Detailed research](ACE_VIBRANT_INK_RESEARCH.md): original-download
ZIP supplied by maintainer, clean CRC, exact 9942-byte theme blob
67d774a6bf8369d6810a2fcdd7543568e5a5f0f1 equals first Ace import.
No express grant in theme or two bundled syntax plists. Distinguish
theme from separate JS addon permission; retain/elevated/review-open.
Source provenance is not rights clearance.

## R5.6e.2g — Official TextMate theme family

[Detailed research](ACE_OFFICIAL_TEXTMATE_THEMES_RESEARCH.md):
first Twilight and Pastels .plist history recovered to 2005; direct
Sheets/Persson/Powers contributions, 2006 open SVN policy witness
and scoped Persson CodeStyler consent. Dawn reversal attribution
corroborated with 19 common scope occurrences and substantial
settings changes; Pastel Ace initial CSS shares 35 selectors/24
equal blocks with immediate predecessor Twilight, four global
settings later adopted in plist. Duplicate-preserving comparator
keeps both Pastels attribute rows and Twilight unscoped separator.
Exact input and PNG pins, no new license identity. All three standard
retained-review-open; independent consolidated review before outreach.

## R5.6e.3 — Consolidated next actions

[Consolidated assessment](ACE_THEME_CONSOLIDATED_ASSESSMENT.md) preserves
all current dispositions and priorities; grouped author candidates and
conditional common official-bundle clarification replace redundant
individual inquiries. Seven standard CSS checks remain before R5.6f.
No outreach authorized or sent.


## R5.9b.10 — Katzenmilch original contribution authority and historical upstream lineage (2026-12-22)

[Reassessment](ACE_KATZENMILCH_AUTHORITY_REASSESSMENT.md): seven Eibbor
and six Coal Graal source-history commits verified. Material correction:
GPLv3 gpl.txt was co-added with original Coal Graal, retained in five
trees; applicability/version and derivative scope require review.
Ten bounded Coal Graal RGB role/field relations via Bubububububad,
four survive in five historical/current CSS declarations (including
nonoperative keyword and invalid backgrounds). Public merged Ace
PRs #1702/#2175 identified; JS wrapper exact, candidate CSS not exact
(9 equal blocks, 26 only after explicitly counterfactual property
normalization). Later guide contribution #4895 separate. Original
grant, scope, execution of contributor CLA and downstream authority
remain open. Existing requests unanswered; conditional Dejean
question refined, not sent. No new runtime, NOTICE, component,
license designation, exclusion, priority or clearance.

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


## R5.9b.12 — Vibrant Ink original authority and historical downstream licensing scope (2026-12-23)

[Reassessment](ACE_VIBRANT_INK_AUTHORITY_REASSESSMENT.md): 40 exact
commit objects, four separately pinned Vim API roots, 146 exact
trees, 85 file witnesses (53 unique) and 15 path absences. Exact
private ZIP CRC and three member hashes rechecked; theme equals
initial Ace input. March 1 SourceKit predecessor and March 2 Ace
three Schwartz carriers identical. Public PR #172 contemporaneously
records unresolved original permission, relevant also to
Merbivore/Soft and linked Chaos. December CSS replay exact (2,016
bytes, 27 nonempty blocks); March first carrier not a pure
conversion, ten equal nonempty current CSS blocks. Historical
contributor header and BSD wrapper changes do not establish later
individual authority. Existing Palmer scoped MIT unchanged;
Schwartz port/relicensing, later graphics/contributions, historical
HTTP provenance and independent review remain open. No new
outreach, runtime, license designation, NOTICE, component,
exclusion, priority or clearance.

## R5.9b.14 — iPlastic original contribution authority and historical Colorsublime licensing boundary (2026-12-23)

[Reassessment](ACE_IPLASTIC_AUTHORITY_REASSESSMENT.md): 35 Git
commits, 80 trees, 71 file witnesses (34 unique), 25 absences.
April original Simple Theme, May exact rename, July root
permission addition with unchanged iPlastic and exact copy to
Themes; August/September original author contributions under the
published permission and 2011 official author edit. Three exact
SVN/subtree correspondences; September attribute role persists.
Colorsublime initial Apache root predates iPlastic, first theme
under advertising-condition text, November 2015 MIT transition is
not original-holder authority. Three 2015 Ace port commits, 41
equal retained CSS blocks and exact existing ICC-only overlay.
Original third-party scope, precise personal input, downstream
catalog authority, express terms/CLA and shared/retained graphics
remain open. Retained/elevated/retained-review-open; no outreach,
license designation, NOTICE, component, runtime, exclusion,
priority or clearance change.
