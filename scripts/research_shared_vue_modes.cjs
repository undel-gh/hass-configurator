// Research-only baseline: inspect exact delivered module definitions and run
// trusted, vendored Ace in isolated Node contexts. Never execute historical inputs.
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
    "mode-jade.js": "b2bfa71c7c3aec18923d0ebb4be72b656c8a50b3c9df28d2d3492bf486974b0d",
    "mode-typescript.js": "823fa8202f8dffe94db7de1b32aa4ce2bc4907bcd93acb6d0144df2d77196e9f",
    "mode-tsx.js": "a397142c99fe29250fc92cebbeec9e069dfd6101047f1044aec0aee496a12e02",
    "mode-vue.js": "d751fb38ae3e3c8ad32435d2c239107ca2d8c4cca2b20e59aa070c8ab31eb1f2"
};
const modules = {
    "ace/mode/jade_highlight_rules": {
        files: ["mode-jade.js", "mode-vue.js"],
        sha: "dd82d087d4e12ada43ab8e00d04c6036494d0d4c503f51c8d4bfa2fe1598f69a", bytes: 3373
    },
    "ace/mode/typescript_highlight_rules": {
        files: ["mode-tsx.js", "mode-typescript.js", "mode-vue.js"],
        sha: "b12c792d5fa6e5d85c6a810d61e6772272e526499b7dd2eac64c727be53fb469", bytes: 1058
    }
};
const raw = {};
for (const [file, digest] of Object.entries(pins)) {
    const bytes = fs.readFileSync(path.join(vendor, file));
    assert.equal(hash(bytes), digest, "Delivered source drift: " + file);
    raw[file] = bytes.toString("utf8");
}
// Byte offsets, using latin1 solely for the ASCII module header scan.
const definitions = data => Array.from(data.toString("latin1").matchAll(/\bace\.define\(\s*['"]([^'"]+)['"]\s*,/g));
const fileNames = fs.readdirSync(vendor, {recursive: true}).filter(name => name.endsWith(".js")).sort();
const moduleReport = {};
for (const [id, spec] of Object.entries(modules)) {
    const hits = [];
    for (const file of fileNames) {
        const data = fs.readFileSync(path.join(vendor, file));
        const defs = definitions(data);
        for (const [i, match] of defs.entries()) {
            if (match[1] !== id) continue;
            const body = data.subarray(match.index, defs[i + 1]?.index ?? data.length);
            assert.equal(body.length, spec.bytes);
            assert.equal(hash(body), spec.sha);
            hits.push(file);
        }
    }
    assert.deepEqual(hits, spec.files);
    moduleReport[id] = {files: hits, bytes: spec.bytes, sha256: spec.sha};
}
const modeNames = ["jade", "typescript", "tsx", "vue"];
const modeFile = name => "mode-" + name + ".js";
const clone = value => JSON.parse(JSON.stringify(value));
function context(names) {
    const ctx = vm.createContext({console, setTimeout, clearTimeout});
    for (const file of ["ace.js", "ext-modelist.js", ...names.map(modeFile)])
        vm.runInContext(raw[file], ctx, {filename: file, timeout: 5000});
    return ctx;
}
const expectedMapping = { "sample.jade": "jade", "sample.pug": "jade", "sample.ts": "typescript",
    "sample.tsx": "tsx", "sample.vue": "vue" };
const cases = {
    jade: [
        ["div.card#main", "start", [["entity.other.attribute-name.class.jade", ".card"], ["entity.other.attribute-name.id.jade", "#main"]]],
        ["  p Hello #{name}", "start", [["string.interpolated.jade", "#{name}"]]],
        ['  a(href="/x") Link', "start", [["punctuation", ")"]]],
        ["// note", ["comment_block", 0, "start"], [["comment", "// note"]]],
        ["p Done", "start", [["meta.tag.any.jade", "p"]]]
    ],
    typescript: [
        ["interface Example {", "start", [["keyword", "interface"]]],
        ["  value: string;", "start", [["storage.type.variable.ts", "string"]]],
        ["  flag: bool;", "start", [["storage.type.variable.ts", "bool"]]],
        ["}", "no_regex", [["paren.rparen", "}"]]],
        ["class Example {}", "no_regex", [["storage.type.variable.ts", " Example"]]],
        ["const x = value as string;", "start", [["keyword", "as"], ["storage.type.variable.ts", "string"]]],
        ["const y = AS;", "start", [["keyword", "AS"]]]
    ],
    tsx: [
        ["interface Props { value: string }", "no_regex", [["keyword", "interface"], ["storage.type.variable.ts", "string"]]],
        ["const View = (p: Props) => <div>{p.value}</div>;", "start", [["meta.tag.tag-name.xml", "div"], ["paren.quasi.start", "{"]]]
    ],
    vue: [
        ['<template lang="jade">', "jade-start", [["string.attribute-value.xml", '"jade"']]],
        ["div.card#main", "jade-start", [["entity.other.attribute-name.class.jade", ".card"], ["entity.other.attribute-name.id.jade", "#main"]]],
        ["  p Hello #{name}", "jade-start", [["string.interpolated.jade", "#{name}"]]],
        ["</template>", "start", [["meta.tag.template.tag-name.xml", "template"]]],
        ['<script lang="ts">', "ts-start", [["string.attribute-value.xml", '"ts"']]],
        ["interface Example { value: string; }", "ts-no_regex", [["keyword", "interface"], ["storage.type.variable.ts", "string"]]],
        ["class Example {}", "ts-no_regex", [["storage.type.variable.ts", " Example"]]],
        ["</script>", "start", [["meta.tag.script.tag-name.xml", "script"]]],
        ["<template>", "start", [["meta.tag.tag-name.xml", "template"]]],
        ["<div>{{ value }}</div>", "start", [["punctuation", "{{"], ["punctuation", "}}"]]],
        ["</template>", "start", [["meta.tag.tag-name.xml", "template"]]],
        ["<style>", "css-start", [["meta.tag.style.tag-name.xml", "style"]]],
        ["div { color: red; }", "css-start", [["support.type", "color"]]],
        ["</style>", "start", [["meta.tag.style.tag-name.xml", "style"]]],
        ['<template lang="pug">', "start", [["string", '"pug"']]],
        ["div.card#main", "start", [["text.xml", "div.card#main"]]],
        ["</template>", "start", [["meta.tag.tag-name.xml", "template"]]]
    ]
};
function replay(ctx, name) {
    const modelist = ctx.ace.require("ace/ext/modelist");
    for (const [file, mode] of Object.entries(expectedMapping))
        assert.equal(modelist.getModeForPath(file).mode, "ace/mode/" + mode);
    const instance = new (ctx.ace.require("ace/mode/" + name).Mode)();
    assert.equal(instance.$id, "ace/mode/" + name);
    const tokenizer = instance.getTokenizer();
    let state = "start";
    return cases[name].map(([line, expectedState, expectedTokens]) => {
        const result = tokenizer.getLineTokens(line, state);
        state = result.state;
        const tokens = clone(result.tokens).map(t => [t.type, t.value]);
        assert.equal(tokens.map(t => t[1]).join(""), line);
        assert.deepEqual(clone(state), expectedState);
        for (const witness of expectedTokens)
            assert(tokens.some(t => t[0] === witness[0] && t[1] === witness[1]),
                name + " missing token " + JSON.stringify(witness));
        return {state: clone(state), tokens};
    });
}
const separate = Object.fromEntries(modeNames.map(name => [name, replay(context([name]), name)]));
const orders = [modeNames, [...modeNames].reverse()];
for (const order of orders) {
    const ctx = context(order);
    for (const name of modeNames)
        assert.deepEqual(replay(ctx, name), separate[name], "Shared carrier load order drift: " + name);
}
const output = process.argv[2];
assert(output, "Specify output evidence path");
const sourceCheckout = execFileSync("git", ["rev-parse", "HEAD"], {cwd: root, encoding: "utf8"}).trim();
fs.writeFileSync(output, JSON.stringify({
    source_checkout: sourceCheckout, status: "bounded-current-tokenizer-baseline", clearance: "not-granted",
    node_version: process.version, file_pins: pins, scanned_js_files: fileNames.length, module_copies: moduleReport,
    modelist: expectedMapping, mixed_load_orders: orders, cases_per_order: Object.values(cases).reduce((sum, rows) => sum + rows.length, 0),
    modes: separate, limitations: "Exact delivered Node tokenizer, synthetic fixtures only; not browser, external license or future replacement acceptance."
}, null, 2) + "\n");
