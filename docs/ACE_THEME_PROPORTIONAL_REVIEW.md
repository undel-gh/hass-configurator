# R5.6d.3 — Upstream File Editor licensing baseline and proportional review policy

Status: maintainer-working policy, independent review pending; not legal advice,
license clearance, a risk waiver, or authorization to merge/release.
Observed 2026-11-30; fork baseline `4b02dbc886343ade94acd5b2417f8f40eec3a86b`.
Scope: Ace theme payloads; do not extend to workers, snippets, grammars,
fonts, trademarks, or other dependencies without separate assessment.

## 1. Comparative upstream baseline

| Layer | Version | Declared project license | Delivery |
| --- | --- | --- | --- |
| HA app catalog | File editor 6.3.1 | Catalog metadata only | Points to ghcr.io/home-assistant/app-configurator |
| HA app-configurator | 6.3.1 | Apache-2.0 | Dockerfile installs hass-configurator==0.7.0 |
| Original HASS Configurator | 0.7.0 | MIT | Packaged dev.html loads Ace 1.9.6 from cdnjs.cloudflare.com |
| Ace Builds | 1.9.6 | BSD-3-Clause | CDN-referenced release family |
| Our curated fork | Ace 1.45.2 | Parent Ace BSD-3-Clause plus scoped embedded notices | Bundled locally in source and intended wheel/sdist/image |

The Dockerfile and MANIFEST.in do not specify local Ace delivery; the
packaged source HTML references ace.js, ext-modelist.js and
ext-language_tools.js at the versioned CDN URL. Do not confuse the
repository-root development HTML with hass_configurator/dev.html.
Source/recipe evidence, not direct examination of the published PyPI
wheel, actual CDN response, container contents, registry attestations,
or a live upstream instance. No claim about unpublished legal review.
Neither HA's Apache license nor HASS Configurator's MIT license
relicenses Ace or upstream third-party contributions. CDN referencing
and copying into our distributions are different delivery models;
neither is a blanket exemption from copyright obligations.

### Immutable source references

