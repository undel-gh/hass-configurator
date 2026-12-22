# R5.6e.2f.1 — Historical TextMate Wiki publication and licensing evidence

Baseline `296cde14843e1453f9db653cdd6abade84c42c85`, 2026-12-01.
Previous Vibrant Ink workflows 46674299266 / 46674299454 / 46674299523
all SUCCESS (workflow metadata, not artifact content inspection).
This is a documentary addendum to individual theme research, not a
license-clearance decision. No runtime, vendor, lock, manifest, notice
file, library identity, exclusion or author outreach.

## Evidence custody and limitations

Maintainer-supplied browser MHTML, "Themes _ UserSubmittedThemes browse — TextMate Wiki.mhtml".
Snapshot-Content-Location:
https://web.archive.org/web/20111114192542/http://wiki.macromates.com/Themes/UserSubmittedThemes
(browser-saved 2026-12-01 15:15:05 UTC, archive timestamp 2011-11-14 19:25:42 UTC).
MHTML 7144825 bytes, SHA-256
3b76c2eb0f78e8d03e7638d4ed5f3bf42a2ffc44e887d3de6eccdd970790a735.
Main MIME text/html part 76399 decoded bytes, SHA-256
21e0f0369c5a2724f9a123cc238c0d2073ec59033aa05861ce2b2f4e6a355e5e.
Parsed MIME and main HTML directly, without running any active content.
Parts include screenshots/styles and ancillary HTML, no standalone
tmTheme or ZIP attachments. Full MHTML is not committed (includes
third-party images and archived HTML); retain the original separately.
Hashes identify the supplied browser capture, not a server-authenticated
original WARC or proof of authenticity of every wiki edit. Direct archive
access unavailable from research environment; independently inspect the
same capture or verify archive links where possible.

The installation section invites downloading tmTheme files and adding
theme images and links. No express general license, copyright notice,
redistribution grant or public-domain declaration found in main HTML's
visible text. Wiki is user-editable; an entry provides contemporary
attribution/publication context, not proof of rights or identity by
itself. Download URLs establish historical pointers, not recovered
payload bytes or proof a target is archived.

## Relevant entries and linked sources

| Wiki entry | Historical attribution / relationship | Original link (as recovered from archived href) | Disposition effect |
| --- | --- | --- | --- |
| Merbivore & Merbivore Soft | Mig; first-person statement about other themes created/customized | http://blog.pggbee.com/ ; http://github.com/mig/tm_themes | New original-author lead, corroborated below |
| monoindustrial | Heading Rob Rix, alias rbrtrx; body explicitly identifies a separate author's unavailable host and mirroring | http://yeahnah.org/files/monoindustrial.tmTheme ; http://solace.homeip.net/ | Rix is historical mirror publisher, not established original author |
| Text Ex Machina | Matthew Ratzloff | http://www.builtfromsource.com/ ; http://matthew.ratzloff.name/textmate/TextExMachina.tmTheme.zip | New Katzenmilch predecessor attribution; exact original input/grant still open |
| Clouds / Clouds Midnight | Fred LeBlanc | http://fredhq.com/projects/clouds | Corroborates author and distribution, not express grant |
| Coal Graal | Bastien Dejean | http://github.com/baskerville | Corroborates earlier research |
| Cobalt | Jacob Rus, loosely based on Slate; TextMate SVN distribution | no direct SVN link in entry | Corroborates historical dependency |
| Slate | Wilson Miner | http://media.wilsonminer.com/share/textmate/slate/Slate.tmtheme | Direct historical author-file lead; no retrieved bytes |
| Dawn | David Powers, reversal of Twilight | http://www.grayskies.net/Dawn.tmTheme | Corroborates author and upstream relationship; use in R5.6e.2g |
| idleFingers | Download | http://idlefingers.co.uk/ | Corroborates known historical source |
| Monokai | author site | http://www.monokai.nl/blog/wp-content/asdev/Monokai.tmTheme | Direct historical original-file lead; no original grant |
| 2morrow / Night / Blue / Eighties / Bright | Chris Kempson | https://github.com/ChrisKempson/Tomorrow-Theme | Corroborates existing family attribution, no change to MIT scope |
| _krTheme | Kenneth Reitz | https://github.com/kennethreitz/textmate-krtheme | Historical distribution, no restoration or grant |
| Bespin | Michael Diolosa, modification of Twilight to resemble Bespin | separate download | Separate downstream theme, not proof of original Ace Bespin source |
| Ruby Blue | Modeled on ruby-lang.org; J. Long repository/blog | http://github.com/jlong/rubyblue ; http://wiseheartdesign.com/articles/2006/03/11/ruby-blue-textmate-theme | Related historical theme, not evidence of a retained Ace payload |

No distinct original Vibrant Ink, iPlastic, Pastel on Dark or Twilight
entry found among inspected theme headings. Upstream Vibrant and
Twilight-derived Bespin/Dawn are not substitutes for original publications.
No claim of exhaustive coverage of every wiki revision.

## Merbivore author corroboration

Wiki links:
- http://dl.getdropbox.com/u/127665/Merbivore.tmTheme
- http://dl.getdropbox.com/u/127665/Merbivore%20Soft.tmTheme
- http://dl.getdropbox.com/u/127665/Merbivore.zip

