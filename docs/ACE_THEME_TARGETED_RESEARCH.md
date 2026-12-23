# R5.6a — targeted theme provenance: Monokai, Xcode, Kuroir, Chrome

Date: 2026-11-30. Baseline `eea71daa16e62dc0041ee34592fb8e0492a53780`. Status: research and proposed priorities; all four retained/review-open. No rights determination, outreach, removal, replacement or merge. Prior detailed evidence: [ACE_WORKER_ATTRIBUTION.md](ACE_WORKER_ATTRIBUTION.md). Canonical matrix: [ace-theme-dispositions.json](ace-theme-dispositions.json).

## Product relevance

At baseline [dev.html](https://github.com/undel-gh/hass-configurator/blob/eea71daa16e62dc0041ee34592fb8e0492a53780/hass_configurator/dev.html#L3092), application light UI selects Chrome and dark UI selects Monokai; [ace-bootstrap.js](https://github.com/undel-gh/hass-configurator/blob/eea71daa16e62dc0041ee34592fb8e0492a53780/hass_configurator/ace-bootstrap.js) maps excluded krTheme to Monokai. All four themes are selectable manually. Chrome and Monokai therefore have direct application dependencies; Xcode/Kuroir are optional appearances. No usage telemetry. Prefer retaining byte-identical vendor files when rights evidence supports it. A future removal would require profile/UI/extension/saved-preference/default compatibility work and independently approved scope.

## Chrome: a temporary generated port, then restoration

Earlier research treated the Cummings input in the upstream tree as a potential source of current CSS. Re-read the complete restore diff and compare historical snapshots; distinguish a repository input from the actually retained output.

| Source | Git blob |
|---|---|
| [Bernie Telles initial theme, 2011-11-16](https://github.com/ajaxorg/ace/blob/a32ade33006608b9b2ba68439d2910fcf3d2477b/lib/ace/theme/chrome.js) | `546766f1338da39abc932532ca4be7861758aa82` |
| [Pre-import, 6996d53](https://github.com/ajaxorg/ace/blob/6996d538dab6dc87f2198978235ba82d01b2bd16/lib/ace/theme/chrome.css) | `000c4e53cb1348437d69e735b1e04e8bc545868f` |
| [Generated CSS, f1e5e6f](https://github.com/ajaxorg/ace/blob/f1e5e6fbffbd4f2ad3dba696ae665c21fa7df24c/lib/ace/theme/chrome.css) | `8dc0285d5b2bb0b9bc3aff6f2fe7c0bbd68f315a` |
| [Restore themes, 520c0b8](https://github.com/ajaxorg/ace/blob/520c0b82850c6e568b8caa1c0d7821fafa50142f/lib/ace/theme/chrome.css) | `8a50d17fd221fd843b49bed27d0f3bd3a8e18c29` |
| [Merge PR #922, 994a0b3](https://github.com/ajaxorg/ace/blob/994a0b3cc373486608a9ebb73fd7bdbafaf55f8b/lib/ace/theme/chrome.css) | `7c0ed3bd357655ab03ff66c87b8a70b06b8b106d` |
| [Current source](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/chrome-css.js) | `419f25a12639f21c01e68a3341e9598a4c25c432` |
| [2012 Cummings input](https://github.com/ajaxorg/ace/blob/f1e5e6fbffbd4f2ad3dba696ae665c21fa7df24c/tool/tmthemes/Chrome.tmTheme) | `8f14e4fa36a49e2ba7467b8e2efafafeaf7c0362` |
| [Later Colorsublime copy, 2013-09-09](https://github.com/Colorsublime/Colorsublime-Themes/blob/3e22204caa8a3a6d14e8d8536ff29dde64d06441/themes/Chrome_DevTools.tmTheme) | same blob `8f14e4fa36a49e2ba7467b8e2efafafeaf7c0362` |

Both import and restore are authored 2012-09-11. Restore explicitly removes UUID 4FCFA210-B247-11D9-9D00-000D93347A42 comment, restores old string/comment/selection/keyword colors and numerous previous declarations, with small changes relative to old CSS; not whole-file equality. Merge retains restored colors. Current converter has Chrome commented out. Colorsublime mirror postdates Ace import and supplies no original grant. No author-controlled external Cummings source found.

Reproducible bounded palette procedure (author-side JS, not new CI comparator): remove block comments and double-quoted url payloads; extract unique case-insensitive HEX 3–8 digit values, rgb()/rgba() and named black/white/blue; lower-case and remove whitespace; expand #rgb, convert integer rgb() to six-digit HEX and the three names to HEX; rgba() kept normalized as text. No declaration/scope normalization or semantic CSS parse. Results:

| Snapshot | Distinct normalized values | Contains values introduced by temporary import and absent pre-import |
|---|---:|---:|
| pre-import | 35 | 0 |
| temporary port | 16 | 9 |
| restore | 35 | 0 |
| merge | 35 | 0 |
| current | 33 | 0 |

Nine import-only values: #bad6fd, #c6dbae, rgba(179,179,179,0.96), rgba(0,0,0,0.10), #aa0d91, #1c00cf, #c41a16, #007400, #994500. Restore and merge color sets equal pre-import. Current set is a subset of pre-import/merge, missing only #9f9f9f and #327fbd. Initial 2011 inline CSS already includes original comment color, selection, numeric, support and attribute styles; historical tri-license header, later Ace BSD wrapper/root established. Current string #1a1aa6 derives from pre-import snapshot (earliest 2011 string #1919a6 differs). 2012 a60af003 patch shows selector simplification preserving colors; no full path-history replay. Prior native gate maps current literal CSS to official build. Evidence supports restored Ace lineage rather than current Cummings-derived palette. No proof of absence of all copied protected expression or every antecedent. Recommend retain and downgrade Chrome to standard review priority; defer Cummings outreach unless independent review finds retained attributable material. No new license grant or removal of historical evidence.

## Kuroir: contributor delta narrowed

Original author field Stanley Rost is present in Mario Ricalde's first published file [9898a1f3](https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/9898a1f309e2790a2bdfaf7fa8b3402868f5fbbd/Kuroir%20Theme.tmTheme) blob `38aace1eb4af77746eed7c296d0c7fcb4b035d9d` (2010-07-17); original README empty. Repo description says based on an earlier theme the maintainer cannot name; no express grant in inspected pinned tree/README, current GitHub repo license null, non-archived, issues enabled. Ricalde changed colors at [c7726c12](https://github.com/MarioRicalde/TextMate-Kuroir-Theme/blob/c7726c12992ae0b02eae7e8259b7a5821780df0f/Kuroir%20Theme.tmTheme) blob `93e2e7179a5f4c15dc3f488122d368db73b4ced5` (2012-07-02). [Kevin Yank's PR #2](https://github.com/MarioRicalde/TextMate-Kuroir-Theme/pull/2), [beedeed4](https://github.com/MarioRicalde/TextMate-Kuroir-Theme/commit/beedeed405a6893ded94cfcd348faf5cdaef5fbf) adds one 15-line dictionary (markup.other, background #B1B3BA08, foreground #578BB3). Exact file blob `36acd588d1f636c411071c0d48fefc8c6d1f14d4` at head, merge 142d089b, later 085bd4d4, Ace input ab6aa3be (2014-10-05) and current. This is a more precise endpoint chain than the later README-only commit.

[Initial generated Ace CSS 4d887704](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/lib/ace/theme/kuroir.css) (2013-10-30, `fe2ba3027bbb64f0e59b0d6812f5ba227b993934`) has same UUID as the later checked-in input and adapted global colors. Both tested Kuroir input filenames at 2013 ref returned 404; do not claim exact 2013 input identity. [Converter at 4d887704](https://github.com/ajaxorg/ace/blob/4d88770435f1700b8de66630d97fef8b3d82b890/tool/tmtheme.js) blob `003748a36cf0b043f58fbc83f9e3a5f0ee68580c` does not list markup.other in supportedScopes; current and initial CSS contain neither corresponding selector nor #578BB3/#B1B3BA08 or RGB 177,179,186 literal. This suggests Kevin's specific dictionary did not propagate, not comprehensive proof or waiver of his rights. Other Ricalde and possible earlier contributor material remains open. Current [kuroir-css.js](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/kuroir-css.js) blob `536d4858759abc8d06540ed02d114a4b403b3953`. Recommend contact Ricalde at his own [repository](https://github.com/MarioRicalde/TextMate-Kuroir-Theme/issues) for original source/terms, permission for his own adaptations and knowledge of other contributors; do not ask him to grant Rost's rights. No verified current author-controlled contact for Stanley Rost; no identity inferred from name-only matches. No new permission found.

## Xcode: exact contributor source and stronger output correspondence

[crmne/xcode-default.tmtheme](https://github.com/crmne/xcode-default.tmtheme) archived (API archived=true, license=null), only two commits f6ccc816 and 88df84da (2010-07-30 and 2010-08-17). Tree at final commit: README.markdown `1d7b8dc487917a7715187b12d414cc0587f80301`, Xcode default.tmTheme `c7b5072cd31169ec9582bab8de3e007adfaede01`; no explicit grant found. Exact current Ace input same blob. [Current xcode-css.js](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/theme/xcode-css.js) blob `8e4efbc7ec844bbdce5de45c6b3f89abc4871a72`, UUID EE3AD170-2B7F-4DE1-B724-C75F13FE0085 matches input and 2012 generated CSS `c457d2f7a0c60f726d35a3b8dbe1bff0158c4247`. After removing XML comments, collect distinct literal six-digit HEX values case-insensitively: source 14, current CSS 13, intersection 12; current-only #e8e8e8, input-only #7d4726 and #438288. This excludes RGB/alpha/short HEX and is not a full transformation proof. Prior native gate maps static payload. Author [public profile](https://github.com/crmne) links [paolino.me](https://paolino.me). Archived repo cannot accept new issues; prefer author's public contact route or a scoped request in Ace referencing him, not unrelated project issue spam. Ask about original Xcode-lookalike theme, own BSD-3-Clause permission and whether Apple material was copied versus color/visual recreation. No assumption of Apple's grant or that visual resemblance establishes protected copying.

## Monokai: retain and request author clarification

[Author's official history](https://monokai.pro/history) distinguishes 2006 original TextMate palette and its publication on TextMate wiki from the 2017 commercial Monokai Pro. Confirms adaptation history, but no explicit original redistribution grant found. The [official Pro license](https://monokai.pro/license) and [contribution page](https://monokai.pro/contribute) concern modern Pro; neither a license for nor a restriction automatically applicable to 2006 classic. Current Ace input blob `c179cbe2f97509d5f1d96132641e50707c7b223f`, UUID D8D5E82E-3D5B-46B5-B38E-8C841C21347D. Prior third-party mirror and 2010 inline tri-license/2012 BSD evidence remain. Wimer Hazenberg's public [GitHub profile](https://github.com/monokai) and official site link [issue tracking](https://github.com/monokai-pro/monokai-pro); prefer direct official contact channel on site for historical license query, Pro repository only if appropriate to maintainer. Request limited to own original 2006 palette/scope definitions incorporated in Ace, redistribution and adaptations under BSD-3-Clause with any required attribution. Do not request or imply permission for Monokai Pro or its icons. No current grant found; no categoric uncopyrightability assertion.

## Proposal and review scope

Chrome retain, standard review priority; other three retain/review-open with elevated priority and scoped clarification proposed. No author contact sent; no extra component, notice or new license assignment. Existing embedded review record augmented with immutable file/marker evidence; source-pin validation does not automate the palette/scope analysis. Four matrix rows updated, no other theme decisions. No vendor/runtime/profile/lock change. Independent review should reproduce Chrome palette extraction, restore diff, Kuroir supportedScopes and Xcode bounded correspondence; review author requests if approved. If no adequate grants for optional Xcode/Kuroir, reassess cost vs product relevance; no removal authorized. Monokai/Chrome are app defaults and must not be removed casually.

## Baseline verification: R5.5c.2

Exact `eea71daa16e62dc0041ee34592fb8e0492a53780`: Offline 46417891614 (4/4), rehearsal 46417891611 (1/1), research 46417891631 (2/2), all SUCCESS. Python job 141845161111 log: 225 tests, 12.861s. Actual five archive downloads, CRC and SHA-256 verified; JSON and embedded Playwright report read.

| Artifact | ID | SHA-256 |
|---|---:|---|
| source | 15377907440 | d232d87318969fe212254469d6ee7bd494b72f99912c255fdf4ae4fdc24c27f5 |
| installed/E2E | 15376734016 | 5ae55f0530a7d5669c6d2533a66e86e8dbbf43ae6ff3d48e55c723d158fdcec2 |
| rehearsal | 15377747360 | 66a2a8fe3b58e7855a70d096eea37871a72e341fd7330b4fb7ca2131d0eae7c2 |
| native | 15377741939 | 4c29078cafeb81a81438a31a40756dcbe668a1459f55694ba1b44774db8be34f |
| rebuild | 15376393828 | 3006f5bfeb1f84f8040c7a1628a3a01c984315826b5be19e655d74edfd24a1cd |

Actual source 56 SBOM, 48 records, 72 notices, 447 source-file records, 4 literal +48 transformed relations; Zorba scanner/NOTICE/license evidence present. All wheel/sdist/Docker 577 app resources and 5 first-party, curated closure true, Docker lock true (wheel/sdist false). 10 layers /481 JS /zero hits, empty runtime attempts; 473 curated Ace, 493 overlay +2 js-yaml checks. Native 47 theme static equality, 150 generated empty stubs, 52 static nonempty comparisons (includes excluded historical payloads). Playwright 14/14 and 24/24 expected, no unexpected/flaky/skipped. Rebuild exact 5 workers /16 contributing paths, none missing/unexpected. This is author-side report inspection, not independent review or real HAOS. New exact HEAD CI/artifacts pending. PR #36/#32 Draft/HOLD; #9/#24/#33/#34/#35/#37 remain open.

## R5.6a CI correction (2026-11-30)

Exact R5.6a HEAD `62987901581c5bb20ef319858d583dcf86342fb9`: Offline foundation [46423083889](https://github.com/undel-gh/hass-configurator/actions/runs/46423083889) failed in Python job 141862982513 step 7 and Chromium job 141862982518 step 12, both with Unsafe encoded embedded evidence URL for Kuroir%20Theme.tmTheme. Browser source suite itself reported 40 passed / 1 skipped before installed inventory failure. Other two Offline jobs and all rehearsal/research jobs succeeded (5/7 jobs overall). Author error: the five newly introduced external evidence URLs with spaces were not in the strict validator allowlist. Add only five exact owner/repo/commit/decoded-path tuples, retain canonical re-encoding and existing path checks, add positive and negative regression coverage against independent literal URL expectations and actual inventory. No evidence removed, no arbitrary percent-encoding allowed; Git blob and marker validation unchanged. Fresh exact-HEAD CI required; failed artifacts are not acceptance evidence. Maintainer reports low Ricalde GitHub activity since February/March; this lowers expected outreach yield, not proof of unavailability or lack of rights. Keep Kuroir retained/review-open; at most one bounded contact attempt if authorized, no release delay solely for optional theme, reassess exclusion if adequate evidence unavailable. No request or removal authorized by this correction.

## R5.6e.2f.2 — Monokai author archive (supersedes earlier absence of concrete license evidence)

[Author archive research](ACE_AUTHOR_ARCHIVE_RESEARCH.md) recovers Wimer
Hazenberg's 2006 article (2007 capture) with site-wide CC BY-NC-SA
1.0 NL footer link, and full 22-row original download from embedded
MHTML frame. LF-normalized XML exactly matches 2009 mirror blob
c7e77687990a26c389a6408783908fc47082fc30. 21/22 complete settings
equal in initial and current Ace inputs. Footer applicability to
download unresolved; potential restrictive original terms are a
priority public-release gate, not a definitive CC license assignment.
Existing author request needs scoped clarification, no new outreach.
Dark default and krTheme fallback unchanged, retain/elevated/HOLD.


## R5.9b.13 — Xcode original contribution authority and historical downstream licensing scope (2026-12-23)

[Reassessment](ACE_XCODE_AUTHORITY_REASSESSMENT.md): 33 exact
commit objects (five signed preimages), 100 trees, 71 file
witnesses (37 unique), 12 absences. Two Paolino original commits
and contemporaneous first-person publication; August tag and
attribute additions exactly retained. Lickel 2011 and ElDeveloper
2012 fork history separated, 2014 Atom MIT metadata not original
authority. First Ace PR #931 / merged #957 wrapper exact, first
CSS reproduced from 2,296-byte formatted template plus one
explicit duplicate editor rule. 26 equal nonempty first/current
selector rows, 22 named original role links. #4715/#4802 exact
inverse later Xcode edits; normal and active guide history verified.
Existing request unanswered; original grant, construction method
and downstream authority open. No new outreach, runtime, license
designation, NOTICE, component, exclusion, priority or clearance.