| Repository / path | Commit | Git blob |
| --- | --- | --- |
| [home-assistant/apps/configurator/config.yaml](https://github.com/home-assistant/apps/blob/d812da545d64c8f4f2a0ed8ec265e4556c1ca955/configurator/config.yaml) | `d812da545d64c8f4f2a0ed8ec265e4556c1ca955` | `ad9bec453069863de6ee802657a5213ec7f12cb8` |
| [home-assistant/app-configurator/configurator/Dockerfile](https://github.com/home-assistant/app-configurator/blob/c4e65fcb0b2c7e21dcd5c730092bdb6a50991b37/configurator/Dockerfile) | `c4e65fcb0b2c7e21dcd5c730092bdb6a50991b37` | `10759cfbbaf14e235098f202e83eba72339dec5b` |
| [home-assistant/app-configurator/LICENSE](https://github.com/home-assistant/app-configurator/blob/c4e65fcb0b2c7e21dcd5c730092bdb6a50991b37/LICENSE) | `c4e65fcb0b2c7e21dcd5c730092bdb6a50991b37` | `ff6f65d61dec7f172e7d4ed91becd905121e76db` |
| [danielperna84/hass-configurator/hass_configurator/dev.html](https://github.com/danielperna84/hass-configurator/blob/dbc81a2219b1ee4884c1c05714a438aa4375827b/hass_configurator/dev.html) | `dbc81a2219b1ee4884c1c05714a438aa4375827b` | `6f12e942b2f862d32f5c0644cfb8bcd26e0dc3cd` |
| [danielperna84/hass-configurator/MANIFEST.in](https://github.com/danielperna84/hass-configurator/blob/dbc81a2219b1ee4884c1c05714a438aa4375827b/MANIFEST.in) | `dbc81a2219b1ee4884c1c05714a438aa4375827b` | `ebba6bf6225db1d4d9a5ae4f5d3fff747faa1444` |
| [danielperna84/hass-configurator/LICENSE.txt](https://github.com/danielperna84/hass-configurator/blob/dbc81a2219b1ee4884c1c05714a438aa4375827b/LICENSE.txt) | `dbc81a2219b1ee4884c1c05714a438aa4375827b` | `8b3412384b8340b3e0d9326190d8a733a7f715b8` |
| [ajaxorg/ace-builds/LICENSE](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/LICENSE) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `4760be2a6220cf545129b233e20574f2a7bb630e` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-kr_theme.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-kr_theme.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `f2ca6e0d06eb1207bea33c1bf344387561b45e7a` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-kuroir.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-kuroir.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `8c6a919185730f1e04562afc9d0197aac718aeea` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-monokai.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-monokai.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `68f0254033f962849add7b901dd79bc1a5deb8ba` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-textmate.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-textmate.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `fa36d4614f882ad26f3ad76f8cada2596ef946c8` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-cobalt.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-cobalt.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `5d5066db550139623e9f487aa280f7d715d42376` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-xcode.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-xcode.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `b066cb54d19d753df53937a8a1ac6c62cbdc08c6` |
| [ajaxorg/ace-builds/src-min-noconflict/theme-github.js](https://github.com/ajaxorg/ace-builds/blob/dd3b61af1e97e4cb6e5f4c874c1795865b50a612/src-min-noconflict/theme-github.js) | `dd3b61af1e97e4cb6e5f4c874c1795865b50a612` | `419af0f7acb812b61c3fe3d07ee05ba0b79a1325` |

The first seven files were fetched and blob identities checked in the
comparative investigation; the seven theme blob IDs are from the
non-truncated immutable Ace Builds tree (the files were inspected in the
earlier comparison; current pass uses tree identity, not a byte replay).
The v1.9.6 recursive tree lists only LICENSE on a case-insensitive
license/notice filename search. This is a bounded filename observation,
not proof that no additional attribution exists anywhere in code or
documentation.

### Theme comparison (exact IDs, not payload equivalence)

Extraction: HTML option values with ace/theme/ prefix; upstream tree
paths matching src-min-noconflict/theme-*.js; fork distribution=retained
from canonical matrix. All counts are source-level, not a live UI test.

- Official menu: 35 IDs: ambiance, chaos, chrome, clouds, clouds_midnight, cobalt, crimson_editor, dawn, dreamweaver, eclipse, github, gruvbox, idle_fingers, iplastic, katzenmilch, kr_theme, kuroir, merbivore, merbivore_soft, mono_industrial, monokai, pastel_on_dark, solarized_dark, solarized_light, sqlserver, terminal, textmate, tomorrow, tomorrow_night, tomorrow_night_blue, tomorrow_night_bright, tomorrow_night_eighties, twilight, vibrant_ink, xcode.
- Upstream Ace Builds 1.9.6: 44 theme files: ambiance, chaos, chrome, cloud9_day, cloud9_night, cloud9_night_low_color, clouds, clouds_midnight, cobalt, crimson_editor, dawn, dracula, dreamweaver, eclipse, github, gob, gruvbox, gruvbox_dark_hard, gruvbox_light_hard, idle_fingers, iplastic, katzenmilch, kr_theme, kuroir, merbivore, merbivore_soft, mono_industrial, monokai, nord_dark, one_dark, pastel_on_dark, solarized_dark, solarized_light, sqlserver, terminal, textmate, tomorrow, tomorrow_night, tomorrow_night_blue, tomorrow_night_bright, tomorrow_night_eighties, twilight, vibrant_ink, xcode.
- Current fork: 46 retained; 33 of the 35 official menu IDs, 42 of 44 upstream theme file IDs; four later names: cloud_editor, cloud_editor_dark, github_dark, github_light_default.
- kr_theme and kuroir present in official menu and old build, deliberately excluded here. No restoration implied.
- Monokai, TextMate, Cobalt, Xcode and Legacy GitHub all occur in the official menu. GitHub Dark does not occur in the old build.

Name overlap is not byte identity, source lineage, author permission,
legal clearance or proof that a given historical version is safe.
Old release practice is contextual evidence only; it cannot override
specific adverse rights evidence or new retained third-party material.

## 2. Proportional review policy

Objective: achieve a documented, defensible assessment of retained
expression and applicable redistribution conditions, not reconstruct
every historical palette revision. Apply per theme and per separately
identifiable retained component, distinguishing wrapper, CSS, converter
input, images and embedded core material. Product relevance determines
research effort and optional exclusion proposals, never whether a
required license or permission may be ignored.

| Evidence class | Working recommendation | Required record / escalation |
| --- | --- | --- |
| Explicit applicable permissive grant and mapped retained material | Retain candidate | Pin source and terms, preserve required notices, document scope and gaps |
| Direct contribution grant or historical directory grant with mapped ancestry and no specific adverse evidence | Retain candidate after bounded review | Establish timing, exceptions, retained material and contributor authority limits; grant covers only rights held |
| Root BSD and historical wrapper with no affirmative evidence of retained external expression after bounded checks | Standard review, retention candidate | Record checked sources, coverage/limitations and any open ancestry; root license alone is not sufficient if third-party origin is indicated |
| Known external input, unclear grant or unresolved substantive retained expression | Elevated review | Pin material, investigate exact source/terms, consider focused author query or optional exclusion |
| Express restrictive terms, contradictory grants or unmet obligations affecting retained material | Hold affected distribution decision | Obtain sufficient permission/resolve obligations or propose physical removal; no unilateral risk waiver |
| Isolated RGB value or uncertain exact revision with otherwise supported lineage | Not automatically a standalone blocker | Record uncertainty; assess expressive selection/arrangement and other retained code, not just color counts |

No assumption that all palettes or CSS are unprotectable. Common styling
and single color matches cannot independently establish provenance,
copying or clearance. CLA request, promised signature and merge are not
proof of execution or scope. A later license snapshot is not by itself
proof of permission at an earlier import; assess its scope for current
redistribution and third-party rights. Public source availability,
silence, archived repository or CDN delivery is not consent.

### Bounded per-theme procedure and stopping criteria

1. Confirm exact retained paths, upstream version/lock and whether CSS
   resides in a wrapper or ace.js. Preserve upstream bytes unless
   separate change approved.
2. Use existing research pins; review historical wrapper/CSS, declared
   input, converter status, source ancestry, license and exceptions.
   Where relevant, compare retained declaration blocks or payloads;
   record normalization, counts and limitations. Do not equate palette
   matches or absence of a marker with byte identity.
3. Search specifically for contradictory/restrictive terms and
   identifiable external material. Group shared source families, but
   record an individual outcome for each theme. No automatic transfer
   of a grant across unrelated inputs or forks.
4. Map confirmed or conservative source-family notices with honest scope
   (partial when unresolved); validate notice text and evidence pins.
   Do not invent versions, PURLs or broad license assertions.
5. Stop routine research when the above checks are documented, known
   required notices accounted for, and no specific substantive unresolved
   rights question remains beyond explicitly bounded historical gaps.
   Record a retain recommendation for independent review, not clearance.
   If a specific material issue remains, escalate rather than hiding it.
6. For low-value optional themes, one focused clarification round may
   suffice before proposing removal; exclusion and outreach require
   maintainer authorization. Core/default dependencies require a
   separately reviewed migration if removal contemplated. No fixed
   timeout converts silence to permission.

A per-theme record should contain source/commit/blob, actual runtime
locations, license scope, contrary evidence checked, notice mapping,
residual uncertainty, reason for stopping or escalation, and proposed
disposition. Reopen if new rights evidence, source/asset/profile/version
change, or reviewer challenge undermines the conclusion.

## 3. R5.6e work queue (current canonical matrix)

41 Standard retained: 17 with additional component mappings
and 24 without. "Standard" is proposed review priority,
not risk classification or clearance. Additional mapping does not
imply all material covered.

Existing mapped group (reconcile notice/payload and outstanding scope):
ambiance, chaos, dracula, github_dark, github_light_default, gruvbox, gruvbox_dark_hard, gruvbox_light_hard, nord_dark, one_dark, solarized_dark, solarized_light, tomorrow, tomorrow_night, tomorrow_night_blue, tomorrow_night_bright, tomorrow_night_eighties.

| Group | Theme IDs | Count |
| --- | --- | ---: |
| Early Ace and prior CSS lineage | chrome, dreamweaver | 2 |
| Cloud9 / Cloud Editor contribution families | cloud9_day, cloud9_night, cloud9_night_low_color, cloud_editor, cloud_editor_dark | 5 |
| Historical TextMate inputs and converter lineage | clouds, clouds_midnight, dawn, idle_fingers, iplastic, katzenmilch, merbivore, merbivore_soft, mono_industrial, pastel_on_dark, twilight, vibrant_ink | 12 |
| Other historical Ace wrapper/CSS | crimson_editor, eclipse, gob, sqlserver, terminal | 5 |
| Total without additional mappings | | 24 |

Chrome/Dreamweaver: use existing R5.6a/b evidence, do not redo resolved
source comparisons unless material gap. For remaining groups, use
historical source and converter evidence already pinned, identify
actual retained expression and individual exceptions. Do not presume
new notice is needed or unnecessary based solely on group membership.

Elevated retained (5): Monokai, Cobalt, Xcode, Legacy GitHub (outreach
recorded in ACE_THEME_LINEAGE_RESEARCH.md), TextMate (core dependency;
independent review). Existing GitHub Dark standard recommendation and
Gollum/Smeagol partial notices remain unchanged. Two excluded themes
stay excluded. No new outreach or exclusions in this increment.

## 4. Review and release boundaries

R5.6e proposes per-theme outcomes; R5.6f reconciles NOTICE, inventory,
SBOM, retained runtime, tests, and source/package/image evidence.
Independent review must examine sufficiency and exceptions, and the
maintainer must explicitly approve any disposition requiring a decision.
Green CI does not establish licensing rights. Exact-HEAD CI, artifact
inspection, actual HAOS acceptance including upgrade/rollback, and
existing #9/#24/#33/#34/#35/#37 gates remain unchanged.
PR #36/#32 Draft/HOLD; no P1/AT-12 or public-release signoff.

Baseline CI at observation: 46446989855 retained rebuild SUCCESS,
46446989803 rehearsal SUCCESS, 46446987800 Offline foundation in progress.
No local test run or archive inspection in this documentation increment.
