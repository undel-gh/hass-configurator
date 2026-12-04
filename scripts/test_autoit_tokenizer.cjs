// Runtime differential in an isolated Node VM, only pinned Ace and the exact
// upstream/delivered mode files provided by the Python launcher.
"use strict";
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const [aceFile, originalFile, deliveredFile, output] = process.argv.slice(2);
const read = p => fs.readFileSync(p, "utf8");
const original = read(originalFile), delivered = read(deliveredFile);
const digest = s => crypto.createHash("sha256").update(s).digest("hex");
assert.equal(digest(original), "0057b52d2e742b5647486b80c620111fe00d6b1145847a86ef91f63e2ed9b523");
assert.equal(digest(delivered), "5f07a9a090b55579704471102f7877c9a39a6e92f3bf6f91f009774f2a4f9e4a");
const dict = original.match(/var \w+="(And\|ByRef\|Case[^"]+)",\w+="(AppDataCommonDir\|AppDataDir[^"]+)";(?=this\.\$rules=)/);
assert(dict);
assert.equal(digest(dict[1]), "5dbd6d46ae7e1220166cb9ef88de9396f4e9947b7b55c20cfe56f30d1fc82ec5");
assert.equal(digest(dict[2]), "630f9bcaf78752cd854302877da3d90038c708f5c2bbebf18c584d2fc8922d54");
function load(mode) {
    const ctx = vm.createContext({console, setTimeout, clearTimeout});
    vm.runInContext(read(aceFile), ctx, {filename: "ace.js", timeout: 5000});
    vm.runInContext(mode, ctx, {filename: "mode-autohotkey.js", timeout: 5000});
    const Mod = ctx.ace.require("ace/mode/autohotkey").Mode;
    const instance = new Mod();
    assert.equal(instance.$id, "ace/mode/autohotkey");
    assert.equal(instance.lineCommentStart, ";");
    const tokenizer = instance.getTokenizer();
    return {tokenizer, instance, metadata: {id: instance.$id, lineComment: instance.lineCommentStart,
        blockComment: JSON.parse(JSON.stringify(instance.blockComment))}};
}
const left = load(original), right = load(delivered);
assert.deepEqual(left.metadata, right.metadata);
function chars(result, replace) {
    return Array.from(result.tokens).flatMap(t => Array.from(t.value, c =>
        [c, replace && t.type === "constant.language" ? "text" : t.type]));
}
let lines = 0, changed = 0, macroHits = 0, unchanged = 0;
function compare(input, stateA = "start", stateB = "start") {
    const a = left.tokenizer.getLineTokens(input, stateA);
    const b = right.tokenizer.getLineTokens(input, stateB);
    assert.equal(Array.from(a.tokens, x => x.value).join(""), input);
    assert.equal(Array.from(b.tokens, x => x.value).join(""), input);
    assert.deepEqual(JSON.parse(JSON.stringify(a.state)), JSON.parse(JSON.stringify(b.state)));
    const before = chars(a, false), after = chars(b, false);
    assert.deepEqual(chars(a, true), after, "Unexpected token delta");
    if (before.some(x => x[1] === "variable.function")) macroHits++;
    if (JSON.stringify(before) === JSON.stringify(after)) unchanged++;
    else changed++;
    lines++;
    return [a.state, b.state];
}
const words = [...new Set(dict[1].split("|"))];
for (const word of words) {
    compare(word);
    compare(word.toLowerCase());
}
const macros = [...new Set(dict[2].split("|"))];
for (const word of macros) {
    compare("@" + word);
    compare("@" + word.toLowerCase());
}
const samples = [
    "MsgBox, Hello", "If x = 1", "Run, notepad.exe", "abs(1)", "A_TickCount",
    "  ; comment", 'x := "word"', "12.5", "-1", "x := 123", "Label:",
    "x := 2+3", "@UNKNOWN", "unknown_name", "#include x", "{", "}"
];
for (const line of samples) compare(line);
for (const sample of [["/*", "If hidden", "*/", "MsgBox, Hello"],
                      ["#cs", "@HOUR hidden", "#ce", "Run, test"]]) {
    let a = "start", b = "start";
    for (const line of sample) [a, b] = compare(line, a, b);
}
assert(changed > 0 && unchanged > 0);
assert.equal(macroHits, 0);
// The last historical createKeywordMapper overwrote $keywordList with
// the macro dictionary. Preserve regex-derived AHK keyword discovery,
// but do not retain this AutoIt completion list through another channel.
const completions = instance => Array.from(
    instance.getCompletions("start", null, {row: 0, column: 0}, ""), c => c.value);
const oldCompletions = completions(left.instance);
const newCompletions = completions(right.instance);
assert.deepEqual(oldCompletions, dict[2].split("|").reverse());
assert.deepEqual(newCompletions, []);
const oldCombined = Array.from(left.instance.getKeywords(true));
const newCombined = Array.from(right.instance.getKeywords(true));
assert.deepEqual(oldCombined, newCombined.concat(oldCompletions));
// This mode has no regex-derived keyword discovery entries in the pinned Ace.
// Equality above still checks that removal has not altered that baseline.
assert.equal(newCombined.length, 0);
assert.deepEqual(Array.from(left.instance.getKeywords()), oldCompletions);
assert.deepEqual(Array.from(right.instance.getKeywords()), []);
fs.writeFileSync(output, JSON.stringify({
    status: "expected-token-delta-only", original_sha256: digest(original),
    delivered_sha256: digest(delivered), unique_dictionary_words: words.length,
    unique_macros: macros.length, lines, changed, unchanged, macro_hits: macroHits,
    metadata: left.metadata,
    keyword_completions_before: oldCompletions.length,
    keyword_completions_after: newCompletions.length,
    regex_keyword_patterns: newCombined.length,
    regex_keyword_patterns_equal: true,
    limitations: ["Pinned tokenizer, standalone vocabulary and bounded samples, not all documents or editor APIs.",
                  "Expected original constant.language character classification changes to text."]
}, null, 2) + "\n");
