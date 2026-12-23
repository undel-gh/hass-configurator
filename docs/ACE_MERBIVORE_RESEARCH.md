# R5.6e.2d — Merbivore / Merbivore Soft historical lineage and licensing research

Baseline `1893e9a5585b2e2038870b65ad7ec169b3cddde7`, 2026-12-01.
Katzenmilch exact-HEAD runs 46660472036 / 46660472448 / 46660472252
all SUCCESS (workflow metadata; separate artifact inspection/review pending).
Research only plus conservative reference notice; no runtime, vendor,
manifest, upstream lock, exclusion, new outreach or release approval.

## Historical source chain

- 2008-08-14: Ryan Bates [original Railscasts repository](https://github.com/ryanb/textmate-themes/tree/d0bf68845043230e2e3623fd397b6393822ad03a), single initial import, root MIT LICENSE (Copyright (c) 2008 Ryan Bates), README identifies his themes. This is a licensed comparison witness, not proof of exact Merbivore input.
- 2009-03-31: [GMate 7800175a](https://github.com/gmate/gmate/commit/7800175a9f685f92ea9e6a834fb2293968b6863d) adds both GtkSourceView schemes generated from named TextMate themes by tm2gtksw2 (Alexandre da Silva). Headers declare GNU Library GPL v2 or later for generated files. Eight specific mapped attributes match 2010 plist: text background/foreground, cursor, active line, comment, keyword, string, decimal. Selection differs because generated output differs; no claim exact original input or compositing replay. No GMate code import into Ace shown, no original author grant inferred from port.
- 2010-07-07: [filmgirl collection](https://github.com/filmgirl/TextMate-Themes/tree/5f55dce00d448310305538795424ad352258ef47) has both exact plist inputs; no original author field or specific permission. UUIDs 2ABC646D-06F3-48A5-94E9-18EF34474C97 / B3517E4B-5243-46CF-AB04-9AE7B41DE3F2.
- 2011-03-02: [Ace 1c6de6ba](https://github.com/ajaxorg/ace/commit/1c6de6babe4b8e031feab04dbda818384b978d3d), public author identity mrpants / GitHub mjschwart, inline CSS under historical MPL 1.1/GPL 2.0+/LGPL 2.1+; header names Michael Schwartz as contributor. Also adds Vibrant Ink. Ace CHANGELOG 0.2.0 credits all three to Schwartz. This identifies Ace port contributor, not author of earlier TextMate themes.
- 2011-03-03: [2eea795e](https://github.com/ajaxorg/ace/commit/2eea795ed9d70a8126c6527621b00040d32d32f4), same contributor, adds "original Textmate themes" in lib/ace/theme/textmate, exactly identical blobs to 2010 collection. 2011-03-07 [abd7a158](https://github.com/ajaxorg/ace/commit/abd7a158583ae06fa95d14716977f119d8b89d15) moves them byte-identically to tool/tmthemes, directory permissive LICENSE blob 08f1380f3a9bce3135253bc69f5861dec3dcae17. No claim exact original acquisition path.
- 2011-12-13: [9ef05262](https://github.com/ajaxorg/ace/commit/9ef05262f4d93cc37a0b27d1d1cbdd2324fb4eea) modifies both plist, still exact current input. Merbivore 23 -> 24 settings rows: selection #5A647EE0 -> #454545, support.function changes, constant.library added, scope ordering changes. Soft 23 -> 26: selection #392243E0 -> #494949, adds invalid.deprecated, constant.library, meta; otherwise 22/23 common settings equal. The initial Ace port already uses opaque selection colors #454545/#494949; later plist adopts them.
- 2012-05-11: [8a3e7b0f](https://github.com/ajaxorg/ace/commit/8a3e7b0f00e7cf7e0f10e693f0502a3da6920576) separates CSS from JS. Exact pre-split JS at 0e6bf2bd, both tri-license headers now name Fabian Jakobs rather than Schwartz; decoded physical backslash/LF source-text extraction equals newly split CSS byte-for-byte, verified author-side and pinned in CI. Header history is not proof of assignment or individual license change.
- 2012-09-06: root BSD change 40aeec69 and wrapper headers 8b971619 (existing audit pins 254fdad0/d5e7dbbd). [Mozilla announcement 2012-09](https://hacks.mozilla.org/2012/09/the-ace-editor-hits-v1-0/) corroborates project transition. Individual Schwartz consent / executed CLA / original third-party grant not established. No active MPL/GPL/LGPL assignment inferred from historical declaration alone, nor assertion that BSD wrapper settles original input rights.

## Scope and retained-expression comparisons

Same bounded unique scope/settings method as Katzenmilch: normalize scope
whitespace and hex case only, no splitting, ignore no settings keys, include
global row. The original 2010 Merbivore and Soft share 23/23 ordered scope
identifiers and names, six equal settings dictionaries (mostly empty or
fontStyle-only). Their modified Ace inputs retain all 23 original scope
identifiers, 21 and 22 equal settings respectively.

| Witness | Rows | Common scope/name rows | Equal full settings |
| --- | ---: | ---: | ---: |
| Merbivore vs Soft (2010) | 23 / 23 | 23 | 6 |
| Merbivore vs Ryan Bates Railscasts 2008 | 23 / 29 | 20 | 5 |
| Soft vs Ryan Bates Railscasts 2008 | 23 / 29 | 20 | 0 |
| Merbivore vs filmgirl Railscasts 2010 | 23 / 21 | 20 | 5 |
| Soft vs filmgirl Railscasts 2010 | 23 / 21 | 20 | 0 |

All shared scope identifiers and names are in the same relative order in
these family/railscasts comparisons. Railscasts 2008 and collection 2010
have different UUIDs (FC05BACA-10E3-4636-82C5-758C2334DA9D vs
B80CD0D8-613C-46FD-9C06-A1201108BC2A), 29 vs 21 settings; 19 of 21 shared
settings equal (global and source differ). Earlier source-family relation
is stronger than palette resemblance, but exact editing sequence and
intermediate source not established. The five identical complete
Merbivore/Railscasts settings are invalid, combined string interpolation/
escape scope, markup.inserted, markup.deleted and combined diff header.
Both current Ace themes retain global #E6E1DC, #FFFFFF, #404040, #333435
in corresponding editor roles. Current Merbivore retains invalid
foreground #FFFFFF/background #990000 and escape #519F50 in specific
selectors. Soft changes these to #FE3838 and #B3E5B4. Three diff settings
remain in current plist but no matching markup inserted/deleted/diff
header selectors in current CSS. The original Railscasts selection alpha
value is not retained in current CSS. No claim all settings represent
copyrightable expression or all upstream expression is MIT.

Original Ryan Bates LICENSE retrieved as exact 1053 bytes without final
LF, independently checked Git blob and SHA-256
88ace283fc2c29172e5d2b49b35a91e2194588cb0a0f7a6c985a9640896004bc.
Retain whole-file MIT notice as a scoped review-only reference, mapped
to both themes; not a new library or new license designation for them.
Merbivore strong retained-value evidence; Soft weaker direct settings
identity but same-family relation. This conservative attribution is
not proof of substantial copying, exact direct input or full clearance.

## Embedded PNG history

Both initial inline JS and May 2012 split CSS have zero PNGs.
[4a8ead5c](https://github.com/ajaxorg/ace/commit/4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9)
2012-07-15 adds first normal indent PNG for each.
[0c1a22b3](https://github.com/ajaxorg/ace/commit/0c1a22b3db602536878724f2a66963192f248ec7)
2013-05-28 changes both to current normal guides.
[f1f6517a](https://github.com/ajaxorg/ace/commit/f1f6517a30d6819d1c8ca045744cdeb2925ccf0a)
2022-08-09 adds identical active PNG to both.
[7f0ed13e](https://github.com/ajaxorg/ace/commit/7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a)
2023-03-02 changes active guide for dark themes, both resulting CSS
blobs identical to current respective source. Current normal PNGs
differ by theme; active PNG is identical. These are separate later Ace
additions, not imported plist images. Prior verified ICC gate shows no
ICC in delivered theme PNGs. No new remediation, no claim of separate
graphic rights clearance.

## Exact evidence pins

| Source | Merbivore blob | Merbivore Soft blob |
| --- | --- | --- |
| 2010 collection / 2011 initial Ace input / move | ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96 | 0a4c97cea018e77e834e22c4e749cb9126274038 |
| 2011 updated / current input | 41afeb81f5d65e901ce3bfab8819e6e2649daa12 | 60c4cc94d138e03dbdd26fe4efc78ef5da00e287 |
| GMate 2009 generated XML | e31a8b2f799907b9083ce6d28b71897bc96fbf2a | bd198362a301f471de6b4799c37b0b772321beff |
| Ace initial inline JS | 0843474c72471d967bfecd78e4fd56226386d867 | 672278bb260403d31989b02ff956f05ea8ea6669 |
| Ace pre-split inline | e0ab764b9e9bfa66e59dc7b374e53303a24a27e6 | c9e407f23cd202b02ea10ad69b4883cc0bb905c3 |
| Ace split CSS | 7d25560322a31d655b61166d3919844effdcb3e6 | 6ab63324eb992ed873f8d48acd54401a80e693df |
| 2012 initial PNG CSS | 4ee7fa731998150af1d3c0d2187100b9336439b1 | 55e401b1d76c891a4de37734d2342835841965d8 |
| 2013 normal PNG CSS | 0f9c89a79698f833af45ad5135aefa8c606291e6 | 038273cb824219b5eff1a9107eb1ff9c3b1feacf |
| 2022 active PNG CSS | 0178e9d61829deb7b19b9842a7a99d887aafb98b | aaa93787310d60e225d530c1cb972d3d289f83dd |
| 2023 active PNG / current CSS | 2dba7da1391627c4a55f654bd4906851ad2f6ad3 | 14acf11e779e9c90067206b5f2f6fb35d2b91345 |

- [Ryan Bates Railscasts](https://github.com/ryanb/textmate-themes/blob/d0bf68845043230e2e3623fd397b6393822ad03a/railscasts.tmTheme) — 1d21e5b0bdc028bb24719ab9901265bf1eb629be.
- [Ryan Bates LICENSE](https://github.com/ryanb/textmate-themes/blob/d0bf68845043230e2e3623fd397b6393822ad03a/LICENSE) — 6b518349cf25dad2dc9d4dc11df80988d6547d08.
- [Collection Railscasts](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Railscasts.tmTheme) — e5c92726f028162a2a8a953ca3739595bb54c9dd.
- [Original Ace input Merbivore](https://github.com/ajaxorg/ace/blob/2eea795ed9d70a8126c6527621b00040d32d32f4/lib/ace/theme/textmate/Merbivore.tmTheme)
  and [Soft](https://github.com/ajaxorg/ace/blob/2eea795ed9d70a8126c6527621b00040d32d32f4/lib/ace/theme/textmate/Merbivore%20Soft.tmTheme).
- [GMate Merbivore](https://github.com/gmate/gmate/blob/7800175a9f685f92ea9e6a834fb2293968b6863d/styles/Merbivore.xml)
  and [GMate Soft](https://github.com/gmate/gmate/blob/7800175a9f685f92ea9e6a834fb2293968b6863d/styles/Merbivore%20Soft.xml).

Pin checks and bounded structural/retained-value/graphics comparisons
wired into audit_external_themes.py research entry point. Space paths
use existing reference() quoting, no validator allowlist expansion.
No whole-archive fixture or copied theme payload added.

## Disposition and remaining evidence

A [2012 install gist](https://gist.github.com/mtarnovan/3488234) links
both themes to historical Dropbox user path /u/127665/. Original files
and ownership of that path not verified; no identity inference.
Colorsublime metadata leaves both author fields empty; tmTheme Editor
gallery links filmgirl collection. VS Code gerane later port and GMate
generated output are not evidence of original grant. Targeted
historical web searches did not identify original author, direct source
or express original license. No full web-archive/fork search; earlier
publication may exist.

Retain both elevated/review-open. In consolidated clarification round
ask Michael Schwartz about exact original download location, authorship,
permissions and scope of his own Ace contributions/relicensing; include
Vibrant Ink only for his port (not original Justin Palmer rights).
Ask Ace maintainers about historical consent evidence if needed.
No request for Ryan Bates to grant unrelated modifications; existing
2008 MIT covers his own material, exact derivative scope open.
Review-only MIT reference and source-level NOTICE credit added without
new library, SBOM entry, license ID, version or PURL. Independent review,
new exact-HEAD CI/artifacts pending. Both PRs Draft/HOLD; issues
#9/#24/#33/#34/#35/#37 remain open. No P1/AT-12/public-release signoff.

## R5.6e.2f.1 — Historical wiki addendum (supersedes earlier unknown-author finding)

[Wiki evidence](ACE_TEXTMATE_WIKI_RESEARCH.md) attributes both themes to Mig,
links pggbee.com, mig/tm_themes and Dropbox /u/127665/ (matches the 2012
gist). Historical mig/gedit-themes commits and files strongly corroborate
Mig as Matthew Swasey. His March 2008 Railscasts clone explicitly credits
Ryan Bates and predates Bates' GitHub import. This independently strengthens
the source-family connection, not proof of an exact intermediate or that
the separate Gtk port's LGPL applies. The original theme repository returns
404; original bytes/license not recovered. Ask Swasey first in consolidated
clarification; Schwartz remains relevant for the Ace port. Conservative
review-only MIT reference and elevated status unchanged.

## R5.6e.2f.2 — Author archive and development history

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) recovers
August 29 2008 repository HEAD 71325dcb (theme based on merbivore.com
syntax highlighting), September 19 2008 9a0aa6af (muted version), and
Matthew Swasey's January 14 2009 first-person blog post explaining
that colors are based on the old Merbivore wiki. These establish
earlier development and explicit palette inspiration; the Railscasts
scope/settings relation remains strong but a different, inferred
ancestry question. Separate surviving website/blog CSS is not the
identified wiki source. Seven other archived repository file views
are not Merbivore source; original pair bytes and grant unrecovered.
Existing Railscasts MIT review-only reference and elevated status
unchanged. No blanket license from blog or collection.

### Homepage and Collective archive follow-up (R5.6e.2f.2)

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) records
September 2008 homepage capture, distinct wiki.merbivore.com link,
and MIT framework footer (not theme grant). Historical Collective
extracted Wiki styling and Chili Ruby CSS are now pinned negative
palette witnesses (1/19 and 0/19 matches respectively for each
historical plist). Old DokuWiki content archive lacks CSS paths.
Exact old Wiki syntax palette remains unresolved; maintainer found
no captures for the two historical Mig commit URLs, themes.pggbee.com
or solace.homeip.net. Keep review-open; no repeated archive requests
without new leads.


## R5.9b.6 — Chaos / Space Editor authority and linked Merbivore scope (2026-12-22)

[Reassessment](ACE_CHAOS_AUTHORITY_REASSESSMENT.md): recovered four
earliest Space-tree backup paths and all 23 bundled theme candidates.
Exact August 2011 Ace Merbivore CSS is the precursor of the earliest
labelled Chaos backup (prefix rename and one gutter block only).
13 nonempty inherited rows survive in current Chaos, 11 from initial
Ace Merbivore, 7 also current Merbivore. Ten specific original-input
field/value mappings across nine retained blocks. Wolfe's project
participation and Kumpf's linked Space/Ace contribution strengthen
original modification authority evidence but anonymous early changes,
downstream license and inherited Merbivore scope remain open. Linked
acceptance/optional remediation, no new outreach, no priority or
disposition change, no runtime/NOTICE/inventory/SBOM change. Draft/HOLD.


## R5.9b.7 — Original Merbivore authority and linked Chaos (2026-12-22)

[Reassessment](ACE_MERBIVORE_AUTHORITY_REASSESSMENT.md): the two
original 2008 Swasey commits and exact Merbivore/Soft bytes are recovered
from two preserved Git histories, superseding the earlier original-byte
gap. The complete bounded 12-commit author segment contains no rights
file; Railscasts is present before Merbivore, and the original pair
matches the exact 2011 Ace input. Ten inherited Chaos field/value
relations are now tied to original author bytes. March 2012 contributor
header replacement and September BSD transition are verified; header
history does not establish individual consent. Original grant, old
Wiki and linked Space/port downstream rights remain open. No new
outreach, exclusion, license designation, priority or release approval.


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


## R5.9b.12 linked authority evidence

R5.9b.12: March 1 SourceKit and March 2 Ace carriers exactly match for all three Schwartz ports. Public PR #172 discussion explicitly identifies missing demonstrated original permission at that time; no separate grant or executed CLA established. Palmer MIT scoped to Vibrant Ink only; Swasey original, Schwartz port and linked Chaos residual authority remain open. See [Vibrant Ink reassessment](ACE_VIBRANT_INK_AUTHORITY_REASSESSMENT.md). No change to existing linked-exclusion or outreach decisions.
