# R5.6e.2f.2 — Historical author archives and original theme recovery

Baseline `5fb07b7c0a977abd7b96193717b15456ef112a29`, 2026-12-01.
Previous Wiki addendum workflows 46677905092 / 46677904858 / 46677904856
all SUCCESS (workflow metadata, not content inspection of new artifacts).
Maintainer supplied 13 archive files. All read; MIME and HTML parsed as
data, not executed. This is documentary source/rights evidence; no
vendor/runtime, lock, manifest, license assignment, new exclusion,
release approval or author outreach.

## Monokai: original publication, possible restrictive license

[Author's article dated 2006-07-15, captured 2007-03-05](https://web.archive.org/web/20070305070728/http://www.monokai.nl/blog/2006/07/15/textmate-color-theme/)
offers the theme for download and invites contributions to improve
Rails support. Footer reads "Some rights reserved 2006 Wimer Hazenberg";
the "Some rights reserved" link points to the Dutch jurisdiction
[Creative Commons Attribution-NonCommercial-ShareAlike 1.0 Netherlands](https://creativecommons.org/licenses/by-nc-sa/1.0/nl/deed.en).
This is a material new restrictive-terms signal. The footer is a site-wide
declaration; it does not explicitly identify the downloadable plist as
the licensed work. The separate plist contains no express grant. Do not
classify the theme as definitively CC BY-NC-SA, do not infer a BSD grant
from the invitation to contribute, and do not infer that the footer
excludes the download. If applicable, NC and SA are not equivalent to
permissive BSD redistribution. Free-of-charge distribution alone does
not resolve either condition. Original scope or alternative grant must
be clarified before permissive public-release signoff.

[Author download captured 2007-03-06](https://web.archive.org/web/20070306172117/http://www.monokai.nl/blog/wp-content/asdev/Monokai.tmTheme).
The outer saved Wayback HTML is a toolbar/frame. A separate nested
text/html MIME part (Content-Location uses 20070306172117if_) contains
a single pre with HTML-escaped XML. Decode the main MIME part and
the nested MIME part separately; extract pre text as UTF-8 preserving
CRLF, then normalize CRLF to LF for comparison (not an assertion of
raw HTTP byte identity).
- Nested HTML: 9631 bytes, SHA-256 9083f1438eba27f72c64e8cf4079966259443771d9d7e1bda195e313b6884331.
- Extracted XML: 6514 bytes, SHA-256 2e6ccbf1a890d850e326d70223b02595dd5442307a32fd602ddf8a525e7a92be,
  Git blob 37631747292c39d24f0101d885528747a4b699cc.
- LF-normalized XML: 6225 bytes, SHA-256 2412e8d5661e9552219bf954209e01bdc0ce8e83150413f7dd4c10aabf2076dd,
  Git blob c7e77687990a26c389a6408783908fc47082fc30.
- 22 settings rows, UUID D8D5E82E-3D5B-46B5-B38E-8C841C21347D.
  Normalized blob equals [pluton1 2009 mirror](https://github.com/pluton1/vibrant-ink-textmate/blob/0ef01203b304de02afdc610d16a8d3c964aa5965/others/Monokai.tmTheme)
  exactly. Hence earlier mirror content now has author-download
  corroboration after explicit newline normalization.

Compare the exact matching Git mirror with Ace (scope whitespace
normalized and hex case folded; complete settings dictionaries,
not just RGB prefixes).
| Pair | Rows | Common scopes | Equal settings |
| --- | --- | ---: | ---: |
| 2007 author download / [2010 Ace import](https://github.com/ajaxorg/ace/blob/cba64d86be96864665b26e109603f021e1141e67/tool/tmthemes/Monokai.tmTheme) | 22 / 22 | 22 | 21 |
| 2007 author download / [current Ace input](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/tool/tmthemes/Monokai.tmTheme) | 22 / 29 | 22 | 21 |

2010 blob fb01ff36d194c6d24a9d68ba6c32ea06e01c109e changes only
global invisibles #3B3A32 and lineHighlight #3E3D32 to #49483E
in settings comparison. Current blob c179cbe2f97509d5f1d96132641e50707c7b223f
restores all six original global values while adding other keys
and seven additional scopes. Strong original lineage; no copyrightability
determination or full converter replay. Earlier no-explicit-grant
finding is updated with a specific unresolved license scope signal.

Retained/elevated/review-open; explicitly treat as priority release
gate. Monokai is application dark default and krTheme fallback.
Existing [author request](https://github.com/Monokai/monokai/issues/2)
should be supplemented, only when authorized, with archive footer
link and a precise question about the original 2006 download and
permission to redistribute/adapt retained Ace material under BSD.
No outreach in this round; no assignment of CC license to whole theme,
no new license file or new SBOM library. If clarification fails,
assess alternative default/fallback and physical curation separately
with maintainer approval. Current Monokai Pro is outside scope.

## Merbivore / Merbivore Soft: 2008 development and author statement

[2008-07-24 repository root](https://web.archive.org/web/20080724123730/http://github.com/mig/tm_themes)
shows seven theme files and no LICENSE or README in the visible root
list at 0fb7c92743cde2ec87770a99df6e250dc4db426f (2008-05-16);
tree a834ed5176054462c5c0cf6f6565fcb14ca3b969, parent
b24ee1e4579ff7a53578e8306dfb355b61f8fc15. Root history shows repository
creation aec38164c82c212010591255c594de3e8c0ed9fe (2008-04-20),
custom Tubster addition 2008-04-23, Bongzilla addition 2008-05-16.
Homepage http://themes.pggbee.com, clone git://github.com/mig/tm_themes.git.
The old HTML contains both public/private explanatory UI strings;
do not infer access restrictions or a general redistribution license
from those template strings.

[Putty file capture 2008-09-08](https://web.archive.org/web/20080908100718/http://github.com/mig/tm_themes/tree/master/Putty.tmTheme)
shows master commit 71325dcb6b10985734963ae5becaab208f52ca6c,
tree 521371199ace11afcb2d4827f1d01890235e739d, parent
476aa50ef6fd21eaf0ce0f956a79a53be86fdc3e; commit dated
2008-08-29 17:27:20 -0700 and message "added theme based on sytax
highlighting on merbivore.com" (sic).
Six other file captures from September 22–23 show master
9a0aa6afe16768309602ba2ba64f288f8f4963c3, tree
b47fe84d27c8c0e92944386ff13df122d08e96b2, parent exactly
71325dcb6b10985734963ae5becaab208f52ca6c, commit dated
2008-09-19 12:10:06 -0700, "added a muted version of merbivore theme".
These are repository HEAD metadata on other files, not recovered
Merbivore plist bytes or a commit diff. Earlier bound on existence
moves from March 2009 to August/September 2008.

[pggbee author blog capture 2009-02-14](https://web.archive.org/web/20090214232053/http://blog.pggbee.com/)
contains [2009-01-14 post](https://web.archive.org/web/20090214232053/http://blog.pggbee.com/post/70479771/merbivore-and-merbivore-soft).
The author reports publishing both favorite themes in the TextMate
Themes Gallery and explicitly says the colors are based on the old
Merbivore wiki site. Links to http://merbivore.com and
http://github.com/mig/color-theme-merbivore (Emacs work in progress).
This is direct author-stated color inspiration, not a general grant.
Combined with R5.6e.2f.1, author attribution strongly corroborated
as Matthew Swasey. Original Railscasts structural relation remains
strong; distinguish author-stated wiki color inspiration from
hypothesized Railscasts scope/settings ancestry. Do not treat
Merbivore as established direct Railscasts derivative only.

Additional public Git research:
- [ezmobius/merbivore](https://github.com/ezmobius/merbivore) metadata
  names merbivore.com; [2008-05-04 initial site CSS](https://github.com/ezmobius/merbivore/blob/3a1678861f9e4668857af9b7e8d0abeebc1a39f5/website/stylesheets/merb.css)
  blob e4f5531b83ee8beee06cc98255da48f89f8c1315 contains site/layout
  and generic pre/code styles, not the identified old wiki scheme.
  No root license identified in the inspected current tree/metadata.
- [ivey/merbivore-blog syntax.css](https://github.com/ivey/merbivore-blog/blob/19632b010024424bd365b6e5cd66eb2548f838f4/public/stylesheets/syntax.css)
  blob 301541aecfef5cdddbdae0b463b822c0a6273ea5 (2008-04-26)
  credits James Wilford and All Hallow's Eve, not the old wiki.
  Root [license.txt](https://github.com/ivey/merbivore-blog/blob/2f7bc7796125c7c43d7fa17b275f7c72fb64ccc7/license.txt)
  blob bd11d3557f8682c2371fc8c285e5928250232641 is MIT for Michael
  Leung and El Draper software. Separate blog application, no
  established exact wiki palette source or permission over Swasey's
  themes. No license import or attribution assignment.
Old wiki source/terms remain open.

All seven uploaded GitHub file views contain parseable XML text:
join pre div.line[id^=LC] text in DOM order with LF, replace HTML
nonbreaking spaces with ordinary spaces for parsing. Do not assert
original Git blob identity because indentation/line endings were
rendered by old GitHub. All are other themes, not Merbivore payloads.
| File | Displayed lines | Settings | Author field |
| --- | ---: | ---: | --- |
| Blackboard Black | 351 | 27 | Domenico Carbotta |
| Bongzilla | 224 | 16 | Domenico Carbotta |
| Friendship Bracelet | 304 | 24 | David Heinemeier Hansson |
| Pastie | 322 | 24 | absent |
| Putty | 276 | 21 | absent |
| Tubster | 281 | 21 | absent |
| Vibrant Tango | 439 | 37 | absent |

No license/copyright/public-domain markers in reconstructed XML.
Repository collection contains works by other authors; no blanket
license conclusion from collection publication or commit author.
Original Merbivore files and original grant still unrecovered.
Existing Railscasts review-only MIT reference remains; no newly
assigned license. Ask Swasey about wiki inspiration, original plist
and own contribution permission, and whether Railscasts settings
were a starting point. Combine Schwartz port/relicensing request
with Vibrant Ink as planned.

## Slate / Cobalt: historical source recovered and compared

Supplied raw Slate.tmtheme (historical author-file lead from R5.6e.2f.1,
http://media.wilsonminer.com/share/textmate/slate/Slate.tmtheme).
9880 bytes, SHA-256 38602475432ca00bee19e031f234b86e85d31dbd7cbe92702b4464524c9e9afb,
Git blob a659888c42b451f36e981bdea7e815894397ec37, UUID
5B697FF1-38A6-4B42-9BF6-84830E816A0D; 35 settings. No author or license
field. Supplied raw bytes are pinned; original download timestamp/HTTP
headers absent, so not proven exact attachment used by Rus in 2006.
Positive original author/lineage evidence already exists in Rus's
Cobalt author credit and earlier Wiki. Source-level comparison,
normalizing scope whitespace and hex case only:

| Comparison | Rows | Common scopes | Equal complete settings |
| --- | --- | ---: | ---: |
| Slate / [Rus original 2006 Cobalt](https://github.com/textmate/themes.tmbundle/blob/1460c67affd930b7ee5d75346719eca10f38e304/Themes/Cobalt.tmTheme) | 35 / 43 | 32 | 14 |
| Slate / [current Ace Cobalt input](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/tool/tmthemes/Cobalt.tmTheme) | 35 / 44 | 28 | 10 |

Common scope order differs. The 14 initial equal settings comprise
string variable, support.constant, two C/C++ preprocessor scopes,
DOCTYPE/XML processing, Meta.tag.A and eight CSS scopes. Current
10 equal are string variable, support.constant and the eight CSS
scopes. Preprocessor/doctype/tag scope identifiers changed; scope
comparison deliberately does not collapse renamed identifiers.
Current literal CSS blob c03a84d41aec8e661a6729bd394e24366343267f
retains #EB939A in support.constant, #9EFFFF in meta.tag (same value
as historical Slate Meta.tag.A and CSS tag-name). Invalid foreground
#F8F8F8 also persists but background changed. Slate global colors
largely changed; current CSS does not encode the full 35-row plist.
The two specifically corresponding retained color roles strengthen
the prior documented derivative relationship, not an assessment of
copyrightable expression or a full converter replay.
Original terms remain open. No new outreach (Miner email already
reported by maintainer and Rus request already filed). Retain/elevated
review-open, supplement existing request only with approval.

## Text Ex Machina / Katzenmilch

Supplied ZIP from historical download lead in Wiki:
http://matthew.ratzloff.name/textmate/TextExMachina.tmTheme.zip.
CRC checks all entries clean. ZIP has one 6401-byte plist, a directory
and 171-byte AppleDouble metadata file (TextEncoding UTF-8); no
license text. ZIP timestamps 2008-03-16 are internal metadata, not
independent proof of publication date. Plist SHA-256
9fb36ff5f715a42139af9f716c1a1ac1f66001024df1397e59489e43352a7edb,
Git blob cf83e83a7c23877f62f4174e8b9f7bef3987dcd9, UUID
1D52A317-43FC-0001-7F76-169092E81006, 22 settings. Exact Git identity
with previously pinned filmgirl 2010 and dmarkow 2010 witnesses.
No author/license field. Wiki attribution to Matthew Ratzloff
corroborates source lead; supplied ZIP has no HTTP capture metadata
so exact original URL acquisition is not independently authenticated.
Earlier Katzenmilch comparison (15 common scopes, zero equal complete
settings) remains applicable without recalculation of the same bytes.
No separate license assignment or claim of clearance. Ratzloff lead
lower priority than Eibbor/Dejean pending retained-material evidence.

## Supplied evidence custody

Original browser MHTML files include third-party material. Keep
originals separately; do not commit them, extracted full theme text,
or repackage as runtime. SHA-256 identifies supplied capture, not
server-authenticated WARC. Raw download files lack HTTP metadata.
MIME extraction: first text/html part, transfer decoded; special
Monokai frame handled separately above. All 13 originals:
| File (abbreviated only for readability) | Bytes | SHA-256 |
| --- | ---: | --- |
| Blackboard Black GitHub MHTML | 120000 | a9b27473d351ed66fca781b455cd6edb389b447182b3ee1b7c9a77ecc448db86 |
| Bongzilla GitHub MHTML | 100500 | 4348e4d4b36bb1db27b65d1345f36d316bd2d3832068baeb806e13bbf430a74e |
| Friendship Bracelet GitHub MHTML | 113126 | 7a32e00afb5caf35134fb37eb13eccb94a37c670a7fc61b379f0ab7950737d32 |
| Pastie GitHub MHTML | 115690 | 52ae36e60f6c7e38e1aa84dd83772b154506196198b908ca3ce3a8370bd6d794 |
| Putty GitHub MHTML | 108987 | 0404ed90da030d48b5d6396b46b93cfb650249e17ed14646d5c3737a1f0b5347 |
| Tubster GitHub MHTML | 109381 | 4ebf0545e689b3f2393f3817841d3dde07e6b31eac331b1de0a2831349461f80 |
| Vibrant Tango GitHub MHTML | 133773 | a9444d0bdcbb6606c97f0e459accd316c97bdaee0b8056f92288f2cc4d39182d |
| mig tm_themes root MHTML | 69735 | 2af45c3edad13652baef1fc05b06d46fa65b8a316d4e6ea1bb0ef730f9acfa68 |
| pggbee.mhtml | 162987 | 9563d001fbe584f7ae9237e3136a19be722c863ca1917d29c1a88a9fab7818a5 |
| Monokai blog MHTML | 84834 | 04172f6eda5f6ab84aa25cd7dfe22c1761c172c8fb5c129098923f871dac61bb |
| monokaiWayback Machine.mhtml | 48611 | 91584b22bb55c6149a2c369c7e2d096515e3214ee9336b7f2076a37de5e71a8c |
| Slate.tmtheme | 9880 | 38602475432ca00bee19e031f234b86e85d31dbd7cbe92702b4464524c9e9afb |
| TextExMachina.tmTheme.zip | 1450 | 093a177b83a7c8b964dac7a58d468706d65ecd834a48814f3eb2340b37c938d0 |

Primary HTML pins (capture timestamps from Snapshot-Content-Location;
not timestamps of author commits):
| View | Snapshot UTC | Decoded bytes | SHA-256 |
| --- | --- | ---: | --- |
| Blackboard Black | 20080922155454 | 72128 | fd1f0aabe2a2a303d1e0c2e948a61ee7924e69f83caf292b1d993f6dc6ac2f83 |
| Bongzilla | 20080922155459 | 54229 | 15169bbf000bf7c932f8af5861d09854c7147467005a08ed6f798d51db4a9c66 |
| Friendship Bracelet | 20080922155505 | 65816 | 9fadb392ccd169bb66056e05cc18a12529d34eb531001cd00b8c062c83094885 |
| Pastie | 20080922155554 | 68245 | e68d8bef6c6ff81991f8c9f42adcd9840498f0adbbd4b910ab53f19b5771e6b7 |
| Putty | 20080908100718 | 62082 | 85043a4131bb20668b0b33ec3050cbdbf8be326e3e73d001ae6c2db3acab8195 |
| Tubster | 20080922155623 | 62431 | ff4a45754be73085018f4559be1517ef90d525ef9999b2f1e3854b43a0c5a8b4 |
| Vibrant Tango | 20080923062627 | 84864 | 3eef8ce98b9a93d6f80e3a0d0eb7593031493a970f4d3ff0d0f7b616db49194b |
| mig repository root | 20080724123730 | 27649 | c75498df6c5d7f6cf9928032a0eaf572c73562f229d619c46afa30230a706b03 |
| pggbee blog | 20090214232053 | 25483 | a0646742df49bcc4d2dcd038bfb7b6d8436da87d3edb7a853538c0bc7a22bf38 |
| Monokai blog | 20070305070728 | 17766 | ffdeee651163eca4ec64c3185a8e78a0f23aee9e2b61d59314e9d8ca113c2564 |
| Monokai outer Wayback | 20070306172117 | 9549 | 9cbb336a3eed5c36c95b177de15eeba8bfa0fa8d920cb1ffea57c02491e9c476 |

All evidence remains review-only; no new library/license ID or
SBOM item. Reproduce comparisons with supplied originals and pinned
Git inputs. Documentary addendum does not introduce an automated
archive-fetch gate or extend URL allowlists; original browser captures
must be retained for independent review. Previous CI success is not
validation of this new commit. No full local suite run or new artifact
content inspection. PR #36/#32 Draft/HOLD; issues #9/#24/#33/#34/#35/#37
remain open.

## Additional Dawn and Merb homepage evidence (2026-12-01)

Baseline `4db1e8dff1c86e80aef69915d209aae3c9dd41f0`: workflows 46686098925 / 46686098388 /
46686098512 all SUCCESS (metadata only). Maintainer reports no
Wayback captures found for themes.pggbee.com, solace.homeip.net,
Merbivore commit 71325dcb and Soft commit 9a0aa6af. This is a bounded
negative search result, not proof no archives exist. Do not repeat
these requests absent new leads. Two additional supplied originals:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| Dawn.tmTheme | 9386 | 5623500a2aa6d8442369e0a44e7de9099fb737dea8392de5ca93072135f86113 |
| Merb _ Looking for a hacker's framework_.mhtml | 113283 | 5672537d046983b6f3fcddd76455b055fc0813e2554ff6e175e347b63526ed38 |

### Dawn

Raw supplied plist, Git blob 5c9d0c5955c77c003466576ec9bb8ea46c0e61b8,
UUID E7E82498-F9EA-49A6-A0D8-12327EA46B01, 31 settings, no author
or explicit license field. Historical Wiki points to grayskies.net;
raw file has no independent HTTP timestamp or acquisition metadata.
Compared against all 13 path-history blob identities in official
textmate/themes.tmbundle; no exact blob match.
Replacing the single literal XML element
`<string>string | punctuation.definition.string</string>` with
`<string>string</string>` produces 9354 bytes and exact historical
Git blob 6f84d88977e02432b69696db17227c6638125053:
[David Powers, 2006-08-13](https://github.com/textmate/themes.tmbundle/blob/4de4cd67024105ce3ce7381d461f6fd4f82a0a8d/Themes/Dawn.tmTheme).
No other bytes change. Reproduce in Python using bytes.replace once
after verifying occurrence count; git blob SHA-1 hashes header
"blob " + decimal byte length + NUL + payload.
The wider string scope appears in official
[2006-09-11 commit](https://github.com/textmate/themes.tmbundle/commit/3350bbb44b912682b2401577f4c57322375bee30),
which also has an extra punctuation row from September 10.
This is strong evidence of the early family, not a proven date
of a standalone author release.

Bounded settings comparison (normalized scope whitespace and hex case):
| Official revision | Rows | Common scopes | Equal complete settings |
| --- | ---: | ---: | ---: |
| 2051f9e0 (2006-08-05) | 33 | 30 | 22 |
| 4de4cd67 (2006-08-13) | 31 | 30 | 30 |
| 657689b1 (2006-09-10) | 32 | 30 | 30 |
| 3350bbb4 (2006-09-11) | 32 | 31 | 31 |
| 0ea11287 (2006-09-12) | 33 | 31 | 31 |
| 8ade77c2 (2007-01-04) | 32 | 31 | 31 |
| 2746dd84 (2008-02-28; exact Ace input) | 32 | 31 | 29 |

Current official/Ace input 12cff9b6e2e9d6e1255678e7af2a685116c5ac32
changes background #F5F5F5 -> #F9F9F9, lineHighlight #5C6C7D12 ->
#2463B41F, selection #7496CF4D -> #275FFF4D, markup.deleted
#B52A1D -> #59140E, and adds punctuation.separator. Same UUID.
29/31 supplied settings unchanged. Preserve Dawn standard review-open;
official contribution and directory permission evidence favorable,
but timing, scope and Twilight lineage remain for R5.6e.2g.
No theme-specific grant inferred from recovered raw file.

### Merb homepage is distinct from Wiki

[Homepage snapshot 2008-09-06 03:53:23 UTC](https://web.archive.org/web/20080906035323/http://merbivore.com/)
browser-saved 2026-12-01 16:09:39 UTC.
Main HTML 16964 decoded bytes, SHA-256
5fc7a3c6f320f91cd33f0b43a1648457a5a6f37159f24968baa3168995532663.
Saved CSS MIME part merb.css?1194280873, 7219 bytes, SHA-256
61feef05298080815743937e5f39cbca997ebf795317003f0f055b62971c8e37.
Browser serialization uses rgb() and archive-rewritten URLs, not
raw upstream CSS. Generic pre rule #222222 background/#FFFFFF
foreground; no token-specific scheme. Footer copyright Ezra
Zygmuntowicz 2008 states Merb released under MIT, not an explicit
grant of website/wiki presentation or Swasey's themes. Crucially
navigation links to the separate http://wiki.merbivore.com/.
The page follows previously examined May 2008 site layout/colors,
not evidence of the old Wiki syntax scheme.

Additional research found [kad3nce/collective](https://github.com/kad3nce/collective),
created April 1 2008, described as extracted from wiki.merbivore.com.
[April 15 README](https://github.com/kad3nce/collective/blob/3d7a85b932247df4ca5ce352f066259866dc34da/README.markdown)
blob 7f4afaa7000001500f1c675d298ba0d732296ace says markup/styling
still resembles that wiki. [April 7 styling](https://github.com/kad3nce/collective/blob/93957529b20acdaa6c2a686aaf7a41066ded53c1/public/stylesheets/merbivore.css)
blob 18be303a5f0adf513c93442fd23950a59e0a8913. Its 13 literal hex RGB
values (expand 3-digit colors, ignore alpha) exactly match May 4
merbivore.com CSS's set; only #FFFFFF overlaps either 19-value
historical Merbivore plist palette. [April 22 Chili Ruby CSS](https://github.com/kad3nce/collective/blob/8f9eaec9de6363c74701cba4719c1afc56595d3e/public/stylesheets/chili/styles/ruby.css)
blob 4c9bb731f978ddf8a46e9b7a9d9e0d4ec884968a contains 9 hex RGB
values, zero overlap with either plist; April 18 change
4e8768c4de81a1cbc67dee8a71c7275e2e6c explicitly approximates
Vibrant Ink, not the recovered Merbivore pair. MIT root
[license added May 9](https://github.com/kad3nce/collective/blob/a8c9e078310d4ac46fac4fd13b57aa82eeead4a0/LICENSE)
blob f88901d9c1dbefa547cfe0ded001a45ad5e84948, Jed Hurt.
No evidence this is the specific old Wiki palette used by Swasey;
do not assign Collective or Chili license to Ace themes.

[merb/old-wiki](https://github.com/merb/old-wiki/tree/22b634a78c7e015c607c9efe0003d63e17eaff6c)
2011-07-19 sole commit: README identifies DokuWiki content archive;
no CSS paths found in inspected tree. pages/about/license.txt
blob a76c5d9ab6d573531df1f8cf8d7b0135446ff0c3 states framework
MIT, copyright Engine Yard 2008. Not proof of old Wiki stylesheet
rights or source. 2008-12-18 [Matt Aimonetti interview](https://rubylearning.github.io/blog/2008/12/18/matt-aimonetti-why-on-earth-would-you-ignore-merb/)
states Wiki was rewritten for Merb 1.0; later captures may not
represent the pre-August-2008 Wiki. Direct pre-2008-08-29
wiki.merbivore.com capture and token CSS remain the precise lead.
Exact Swasey source and license still open. No new outreach,
license designation, vendor changes, or release approval.

These two originals are retained privately; no archived payloads
committed. Documentary addendum only, no full local suite or
new artifact content inspection. PR #36/#32 remain Draft/HOLD.

## Additional cosmix publication and Merb screenshot (2026-12-01)

Baseline `63cedd9f6dbc646213d2b08ec2bbe9cbfb085eaa`: workflows 46690626665 / 46690626808 /
46690626824 all SUCCESS (metadata, not artifact content inspection).
Two additional maintainer-supplied originals:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| cosmix.org _ My Favourite TextMate Themes..mhtml | 489735 | be269bec583ce75ddc2d3d30c52827fe0ba5022181f87ed4699f7001193bb6be |
| image.webp (Merb homepage screenshot) | 130878 | 0d7b117f2598f74fd6fd3161263df20ff08f001fe301f50c013b5bb4b90e956b |

### Contemporary TextMate themes publication

[My Favourite TextMate Themes](https://web.archive.org/web/20070918070853/http://blog.cosmix.org/2006/12/19/my-favourite-textmate-themes/)
article dated 2006-12-19, capture 2007-09-18 07:08:53 UTC,
browser-saved 2026-12-01 16:30:37 UTC. Main decoded text/html
47009 bytes, SHA-256
d8c70546df9481a38e79953993fb8e5d99872d239b243dd6466235ab6000b08a.
Parsed MIME and HTML without active execution. Lists Plastic Code
Wrap (plasticstare.com), Vibrant Ink, Monokai and Twilight (described
as distributed with TextMate). Monokai links to the original
2006-07-15 article already recovered. New exact original download lead:
http://encytemedia.com/blog/files/tm-vibrantink-theme-prototype-bundle.zip
([Wayback target](https://web.archive.org/web/20070918070853/http://encytemedia.com/blog/files/tm-vibrantink-theme-prototype-bundle.zip)).
No ZIP or plist MIME part in capture; archive URL unavailable via
web retrieval, exact filename searches did not recover archive bytes.
A historical link is not proof of target capture or permission.
Any future recovery must distinguish Prototype bundle licensing
from Vibrant Ink theme licensing. Contemporary Twilight bundled
distribution is positive context, not independent downstream grant.
Blog footer is cosmix.org copyright/Terms of Use, not theme terms.

Three preserved screenshots, each 462 x 413 RGB after decoding
with Pillow. SHA-256 of decoded MIME PNG bytes, and illustrative
exact pixel counts (whole image including editor chrome):
| PNG | Bytes | SHA-256 | Selected RGB pixel counts |
| --- | ---: | --- | --- |
| vibrantink.png | 57770 | 7bd2830b89f03902cdf0dffc6df97d94a2f5eea2d1f9021379678f12cb36c25f | #000000 128618; #323300 5267; #9933CC 753; #FFCC00 675 |
| twilight.png | 66613 | 01ec5c2d482fc631adda0efad91d74a8c1632fc9cfd87669949e825c2680237a | #141414 127828; #1A1A1A 5480; #5F5A60 760; #9B703F 508 |
| monokai.png | 59152 | a1e0391603dbed6ae15de96c5b46bf59abf6a0051e025769ee83430bcc79e3b2 | #262822 128139; #3E3D32 5272; #75715E 753; #A6E22E 490 |

Count exact RGB triples after Image.open(...).convert("RGB"), no
ICC conversion. These are historical rendered pixel witnesses, not
complete theme settings or exact original XML. Vibrant Ink black
background predates Ace #0F0F0F; #9933CC and #FFCC00 correspond to
earlier inputs. Twilight #141414/#5F5A60/#9B703F occur in pinned
current Ace input a5984e82e22654f4df93363c23f882645e6df3b4.
Monokai rendered background #262822 differs from plist #272822;
do not normalize the difference away or infer a new source variant
from rendered pixels. No screenshot license inferred; not shipped.

### Merb screenshot

User-supplied WebP shows Wayback toolbar selecting 2007-12-12
for http://merbivore.com/ and headline "Looking for a better
framework?". Earlier visual witness of black/green homepage
design, not wiki.merbivore.com, and visible page contains no
syntax-highlighted example or license footer. Exact archive time,
HTML, CSS and HTTP metadata are not available in screenshot.
Do not infer old Wiki syntax scheme from homepage graphics.
Prior bounded negative CSS comparisons stand. No new exact
Merbivore source or grant found; no repeated checks of previously
reported missing archive targets without new leads.

Documentary evidence only. No raw screenshots, MHTML, downloaded
theme payloads or new license files committed. No runtime changes,
new tests, author contact, or changed disposition. Full local
suite and new artifact-content review not performed.
PR #36/#32 remain Draft/HOLD.

## Vibrant Ink original-download archive recovered (2026-12-01)

[Detailed archive analysis](ACE_VIBRANT_INK_RESEARCH.md) supersedes
earlier missing-ZIP finding. Maintainer-supplied
tm-vibrantink-theme-prototype-bundle.zip: 4380 bytes, SHA-256
283b009d54ca286bd56a4be647e6f95ae47b951813cfb91f615ccce8849ede6b.
CRC clean, three regular plist files; theme raw 9942 bytes, exact
Git blob 67d774a6bf8369d6810a2fcdd7543568e5a5f0f1 equals initial
Ace input. No explicit grant in archive; original HTTP capture
metadata not supplied. Separate syntax-addon consent does not
cover color scheme. No raw files committed, no new component or
license assignment; keep elevated review-open.

## Creative Commons Deed custody addendum and independent replay (2026-12-01)

Additional maintainer-supplied original (review-only; not distributed):

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| Creative Commons Deed.mhtml | 157139 | 6162b145febee2c0464ce246b9c18b924f8519f0bc791d820182969580056f4d |

[Deed capture](https://web.archive.org/web/20070701001228/http://creativecommons.org/licenses/by-nc-sa/1.0/nl/).
Snapshot-Content-Location and primary text/html Content-Location both
identify 20070701001228; MHTML Date 2026-12-01 19:16:06 UTC.
Primary transfer-decoded HTML: 24645 bytes, SHA-256
0358be93ce9196af321c69c16109b080688376e451a348721b75c622659b8e8a.
Original bytes hashed and MIME parsed locally without active execution.
Dutch deed identifies Naamsvermelding-NietCommercieel-GelijkDelen 1.0
Nederland; attribution, noncommercial and same-license distribution of
adaptations are stated. The deed is a human-readable summary, not the
full legal code; it does not identify Monokai or the downloadable plist
as a licensed work. It corroborates the nature of the previously
recorded license signal, not its applicability, author authority or
an alternative permissive grant. No license assignment to Monokai.
Keep original MHTML privately; no archived payload or new license
notice shipped.

Additional supplied independent report on exact
`5405dffa531693d9588f1e298717b0667870bd70` (R14): reviewer reports
19/19 received files verified against archive metadata, 18/18
previously documented SHA-256 pins matched, 155/155 content checks
and 45/45 consistency checks passed. Reviewer independently replayed
Monokai lineage and footer/deed evidence, Vibrant Ink ZIP/CRC and
exact initial Ace input, Dawn, Slate/Cobalt and other archive
comparisons. 26/27 external blob checks passed; the exception was
a moved cobalt.css path on current master, retained color roles
checked in vendor bytes. Do not equate this with a full replay of
every external endpoint. Reviewer reports 253 pytest +1657 subtests
with pinned npm archive and no skips. Scoped PASS, no P1–P3, one P4
(unpinned deed), no merge or license clearance. This addendum
addresses that P4 by pinning both original and decoded HTML; new
exact-HEAD CI/review pending.

The previously pinned Merb homepage image.webp (130878 bytes,
SHA-256 0d7b117f2598f74fd6fd3161263df20ff08f001fe301f50c013b5bb4b90e956b)
was not included in the reviewer transfer. Its independent content
verification remains open; it is a homepage visual witness, not
evidence of the old Wiki syntax scheme. Archive replay substantially
addresses earlier custody gaps for the 19 received files, but the
other reviewer's independent replay and screenshot remain outstanding.
The report corroborates the deed target and historical article
findings; it does not explicitly report a separate extraction of the
article's exact href, so do not mark that specific check complete
solely on this summary. No public archive URL, private contact data,
raw originals, new outreach, exclusion or runtime change. All
dispositions and release gates unchanged.

## R5.6e.4 — Slate author response (2026-12-02)

Maintainer supplied a one-page PDF export of the private email reply
from Wilson Miner, displayed date 2026-12-02 02:52 (export does not
state timezone). Original supplied PDF: 60504 bytes, SHA-256
`f9c6361929572484f694b2c82b20f516ba9725339f4ebe69b0c368250fb9b641`.
File read locally and text extracted directly. Private evidence retained
outside repository; no email addresses, full message, raw PDF, or
private download link published. This is a pin of the supplied export,
not original RFC 5322 message bytes, independently authenticated
sender headers or DKIM verification. Preserve originals privately for
restricted independent review; do not infer authorization to publish
the correspondence.

Miner confirms that he did not attach a license when sharing Slate
in 2005 and no longer holds a copy of the original file. He grants
permission to use, modify and redistribute original Slate material
under MIT to the extent he holds rights in that material. Preferred
credit: **Slate theme by Wilson Miner**. This is a new express scoped
grant, not evidence that the 2005 publication originally carried MIT.
MIT permits commercial redistribution subject to its conditions.
No assertion of rights over another person's material.

The previously pinned supplied Slate file (9880 bytes, SHA-256
38602475432ca00bee19e031f234b86e85d31dbd7cbe92702b4464524c9e9afb)
and historical Cobalt comparisons remain the retained-material basis.
Miner did not independently verify those specific recovered bytes.
The grant covers original Slate material, not a blanket grant over
Cobalt, Rus's additions, Ace wrappers or independently owned graphics.
The original file custody limitation remains unchanged.

Proposed disposition: resolve the Miner-owned original Slate permission
question at author-side scope, pending independent review of evidence
and attribution. Preserve Cobalt elevated/retained-review-open,
including separate Rus/official TextMate grant scope and Ace history.
[Existing Rus request](https://github.com/textmate/themes.tmbundle/issues/16)
had no comments at verification. Final MIT notice text with requested
credit, scoped source mapping and inventory/NOTICE reconciliation
require independent review before implementation/acceptance; do not
invent copyright year or assign MIT to entire Cobalt. No runtime,
notice, SBOM, component or canonical disposition changes in this
receipt checkpoint. No additional outreach sent.

### Original EML custody and authentication evidence (2026-12-02)

Maintainer supplied the original exported RFC 5322/MIME message in
addition to the previously pinned PDF. Raw EML: 12579 bytes, SHA-256
`999774748e3264a2fac9c8b692a97346b8675afe6c9f33bcc6c633ba378721b8`.
225 CRLF line endings; Python email BytesParser (default policy) reported
no top-level defects. Multipart/alternative contains decoded text/plain
(2117 bytes) and text/html (2790 bytes). Plain-text grant agrees with
the PDF. The quoted original inquiry explicitly concerns original Slate
material retained in the Ace Cobalt adaptation, including the requested
MIT/BSD/permissive grant to the extent Miner holds rights. In-Reply-To
and References agree within this message; the separate original sent
message has not been independently matched. Date header:
2026-12-02 00:52:31 +01:00 = 2026-12-01 23:52:31 UTC =
2026-12-02 02:52:31 +03:00 (consistent with PDF display). Receiving
header timestamp: 2026-12-01 23:52:33 UTC.

The preserved mx.google.com Authentication-Results reports DKIM pass
(aligned wilsonminer.com, selector google), SPF pass, DMARC pass
(policy none), ARC pass (i=1). ARC-Authentication-Results i=2 reports
the same. These are receiving-server assertions present in the supplied
export, not newly executed independent SPF/DMARC/ARC validation.

Locally recomputed relaxed body canonicalization directly over raw
MIME bytes (no transfer decoding for this check): split at first
CRLF CRLF, collapse runs of SP/TAB in each body line to SP, remove
trailing SP/TAB, drop trailing empty lines and terminate with one
CRLF; SHA-256 then base64. Result:
`qFWk1n+iofVxKqNqQaC2goHGxIOtjKH3gXgpCksaCtA=`.
Matches all four stored bh tags: sender DKIM-Signature,
X-Google-DKIM-Signature, and ARC-Message-Signature i=1 and i=2.
All four declare relaxed/relaxed and rsa-sha256, no l= body-length
limit. This verifies consistency of the supplied body with the stored
hash tags, not RSA signature authenticity or header integrity.
Sender DKIM t=1796169153, x=1796773953 (2026-12-08 23:52:33 UTC).
Attempted public DNS TXT lookup of google._domainkey.wilsonminer.com
through HTTPS DNS resolver; unavailable in this environment (web
access failure and local DNS resolution failure). No public key
retrieved and no independent RSA or full ARC chain verification.
Independent reviewer should preserve original bytes, capture dated DNS
key evidence if available, verify signed headers/body with a DKIM
implementation and record exact method/time and any expiration
limitation. Do not equate body hash match or receiving-server PASS
with independent signature verification.

Original PDF and EML remain private evidence for restricted reviewer
access; only digest, scoped grant and technical verification summary
recorded. No raw email, message IDs, addresses, transport IPs, signatures
or private download links published. Scope of the MIT grant and
requested attribution unchanged. Cobalt remains elevated and
retained-review-open; independent review and scoped MIT notice
integration remain pending. No change to canonical dispositions,
runtime, NOTICE, embedded inventory or SBOM. No additional outreach.

## R5.6e.4b — Slate MIT attribution integration (2026-12-02)

Implement the new author permission recorded above, without historical
license inference or clearance for Cobalt as a whole. Rechecked
Rus's 2006 Cobalt credit (21aea24e85732c2d588db8de8d32190a73c6c1d2),
current Ace Cobalt input (3c685f253c723122c55800f7ce7ee7374963c428)
and current CSS (c03a84d41aec8e661a6729bd394e24366343267f)
at pinned Git URLs. Both CSS roles explicitly present in source and
delivered JS (Git blob e700e60aa7b0b08828e66d5cabcd4f40285d0df4):
support.constant #EB939A and meta.tag #9EFFFF. The earlier supplied
Slate input pin and 32/14, 28/10 scope comparisons remain the basis;
the private Slate source was not re-read in this increment. No claim
of a complete generated CSS reconstruction or copyrightability of
individual colors.

New embedded record ace-theme-slate-original is an unversioned scoped
source-family attribution (kind library per existing BOM convention,
status partial, ecosystem null, MIT), not a newly installed dependency.
Only vendor/ace/theme-cobalt.js is mapped, with two exact selector/color
markers. Public Git evidence establishes lineage; private grant
custody is separately documented here, not a fictional public pin.
NOTICE adds the requested credit and Copyright (c) Wilson Miner
for original Slate material (no invented year), read together with
the existing complete SPDX MIT standard text
third_party/licenses/embedded/gruvbox-original-mit-standard-reference.txt
(SHA-256 b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5).
This deliberately reuses the already pinned unmodified template,
following the Gruvbox/Smeagol split notice convention; no historical
Slate LICENSE is asserted and no new notice source kind is introduced.
The filename reflects the original use of the shared license text.
The assembled notice is the holder-specific NOTICE plus that template.
No raw correspondence or private data published.

Canonical matrix and clarification plan now map the additional component
but preserve retained/elevated/review-open. Contact status
attribution-integrated-review-pending. Expected source inventory:
53 embedded records, 77 embedded notice files, 59 SBOM components
(prior 52/77/58; one attribution identity, no new notice file or OSV
package query). Counts are expected until exact-HEAD artifact review.
No change to vendor bytes, worker profile, package lock, runtime or
other theme dispositions. Added regression tests for exact retained
markers, notice pin/credit/scope, partial MIT BOM without version/PURL
or OSV query, and matrix consistency. Prior exact HEAD
`d177680bf034e735b7df583ac714df53d91cc4d3` workflows [offline](https://github.com/undel-gh/hass-configurator/actions/runs/46852071869),
[rehearsal](https://github.com/undel-gh/hass-configurator/actions/runs/46852072035),
[native/rebuild](https://github.com/undel-gh/hass-configurator/actions/runs/46852071894)
all SUCCESS (metadata only). New HEAD CI and accumulated independent
review pending; no full RSA verification, Rus permission or final
license clearance. PR #36/#32 Draft/HOLD.

## R5.6e.4c — Vibrant Ink private author response and custody (2026-12-03)

Maintainer supplied original EML, not a PDF, for Justin Palmer's
reply. File 14165 bytes, SHA-256
f42e66486c77209cde11d9c9cf2a43a7d5e3eb3bc32052dd466376377348c753.
Locally re-read the exact bytes with Python email BytesParser
(default policy), no top-level defects. Multipart/alternative
contains text/plain (2765 decoded bytes) and text/html (3650).
Date header 2026-12-02 09:20:18 -0600 = 15:20:18 UTC.
Receiving header timestamp 2026-12-02 15:20:30 UTC.
In-Reply-To and References agree within the supplied message;
no separate sent-message bytes or independent match. Both decoded
parts agree on the operative permission. Quoted inquiry explicitly
identifies the original 2006 color theme, recovered download ZIP,
exact Ace import and downstream use/modification/commercial
redistribution including Ace derivative; expressly excludes
Prototype/Script.aculo.us syntax resources. Author reply:
"The license is MIT. Feel free to use, copy and distribute as you wish."
No special credit/copyright wording or third-party rights statement
given; MIT scope limited to his own original material.

Preserved mx.google.com Authentication-Results reports DKIM pass
(aligned gmail.com, selector 20260707), SPF pass, DMARC pass,
ARC pass (i=1); ARC-Authentication-Results i=2 agrees.
These are receiving-server assertions within the supplied EML.
Locally recomputed relaxed body SHA-256 over original raw body:
split header/body at first empty line, collapse horizontal
whitespace runs to single space, remove line-end whitespace,
remove trailing empty lines and join with CRLF including terminal
CRLF. Base64 rZvLNc89FLNaocMjIBdDY3RksyUuno/+Pof7g4kxFps=
matches all four stored DKIM/ARC bh values. This verifies body
consistency, not header integrity or independent RSA/ARC validation.
Sender DKIM t=1796224830; x=1796829630 (2026-12-09 15:20:30 UTC).

Supplied independent reviewer 2 report for exact HEAD
fd837e79b2546e1b779bed57d8ed143dcdabbc2b separately reports all
four bh matches and successful full DKIM RSA verification with
dkimpy and public DNS key 20260707._domainkey.gmail.com; also
reports Slate RSA verification with google._domainkey.wilsonminer.com.
Reviewer 1 independently read the EML and verified its SHA-256
and scope. These are supplied reviewer results, not a locally
executed RSA replay. No original reviewer DNS TXT bytes, transcript
or signed review package supplied here. Preserve dated DNS key
evidence and verification transcript privately if available.
DKIM authenticates the signed domain/message, not copyright
ownership or personal identity by itself. Public historical identity
chain is in ACE_AUTHOR_CONTACT_VERIFICATION.md; reviewer 2 reports
matching sender identity. No addresses, full headers, Message-ID,
raw message, private file link or entire correspondence committed.
No fabricated PDF pin; private EML available to reviewers with
maintainer authorization. The earlier Slate local RSA limitation
remains historically accurate; reviewer 2's later reported RSA
result is distinct from it.

Canonical scoped MIT attribution integrated, as documented in
ACE_VIBRANT_INK_RESEARCH.md. Existing full MIT reference reused,
no extra notice file or version/PURL. Original theme grant resolved
at author scope; Schwartz port/relicensing and subsequent changes
remain open. No additional outreach or clearance.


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
