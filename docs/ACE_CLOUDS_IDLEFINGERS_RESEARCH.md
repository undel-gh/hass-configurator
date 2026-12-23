# R5.6e.2a — Clouds and idleFingers historical publication and licensing research

Baseline 67f6a282d93ed8b9d5a4d9bf2669567e8f62947b; 2026-11-30. All three baseline workflows SUCCESS
(46454090110, 46454090143, 46454089992). Independent archive inspection
not performed. Full-depth research, no new author contact, exclusion,
license clearance, or merge authorization.

## 1. Clouds / Clouds Midnight — source and direct author statement

The author [repository](https://github.com/fredleblanc/clouds/tree/5483d693b4501a8ea637ed3076d758905ba13ecb)
README credits Fred LeBlanc, links historical fredhq.com/projects/clouds.
The author snapshot (2011-12-13) postdates Ace import, but both inputs
are byte-identical across four independently retrieved locations:

| Theme | Author 2011, collection July 2010, Ace initial input 2010-11-05, current Ace |
| --- | --- |
| Clouds | 821476be783ba004772b44d5de72b66ae0b62efc |
| Clouds Midnight | 1859deba9fb48277dd2527d32db121591cc33a72 |

Author: [Clouds](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/Themes/Clouds.tmTheme),
[Midnight](https://github.com/fredleblanc/clouds/blob/5483d693b4501a8ea637ed3076d758905ba13ecb/Themes/Clouds%20Midnight.tmTheme).
Collection: [2010 tree](https://github.com/filmgirl/TextMate-Themes/tree/5f55dce00d448310305538795424ad352258ef47).
Ace input: [2010 tree](https://github.com/ajaxorg/ace/tree/cba64d86be96864665b26e109603f021e1141e67/tool/tmthemes).
These relations are now checked using raw bytes and pinned Git identities
in clouds_idlefingers_research(); no assumption about direction of copying.

### Direct author response, previously unrecorded

GitHub [fredleblanc/Clouds issue #2, License?](https://github.com/fredleblanc/Clouds/issues/2),
created 2014-09-17, closed 2014-09-18, asks whether a converted Atom
theme can be uploaded and what its license is. Author account
fredleblanc (ID 649331) [response](https://github.com/fredleblanc/Clouds/issues/2#issuecomment-56065634)
says no official license known, treats the theme as colors, and suggests
credit "Clouds by Fred LeBlanc" with a link to his repository as sufficient.
The requester [reports publication](https://github.com/fredleblanc/Clouds/issues/2#issuecomment-56084742).
Direct positive contextual consent for that adaptation/publication, not
an express MIT/BSD grant, not a general relicensing of original material,
not proof of permission at 2010 import. Midnight is not expressly named
in the exchange. No assumption that all theme expression is unprotectable.

Actual Atom port [Rob-ot/Clouds](https://github.com/Rob-ot/Clouds/tree/0a04b03e47bf552cdc005809a33f420ab906d5c1)
2014-09-18: first commit cd02cb1f, latest observed release commit
0a04b03e. README gives requested credit and source link;
package.json version 1.0.5 declares MIT, no separate LICENSE in the
non-truncated tree. LESS token rules and variables retain original
colors (e.g. #AF956F keyword, #5D90CD string, #BDD5FC selection).
MIT is downstream metadata, not a blanket grant by Fred or a component
used by Ace. No new MIT component or notice file added. Add conservative
author credit/link for both Clouds variants to NOTICE, independently
of unresolved scope. Do not equate suggested attribution with a formal
license condition applying to all distributions.

Other public sources: Phoenix theme README at
https://github.com/ozws/phoenix-theme/blob/3c5d21c7de158271afe817e57c9509f4da86382d/README.md
credits historical Clouds Midnight URL, license section refers to Soda
UI theme; no direct original grant. Atom port brianmcallister snapshot
21ae4b133c9f19cbe9629ba0cfc94092bcce4fa0 has a template MIT license
with placeholder copyright, not original grant. No inference from these.

## 2. idleFingers — exact input evolution

Author Damien Timewell [initial commit](https://github.com/idlefingers/idlefingers_textmate_theme/commit/094d026fccf9639991ee3f04084da0710852c2f9)
2008-06-21 adds 31 settings. [2008-07-17](https://github.com/idlefingers/idlefingers_textmate_theme/commit/2cb6e798486acd547ab08103bb8bee20c95b1cd3)
"Apache VHost Constants" changes only the single XML string for
constant scope from constant to constant, support.constant. Exact raw
replacement verified. The 2010 Ace input differs from this July file
only by "-//Apple Computer//DTD" -> "-//Apple//DTD" in XML DOCTYPE.
All parsed values, settings/order, name and UUID unchanged; exact
raw replacement verified. July 2010 collection is byte-identical to
first Ace input. Current input preserves all 31 entries in order and
appends User1 / collab.user1 (#FFF980 background, #323232 foreground);
no other parsed change. These relations now have a fail-closed
research function and synthetic negative regression tests.

| Snapshot | Blob | Settings |
| --- | --- | ---: |
| 2008-06-21 original | 6f1797caac6c3680fe14839d127a627c821be067 | 31 |
| 2008-07-17 author | 0c517a203ecf65153c8f9bf49e536956eb9ace4d | 31 |
| July 2010 collection and first Ace | 51666df3fc100fd15ed9156ee4224bcff5c31958 | 31 |
| Current Ace | d86a0edd29a73726bb317cc86b57120133642067 | 32 |

The later author snapshot a059734d (2011-10-04) has 31 settings
but different colors. TextMate organization [bundle commit](https://github.com/textmate/idlefingers_textmate_theme/commit/02edd997da292fa6996e341738d311e16474b210)
by Michael Sheets (2011-10-04) moves the exact later author blob
4ba25aec746e5098a7dd2777aaf3e633f813662a into Themes and adds info.plist
crediting Damien Timewell. 2012-09-11 semanticClass change
165408ef68fc4340dab594f6f6124ddd4c12e916 changes top-level metadata;
all 31 later-author settings retained. This is a separate repository,
not the themes.tmbundle repository; its inspected tree has README
installation instructions but no separate license. Do not transfer the
latter repository's permission to the separate idleFingers bundle.

Earlier independent ports corroborate publication/derivation:
- [gmate 2009-03-31](https://github.com/gmate/gmate/blob/7800175a9f685f92ea9e6a834fb2293968b6863d/styles/idleFingers.xml):
  generated GtkSourceView port, copyright 2009 Alexandre da Silva
  (tm2gtksw2), LGPL 2 or later declaration. Not original grant.
- [Vim 2010-10-10](https://github.com/shinzui/vim-idleFingers/blob/20969b36f6dc37fe3c4cec0ea72d1d56790ff76e/colors/idleFingers.vim):
  explicitly says not created by original maintainer; refers to
  idlefingers.co.uk, no original permission in header.
- [2010-04-14 Notepad++ mirror](https://gist.github.com/lucasmazza/366152):
  MIT text credits Fabio Zendhi Nagao (2008), thanks unnamed original
  TextMate author. Not independently established original-source rights.
- [2011 Pygments port](https://gist.github.com/honza/844339):
  converter-generated style, no original grant identified.
- [iTerm2 audit](https://github.com/mbadolato/iTerm2-Color-Schemes/blob/master/licenses.yml)
  independently records idleToes (inspired by idleFingers) as unknown.
  Mutable downstream lead, not our license conclusion.

Original repository README is installation-only; inspected master and
initial tree no separate license. GitHub issue searches for author and
TextMate fork returned no relevant licensing issue. Author MIT declarations
for unrelated packages not applicable. Original grant remains open.

## 3. Earliest Ace runtime and surviving declarations

[242cfb76](https://github.com/ajaxorg/ace/commit/242cfb76eb3eb68d3ad8806c98b1e79428eac336)
2010-10-25 Fabian Jakobs adds IdleFingers CSS and input with converter.
[c654ffac](https://github.com/ajaxorg/ace/commit/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec)
same day adds Clouds and CloudsMidnight CSS and converter mappings;
Clouds inputs added 2010-11-05 with directory permission. Current
input identities and exact historical converter mappings support
derivation; no assertion that historical converter executed here.
The early inline cssText literal extracted without executing JS;
only backslash-LF removed. Compared with current source templates
using R5.6e.1 simple normalized block method (selector split, leading
theme class replacement, whitespace around punctuation, preserve
value case/order, last selector wins; not cascade equivalence).
Early/current selectors and equal shared declarations:

| Theme | Early | Current | Shared | Equal |
| --- | ---: | ---: | ---: | ---: |
| Clouds | 35 | 33 | 14 | 11 |
| Clouds Midnight | 35 | 33 | 14 | 10 |
| idleFingers | 33 | 31 | 11 | 8 |

Examples retained: Clouds keyword #AF956F, numeric #46A609, string
#5D90CD; Midnight keyword #927C5D, comment #3C403B; idleFingers keyword
#CC7833, string #A5C261, italic comment #BC9458. No URL images in the
earliest CSS; current indent guides are later Ace additions. Not a new
independent image-origin clearance. Exact current vendor/source identity
previously checked R5.6e.2; no vendor changes here.

## 4. Search limits and dispositions

Public indexed searches for author names, project URLs, theme license,
permission, historical ports; GitHub path history, tree and issue
searches. Direct sites fredhq.com/projects/clouds and idlefingers.co.uk
not accessible via web lookup. Internet Archive availability API
queries around 2010-11-05 (Clouds) and 2008-07-17 (idleFingers), and
known idleFingers 2012-06-21 snapshot URL
https://web.archive.org/web/20120621162341/http://idlefingers.co.uk/
not accessible via this lookup. Do not claim archives absent or inspected.
GitHub branch queries returned master only; tag/fork endpoints not
available through connector. Earlier author publication or other grants
may exist. No new outreach sent; retain all three elevated pending
scope/independent review. Clouds has stronger positive evidence;
idleFingers precise lineage but no express original grant. No risk
acceptance, no runtime, inventory license ID, SBOM component or notice
file change. Record credit in existing NOTICE only.

## 5. Immutable documentary evidence additions

- [ajaxorg/ace / tool/tmthemes/idleFingers.tmTheme ](https://github.com/ajaxorg/ace/blob/242cfb76eb3eb68d3ad8806c98b1e79428eac336/tool/tmthemes/idleFingers.tmTheme) — `51666df3fc100fd15ed9156ee4224bcff5c31958`, marker `constant, support.constant`
- [ajaxorg/ace / tool/tmthemes/idleFingers.tmTheme ](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/tool/tmthemes/idleFingers.tmTheme) — `d86a0edd29a73726bb317cc86b57120133642067`, marker `collab.user1`
- [ajaxorg/ace / src/ace/theme/Clouds.js ](https://github.com/ajaxorg/ace/blob/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec/src/ace/theme/Clouds.js) — `67e2b330188eefed9c65b3b49f794d34fc568f69`, marker `ace/theme/Clouds`
- [ajaxorg/ace / src/ace/theme/CloudsMidnight.js ](https://github.com/ajaxorg/ace/blob/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec/src/ace/theme/CloudsMidnight.js) — `4cf16ad7d1ad7034c0a8a3f530f5e9f51cb12a9e`, marker `ace/theme/CloudsMidnight`
- [ajaxorg/ace / src/ace/theme/IdleFingers.js ](https://github.com/ajaxorg/ace/blob/242cfb76eb3eb68d3ad8806c98b1e79428eac336/src/ace/theme/IdleFingers.js) — `a530fe8d001ee979965d18f09c3d9a67922fca5d`, marker `ace/theme/IdleFingers`
- [ajaxorg/ace / tool/tmtheme.js ](https://github.com/ajaxorg/ace/blob/c654ffacd01e4dcdaf5d93cfeabdaa97087036ec/tool/tmtheme.js) — `45db487fd02ae64d19d3356d5b4441fcd727e6e6`, marker `Clouds Midnight`
- [textmate/idlefingers_textmate_theme / Themes/idleFingers.tmTheme ](https://github.com/textmate/idlefingers_textmate_theme/blob/02edd997da292fa6996e341738d311e16474b210/Themes/idleFingers.tmTheme) — `4ba25aec746e5098a7dd2777aaf3e633f813662a`, marker `95BEF169-A2E5-4041-A84A-AAFC1DD61558`
- [textmate/idlefingers_textmate_theme / info.plist ](https://github.com/textmate/idlefingers_textmate_theme/blob/02edd997da292fa6996e341738d311e16474b210/info.plist) — `2403ed2cceba80c876258cb29284265e4417bae9`, marker `Damien Timewell`
- [textmate/idlefingers_textmate_theme / Themes/idleFingers.tmTheme ](https://github.com/textmate/idlefingers_textmate_theme/blob/165408ef68fc4340dab594f6f6124ddd4c12e916/Themes/idleFingers.tmTheme) — `2fb7d94ebdf9209da07a4c251a265a5471d685b6`, marker `theme.dark.idlefingers`
- [gmate/gmate / styles/idleFingers.xml ](https://github.com/gmate/gmate/blob/7800175a9f685f92ea9e6a834fb2293968b6863d/styles/idleFingers.xml) — `c5ad7626730115ee28471e3a70dbcce745cec33d`, marker `GNU Library General Public`
- [shinzui/vim-idleFingers / colors/idleFingers.vim ](https://github.com/shinzui/vim-idleFingers/blob/20969b36f6dc37fe3c4cec0ea72d1d56790ff76e/colors/idleFingers.vim) — `fe91f66266d858fd7edb1c0c7d96e8d386088201`, marker `NOT created by the maintainer`
- [Rob-ot/Clouds / README.md ](https://github.com/Rob-ot/Clouds/blob/0a04b03e47bf552cdc005809a33f420ab906d5c1/README.md) — `a0cc28a848a91b735e251d8146f991ae0aa9e8c4`, marker `Clouds by Fred LeBlanc`
- [Rob-ot/Clouds / package.json ](https://github.com/Rob-ot/Clouds/blob/0a04b03e47bf552cdc005809a33f420ab906d5c1/package.json) — `09b4a053bb13bd5a42302f854f443524e236093e`, marker `"license": "MIT"`
- [Rob-ot/Clouds / stylesheets/base.less ](https://github.com/Rob-ot/Clouds/blob/0a04b03e47bf552cdc005809a33f420ab906d5c1/stylesheets/base.less) — `f4bf77183120b17acf69488e31ac9312f6e9ad3d`, marker `#AF956F`
- [Rob-ot/Clouds / stylesheets/syntax-variables.less ](https://github.com/Rob-ot/Clouds/blob/0a04b03e47bf552cdc005809a33f420ab906d5c1/stylesheets/syntax-variables.less) — `fe2f82a9393d0d319ea31de1df0a69e4733459fd`, marker `#BDD5FC`

Space-containing historical file paths are pinned by reference() in the
research script (URL-quoted path), not added to the embedded URL allowlist.
Mutable issue/comment URLs and external archive/search leads recorded
as documentary references, not immutable source blobs. Full new CI
and artifact inspection pending. PR #36/#32 Draft/HOLD; existing issue
gates remain.


## R5.9b.8 — idleFingers original authority and upstream Railscasts (2026-12-22)

[Reassessment](ACE_IDLEFINGERS_AUTHORITY_REASSESSMENT.md): the complete
four-commit Timewell history and three separate TextMate bundle commits
are verified, without a root/adjacent rights file. Dated first-person
Bates June 2008 About credit links the RailsForum post; December link
change identifies FluidSyntax. Exact first 2010 Ace idleFingers module
reproduced from original input and pinned converter/templates; nine
unchanged CSS blocks, 21 original-field/current-CSS correspondences.
Comparison to Bates and both Swasey inputs distinguishes exact scopes,
semantic aliases and ordinary shared values (invisibles, invalid
foreground, italic comment); no new direct idleFingers-to-Chaos CSS
derivation or broader grant. Original pre-Git publication/terms and
individual downstream authority remain open. Existing request and
B6/B7 linked gates unchanged. No outreach, exclusion or clearance.


## R5.9b.9 — Clouds / Clouds Midnight original authority and Atom permission boundary (2026-12-22)

[Reassessment](ACE_CLOUDS_AUTHORITY_REASSESSMENT.md): all four Fred
LeBlanc author-history commits and all nine Rob Middleton Atom-port
commits verified. The exact first Ace carriers replay for both source
inputs; 12 and 11 exact retained nonempty CSS blocks respectively.
2014 author consent precedes first Atom commit; all nine package MIT
declarations are downstream. In 27 explicitly compared roles the
actual Atom port has 17 light-only matches, 7 shared, zero
Midnight-only, and 3 neither. No express grant for Midnight or
general downstream Ace licensing identified. The existing coordinated
follow-up remains unanswered; no new outreach, priority, runtime,
NOTICE, component, exclusion or clearance change.
