# R5.6e.2f — Vibrant Ink historical lineage and licensing research

Baseline `2ff94e06bb06578009ad0488274a010387c4fc16`, 2026-12-01.
Previous Mono Industrial workflows 46669269592 / 46669269526 /
46669269573 all SUCCESS (metadata, not new ZIP inspection).
Research and scoped credit only; no runtime, vendor, lock, manifest,
exclusion, new license assignment or external contact.

## Original publication and scope of contemporary permission

Original author Justin Palmer independently credited by historical
Vim and Notepad++ ports, and contemporary [Andrew Dupont TextMate
discussion, 2006-05-12](https://lists.macromates.com/hyperkitty/list/textmate@lists.macromates.com/thread/SIGCB4DLT6PO3VT4U3FFZQ63RABYZPJW/?sort=date).
The original article path encodes 2006-01-03:
http://encytemedia.com/blog/articles/2006/01/03/textmate-vibrant-ink-theme-and-prototype-bundle
and http://alternateidea.com/blog/articles/2006/01/03/textmate-vibrant-ink-theme-and-prototype-bundle.
Both article URLs unavailable in this session. Wayback CDX queries for
both returned access errors, not proof of no archive. No original
article bytes, download, or original license retrieved.
Dupont says Palmer gave his blessing to planned integration of part of
the JavaScript syntax addon into the main JavaScript bundle. Positive
contemporary, scope-specific consent evidence, not a permission from
Palmer to redistribute the color scheme or derived CSS under BSD.
Do not conflate bundle syntax rules with theme settings.

[Jo Vermeulen Vim port](https://www.vim.org/scripts/script.php?script_id=1794)
initial release 2007-02-05, based on John Lam's 2006 Vim port; version
1.2 2007-07-30 added license information. Later 1.3 header declares
public domain for that port, credits Palmer and Lam. It does not show
Palmer dedicated the original to the public domain.
[Yehuda Katz's 2007-05-26 mirror announcement](https://yehudakatz.com/2007/05/26/vibrant-ink-theme-for-textmate/)
explains that the EncyteMedia restructuring made the original harder
to find. Linked wp-content/uploads/VibrantInk.tmTheme returned HTTP 404;
not recovered or compared. It corroborates contemporary distribution
but is not a grant. Historical [2007 John Resig blog discussion](https://johnresig.com/blog/beautiful-programming-books/)
also credits Palmer (comment by Eivind Uggedal).
[Notepad++ 5.6.3, 2009-12-17](https://github.com/notepad-plus-plus/notepad-plus-plus/blob/56a236af40108b0c736797e4631ad513fb182110/PowerEditor/installer/themes/Vibrant%20Ink.xml)
contains Tyler's port, dated 2007.11.16 in header, explicitly credits
Palmer and links AlternateIdea. Declares the ambiguous wording "GNU
Free License"; no specific SPDX identifier inferred. Its date is a
header date, not independent proof of 2007 publication of this exact
file. [GMate 2009-03-31](https://github.com/gmate/gmate/blob/7800175a9f685f92ea9e6a834fb2293968b6863d/styles/Vibrant%20Ink.xml)
conversion by Alexandre da Silva declares GNU Library GPL v2 or later.
Seven exact named attributes match original palette: editor background
and foreground, cursor, comment, string, decimal (same value as
original constant), keyword. Port-specific licenses not original
authority or evidence of use of their converted implementations in Ace.
Later MIT Pulsar/Atom and other ports likewise do not establish original
terms. No new license notice for these separate ports.

## Exact historical input relation

All four plist variants have UUID 4B7A9AA6-C472-4460-BA48-199E2624956B.
The [2009-07-31 mirror](https://github.com/pluton1/vibrant-ink-textmate/blob/0ef01203b304de02afdc610d16a8d3c964aa5965/VibrantInk.tmTheme)
has one commit and no LICENSE in that tree. Its only difference from
2011 Ace initial input is one selection value #3833E3E0 -> #35493CE0.
[2010 collection](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Vibrant%20Ink.tmTheme)
is identical to initial Ace input except one DOCTYPE public identifier
(Apple vs Apple Computer). No other bytes differ in either comparison.
These are independent witnesses, not proof of the exact acquisition path
or recovery of the original 2006 author release. Neither grants original
rights. Automatic exact one-edit checks reject additional changes.

## Ace port and subsequent settings

[2011-03-02 1c6de6ba](https://github.com/ajaxorg/ace/commit/1c6de6babe4b8e031feab04dbda818384b978d3d)
adds Vibrant Ink, Merbivore and Merbivore Soft; header credits Michael
Schwartz (mjschwart) under historic MPL 1.1/GPL 2.0+/LGPL 2.1+.
[2011-03-03 2eea795e](https://github.com/ajaxorg/ace/commit/2eea795ed9d70a8126c6527621b00040d32d32f4)
adds original TextMate files; 2011-03-07 abd7a158 moves identical input
to tool/tmthemes. Existing directory permission (08f1380...) and
later root BSD are positive upstream declarations, not proof of
Palmer's grant or individual Schwartz relicensing consent.
[2011-12-13 9ef05262](https://github.com/ajaxorg/ace/commit/9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea)
updates input to exact current blob. 37 initial settings rows, 38
current, 35 common scope identifiers, 34 equal complete settings.
Global changes: background #000000 -> #0F0F0F; lineHighlight #333300 ->
#333333; selection #35493CE0 -> #6699CC. Original Ruby Number
constant.numeric.ruby and ActiveRecord Function
support.function.activerecord.rails removed; invalid/invalid.deprecated,
constant.numeric, support.function added. Three revised globals
already in Schwartz's initial CSS, before input update. Initial
invalid #CCFF33/#000000, numeric #99CC99, support function #FFCC00
likewise present in initial port; later plist includes them explicitly.
Thus input update is not evidence that the earlier port used the
unmodified original settings in every role.

Six named roles survive from 2011 input to current CSS: keyword
#FF6600, comment #9933CC, string #66FF00, constant #339999, regexp
#44B4CC, attribute #99CC99. Function-name #FFCC00 also retained in
current grouped selector. Current CSS is not independent of original
palette, but no full converter replay, claim of copyrightability,
or quantified protected expression.
At 2012-05-03 pre-split JS (0e6bf2bd), historical header credits
Fabian Jakobs rather than Schwartz; exact physical CSS extraction
matches 2012-05-11 split at 8a3e7b0f. Existing BSD wrapper audit pins
2012-09-06 commit 8b971619b73f23df37c8ef915bd76d656b711943,
JS blob 28bd0496a30b9adbb47f1c8a68959623204e7b56.
Header changes not proof of assignment or individual consent. No
historical tri-license carried forward as a new active designation.

## Historical and delivered pins

| Evidence | Git blob |
| --- | --- |
| 2009 mirror | 1bc1b5fcd817144dcbf2b3e467101585d31db2d8 |
| 2010 collection | c81a56f3f3aff7040bfbdbc6822c8df10e5a05bb |
| 2011 initial/moved input | 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1 |
| 2011 modified/current input | a1e5cf288b8fb82ef8a6d2182feef521d886aa4b |
| GMate 2009 XML | 6bb203a6bd847e5736e0a1896dbff544433152bd |
| Notepad++ 2009 XML | 610901d5ae23ffd81f9cd1e8aca99a324e91db32 |
| Ace initial inline JS | a6bf79215c9d0036848680076f07ea4ea3066d73 |
| Ace pre-split inline | 18c3ce2468789b206e61ed97ada4720dd7bb330d |
| Ace split CSS | 9144a27568cc8d95d8d26e9f86ba4705710b6508 |
| 2012 first indent CSS | 7aebc35c0ee20517cf250bf077e2c9bfe514e060 |
| 2013 normal indent replacement | d0cd2582b8cfc4693bd63a58ba67497b61894874 |
| 2022 active indent addition | da8c51af50ee7d9619898bf8122289c0140cc0d0 |
| 2023 active indent replacement / current CSS | 87b296cb71029cb8ec6a134d2ad14fb76e0c8b96 |
| Current delivered minified JS | 0930e2718f1e2f7025b7d70bf4907582058e68df |

Initial 2011 inline and May 2012 split CSS contain zero PNGs.
[4a8ead5c](https://github.com/ajaxorg/ace/commit/4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9)
2012-07-15 adds normal indent; [0c1a22b3](https://github.com/ajaxorg/ace/commit/0c1a22b3db602536878724f2a66963192f248ec7)
2013-05-28 replaces it with the current normal image.
[f1f6517a](https://github.com/ajaxorg/ace/commit/f1f6517a30d6819d1c8ca045744cdeb2925ccf0a)
2022-08-09 adds active indent; [7f0ed13e](https://github.com/ajaxorg/ace/commit/7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a)
2023-03-02 replaces active indent with the same image as current
Merbivore and Mono Industrial. Resulting CSS equals current source.
No PNGs from original plist. Existing delivered ICC audit has zero ICC
hits; no new remediation or independent graphics rights clearance.

## Disposition and consolidated clarification

Retain/elevated/retained-review-open. Conservative NOTICE credits
original author Palmer and Ace port contributor Schwartz. No new
component, license ID, version, PURL, OSV query or port license notice.
Original Palmer historical contact route is corroborated by his
[2007 Mephisto comment](https://mephistoblog.com/2007/3/22/is-mephisto-dead)
and historical rubyosa AUTHORS; current ownership/deliverability not
verified. Verify a current public professional contact before any
outreach. Ask Palmer for original theme-specific permission and any
required notice, including modifications and downstream redistribution
of Ace CSS; distinguish from unrelated JS addon consent.
Combine Schwartz questions with Merbivore family original acquisition
and Ace port relicensing; if necessary ask Dupont/Katz about historical
source/terms, not permission on Palmer's behalf. No contact sent.

Research gate uses existing reference() quoting, no validator
allowlist expansion. Pinned exact early inputs, scope evolution,
port witnesses, CSS extraction, named retained roles and PNG boundaries.
Negative test rejects extra changes to either historic witness.
Full local suite not run; new CI and independent review pending.
Original web archives and forks not exhaustively examined; historical
author publication inaccessible. PR #36/#32 Draft/HOLD,
issues #9/#24/#33/#34/#35/#37 remain open.

## R5.6e.2f.2 — Contemporary download-link witness

[Author archive addendum](ACE_AUTHOR_ARCHIVE_RESEARCH.md) records
the 2006-12-19 cosmix article (2007-09-18 capture), exact original
download link http://encytemedia.com/blog/files/tm-vibrantink-theme-prototype-bundle.zip,
and rendered PNG with black background and retained #9933CC/#FFCC00.
Archive payload not recovered; no original grant inferred. Separate
Prototype bundle terms from theme terms if recovered. Elevated
review-open unchanged, no contact sent.

## R5.6e.2f.2 — Recovered original-download archive

Supersedes earlier original-download-unrecovered findings. Maintainer
supplied `tm-vibrantink-theme-prototype-bundle.zip`, matching the
filename linked by the December 2006 cosmix publication. Original
historical URL:
http://encytemedia.com/blog/files/tm-vibrantink-theme-prototype-bundle.zip.
No independently retrieved HTTP headers/WARC accompany the supplied ZIP;
do not infer the exact capture date or server authenticity from its name.
Archive contents and byte identities were independently inspected.

ZIP: 4380 bytes, SHA-256
283b009d54ca286bd56a4be647e6f95ae47b951813cfb91f615ccce8849ede6b.
Python zipfile.testzip() returned None, no archive comment.
Six entries, three directories and three regular files. Read into
memory without filesystem extraction or execution; all three
regular files parse as plist dictionaries. Internal ZIP local
timestamps (not independently established publication dates):

| Entry (relative to Archive/) | Bytes | Internal timestamp | Git blob |
| --- | ---: | --- | --- |
| Vibrant Ink.tmTheme | 9942 | 2006-01-02 23:14:14 | 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1 |
| Prototype and Scriptaculous.tmbundle/info.plist | 428 | 2005-12-31 17:19:50 | fe49627ace26c0fc36522616e4f80744584d0553 |
| Prototype and Scriptaculous.tmbundle/Syntaxes/Prototype and Scriptaculous.plist | 3623 | 2005-12-31 19:30:54 | 50b8f459f524b61b61a7e63d2cb755e6c682ca7a |

SHA-256 of exact theme payload:
a45025e30fa0bfaae06456201f3243fb79cc66b05d97e0168a05486cb5e6f08a.
Bundle info SHA-256:
159738db294c6c180568e8704185c6708fce93add3755671552b03b6ad3ec6ee.
Syntax SHA-256:
d28620cb267be0225f6709f73850ed0d3310384766998f611588cc1b26b2685d.

Theme contains name, settings, uuid only; 37 settings rows, UUID
4B7A9AA6-C472-4460-BA48-199E2624956B. Global selection #35493CE0.
Compute SHA-1 over b"blob " + decimal byte length + NUL + payload.
Exact result equals the freshly fetched
[2011-03-03 initial Ace input](https://github.com/ajaxorg/ace/blob/2eea795ed9d70a8126c6527621b00040d32d32f4/lib/ace/theme/textmate/Vibrant%20Ink.tmTheme)
(9942 bytes, blob 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1).
No normalization, no reconstruction. Earlier exact one-selection
and DOCTYPE-only comparisons therefore also relate to this original
download witness. The already-verified December 2011 input evolution
(34/37 unchanged complete settings; current blob
a1e5cf288b8fb82ef8a6d2182feef521d886aa4b) remains applicable.
This does not prove which download location Schwartz actually used.

The combined archive corroborates the historical publication
of theme plus separate Prototype/Scriptaculous syntax addon.
Bundle info UUID A5746EA0-27B5-4283-92E8-EEEEB302B988.
Syntax UUID 286930C7-3A0B-4ECE-805A-DE45A4A1FA5D,
scope source.prototype.js. No LICENSE, COPYING or README entry;
no case-insensitive literal license, copyright, permission,
public domain, author or Palmer marker in any of the three plists.
No express license grant found in supplied archive. Absence of
markers is not proof of no separate original publication terms.
The contemporary Dupont evidence concerning JavaScript syntax addon
must not be applied to theme distribution merely because both were
in one ZIP. Neither syntax bundle file is being added to our delivery
or assigned a license/component identity.

At this archive-recovery checkpoint, original theme rights were still
open. Superseded by the direct MIT confirmation in R5.6e.4c below.
Keep retained/elevated/review-open for separate Schwartz/Ace scope;
no outreach was sent in the archive-recovery increment.
Preserve privately supplied ZIP for independent reproduction; do
not commit raw archive, extracted files or new license text.
Documentary update only, no new automated test or local full suite.

## R5.6e.4c — Scoped MIT confirmation and attribution (2026-12-03)

On 2026-12-02 at 15:20:18 UTC, Justin Palmer responded to the
maintainer's inquiry about his original 2006 Vibrant Ink TextMate
color theme, modifications, commercial redistribution and the
derivative Ace theme: "The license is MIT. Feel free to use, copy
and distribute as you wish." MIT is therefore expressly confirmed
for Palmer's original theme material to the extent of his rights.
This does not establish a contemporaneous 2006 license document or
a date for any original license election. No specific copyright
notice, year or extra condition was stated. The inquiry expressly
excluded the separate Prototype/Script.aculo.us syntax resources
from the same ZIP; the response does not license those resources.
No assertion of absence of third-party inputs based on silence.

Private EML SHA-256
f42e66486c77209cde11d9c9cf2a43a7d5e3eb3bc32052dd466376377348c753,
14165 bytes; see ACE_AUTHOR_ARCHIVE_RESEARCH.md for custody,
body hash and distinction between local and supplied reviewer RSA
verification. Recovered theme raw blob 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1
equals the initial 2011 Ace input; current input
a1e5cf288b8fb82ef8a6d2182feef521d886aa4b. Re-fetched exact pinned
initial/current sources and current CSS and delivered JS. The
private ZIP was not re-read in this correction; the recovered
archive pin and earlier exact comparison plus supplied reviewer
archive checks support the source relation. No new HTTP/WARC
provenance or whole converter reconstruction.

Current CSS Git blob 87b296cb71029cb8ec6a134d2ad14fb76e0c8b96
and delivered JS blob 0930e2718f1e2f7025b7d70bf4907582058e68df
contain all seven retained selector/color relations:
keyword #FF6600, constant #339999, string #66FF00,
regexp #44B4CC, comment #9933CC, attribute #99CC99,
function-name #FFCC00 (grouped selectors are not assertions about
every role within the group). Map these exact markers in
ace-theme-vibrant-ink-original, an unversioned partial MIT
source-family attribution (kind library per existing BOM convention,
ecosystem null); not a new installed package. The record pins
initial/current plist UUID and seven exact retained CSS markers.
No claim that individual colors are copyrightable, or that all
theme CSS is covered by this grant.

NOTICE pairs "Copyright (c) Justin Palmer (original Vibrant Ink
material)" and original author credit with the existing complete
unmodified SPDX MIT text at
third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt
(SHA-256 b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5;
original source blob d817195dad53ec992418c28ffca5fbd1cd86502a).
No invented copyright year or author-required wording. Historical
publication year 2006 is separately identified, not presumed to
be a copyright notice. Preserve MIT copyright and permission text
together. Michael Schwartz's 2011 Ace port, historical tri-license
to BSD transition, later contributions, wrapper and separate
graphics remain open, not licensed by Palmer. Original HTTP
provenance and independent corrective integration review also
remain open. Retain/elevated/retained-review-open unchanged.
No runtime bytes, archive/manifest/profile, new outreach or
license terms for other themes changed.

Both supplied reviews of fd837e79b2546e1b779bed57d8ed143dcdabbc2b
identified missing Palmer integration (P2 in reviewer 1,
P3 in reviewer 2); treat as P2 correction. No new independent
approval is inferred for the corrective HEAD. PR #36/#32 Draft/HOLD.

### Corrective URL pin gate

Initial integration HEAD 1565da29bc75cb53b1167ee6a40d7c9d7a976a96:
research 47068316511 and rehearsal 47068316505 SUCCESS; offline
47068316320 FAIL in source SBOM/evidence and installed browser
wheel/sdist verification with "Unsafe encoded embedded evidence URL"
for the initial Vibrant%20Ink.tmTheme path. The validator correctly
rejected an encoded path absent from its exact allowlist. Correct by
adding only the two immutable owner/repository/revision/decoded-path
tuples already pinned above (2011 original input and current Ace
input); existing canonical quote check and all other rejection rules
unchanged. Regression checks exact encoded URLs and Git blobs,
wrong revision including swapped valid revision/path, other path,
owner/repo, aliases, encoded separators/control/dot/query, raw spaces,
double encoding and query/fragment rejection. No runtime change or
reduced provenance validation; new exact HEAD CI required.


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
