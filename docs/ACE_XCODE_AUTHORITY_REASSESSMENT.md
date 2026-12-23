# R5.9b.13 — Xcode original contribution authority and historical downstream licensing scope

2026-12-23. Research-only continuation of R5.6a. No new license
designation, author outreach, runtime change or clearance.

## Author publication and original source scope

[Carmine Paolino's July 30, 2010 Stack Overflow answer](https://stackoverflow.com/a/3370932)
identifies his own creation and links the old earcar/xcode-default.tmtheme
URL, which redirects to the current archived crmne repository. Answer
timestamp 11:17 UTC, after the first Git author timestamp 10:32:08 UTC.
The answer has a later edit; it is present first-person publication
evidence, not a contemporaneous archived HTTP response or grant of
rights to the linked file. A separate earlier answer suggests
duplicating and recoloring a TextMate theme; it is not Paolino's
statement that he followed that method.

[Initial commit](https://github.com/crmne/xcode-default.tmtheme/commit/f6ccc8166a1bc198788b46943ee3fae95abf32c6)
and [August 17 final commit](https://github.com/crmne/xcode-default.tmtheme/commit/88df84daf46d6d5e57742f5c9e82ac0a408cbd67)
reconstruct exactly. Both complete root trees contain only the
README and theme; no explicit rights marker, separate license,
or companion file. README identifies visual basis in the default
Xcode theme; plist comment explicitly credits Carmine Paolino.
Same UUID throughout. Both versions have 21 ordered settings;
19 identical, two precise additions in the final version:

| Scope | July | August |
| --- | --- | --- |
| entity.name.tag | empty | #790EAD |
| entity.other.attribute-name | empty | #450084 |

The final 2010 plist `c7b5072cd31169ec9582bab8de3e007adfaede01`
is byte-identical to both unrebased/rebased first Ace PR source,
the later merged PR import, and current Ace 1.45.2 input.
July initial plist is not the Ace input.

The contemporaneous TextMate Mac Classic and Dawn inputs from the
2010 Ace import provide bounded negative comparisons. July Xcode
shares 13 and 6 exact scope rows respectively; zero complete
settings matches, 5 and 1 common HEX field values. Mac Classic
common scope order differs; Dawn common order agrees. This does
not demonstrate an exact source file or rule out use of a
different TextMate template. No Apple Xcode proprietary theme
file has been identified as the Ace input. Appearance, plist
format/Apple DTD and color similarities are not evidence of
copied proprietary code or Apple permission. No finding of
independent creation *from scratch*, protectability or infringement.

The existing [author clarification issue #49](https://github.com/crmne/jekyll-vitepress-theme/issues/49)
remains open, zero comments at this check. It already asks about
independent recreation, original-input rights and preferred
attribution. No duplicate outreach; do not contact Apple absent
specific proprietary source evidence.

## Historical fork and MIT boundary

[ElDeveloper/xcode-theme](https://github.com/ElDeveloper/xcode-theme)
is reported by the repository API as a fork of Paolino's repo,
created August 18, 2012. Its history includes the first two
Paolino commits and a separate [Adam Lickel November 1, 2011
commit](https://github.com/ElDeveloper/xcode-theme/commit/55471b5557c87a18d0fa60e475e8b33c8f0a3457).
All 21 Paolino settings remain exact in the Lickel revision,
with three appended markup settings (quotation, list, heading).
This is a preserved separate contributor's adaptation, not part
of the original Paolino commit or Ace's exact imported plist.

[Yoshiki's first August 2012 color edit](https://github.com/ElDeveloper/xcode-theme/commit/b5bdae77071caccb20c125f22f3e309d072ffcb9)
contains a malformed plist dictionary (missing key and surplus
angle bracket at line 145); strict parser rejects it. Do not repair
it silently or falsely claim exact replay. The later [August 25
snapshot](https://github.com/ElDeveloper/xcode-theme/commit/5e0b010e1d506955fe2f1b166174a18e6e102d2a)
is valid and has 29 settings; 20 common scope rows with original,
6 completely equal settings and 10 equal HEX fields. See the report for the individual role/field values rather than
assuming every shared color is original authorship.
The original Ace final input is neither later fork revision.

[Atom addition March 1, 2014](https://github.com/ElDeveloper/xcode-theme/commit/9a351d77424d3f19c430adf1f500ac94cb8eb113)
first introduces package.json with MIT metadata and index.less.
The parent has neither. The August 2012 plist bytes remain exact
in the Atom addition and [2017 2.0.0 snapshot](https://github.com/ElDeveloper/xcode-theme/commit/514ec73207bd46daef6ae706561f1aa95e9c9922).
The first Atom index.less preserves 26 named scope foreground
assignments from that later fork plist. The
[March 2, 2014 credit change](https://github.com/ElDeveloper/xcode-theme/commit/ed49b5d99ef800b89c2e823b1539ce35f5278e35)
explicitly lists Paolino, Lickel and Yoshiki; preceding package
already labeled MIT. No separate license file in bounded original
and fork trees. [Pulsar package](https://packages.pulsar-edit.dev/packages/xcode-theme)
continues to identify MIT for the downstream package. This is
documentary evidence of the fork's own claimed terms and
credit, not a demonstrated explicit Paolino or Lickel grant,
nor authority over the earlier Ace file. No additional component
or notice is warranted on this comparison alone.

## Ace's 2012 import and converter

[Original PR #931](https://github.com/ajaxorg/ace/pull/931) was
submitted September 12 by Garen Torikian. First-person description
identifies the added Xcode theme, the theme-generator changes
and selective retention of existing CSS rules. The initial PR
was closed without direct merge after its changes were refactored
into [PR #957](https://github.com/ajaxorg/ace/pull/957), merged
September 26, 2012. Maintainer and contributor discussed
generator/render consistency; no explicit original-source
permission or executed applicable CLA in the checked PR
descriptions/comments. The initial/rebased/merged commits
identify the same author timestamp, exact Paolino input and same
1,934-byte BSD JS wrapper. The initial PR parent, rebase parent
and later merge-path parent lack all three new paths (input,
CSS and JS). Distinguish Git timestamps from first public PR date.

The BSD wrapper is exactly reproduced by filling the historical
JS template with isDark=false, cssClass=ace-xcode and the
relative CSS require call. Root BSD and tmthemes directory
declaration pre-existed the import. These are positive evidence
of the intended Ace distribution and wrapper terms, not proof
that the imported Paolino source was authorized. The historical
converter asks for uppercase Theme.tmpl.js; the tree contains
lowercase theme.tmpl.js. Independently replay the bounded
operations; don't claim historical unmodified JS execution.

| Input | First-template equal nonempty selector rows | Later-template equal nonempty selector rows |
| --- | ---: | ---: |
| Paolino July | 32 | 29 |
| Paolino August | 34 | 31 |
| Lickel 2011 | 34 | 31 |
| ElDeveloper August 2012 | 20 | 18 |

Using the exact Paolino August input, 54-entry first scope
dictionary and template, the bounded extractor produces 34/35
equal selector/declaration rows. Restricted flat CSS formatting
produces 2,296 bytes. Prepending the one additional duplicate
editor-border rule actually present in the first CSS gives an
exact 2,363-byte first PR carrier. This is a byte-level
decomposition, not proof of why the extra duplicate appeared.
The unrebased and rebased first CSS are byte-identical.

The 53-entry later converter extracts 31 of 35 exact rows
from scratch. Reprocessing/retaining existing rules explains the
scope of the comparison; the first/later recorded CSS have
35/35 equal selector/declaration occurrences after grouping and
whitespace normalization (including the repeated editor selector).
No assertion of full generation from scratch.
The first CSS versus current has 35 / 31 rows, 27 common,
26 equal nonempty rows. Independently bind 22 current
selector/property correspondences to original named settings:
15 token selectors and seven global-field relations, including
the original alpha line-highlight conversion to rgba(0,0,0,0.071).
Both specifically added August 2010 tag/attribute roles persist.

## Later contributions and graphics

- [a6ce721d](https://github.com/ajaxorg/ace/commit/a6ce721d92867ac5791814076f9da79f642de287),
  dated September 19, introduces the 76-byte normal indent PNG.
  Neither first PR nor refactored import contained PNGs. The
  contributor adds a canvas generation note to the converter;
  recovered payload identity, not proof of the complete creation
  process. Normal PNG remains byte-identical through 2014 to today.
- Andrew Nester [PR #4715](https://github.com/ajaxorg/ace/pull/4715)
  and [PR #4802](https://github.com/ajaxorg/ace/pull/4802) both include
  explicit broad use/modify/copy/redistribution permission for the
  submitter's contribution. The former briefly adds precisely
  two selectors to Xcode's library-function color group; the
  latter exactly reverses them. Thus Xcode CSS after both is
  identical to before the first: no remaining net expression
  from that pair and no new original-theme clearance.
- [PR #4895](https://github.com/ajaxorg/ace/pull/4895) includes
  express permission for the submitter's contribution. The
  2022-08-09 author-dated commit f1f6517a adds the 147-byte active
  indent PNG, retained exactly along with the normal PNG.
  Keep separate from original Paolino rights and 2012 normal guide.
  CSS literal unchanged through 2023 rename and current Ace,
  and equals delivered Xcode CSS. No additional license record
  for already covered Ace contribution scope.

## Reproducibility and disposition

`ace-xcode-authority.json`: 33 exact commit-object preimages
(including five signed-object preimages, not independent
PGP trust), 100 complete tree witnesses, 71 file witnesses
(37 unique bodies) and 12 path absences. Fetch immutable public
bodies, verify Git blob hashes and record SHA-256. The converter
comparison, original named roles, exact inverse later edit, and
guide lineage are enforced by the research-only CI replay.
PR and Stack Overflow statements are documentary observations,
not independently re-fetched by the graph gate.

Retained/elevated/retained-review-open. Original Paolino authority
and the exact source-construction method remain open; current
public authorship evidence and exact lineage are stronger.
Existing unresolved author issue retained; no new outreach.
No runtime, NOTICE, inventory, SBOM, component, exclusion,
priority or distribution changes. No clearance or release signoff,
PR #32/#36 remain Draft/HOLD; issues #9/#24/#33–#35/#37
remain subject to separate acceptance gates. Cumulative
independent review pending.
