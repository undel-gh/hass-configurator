/* R5.9a.5 research only. No delivered code is modified. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execFileSync } = require('node:child_process');
const pins = {
  "hass_configurator/dev.html": "7ad7078f9ede9d0bb39511e621dbfe323445aa88",
  "hass_configurator/ace-bootstrap.js": "46c7e01828c60e7ac47618b3fd9c5c860e23d4a4",
  "hass_configurator/vendor/ace/theme-monokai.js": "824a528ddd5edb6c3ff523ca885567cbe4dc25af",
  "hass_configurator/vendor/ace/theme-dracula.js": "75ad12708e8827f8f50963c5e1c788633a04bfd0",
  "hass_configurator/vendor/ace/theme-one_dark.js": "f8e75072a0c4f0bc3ca09187c2b66aa02da9a75f",
  "hass_configurator/vendor/ace/theme-nord_dark.js": "07c0428b139283922ddc2eee1a39bde92cb11d46",
  "hass_configurator/vendor/ace/theme-tomorrow_night.js": "89d6a631a9826fdcad72ad56d2d69526e4ddb439",
  "hass_configurator/vendor/ace/ext-options.js": "145af72871a828c01c7bd621724f6b2468d41009",
  "hass_configurator/vendor/ace/ext-settings_menu.js": "8cd60a56342ca4661d93bbf6bf15c3670a0dfd42",
  "hass_configurator/vendor/ace/ext-textarea.js": "55afeadecf4638f4b45c46b44a90dedddc9f81e5",
  "hass_configurator/vendor/ace/ext-themelist.js": "1c9bb5ab5e645f802b27f649b24a5a7233bc9fad",
  "hass_configurator/third_party/licenses/embedded/dracula-theme-mit.txt": "31dfc8c94d094ab3a2d272c3d937207e0fc3da22"
};
function research(files) {
  const check=(v,m)=>{if(!v)throw Error(m)};
  const equal=(a,b,m)=>check(JSON.stringify(a)===JSON.stringify(b),m+": "+JSON.stringify([a,b]));
  const once=(s,a,b)=>{check(s.split(a).length===2,"unique source anchor: "+a);return s.replace(a,b)};
  const between=(s,a,b)=>{check(s.split(a).length===2,"unique start: "+a);let tail=s.slice(s.indexOf(a));let end=tail.indexOf(b);check(end>0,"end anchor: "+b);return tail.slice(0,end)};
  const root="hass_configurator/", vendor=root+"vendor/ace/";
  const dev=files[root+"dev.html"], boot=files[root+"ace-bootstrap.js"];
  const profile=s=>JSON.parse(s.match(/\/\* HC_WORKER_PROFILE_BEGIN \*\/\s*([\s\S]*?)\s*\/\* HC_WORKER_PROFILE_END \*\//)[1]);
  const ids=s=>[...between(s,'id="theme">','</select>').matchAll(/<option value="([^"]+)">/g)].map(m=>m[1]);
  const prefix="ace/theme/";
  const names=["monokai","dracula","one_dark","nord_dark","tomorrow_night"];
  const oldIds=ids(dev);
  equal(names.map(n=>oldIds.includes(prefix+n)),[true,false,false,false,true],"selector baseline");
  equal(profile(boot).excluded_themes,["theme-kr_theme.js","theme-kuroir.js"],"theme profile baseline");
  const luminance=h=>{
    const v=h.slice(1).match(/../g).map(x=>parseInt(x,16)/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);
    return v[0]*.2126+v[1]*.7152+v[2]*.0722;
  };
  const contrast=(a,b)=>{const l=[luminance(a),luminance(b)].sort((x,y)=>y-x);return (l[0]+.05)/(l[1]+.05)};
  const cssByName={};
  const metrics=names.map(name=>{
    const raw=files[vendor+"theme-"+name+".js"];
    check(raw.includes('"ace/theme/'+name+'"')&&raw.includes("isDark=!0"),"dark module "+name);
    // Decode the bounded, pinned CSS string only; never execute vendor JS.
    const literal=raw.match(/n\.exports=(["'])(.*?)\1\}\),ace\.define/);
    check(literal,"CSS carrier "+name);
    const css=literal[2].replace(/\\u([0-9a-f]{4})/gi,(_,h)=>String.fromCharCode(parseInt(h,16))).replaceAll("\\n","\n").replaceAll('\\"','"');
    cssByName[name]=css;
    const cls=".ace-"+name.replaceAll("_","-");
    const rules=[...css.replace(/\/\*[\s\S]*?\*\//g,"").matchAll(/([^{}]+)\{([^{}]+)\}/g)].map(m=>[m[1].trim().split(",").map(x=>x.trim()),m[2]]);
    const get=(sel,prop)=>{
      const d=rules.filter(x=>x[0].includes(sel)).at(-1)?.[1];
      const result=d?.match(new RegExp("(?:^|;|\\n)\\s*"+prop+":\\s*(#[0-9a-fA-F]{6})(?![0-9a-fA-F])"))?.[1];
      check(result,"opaque color "+name+" "+sel+" "+prop);return result.toLowerCase();
    };
    const background=get(cls,"background-color");
    const roles={};
    for(const role of ["text","keyword","constant.ace_numeric","string","comment","cursor","variable"]){
      const fg=get(role==="text"?cls:cls+" .ace_"+role,"color");
      const ratio=contrast(fg,background);
      roles[role]={foreground:fg,ratio:+ratio.toFixed(2),atLeast45:ratio>=4.5};
    }
    return {name,background,selectorPresent:oldIds.includes(prefix+name),roles};
  });
  const draculaHeader=cssByName.dracula.match(/^\/\*[\s\S]*?\*\//)[0];
  equal(draculaHeader,files[root+"third_party/licenses/embedded/dracula-theme-mit.txt"].trimEnd(),"exact Dracula notice");
  const images=n=>[...cssByName[n].matchAll(/data:image\/png;base64,([A-Za-z0-9+/=]+)/g)].map(m=>m[1]);
  equal(images("dracula").length,2,"Dracula PNG count");
  equal(images("tomorrow_night").length,2,"Tomorrow PNG count");
  equal(images("monokai").length,2,"Monokai PNG count");
  const guides={draculaNormalEqualsTomorrow:images("dracula")[0]===images("tomorrow_night")[0],tomorrowActiveEqualsMonokai:images("tomorrow_night")[1]===images("monokai")[1]};
  const catalogs=["ext-options.js","ext-settings_menu.js","ext-textarea.js","ext-themelist.js"].map(file=>{
    const raw=files[vendor+file], marker=file==="ext-textarea.js"?'monokai:"Monokai"':'["Monokai","monokai","dark"]';
    check(raw.split(marker).length===2,"catalog marker "+file);
    return {file,marker,firstPartyLiteralReference:dev.includes("ace/"+file.replace(".js","").replace("ext-","ext/"))||boot.includes("ace/"+file.replace(".js","").replace("ext-","ext/"))};
  });
  function candidate(name){
    const cb=once(once(boot,'"theme-kr_theme.js", "theme-kuroir.js"','"theme-kr_theme.js", "theme-kuroir.js", "theme-monokai.js"'),"'ace/theme/monokai'","'"+prefix+name+"'");
    let cd=once(dev,"'dark':  'ace/theme/monokai'","'dark':  '"+prefix+name+"'");
    cd=once(cd,'<option value="ace/theme/monokai">Monokai</option>',name==="dracula"?'<option value="ace/theme/dracula">Dracula</option>':"");
    check(!ids(cd).includes(prefix+"monokai"),"removed selector");
    equal(ids(cd).filter(x=>x===prefix+name).length,1,"unique fallback selector");
    return {boot:cb,dev:cd};
  }
  // Execute only exact first-party snippets with inert test doubles. The model
  // records requested themes, not asynchronous module loads or actual DOM/CSS.
  function simulate(source,saved,mode,systemDark){
    const window={},storage=saved===undefined?{}:{pochass:JSON.stringify(saved)};
    const before=storage.pochass, calls=[],posts=[],options={};
    let system=systemDark,attr=mode==="auto"?null:mode,listener,selectValue="";
    const themeIds=ids(source.dev);
    const select={tagName:"SELECT",get value(){return selectValue},set value(v){selectValue=themeIds.includes(v)?v:""}};
    const document={documentElement:{getAttribute:()=>attr,setAttribute:(_,v)=>{attr=v},removeAttribute:()=>{attr=null}},getElementById:id=>id==="theme"?select:null};
    window.matchMedia=()=>({matches:system,addEventListener:(_,fn)=>{listener=fn}});
    const editor={setOptions:o=>{Object.assign(options,o);if(Object.hasOwn(o,"theme"))calls.push(o.theme)},getOptions:()=>({...options}),setTheme:t=>{calls.push(t);options.theme=t},getSession:()=>({setMode:m=>{options.mode=m}})};
    const $={ajax:o=>{posts.push({url:o.url,type:o.type,body:JSON.parse(o.data)})}};
    const Materialize={toast:()=>{}};
    const resolver=between(source.boot,"window.hcAceResolveTheme = function (theme) {","    window.hcAceSupportsWorker");
    const restore=between(source.dev,'if (localStorage.hasOwnProperty("pochass")) {',"    function set_save_prompt");
    const apply=between(source.dev,"function apply_settings() {","    function update_worker_status");
    const management=between(source.dev,"var THEME_MODES =","    function save_ace_settings");
    const save=between(source.dev,"function save_ace_settings() {","    }")+"    }";
    const run=new Function("window","profile","localStorage","editor","document","$","Materialize",
      "'use strict';\n"+resolver+"\n"+restore+"\n"+apply+"\n"+management+"\n"+save+"\nreturn {cycleTheme,save_ace_settings};");
    const api=run(window,profile(source.boot),storage,editor,document,$,Materialize);
    return {calls,posts,options,before,storage,select,window,api,get mode(){return attr||"auto"},os:v=>{system=v;listener()}};
  }
  const legacy={dev,boot},variants=[["legacy",legacy,"monokai"],["dracula",candidate("dracula"),"dracula"],["tomorrow_night",candidate("tomorrow_night"),"tomorrow_night"]];
  const inputs=[undefined,{},...["monokai","kr_theme","kuroir"].flatMap(n=>[n,prefix+n]),prefix+"github",prefix+"dracula",prefix+"tomorrow_night"].map((x,i)=>i===0?undefined:i===1?{tabSize:3,useWorker:true,mode:"ace/mode/yaml",showInvisibles:true}:{theme:x,tabSize:3,useWorker:true,mode:"ace/mode/yaml",showInvisibles:true});
  const modes=[["auto",false],["auto",true],["light",false],["light",true],["dark",false],["dark",true]];
  let startup=0,modeEvents=0,rollback=0,resolverCases=0;
  for(const [label,source,dark] of variants){
    const resolved=(t)=>{
      if(typeof t!=="string")return t;
      const n=t.replace(/^ace\/theme\//,"");
      if(n==="kuroir")return prefix+"chrome";
      if(n==="kr_theme"||(label!=="legacy"&&n==="monokai"))return prefix+dark;
      return t;
    };
    for(const saved of inputs)for(const [mode,os] of modes){
      const s=simulate(source,saved,mode,os);
      const final=prefix+((mode==="dark"||(mode==="auto"&&os))?dark:"chrome");
      equal(s.calls.at(-1),final,label+" startup final");
      equal(s.select.value,final,label+" selector");
      equal(s.mode,mode,label+" mode preserved");
      equal(s.storage.pochass,s.before,label+" storage not rewritten");
      equal(s.posts,[],label+" startup no write");
      equal(s.options.useWorker,false,label+" worker off");
      if(saved){
        equal(s.options.tabSize,3,label+" tab size");
        equal(s.options.mode,"ace/mode/yaml",label+" mode option");
        equal(s.options.showInvisibles,true,label+" invisible option");
        if(Object.hasOwn(saved,"theme"))equal(s.calls[0],resolved(saved.theme),label+" first restoration");
      }
      if(label!=="legacy")check(!s.calls.some(x=>x==="monokai"||x===prefix+"monokai"),"candidate requests Monokai");
      startup++;
    }
    const s=simulate(source,undefined,"auto",false);
    for(const x of [undefined,null,42,{},[],...["monokai","kr_theme","kuroir"].flatMap(n=>[n,prefix+n]),prefix+"github",prefix+"unknown"]){
      equal(s.window.hcAceResolveTheme(x),resolved(x),label+" resolver");resolverCases++;
    }
    s.os(true);equal(s.calls.at(-1),prefix+dark,"auto dark");
    s.os(false);equal(s.calls.at(-1),prefix+"chrome","auto light");
    equal(s.posts,[],"OS no preference POST");modeEvents+=2;
    for(const [m,t] of [["light","chrome"],["dark",dark],["auto","chrome"]]){
      s.api.cycleTheme();equal(s.mode,m,"cycle mode");equal(s.calls.at(-1),prefix+t,"cycle theme");
      equal(s.posts.at(-1),{url:"api/prefs",type:"POST",body:{ui_theme:m}},"POST schema");
      modeEvents++;
    }
    const explicit=simulate(source,undefined,"dark",true);
    explicit.os(false);equal(explicit.calls.length,1,"explicit dark ignores OS");modeEvents++;
    if(label!=="legacy"){
      for(const saved of [{theme:prefix+"monokai",tabSize:3,useWorker:true},{theme:"kr_theme",tabSize:3,useWorker:true}]){
        const up=simulate(source,saved,"dark",false);
        const old=simulate(legacy,JSON.parse(up.storage.pochass),"dark",false);
        equal(old.calls[0],saved.theme==="kr_theme"?prefix+"monokai":saved.theme,"rollback unchanged saved identity");
        equal(old.calls.at(-1),prefix+"monokai","rollback UI dark");rollback++;
        up.api.save_ace_settings();
        const persisted=JSON.parse(up.storage.pochass);
        equal(persisted.theme,prefix+dark,"explicit save persists candidate");
        const oldSaved=simulate(legacy,persisted,"dark",false);
        equal(oldSaved.calls[0],prefix+dark,"rollback reads candidate retained module");
        equal(oldSaved.calls.at(-1),prefix+"monokai","rollback final dark");rollback++;
      }
    }
  }
  return {status:"research-only",clearance:"not-granted",metrics,guides,catalogs,counts:{startup,resolverCases,modeEvents,rollback},limitations:["Exact pinned first-party snippets with synchronous inert doubles; no actual browser, Ace module loading, CSS cascade, network, cache or installed artifact acceptance.","Static opaque foreground/background pairs only, not full accessibility conformance.","No runtime change, physical absence, license grant or selection authorization."]};
}
const root = path.resolve(__dirname, '..');
const files = {};
for (const [name, expected] of Object.entries(pins)) {
  const bytes = execFileSync('git',['show','b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c:'+name],{cwd:root,maxBuffer:4*1024*1024});
  const hash = crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
  if (hash !== expected) throw Error('R5.9a.5 pinned source drift: '+name);
  files[name] = bytes.toString('utf8');
}
const result = research(files);
result.historicalTree = "b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c";
result.sourceCheckout = execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();
result.nodeVersion = process.version;
result.sourcePins = pins;
console.log(JSON.stringify(result,null,2));
