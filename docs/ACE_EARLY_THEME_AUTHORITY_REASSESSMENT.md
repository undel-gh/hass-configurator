# R5.9b.5 — Earliest Ace TextMate/Eclipse CSS authority and historical BSD transition

2026-12-22. Research baseline `08a062c3d94b1440d3260d55010ea42ddba335b2`.
Evidence refinement, not final license clearance. No runtime, distribution,
component, notice, license, SBOM, preference or outreach change.

## Earliest independent Ace CSS lineage

The immutable [initial repository commit](https://github.com/ajaxorg/ace/commit/7e462ec372892733c3220df734c4d0a3acb34a49)
(2010-04-02) has no parents, is authored by Fabian Jakobs and contains
`editor.html` with his explicit author metadata and inline CSS. The
[2010-04-06 extraction](https://github.com/ajaxorg/ace/commit/d1ba11811db1b91f187320724a3fe93dfd47e169)
creates `editor.css` (blob `ceebf7930f48109e98d32acedeceaf3c045c18cb`).
Its direct parent's HTML style has 12 flat selector occurrences; the
extracted CSS also has 12, 8 matching selectors and 8 equal blocks under
the bounded normalization. This is a refactor, not a byte-identical extraction.
The root stylesheet moves to `css/editor.css` on 2010-04-12
([72b556ef](https://github.com/ajaxorg/ace/commit/72b556efaac1364776121393a1fee5e9eee49694)).
The April 6 stylesheet already uses the RGB string color later present in
TextMate. The original HTML and early separate CSS are not licensed by
a root LICENSE in the inspected trees; no bounded copyright/license
markers appear within the selected first CSS bodies.

On [2010-04-19](https://github.com/ajaxorg/ace/commit/a9e2986121b827784ac398a1f3219b174556ce2a)
Jakobs splits the general CSS into common styling and `css/tm.css`,
blob `b9d8dfd2f8ea141b144687e144af1c86400b7043`. Its direct-parent
`css/editor.css` blob is `79d7ac30cb` (full pin in JSON).
The parent has 23 selector occurrences, new theme 19, all 19 shared,
11 equal blocks. For example, selection positioning remains in common CSS
while the background moves into the theme. TextMate's initial keyword,
string, comment and documentation colors already occur in the direct
parent. This moves the earliest established TextMate CSS lineage from
September 2010 to April, before the separately imported Mac Classic input.
R5.9b.4's input-specific grant is relevant but is not the license of this
early CSS.

On [2010-04-26](https://github.com/ajaxorg/ace/commit/fe837c321a2c1fba90ca62cc77386ed6cd7532c5)
Jakobs adds `css/eclipse.css`, blob
`5206e22a30f0a4647db7e8c09c3aab394a1d9e7d`. Its direct parent
has `css/tm.css` and `css/editor.css`. The same-parent tm sheet has 23
selector occurrences, Eclipse 22, 19 shared, 9 equal blocks after removing
only observed old `.ace_` spelling in the early comparison. There are
different keyword, string and comment colors and two initial
`rbg(...)` spellings; they are not silently corrected to `rgb(...)`.
This is positive evidence for a common Ace CSS scaffold and author-led
adaptation, not proof of an external Eclipse stylesheet or an exact
reproduction of the Eclipse IDE. No EPL component or notice is inferred.

## License chronology and content continuity

| Event | Evidence | Scope |
|---|---|---|
| 2010-09-22 | [6f8f346e](https://github.com/ajaxorg/ace/commit/6f8f346e408d0f9afb879e085452cc11d49ba314), Mike de Boer | First root LICENSE in inspected path history, LGPL **version 3** text; both theme CSS blobs unchanged from direct parent. No proof of the terms of April publication. |
| 2010-11-18 | [bb6854ae](https://github.com/ajaxorg/ace/commit/bb6854aeeb62efd0a5bf084175c170b100bcaa3c), Joe Walker | Both wrappers declare MPL 1.1/GPL 2.0/LGPL 2.1, name Ajax.org Services B.V. as initial developer and Fabian Jakobs as contributor, load their separate CSS. Root still contains the prior LGPL v3 body; do not conflate terms. |
| 2011-01-12–15 | [03cf6c84](https://github.com/ajaxorg/ace/commit/03cf6c84fbb242edfef4464dd592dc40ac0341e8), [1d45d8ba](https://github.com/ajaxorg/ace/commit/1d45d8baad837bbc6f9c8b71ee9844735cd8a7df), [76445227](https://github.com/ajaxorg/ace/commit/764452278351179b8c6c36666eb59814b72c9786) | Root explicit tri-license and MPL text; Jakobs corrects company name to Ajax.org B.V. in headers. Correction is evidence of declared corporate authority, not a corporate transfer or employment instrument. |
| 2011-02-15 | [db757582](https://github.com/ajaxorg/ace/commit/db7575829c87ccfa7407b2162220cd3d7d580d53), Julian Viereck | Both CSS bodies moved into JS under the corrected tri-license header. TextMate 34/34 normalized blocks and line sequence equal except trailing whitespace; Eclipse 19/21 old blocks equal, two gutter modifications and one new gutter-cell rule. |
| 2012-05-11 | [8a3e7b0f](https://github.com/ajaxorg/ace/commit/8a3e7b0f00e7cf7e0f10e693f0502a3da6920576) | Both standalone CSS bodies exactly equal after bounded reversal of the preceding literal's backslash/LF continuation; no old JS executed. |
| 2012-09-06 | [40aeec69](https://github.com/ajaxorg/ace/commit/40aeec694afb076eb0929eadb57b7e4020158bf0), Lennart Kats | BSD root LICENSE sole root-tree entry delta, exact same blob as pinned Ace 1.45.2 LICENSE (`4760be2a6220cf545129b233e20574f2a7bb630e`); both theme CSS unchanged. |
| 2012-09-06 | [8b971619](https://github.com/ajaxorg/ace/commit/8b971619b73f23df37c8ef915bd76d656b711943), Lennart Kats | Both wrappers switch to Ajax.org BSD headers, unchanged executable wrapper bodies; both CSS blobs unchanged from before root change through after wrapper change. |
| 2012-09-07 | [Cloud9 developer evangelist Matt Pardee, Mozilla Hacks: Ace 1.0](https://hacks.mozilla.org/2012/09/the-ace-editor-hits-v1-0/) | Contemporaneous public explanation explicitly identifies the project's transition from Mozilla tri-license to New BSD on September 7 and both communities' roles. Corroborates intentional project-level transition; not a contributor-specific list of consents. |

The old source is not inferred to have been BSD in April 2010. The exact
later inline CSS grant and split/transition witnesses are materially
stronger than relying on an isolated JS wrapper header. The declared
initial developer name, direct author history and corporate correction
create affirmative evidence of original Ace project authority. They do
**not** establish title to every contribution, an executed individual
CLA, a universal third-party relicense, or the absence of earlier
unpublished material. The April colors/scaffold and later contribution
rights are separate from imported theme source rights and later images.
The exact public issue [Ace #6038](https://github.com/ajaxorg/ace/issues/6038)
was still open with zero comments at this check. No new request sent.

## Retained expression and research gates

The selected earliest roles are mapped to current explicit selector/property
pairs without pretending equivalence of the entire cascade. TextMate
retains seven of seven selected early color/background values (keyword,
string, comment, documentation comment, documentation tag, XML PE,
selection). Eclipse retains six of seven; ordinary comment color changed
from RGB(63,127,95) to RGB(113,150,130). The success criterion is a
bounded value correspondence, not uniqueness or legal protectability.
The pinned 1.45.2 `src/theme/textmate-css.js` literal is exactly equal
to the delivered `ace/theme/textmate-css` literal within `ace.js`;
`theme-textmate.js` is a wrapper, not the standalone CSS carrier.
The Eclipse literal also exactly matches delivered `theme-eclipse.js`.
Only the observed escaped LF is decoded.

`ace-early-theme-authority.json`: 20 exact unsigned commit preimages
(including two zero-terminal-LF messages), 50 complete immediate tree
preimages, 54 path-to-blob observations (35 distinct blobs). The
standalone research runner checks their graph, eight direct-parent
pairs, bounded root rights-file absence, file paths and Git blob SHA-1,
and reports actual SHA-256, source identities and relationship results.
It reports the exact executing checkout. Local replay used independently
retrieved base64 source bytes, checked against each Git blob. CI fetches
immutable raw paths and persists its report under
`ace-native-payload-research/early-ace-theme-authority.json`.
No source bodies are added to the application or used as runtime inputs.
Tests exercise tampered commit/tree/blob, omitted witness, repeated
declarations, inline and carrier escape boundaries.

## Disposition

- TextMate: retain core-linked review. Source origin and transition
  materially strengthened; contributor/title and independently evaluated
  retained scope remain open. No automatic new license or notice.
- Eclipse: retain standard review with affirmative direct Ace evidence;
  current/earlier source and scope gate remains. Shared guide graphics
  and subsequent contributors are separate.
- Cloud9 Day: linked TextMate authority evidence only, not a distinct
  grant. Dreamweaver's different contributor and inactive import path
  remain separate; no new conclusion for it.
- Official TextMate theme families: R5.9b.4 scoped permission remains;
  general Ace BSD transition evidence cannot relicense inherited third-party
  material. Do not equate any original theme's grant with later ports.
- No changes to canonical priorities, dispositions, contacts, product
  bytes, notices, component identities, or package metadata. No final
  legal or independent review, no new physical exclusion, no merge.

Previous checkpoint R5.9b.4 exact HEAD CI 9/9 successful. Actual native
ZIP artifact 17538022617 was downloaded, SHA-256
`dff0f5e480a98189a2e9858315d94e094da807efe729f38899ff803fe9f3762d`
matched published metadata, all CRC entries passed, and the contained
SVN authority report binds to the B4 HEAD and confirms 20 commits, 32
trees, 8 crossed official trees, 15 file observations and 5 exact
initial imports. This is not an independent review of all artifacts.

PR #36 and #32 remain Draft/HOLD; issues #9, #24, #33–#35, #37 and
P1/AT-12/public-release/real HAOS gates remain unaffected.
