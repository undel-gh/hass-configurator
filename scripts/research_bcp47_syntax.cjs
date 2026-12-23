"use strict";
// R5.9a.4 research only. Functional requirements: RFC 5646 sections 2.1, 2.2.9, 4.4.
// This is project-authored experimental code; not shipped or imported by the application.
// Fixed technical tag identifiers: RFC 5646 section 2.1 (case-normalized).
const grandfathered = [
  "art-lojban",
  "cel-gaulish",
  "en-gb-oed",
  "i-ami",
  "i-bnn",
  "i-default",
  "i-enochian",
  "i-hak",
  "i-klingon",
  "i-lux",
  "i-mingo",
  "i-navajo",
  "i-pwn",
  "i-tao",
  "i-tay",
  "i-tsu",
  "no-bok",
  "no-nyn",
  "sgn-be-fr",
  "sgn-be-nl",
  "sgn-ch-de",
  "zh-guoyu",
  "zh-hakka",
  "zh-min",
  "zh-min-nan",
  "zh-xiang"
];
function inspectTag(value) {
  // Reject before case folding: Unicode case mappings must not introduce ASCII.
  if (typeof value !== "string" || value.length === 0) return { wellFormed: false, unique: false };
  const parts = value.split("-");
  for (const part of parts) {
    if (part.length < 1 || part.length > 8) return { wellFormed: false, unique: false };
    for (let j = 0; j < part.length; j++) {
      const c = part.charCodeAt(j);
      if (!(c >= 48 && c <= 57 || c >= 65 && c <= 90 || c >= 97 && c <= 122)) {
        return { wellFormed: false, unique: false };
      }
    }
  }
  const tokens = parts.map(p => p.toLowerCase());
  if (grandfathered.includes(tokens.join("-"))) return { wellFormed: true, unique: true };
  const fail = { wellFormed: false, unique: false };
  if (tokens[0] === "x") return tokens.length > 1 ? { wellFormed: true, unique: true } : fail;
  const alpha = p => typeof p === "string" && /^[a-z]+$/.test(p);
  const digit = p => typeof p === "string" && /^[0-9]+$/.test(p);
  const primary = tokens[0];
  if (!alpha(primary) || primary.length < 2) return fail;
  let i = 1;
  if (primary.length <= 3) {
    for (let n = 0; n < 3 && tokens[i]?.length === 3 && alpha(tokens[i]); n++) i++;
  }
  if (tokens[i]?.length === 4 && alpha(tokens[i])) i++;
  if (tokens[i]?.length === 2 && alpha(tokens[i]) || tokens[i]?.length === 3 && digit(tokens[i])) i++;
  const variants = new Set();
  const extensions = new Set();
  let unique = true;
  while (i < tokens.length && (tokens[i].length >= 5 ||
      tokens[i].length === 4 && digit(tokens[i][0]))) {
    if (variants.has(tokens[i])) unique = false;
    variants.add(tokens[i++]);
  }
  while (i < tokens.length && tokens[i].length === 1 && tokens[i] !== "x") {
    const key = tokens[i++];
    if (extensions.has(key)) unique = false;
    extensions.add(key);
    const start = i;
    while (i < tokens.length && tokens[i].length >= 2) i++;
    if (i === start) return fail;
  }
  if (tokens[i] === "x") {
    i++;
    if (i === tokens.length) return fail;
    // All remaining subtags are already checked ASCII, 1..8.
    i = tokens.length;
  }
  return i === tokens.length ? { wellFormed: true, unique } : fail;
}
const valid = [
  "sr-Qaaa-RS",
  "en-US-u-islamcal",
  "zh-CN-a-myext-x-private",
  "en-a-myext-b-another",
  "de",
  "fr",
  "ja",
  "i-enochian",
  "zh-Hant",
  "zh-Hans",
  "sr-Cyrl",
  "sr-Latn",
  "zh-cmn-Hans-CN",
  "cmn-Hans-CN",
  "zh-yue-HK",
  "yue-HK",
  "zh-Hans-CN",
  "sr-Latn-RS",
  "sl-rozaj",
  "sl-rozaj-biske",
  "sl-nedis",
  "de-CH-1901",
  "sl-IT-nedis",
  "hy-Latn-IT-arevela",
  "de-DE",
  "en-US",
  "es-419",
  "de-CH-x-phonebk",
  "az-Arab-x-AZE-derbend",
  "x-whatever",
  "qaa-Qaaa-QM-x-southern",
  "de-Qaaa",
  "sr-Latn-QM",
  "en-a-aaa-b-bbb-x-xyz",
  "en-b-ccc-bbb-a-aaa-X-xyz",
  "lv",
  "ru",
  "EN-us",
  "zh-Hant-TW",
  "X-a",
  "x-1",
  "en-X-a",
  "en-0-aa",
  "en-a-12345678",
  "en-u-ca-gregory",
  "en-x-x-x",
  "abcd",
  "abcdefgh",
  "en-abc-def-ghi",
  "en-123",
  "en-1abc",
  "en-abcde",
  "en-abcdefgh",
  "en-x-1901-1901",
  "en-a-aaa-aab",
  "zz-Zzzz-ZZ",
  "en-abc-def-ghi-Latn-US-1901-a-xx-x-1",
  "art-lojban",
  "cel-gaulish",
  "en-gb-oed",
  "i-ami",
  "i-bnn",
  "i-default",
  "i-enochian",
  "i-hak",
  "i-klingon",
  "i-lux",
  "i-mingo",
  "i-navajo",
  "i-pwn",
  "i-tao",
  "i-tay",
  "i-tsu",
  "no-bok",
  "no-nyn",
  "sgn-be-fr",
  "sgn-be-nl",
  "sgn-ch-de",
  "zh-guoyu",
  "zh-hakka",
  "zh-min",
  "zh-min-nan",
  "zh-xiang",
  "ART-LOJBAN",
  "CEL-GAULISH",
  "EN-GB-OED",
  "I-AMI",
  "I-BNN",
  "I-DEFAULT",
  "I-ENOCHIAN",
  "I-HAK",
  "I-KLINGON",
  "I-LUX",
  "I-MINGO",
  "I-NAVAJO",
  "I-PWN",
  "I-TAO",
  "I-TAY",
  "I-TSU",
  "NO-BOK",
  "NO-NYN",
  "SGN-BE-FR",
  "SGN-BE-NL",
  "SGN-CH-DE",
  "ZH-GUOYU",
  "ZH-HAKKA",
  "ZH-MIN",
  "ZH-MIN-NAN",
  "ZH-XIANG"
];
const malformed = [
  "de-419-DE",
  "a-DE",
  "",
  "e",
  "abcdefghi",
  "123",
  "en-",
  "-en",
  "en--US",
  "!en!",
  "en_US",
  " en",
  "en ",
  "en\n",
  "en\r",
  "en\t",
  "en ",
  "en\u0000",
  "en ",
  "en-K",
  "en-İ",
  "en-ſ",
  "еn",
  "en-😀",
  "en–US",
  "en-ＡＢ",
  "x",
  "X",
  "x-",
  "x-123456789",
  "en-x",
  "en-X",
  "en-x-",
  "en-x-123456789",
  "en-a",
  "en-a-x-z",
  "en-a-b-foo",
  "en-0",
  "en-a-123456789",
  "en-Latn-Cyrl",
  "en-US-GB",
  "en-US-Latn",
  "en-abc-def-ghi-jkl",
  "abcd-abc",
  "en-1234-Latn",
  "en-12",
  "en-abcd-efgh",
  "en-123456789",
  "en-abcde-US",
  "en-a-aa-US-x",
  "en-9-z",
  "en-x--a",
  "i-klingon-x-a",
  "en-GB-oed-x-a",
  "sgn-BE-FR-x-a",
  "en-a-aa-",
  "en-9-1",
  "en-1ab",
  "en-abcde-abc",
  "en-abc-def-ghi-jkl-MN"
];
const duplicates = [
  "ar-a-aaa-b-bbb-a-ccc",
  "de-1901-1901",
  "en-abcde-ABCDE",
  "en-a-foo-A-bar",
  "en-0-aa-0-bb",
  "en-a-aa-b-bb-a-cc",
  "en-1abc-1ABC"
];
function runResearch() {
  const cases = new Map();
  function add(tag, wellFormed, unique) {
    const key = JSON.stringify(tag);
    const expectation = {tag, wellFormed, unique};
    if (cases.has(key) && JSON.stringify(cases.get(key)) !== JSON.stringify(expectation)) throw Error("Conflicting fixture: "+key);
    cases.set(key, expectation);
  }
  for(const tag of valid) add(tag,true,true);
  for(const tag of malformed) add(tag,false,false);
  for(const tag of duplicates) add(tag,true,false);
  // Deterministic independent boundary families, not derived from the historical regex.
  for(let n=0;n<=10;n++){
    add("a".repeat(n), n>=2&&n<=8,n>=2&&n<=8);
    add("x-"+"a".repeat(n),n>=1&&n<=8,n>=1&&n<=8);
    add("en-a-"+"a".repeat(n),n>=2&&n<=8,n>=2&&n<=8);
    add("en-"+"1"+"a".repeat(n),n>=3&&n<=7,n>=3&&n<=7);
    add("en-"+"a".repeat(n),n>=2&&n<=8,n>=2&&n<=8);
  }
  for(const tag of valid){
    add(tag+"!",false,false);
    add(" "+tag,false,false);
    add(tag+"-",false,false);
  }
  // No invented RFC maximum; exercise a long valid private-use suffix and an invalid tail.
  const long="en-x-"+Array(4096).fill("abcdef12").join("-");
  add(long,true,true);
  add(long+"!",false,false);
  for(const row of cases.values()){
    const observed=inspectTag(row.tag);
    if(observed.wellFormed!==row.wellFormed||observed.unique!==row.unique) throw Error("Candidate mismatch: "+JSON.stringify(row.tag.slice(0,100)));
  }
  for(const value of [null,undefined,123,{},[],true]) {
    const observed=inspectTag(value);
    if(observed.wellFormed||observed.unique) throw Error("Non-string accepted");
  }
  const counts={accepted:0,malformed:0,duplicates:0};
  for(const row of cases.values()) counts[!row.wellFormed?"malformed":row.unique?"accepted":"duplicates"]++;
  return {cases:[...cases.values()],counts,nonStringCases:6,longInputLength:long.length};
}
function extractLegacyExpression(workerText) {
  const marker = '"../../node_modules/htmlhint/dist/core/rules/html-lang-require.js"';
  const sections = workerText.split(marker);
  if (sections.length !== 2) throw Error("HTMLHint rule marker drift");
  const section = sections[1].split('"../../node_modules/htmlhint/dist/core/rules/')[0];
  const matches = [...section.matchAll(/new RegExp\(("(?:[^"\\]|\\.)*"),"g"\)/g)];
  if (matches.length !== 1) throw Error("HTMLHint expression shape drift");
  const expression = JSON.parse(matches[0][1]);
  if (expression.length !== 590) throw Error("HTMLHint expression length drift");
  return expression;
}
function compareLegacy(workerText, cases) {
  const expression = extractLegacyExpression(workerText);
  const counts = {bothAccept:0,bothReject:0,oldAcceptNewReject:0,oldRejectNewAccept:0,excludedLong:0};
  const newlyAccepted = [];
  for (const row of cases) {
    // This is a bounded correctness replay, not an old-expression stress benchmark.
    if (row.tag.length > 1000) { counts.excludedLong++; continue; }
    const before = new RegExp(expression, "g").test(row.tag);
    const after = row.wellFormed && row.unique;
    counts[before ? (after ? "bothAccept" : "oldAcceptNewReject") :
      (after ? "oldRejectNewAccept" : "bothReject")]++;
    if (!before && after) newlyAccepted.push(row.tag);
  }
  return {counts,newlyAccepted};
}
if (require.main === module) {
  const {cases, ...report} = runResearch();
  const evidence = {schema: 1, status: "research-only", clearance: "not-granted",
    sourceCheckout: process.env.HC_RESEARCH_HEAD || null,
    nodeVersion: process.version, ...report, totalStringCases: cases.length};
  const args = process.argv.slice(2);
  if (args.length) {
    if (args.length !== 2 || args[0] !== "--legacy-worker") throw Error("Usage: node scripts/research_bcp47_syntax.cjs [--legacy-worker PATH]");
    const bytes = require("node:fs").readFileSync(args[1]);
    const crypto = require("node:crypto");
    const sha = crypto.createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");
    if (sha !== "63e2c21f5fbe7987bae23da5abacb78bf9f4131b") throw Error("Legacy worker Git blob drift");
    evidence.legacyWorkerGitBlob = sha;
    evidence.legacyComparison = compareLegacy(bytes.toString("utf8"), cases);
  }
  process.stdout.write(JSON.stringify(evidence, null, 2) + "\n");
}
module.exports = {inspectTag, runResearch, extractLegacyExpression, compareLegacy};
