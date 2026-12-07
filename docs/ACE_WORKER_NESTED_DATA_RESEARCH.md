# R5.8a.3 — Nested CSS data rights and HTMLHint rule provenance

Status: research checkpoint; integration and independent review open. Baseline: 79058383db82bd3e5354e50123b8357d964ed3d9. PR #36 and #32 remain Draft/HOLD. No runtime, notice, inventory, SBOM or package identity changes.

## CSS data

The exact upstream snapshots used in the existing worker projection are microsoft/vscode-custom-data 23b85b992e52a06bebee444bd788ccaa549ae5a1, mdn/data 8b1079528c02bd3eb6f180e47011cf2075849961 (2.27.1), and mdn/browser-compat-data 4d8f7b5604bc54b565847cc0d367aaaa3b44ab20 (7.3.3). Both MDN LICENSE blobs are 670154e3538863b2d9891fd5483160fbdfc89164 (CC0-1.0). These grants support scoped data-source attribution candidates, not a blanket grant over worker-css.js.

MDN properties: 651; descriptor occurrences: 35; overwrite collisions: 8; excluded keys: 6 (--*, block-overflow, motion, motion-offset, motion-path, motion-rotation). Flattened MDN keys: 677. Enabled schema names: 596. Output properties: 888 = 292 MDN-only + 385 shared + 211 schema-only. At-rules: 25 = 7 MDN-only + 12 shared + 6 schema-only. All 211 schema-only statuses absent; 517 standard MDN entries omit status.

Among the remaining 160 MDN entries, 62 historical BCD files were inspected (61 property files and font-face); 98 lack a directly corresponding file and match the original MDN status. The historical BCD tree contains 3022 entries, 840 CSS JSON files, and is not truncated. The loader merges JSON; the filename linter constrains feature paths. This supports a source-level reconstruction, not proof of exact npm archive contents. The Microsoft importer uses the original @-prefixed at-rule key; BCD uses unprefixed keys. Do not normalize this mismatch: font-stretch falls back to MDN descriptor status. Positive override witnesses: 12 nonstandard-to-obsolete and 22 experimental-to-absent. Preserve precedence experimental, deprecated, standard_track, nonstandard. Exact lock-integrity archive replay remains required before integration.

Historical schema lineage: VS Code 8f35cc4768393b25468416829e980d7550619fb1, src/vs/languages/css/common/buildscripts/css-schema.xml (200/211 properties, 6/6 at-rules); cf695aed5893bddc84650ebe7de1b3981331125a (211/211, 6/6); CSS language service d6048e02d1336c45c9990b15d88d146e384be6e8, build/css-schema.xml (211/211, 6/6). The MIT LICENSE.md blob is 1c65de1db32e326f2bd84b036db911248779eaa7. CSS language service f3c59a7c7ba4aed75dddfc14d18858efded5e5bb and custom-data f024023ee2318cb1a63a775b4c169e5b8b23d0d6 web-data/css/css-schema.xml have identical blob 5bf6823ec5c69db56165ef4ee1a20b814d29ae7f. XML-to-JSON transition d191e1d34586ea8c63d40924ece029425aaf3b56. Earlier proprietary/pre-public lineage and specification-derived rights not resolved by these matches. Retained schema-only projection contains names, not descriptions.

## HTMLHint

All 48 corresponding TS sources (44 rules, rule index, core/parser/reporter) inspected at htmlhint/HTMLHint 2f60ba4c2e5a93feab8880cbc22d915b46954271, v1.9.2. The earlier exact rebuild established 48 contributing dist/core members. Name correspondence does not prove TS-to-JS compilation identity. Existing MIT LICENSE.md blob 09b58e03bf8bdac27a7d4e8375023bd6f97d6efc remains applicable at package level; no blanket nested clearance.

- html-lang-require: original rule 51471a99d2e946c124222f6a74fa3fbd1876ac69 (PR #632), follow-up #655. Earlier Stack Overflow answer https://stackoverflow.com/a/7036171 (2011, edited 2015) has closely corresponding composed BCP 47 expressions. Readium webpub-manifest a15549b645bf88f90b88d1e1e5235b581547fe23, schema/metadata.schema.json blob 5a87c3f07986a51f7aa05f5e17221d30d837a4f7, contains related expanded expression. Investigate original contributor authority, terms and exact expression transformation; no automatic CC BY-SA or BSD assignment. Elevated review.
- attr-unsafe-chars: initial HTMLHint f55b21dc924a033c337fd9fcf5377534e1cf1dfb, src/rules/attr-unsafe-chars.js. JSON-js 11c7bdf47c3f21b014b1e984be52211142d8d8b7 json2.js blob 22b44d96197a885e7752eb8e46a0068b5a3917ce and 2468916ef05a9324d8e544ff04dd5200728e90a0 blob deb88ec9a77f424aa060b2284d41e279829e86ac explicitly declare Public Domain. Related escapable character class, not exact cx match: remove slash/quote alternatives and normalize x/u escapes; HTMLHint later excludes tab/LF/CR. Direct inheritance and authority remain unproven.
- attr-lowercase aa167227ac153987e7dcc2ff728c6c3372cd9037, tagname-lowercase 87a1191c636a64508ead7884fd7aec37b11aaa00 (PR #1795): SVG vocabulary and helper lineage.
- tag-no-obsolete a925071a863b1fe8576c6ca9792b18f4953ee8d7 (PR #1660): obsolete HTML vocabulary.
- tag-pair, tag-self-close, empty-tag-not-self-closed: HTML void lists, historical 591f103a065336a2a5d561562c6965cf16f97bcb and ec171ac847b98f495006845836d17f1d19d79b06 (#696).
- attr-sorted: earlier JS history 878304a03c5322ecda4d3784c3d370af5533ec9e, ordering convention candidate; no external source asserted.
- HTML parser initial a4c1b11be6d8068bdc6499259408dec4c06f9164, subsequent regex changes b6a4d1a41994933bf183729c19ee61a32c872921 and 67c89226fd7dc5085167c1af4aa7f703ac54108e; TS migration bdd82b58855071c40d69a73acd885037f750667a. Historical header removal aa961779d5e3bb543afe98319a2f14fdf89e6fcc. Missing modern headers alone do not negate package license.

## Next acceptance

Exact MDN/BCD archive integrity and field replay, stable source-family witnesses, nested HTMLHint authority and scope assessment, then scoped attribution/notice/inventory/SBOM integration and regression tests. No author outreach or runtime remediation authorized by this checkpoint. Exact-HEAD CI and artifact inspection pending. No license clearance.
