// Research-only delivered tokenization, not execution of external source.
"use strict";
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const {execFileSync} = require("node:child_process");
const root = path.join(__dirname, "..");
const vendor = path.join(root, "hass_configurator", "vendor", "ace");
const hash = data => crypto.createHash("sha256").update(data).digest("hex");
const pins = {
    "ace.js": "6430923a29a3d30f94eb321700a56ec12cb8060270831632087d166bbac7aca9",
    "ext-modelist.js": "0cca2a5f5d08d05ea7928a5c967b640fd6abb0ef0dd813bd182b5a2c206cae71",
    "mode-plsql.js": "982c665903a599c5781ba9154f52ce4470e4d4259e1d904e987a45391948d18d",
    "mode-sql.js": "6569712317b0729fd77db9423cd427febc2e9b1cfe93a09913ddca004939bca7"
};
const raw = {};
for (const [file, digest] of Object.entries(pins)) {
    const bytes = fs.readFileSync(path.join(vendor, file));
    assert.equal(hash(bytes), digest);
    raw[file] = bytes.toString("utf8");
}
const files = fs.readdirSync(vendor, {recursive: true}).filter(f => f.endsWith(".js")).sort();
const hits = [];
for (const file of files) {
    const source = fs.readFileSync(path.join(vendor, file), "utf8");
    for (const match of source.matchAll(/\bace\.define\(\s*['"]ace\/mode\/plsql_highlight_rules['"]\s*,/g))
        hits.push(file);
}
assert.deepEqual(hits, ["mode-plsql.js"]);
// Exact delivered four literal dictionaries (validated against immutable Ace
// source and plain archive separately by research_imported_grammars.py).
const fields = [...raw["mode-plsql.js"].matchAll(/"([a-z0-9_]+(?:\|[a-z0-9_]+)+)"/g)]
    .slice(0, 4).map(m => m[1].split("|"));
assert.deepEqual(fields.map(f => f.length), [106, 2, 137, 28]);
for (const f of fields) assert.equal(new Set(f).size, f.length);
const expected = new Map();
// Match the explicitly pinned mapper's category precedence, not lexer categories
// from ANTLR. CASE appears in both functions and keywords.
for (const [index, category] of [[2,"support.function"],[0,"keyword"],[1,"constant.language"],[3,"storage.type"]])
    for (const word of fields[index]) expected.set(word, category);
assert.equal(expected.size, 272);
assert.equal(expected.get("case"), "keyword");
const mapping = {"a.sql":"sql","a.SQL":"sql","a.plsql":"plsql","a.PLSQL":"plsql",
    "a.pls":"text","a.pks":"text","a.pkb":"text","a.ora":"text"};
const cases = [
    ["SELECT case TRUE false decimal rOw_NuMbEr rownum qualify order overlaps", "start",
        [["keyword","SELECT"],["keyword","case"],["constant.language","TRUE"],["constant.language","false"],["storage.type","decimal"],["support.function","rOw_NuMbEr"],["support.function","rownum"],["keyword","qualify"],["keyword","order"],["keyword","overlaps"]]],
    ["abs count user sysdate varchar2 custom_id 42", "start",
        [["support.function","abs"],["support.function","count"],["support.function","user"],["support.function","sysdate"],["storage.type","varchar2"],["identifier","custom_id"],["constant.numeric","42"]]],
    ["-- qualify rownum", "start", [["comment","-- qualify rownum"]]],
    ["/* begin", "comment.start", [["comment.start","/*"],["comment"," begin"]]],
    ["end */ SELECT", "start", [["comment","end "],["comment.end","*/"],["keyword","SELECT"]]],
    ["'case' \"rownum\" `select`", "start", [["string","'case'"],["string",'"rownum"'],["keyword","select"]]],
    ["order,overlaps", "start", [["keyword","order"],["keyword","overlaps"]]],
    ["selectx row_numberx", "start", [["identifier","selectx"],["identifier","row_numberx"]]]
];
const clone = v => JSON.parse(JSON.stringify(v));
const orders = [["plsql","sql"],["sql","plsql"]];
const replays = [];
for (const order of orders) {
    const ctx = vm.createContext({console,setTimeout,clearTimeout});
    for (const f of ["ace.js","ext-modelist.js",...order.map(x => "mode-"+x+".js")])
        vm.runInContext(raw[f],ctx,{filename:f,timeout:5000});
    const modelist = ctx.ace.require("ace/ext/modelist");
    for (const [f, mode] of Object.entries(mapping))
        assert.equal(modelist.getModeForPath(f).mode,"ace/mode/"+mode);
    const tokenizer = name => new (ctx.ace.require("ace/mode/"+name).Mode)().getTokenizer();
    const plsql = tokenizer("plsql"), sql = tokenizer("sql");
    for (const [word,type] of expected)
        for (const spelling of [word,word.toUpperCase()])
            assert.deepEqual(clone(plsql.getLineTokens(spelling,"start")),
                {tokens:[{type,value:spelling}],state:"start"});
    let state = "start";
    const observations = cases.map(([line, next, witnesses]) => {
        const result = clone(plsql.getLineTokens(line,state));
        state = result.state;
        assert.equal(state,next);
        assert.equal(result.tokens.map(t=>t.value).join(""),line);
        for (const [type,value] of witnesses)
            assert(result.tokens.some(t=>t.type===type && t.value===value),line+": "+value);
        return result;
    });
    const sqlControls = [];
    for (const [word,type] of [["qualify","identifier"],["row_number","identifier"],
        ["rownum","identifier"],["decimal","storage.type"],["CASE","keyword"],["`select`","string"]]) {
        const r = clone(sql.getLineTokens(word,"start"));
        assert.deepEqual(r,{tokens:[{type,value:word}],state:"start"});
        sqlControls.push(r);
    }
    replays.push({observations,sqlControls});
}
assert.deepEqual(replays[0],replays[1]);
assert(process.argv[2],"Specify output evidence path");
fs.writeFileSync(process.argv[2], JSON.stringify({
    source_checkout:execFileSync("git",["rev-parse","HEAD"],{cwd:root,encoding:"utf8"}).trim(),
    status:"bounded-current-tokenizer-baseline",clearance:"not-granted",
    node_version:process.version,file_pins:pins,scanned_js_files:files.length,module_copies:hits,
    dictionary_positions:273,distinct_identifiers:272,category_collisions:["case"],
    load_orders:orders,word_assertions_per_order:544,modelist:mapping,fixtures:replays[0],
    limitations:"Exact current tokenizer; no external lexer execution, independent rewrite, browser or original rights acceptance."
},null,2)+"\n");