Dropbox path matches the already documented 2012 installation gist
(3488234). The wiki connects this download path to Mig and pggbee.com.
Historical repository mig/tm_themes returned 404 for repo, history,
and tree; no deletion date inferred. Software Heritage origin and
Wayback target fetches not accessible through available web retrieval.
No original download bytes or LICENSE recovered.

Independent public Git history in [mig/gedit-themes](https://github.com/mig/gedit-themes):
- [2008-03-09 initial commit d3fca939](https://github.com/mig/gedit-themes/commit/d3fca9392825805223f7a55fedc49ca4e60fb7ad),
  author Matt Swasey. Its [railscasts.xml](https://github.com/mig/gedit-themes/blob/d3fca9392825805223f7a55fedc49ca4e60fb7ad/railscasts.xml)
  blob 6e8ae4878c55e994d784163d5cc5d57457f089ff identifies Matthew Swasey
  (2008 copyright), describes a clone of Ryan Bates' RailsCasts TextMate
  theme, and declares GNU Library GPL v2 or later for that specific port.
  This precedes Bates' GitHub initial import 2008-08-14, and proves
  Swasey's documented familiarity with Railscasts before March 2009
  GMate Merbivore witnesses. Background #2b2b2b and other named colors
  corroborate the historical variant, but no direct derivation from
  this GtkSourceView XML to Merbivore is established.
- [2008-06-25 7b9f2e7d](https://github.com/mig/gedit-themes/commit/7b9f2e7d2949decc68aad392a0b57729e5237428),
  author Mig Swasey, adds [vibrant_ink.xml](https://github.com/mig/gedit-themes/blob/7b9f2e7d2949decc68aad392a0b57729e5237428/vibrant_ink.xml)
  blob 9f3a801c6e06f0e03982aa0a4f4b97f5f31f3688, explicitly names Matthew
  Swasey as author of a clone of VibrantInk. No inference of Palmer's
  original grant.
- [2009-02-17 17f932b3](https://github.com/mig/gedit-themes/commit/17f932b3ff0fcacbb015aff5083c7c45f95b02d3)
  commit message signed off by Matthew Swasey with historical
  pggbee.com domain, corroborating Wiki's blog link.

Taken together, strongly corroborated historical attribution to
Mig (Matthew Swasey). Not verified exact original 2009 publication or
ownership of every scope/palette change. Existing Railscasts MIT
review-only notice remains unchanged; do not extend LGPL from the
separate Gtk port to Merbivore or Ace. Update conservative NOTICE
and review record; still retained/elevated/review-open.
First targeted inquiry should now be Swasey, then Schwartz for port
and original acquisition/relicensing, not unrelated converter authors.

## Additional pre-Ace collection witness

Search located [dmarkow/tm_themes initial commit c5c434b2, 2010-10-15](https://github.com/dmarkow/tm_themes/tree/c5c434b2cb660452fd79a4dc8a250ae4e8e7c626).
GitHub metadata fork=false, license=null; this is a separate collection,
not a recovered fork of mig/tm_themes. Exact tree blob identities:
| Path | Git blob |
| --- | --- |
| Merbivore.tmTheme | ce8e56e3ad9d0906bbf9c1987140dc22dc66cf96 |
| Merbivore Soft.tmTheme | 0a4c97cea018e77e834e22c4e749cb9126274038 |
| monoindustrial.tmTheme | 3596802a4ad5740fa2fd608ceddad35fba9d46f4 |
| Text Ex Machina.tmTheme | cf83e83a7c23877f62f4174e8b9f7bef3987dcd9 |
| Railscasts.tmTheme | e5c92726f028162a2a8a953ca3739595bb54c9dd |
| Vibrant Ink.tmTheme | c81a56f3f3aff7040bfbdbc6822c8df10e5a05bb |

All match earlier pinned July 2010 filmgirl witnesses; no new
original grant, exact original acquisition path, or license inferred.
Machine checks in earlier research already cover those exact byte
identities; this addendum records new documentary corroboration,
not new runtime gate or GitHub URL allowlist changes.

## Remaining work

Recover historical linked downloads and author pages where possible:
Mig repo/Dropbox, solace.homeip.net and Rix mirror, Ratzloff archive,
Dawn author file, Slate/Monokai original author files. If maintainer
can access archive targets, preserve exact original raw bytes or MHTML
with capture URLs; do not reconstruct from screenshots. Ask Mig for
original theme terms and Railscasts relationship; ask Rix for original
Mono Industrial author/source/terms, not a grant on another's behalf.
Ratzloff clarification only if retained influence warrants; do not
infer legal obligation from author attribution. Preserve earlier
requests/decisions. Original permissions remain open; no priority
downgrade or release approval. PR #36/#32 Draft/HOLD.

## R5.6e.2f.2 — Author archive follow-up

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) records
13 newly supplied originals, source hashes and bounded comparisons.
Monokai author download and historical CC BY-NC-SA footer recovered;
Merbivore 2008 repository metadata and 2009 author explanation of
old wiki inspiration; Slate plist and Text Ex Machina ZIP recovered.
Historical Mono Industrial original host and Dawn download remain
open. No raw archives committed or new license assignment.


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
