# R5.7d.4 — Emmet historical licensing and core loading assessment

Date: 2026-12-02. Baseline d65b4dc09814eea2a680e14118d49f8f50fc5ae6.
Exact baseline all three workflows success (46883651665, 46883651893,
46883651639). Scoped research, no license clearance. PR #36/#32 Draft/HOLD.

## Author and import chronology

- [2012-10-02 first preprocessing](https://github.com/sergeche/emmet-sublime/commit/1cd225653881457e7341b6cbfe93e60e8c990339):
  author Sergey Chikuyonok, login sergeche; escape-only pyPreprocessText
  in editor.js c292378033fb0b080d29d79346ec3703c662c420.
- [2012-10-02 tabstop generation](https://github.com/sergeche/emmet-sublime/commit/24f00143b92394a45090bfa6ddd9331f9d6f067f):
  same author; editor.js b8a3c681b0fa733087149f3e4d715d5a9cb970e6
  adds base 1000, zeroBase and grouping.
- [2012-11-18 final tabstop option](https://github.com/sergeche/emmet-sublime/commit/aa197292949324bd81ebe5d7605a8cf4981b0982):
  same author; editor.js 7f844cb44945d33ab64d162eb7c4849ee2eba366
  contains lastZero, nested processing, escapes and final tabstop selection.
- [2013-03-17 Ace adapter addition](https://github.com/ajaxorg/ace/commit/55af92676f387a55bcc0351b50395396952b165d):
  nightwing, lib/ace/ext/emmet.js a88dcab5cbc759efc5cb8c142fb5e190c8e8af2d,
  BSD header, no $updateTabstops. Demo kitchen-sink/demo.js
  48cf71b30dd6458a929d897b8a7e4fbce6cccd0b explicitly loads
  rawgithub.com/nightwing/emmet-core/master/emmet.js and calls setCore.
  This is historical demo behavior, not HASS runtime.
- [2013-04-08 Sublime source](https://github.com/sergeche/emmet-sublime/blob/5851dfac17f88101f00fbfe9a5f9eff14c693c25/editor.js):
  4e9b49dce447229045e578081bfee72d702b7762. Tree untruncated, no LICENSE
  or COPYING found, README no explicit license (prior review).
- [2013-07-26 Ace snippet integration](https://github.com/ajaxorg/ace/commit/d4dcdb7736d5c8d1d98e68be7e8e91e2193d6c3d):
  $updateTabstops in 5c80ee47df56c734d470351f6d939fab4572b037.
  Distinctive grouping, recursion, replacement and final tabstop flow
  copied/adapted; not merely independent use of same API.
- [2013-12-22 license addition](https://github.com/sergeche/emmet-sublime/commit/dd44035ac7c789cf5da46544d080aab1ceed2ddd):
  same author Sergey Chikuyonok / sergeche; only LICENSE added.
  Exact LICENSE blob e94c2b4932850938b9d011bc8ab566ca6f63c2ab equals
  existing shipped reference. Copyright 2012, MIT. Crucially, editor.js
  in this exact tree 71a13072795b0e8d9b58816d5622f96208e40c65 still
  contains pyPreprocessText with the related expression.
- [Current Ace source](https://github.com/ajaxorg/ace/blob/68d7fd1c0f5ac50cdb610bf06b86074eab3be652/src/ext/emmet.js):
  7e166125066016aebbd68c10576c1afd7ad9d4d6 explicitly credits
  emmet-sublime editor.js; adapted resource access and range representation.

Historical license date predates current redistribution, not original Ace
import. Same author's positive MIT grant on a tree retaining the related
expression is stronger than a later license on unrelated replacement code.
This supports prospective reuse of the overlapping original expression
with preserved notice; does not prove a grant in July 2013, all contributor
authority or full adapter licensing. Keep existing review-only record
license:null and partial, no new package identity. No external query sent.

## Bounded ordered comparison

Connector-returned text; isolate pyPreprocessText from declaration to
column-zero closing brace, Ace method from declaration to four-space
closing brace. Strip surrounding whitespace and empty lines; compute
longest common subsequence of exact lines, preserving order (not a measure
of legal originality or percent copied).

| Block | Nonempty lines |
| --- | ---: |
| Sublime April 2013 | 43 |
| Sublime December 2013 licensed tree | 41 |
| Ace July 2013 | 39 |
| Ace 1.45.2 | 41 |

Ordered LCS: April vs December 38; April vs July Ace 32; April vs current
Ace 30; December vs current Ace 28; July vs current Ace 32.
Inspect changes: range.create vs array offsets, require vs emmet resources,
escape formatting, settings access, semicolons. Same base/zeroBase/lastZero,
group numbering, recursive placeholder handling and result construction.
Not a byte-identical import or complete contributor history. No new
production comparator asserted; exact source pins added for reviewers.

## Actual delivered core evidence

Downloaded [native artifact 15603013921](https://github.com/undel-gh/hass-configurator/actions/runs/46883651639/artifacts/15603013921).
ZIP SHA-256 b4020fe231b4bdac3cbf9221a566092ce366dfcf3d3ff260bd8333ea6d0cf2ac
matches GitHub metadata, CRC clean. Read residual-attribution.json
886014 bytes, SHA-256 eba4a971877f53639da2e58ee4758ea21d593704fef34f1529f74ac416066827.
Exact source_checkout baseline, 233 assets (202 modes, 27 ext, four
keybindings), 492 module candidates, no unmapped/ambiguous. Only Emmet
module ID is ace/ext/emmet; ext-emmet.js defines ace/ext/emmet and
ace/snippets in both forms. External require candidates actions/resources/
tabStops/utils are emmet.require calls, not standalone packages.
Delivered SHA-256 41b098c35e9c658b6e4c7679dcc968cd9db57e66710c1984f9bcabc3cc55facf,
Git blob 794aa6e6c87f42a81c152cb51461450aeaea452e. Exact project tree
has no other Emmet runtime-named file. Native-payloads.json not re-reviewed.

Historical Sublime [emmet/emmet-app.js](https://github.com/sergeche/emmet-sublime/blob/5851dfac17f88101f00fbfe9a5f9eff14c693c25/emmet/emmet-app.js)
a268f70a50a88eaa5cce0d735cb96afc57630547, connector text 372604 chars:
Underscore.js 1.3.3 copyright header, own global emmet module loader,
emmet.define('abbreviationParser', ...). This is a separate historical
core source witness, not evidence that Ace imported that core or exact
version. Current Ace adapter uses injected emmet object; no parser
implementation established. Add bounded known-marker negatives across
shipped Ace JS, not absence proof for transformed core. No separate
Emmet/Underscore record, notice or vulnerability identity from this lead.

## Loading and product boundary

Current adapter has no default core URL. setupContext reads window.emmet
if private emmet unset. setCore(string) stores emmetPath, setCore(object)
sets core directly. load() warns and returns false unless path is a string;
otherwise calls config.loadModule(path, callback). On supported mode
change it calls load and attaches commands; enableEmmet default true
only once adapter's option registered. This is not a network request
from HTML/CSS mode alone. Ace config.moduleUrl uses configured paths or
explicit setModuleUrl; loadModule invokes net.loadScript when packaged.
Do not claim arbitrary setCore strings are always fetched verbatim.

Current upstream demo/emmet.html 2b159bfe9cf85582d2b07da8aa4d22c20786f52a
contains placeholder comment for separately compiled Emmet script; Ace
emmet_test.js ec6ba4a3cb99f7051d6579736aeb5f748355f718 tests Tab without
core and injected mock. HASS dev.html 7ad7078f9ede9d0bb39511e621dbfe323445aa88
loads ace.js/bootstrap/modelist/language_tools; editor initialization
has completion/snippets/workers, no Emmet load or setCore. Restored
localStorage pochass options passed to editor.setOptions; no explicit
Emmet feature or core URL. ace-bootstrap 46c7e01828c60e7ac47618b3fd9c5c860e23d4a4
sets local asset paths; guards workers/excluded snippets, not arbitrary
Emmet module or arbitrary page JS. CSP script-src self + nonce blocks
cross-origin scripts absent separately authorized paths; not a blanket
no-network sandbox. Same-origin arbitrary module loading not generally
deny-by-default. Do not equate browser console/manual injection with
normal application workflow. No runtime policy change here.

Added direct/simulated Ingress browser probe: ordinary HTML/CSS edit,
no ext-emmet request or global core; explicitly load local adapter,
intercept loader observation, assert load false/no core request or
callback with no configured core, no external requests/page errors.
No intentional external injection. Added static pin/module and historical
marker negative tests. CI pending, not executed locally.

## Disposition

Historical evidence integrated into existing partial review record and
NOTICE, identical preserved MIT notice; no new runtime component or
license file. Recommend retaining adapter pending independent review
or separately approved exclusion if product utility judged insufficient.
Core is not an established shipped or configured feature. No automatic
removal, no new author request, no core license clearance. Exact import
chronology/authority limitations, independent review and CI pending.
