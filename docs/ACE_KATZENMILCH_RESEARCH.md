# R5.6e.2c — Katzenmilch historical lineage and licensing research

Baseline `3ea75c0e73fc6eaff1e8ccd2fc0a946c72652324`, 2026-12-01.
Research and conservative provenance credit only. No rights clearance,
runtime payload change, new exclusion, external contact or release approval.

## Author publication and original input

The [Eibbor repository](https://github.com/eibbors/Bubububububad) has seven
commits on its only returned branch (master). Initial 80cf31662aa83f1f0da55a67214ee071a667a75c
2012-08-18 contains Bubububububad.tmTheme (blob b16c649210642e0e8286b1895464dd1c2270462c).
The author is identified by the public commit/README name Eibbor Srednuas.
9eaa8a2459c8a90658f9640193b7a22d936b862a, 2012-09-29, introduces Katzenmilch.
The final two commits change README/images; current author file, initial
Katzenmilch, Ace input introduced 2014-10-05 and current Ace input have
the same Git blob 3878ffe9c3b7911bc27d6cca60e24661bc496b03.
Author README describes Katzenmilch as a light adaptation of Bubububububad,
and the latter as inspired by Text Ex Machina, Coal Graal and Monokai.
Installation/clone/Package Control instructions and public sharing intent
are positive use/distribution context, not an explicit sublicensable
redistribution or modification grant. No separate license file in the
inspected initial/addition/final trees, no express license in the final
README, current GitHub license metadata null. All three repository issues
were returned. [Issue #1](https://github.com/eibbors/Bubububububad/issues/1)
announces three Atom ports; its only returned comment updates links
(weblancaster), not author permission. No grant in the returned issue
bodies; repository search for license found none. Tags/forks API access
was unavailable in this session; earlier site archives not inspected.

## Predecessor comparison (bounded, not legal clearance)

Bastien Dejean's author repository [Coal Graal](https://github.com/baskerville/Coal-Graal.tmTheme)
has six commits. 4acaa1b729b83badadb74111bbf1af1d3d9a53cc (2010-07-31)
first upload identifies him in its comment. Current default snapshot
33d4a4f43745fb6acad755b172bfd8c7388e3e6a still has identical theme blob.
Initial theme-containing tree has theme, preview README and GPLv3 gpl.txt; the original observation incorrectly omitted the latter. See the R5.9b.10 reassessment below for verified complete history and scope limits. Repository license metadata null. A 2010 third-party collection copy of Text Ex
Machina (filmgirl) has UUID 1D52A317-43FC-0001-7F76-169092E81006, no
author/grant identified in the file; repository describes itself as a
collection. Not the established exact input. Monokai 2010 and 2013 Ace
inputs are historical comparison witnesses, not proof of the particular
version used by Eibbor. See separate Monokai research for rights scope.

Author-side bounded XML row comparison (scope identifiers normalized
for whitespace, hex case only; include global settings row) gives:

| Comparison witness | Witness rows | Common scope identifiers | Equal complete settings dictionaries |
| --- | ---: | ---: | ---: |
| Bubububububad (same author snapshot) | 27 | 27 | 1 |
| Boneyfied (same author snapshot) | 29 | 27 | 1 |
| Coal Graal 2010 | 23 | 23 | 1 |
| Text Ex Machina 2010 collection | 22 | 15 | 0 |
| Monokai 2010 Ace input | 22 | 15 | 0 |
| Monokai 2013 Ace input | 29 | 15 | 0 |

Katzenmilch has 27 rows. All 27 Bubububububad scope identifiers AND
names are equal in the same order. All 23 Coal Graal scope identifiers
AND names match in relative order, including list punctuation,
function.misc/predicate/io and external-symbol categories. Strong
structural evidence beyond a few palette matches; does not establish
precise editing sequence or ownership of conventional scope vocabulary.
Only the invalid settings dictionary matches fully in each of the
three positive comparisons. Its foreground #DFDFD5 and background
#CC1B27 survive in Ace initial/current CSS. Ace's property for the latter
is rbackground-color, not an operative ordinary CSS background property.
Coal Graal selection #6405D0 -> Bubububububad #6405D069 -> Katzenmilch
#6405D044; initial/current Ace CSS rgba(100, 5, 208, 0.27).
This is a specific retained-value relation, not evidence that all Coal
Graal expression or the entire predecessor palette is in the delivered
CSS. No equal full settings dictionary in either Monokai witness or the
Text Ex Machina witness; not a negative finding of all possible
influences or prior versions. No separate Monokai/Text Ex Machina
license inferred from these color/scope comparisons.

## Ace import, converter and embedded graphics

4d88770435f1700b8de66630d97fef8b3d82b890 (2013-10-30, nightwing)
adds initial CSS and Ajax BSD wrapper while modifying converter color
parsing. Converter includes Katzenmilch mapping and preserves existing
hand-modified rules; initial CSS explicitly says generated. Exact
author plist enters repository only at ab6aa3be5c59b2202a737f90b78c488b419a241d
(2014-10-05). Direct input at original 2013 build not independently
recovered; do not claim a full conversion replay. Initial wrapper
4787483dac3b41518a56a8d1f016f5de9cdb88bc has Ajax BSD header.
The directory permission text (08f1380...) and CLA-before-acceptance
policy (c44edcb...) exist at both relevant commits. They are positive
upstream distribution/quality evidence, not proof Eibbor or Dejean
gave the necessary authority or executed an Ace CLA. Search of Ace
issues and commits for Katzenmilch/Bubububububad yielded no relevant
permission or import PR beyond historical path history; not exhaustive.

Initial 2013 CSS and 2015 cleanup commit 6d3de383c09b7cf59bfd523908ac28a0d10d9473 (CSS blob 659f7fa6b8d9798dc15c00e67b57b00ad8a3ca1d)
contain no PNG data URIs. Exact parent 17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612
of 2022 commit f1f6517a30d6819d1c8ca045744cdeb2925ccf0a (PR #4895)
contains no PNG URI; patch adds both indent-guide and active-indent-guide
PNGs. Its resulting CSS blob equals Ace 1.45.2 current CSS, 83322ad4...
Thus graphics are separate later Ace additions, not embedded in the
author's original plist. No new claim of independent graphic origin
or author-specific rights. Prior approved delivered ICC scan has zero
ICC hits; no new ICC remediation needed. Current delivered theme JS and
Ace builds minified JS both have blob 5571532dfa8168f9c092d920780c9af72dccda8f.
No runtime transform or binary graphic removal proposed.

## Other distribution leads and limits

[Package Control listing](https://packagecontrol.io/packages/Bubububububad%20and%20Boneyfied%20Color%20Schemes)
repeats author's sharing/installation context. [SoDaReloaded](https://github.com/michael-jahn-dev/SoDaReloaded-Theme)
identifies Katzenmilch and Boneyfied as demo color schemes available from
the separate package. Its CC BY-SA 3.0 statement concerns SoDaReloaded;
not evidence for the original Katzenmilch license. Atom-inspired ports
and later collection/port licensing cannot supply original rights
without source-specific authority. No exact original Text Ex Machina
author or grant established in that bounded search (see subsequent addenda). Forks, tags, web
archives, source-author private correspondence and executed CLA not
inspected. No author outreach sent.

## Pinned documentary evidence additions

- [eibbors/Bubububububad / Katzenmilch.tmTheme](https://github.com/eibbors/Bubububububad/blob/9eaa8a2459c8a90658f9640193b7a22d936b862a/Katzenmilch.tmTheme) — `3878ffe9c3b7911bc27d6cca60e24661bc496b03`, marker `Katzen-Milch`
- [eibbors/Bubububububad / Bubububububad.tmTheme](https://github.com/eibbors/Bubububububad/blob/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75/Bubububububad.tmTheme) — `45572b337d1c35bf8b651b598dd9093b899a56da`, marker `#CC1B27`
- [eibbors/Bubububububad / Boneyfied.tmTheme](https://github.com/eibbors/Bubububububad/blob/20ba138d01d179f8ee1bfa97e9a4fe8b328d1a75/Boneyfied.tmTheme) — `d5ed6036e9a516b64f54353dbc1be0d11329025c`, marker `#CC1B27`
- [Coal Graal author snapshot](https://github.com/baskerville/Coal-Graal.tmTheme/blob/4acaa1b729b83badadb74111bbf1af1d3d9a53cc/Coal%20Graal.tmTheme) — `599f2e9aa4d62eb2f0f99aed493aef953f104ea5`, marker `Bastien Dejean`
- [Coal Graal README](https://github.com/baskerville/Coal-Graal.tmTheme/blob/4acaa1b729b83badadb74111bbf1af1d3d9a53cc/README.mdown) — `68cb363839626e33c1dc4ac203dd69d49133b96d`, marker `Coal Graal TextMate Theme`
- [Text Ex Machina 2010 collection](https://github.com/filmgirl/TextMate-Themes/blob/5f55dce00d448310305538795424ad352258ef47/Text%20Ex%20Machina.tmTheme) — `cf83e83a7c23877f62f4174e8b9f7bef3987dcd9`, marker `1D52A317-43FC-0001-7F76-169092E81006`
- [Monokai 2010 Ace input](https://github.com/ajaxorg/ace/blob/cba64d86be96864665b26e109603f021e1141e67/tool/tmthemes/Monokai.tmTheme) — `fb01ff36d194c6d24a9d68ba6c32ea06e01c109e`, marker `Monokai`
- [Monokai 2013 Ace input](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/tool/tmthemes/Monokai.tmTheme) — `c179cbe2f97509d5f1d96132641e50707c7b223f`, marker `Monokai`
- [Ace initial CSS](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/lib/ace/theme/katzenmilch.css) — `e2526b93e20ea1bcd9d8673928d62951a9bdb33c`, marker `rbackground-color: #CC1B27`
- [Ace converter](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/tool/tmtheme.js) — `003748a36cf0b043f58fbc83f9e3a5f0ee68580c`, marker `Katzenmilch`
- [Ace directory LICENSE](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/tool/tmthemes/LICENSE) — `08f1380f3a9bce3135253bc69f5861dec3dcae17`, marker `Permission to copy`
- [Ace contribution policy](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/CONTRIBUTING.md) — `c44edcb03f4dad8762678dab9332749558798da3`, marker `Contributors License Agreement`
- [Ace pre-2022 guides CSS](https://github.com/ajaxorg/ace/blob/17cce9b9f6b4d3dc7a99003e9a72f09e72ffe612/src/theme/katzenmilch.css.js) — `9f6660a878f57f6bc0cf429925d3ccfa61a59cae`, marker `module.exports`
- [Ace post-2022 guides CSS](https://github.com/ajaxorg/ace/blob/f1f6517a30d6819d1c8ca045744cdeb2925ccf0a/src/theme/katzenmilch.css.js) — `83322ad4dcd62c621613096595473e29ccf27963`, marker `ace_indent-guide-active`

New research function in audit_external_themes.py pins the original,
historical and current inputs, comparison witnesses, converter, directory
terms, policy and 2022 CSS boundary; structured plist comparisons and
retained value assertions fail closed on changed evidence. The report
is connected to the existing native research entry point. Local
synthetic test added; full Python/networked CI and independent review
pending. No new library, license ID, version, PURL or license notice
file. Existing NOTICE receives conservative original author/source
credit, not a purported grant. Theme remains elevated / retained-review-open.
Proposed consolidated clarification: ask Eibbor about original scheme and
Katzenmilch permission covering Ace-derived CSS and downstream
redistribution, exact inputs and authority over predecessors; ask Dejean
about Coal Graal and permitted derivative/distribution scope if still
needed. No contact until maintainer-approved consolidated round.
Optional-theme exclusion may be assessed separately; no authorization.
PR #36/#32 Draft/HOLD; issues #9/#24/#33/#34/#35/#37 remain open.

## R5.6e.2f.1 — Historical wiki addendum

[Wiki evidence](ACE_TEXTMATE_WIKI_RESEARCH.md) attributes Text Ex Machina
to Matthew Ratzloff and links builtfromsource.com and original archive
http://matthew.ratzloff.name/textmate/TextExMachina.tmTheme.zip.
Original download not recovered; no grant or exact input identity
established. Coal Graal/Bastien Dejean attribution independently
corroborated. The earlier bounded settings comparison remains valid.
No new license assignment or claim of clearance.

## R5.6e.2f.2 — Text Ex Machina source archive recovered

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) verifies
supplied ZIP CRC and exact 6401-byte plist blob
cf83e83a7c23877f62f4174e8b9f7bef3987dcd9 matching earlier comparison
witnesses. The remaining entry is AppleDouble metadata, not license
text. No explicit grant, raw HTTP provenance unavailable. Prior
15 common scopes/zero equal settings remains valid on exact same
bytes. Attribution to Matthew Ratzloff supported by historical Wiki;
no new component/notice or priority change.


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
