/* R5.9a.5.3 — research-only, no runtime writes. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {execFileSync}=require('node:child_process');
const pins={
  "hass_configurator/dev.html": "7ad7078f9ede9d0bb39511e621dbfe323445aa88",
  "hass_configurator/ace-bootstrap.js": "46c7e01828c60e7ac47618b3fd9c5c860e23d4a4",
  "hass_configurator/vendor/ace/ace.js": "67d887d16947036adeb83b52d8255b765e0c5199",
  "hass_configurator/vendor/ace/ext-themelist.js": "1c9bb5ab5e645f802b27f649b24a5a7233bc9fad",
  "hass_configurator/vendor/ace/ext-options.js": "145af72871a828c01c7bd621724f6b2468d41009",
  "hass_configurator/vendor/ace/ext-settings_menu.js": "8cd60a56342ca4661d93bbf6bf15c3670a0dfd42",
  "hass_configurator/vendor/ace/ext-textarea.js": "55afeadecf4638f4b45c46b44a90dedddc9f81e5",
  "docs/ace-builds-1.45.2-lock.json": "bc5feacda1d5542acfd4daf97c452fbd173df010",
  "hass_configurator/vendor/manifest.json": "b0ebaf326b7443a5a52112cf4ef352cffbeeb4e1",
  "scripts/ace_worker_profile.py": "fc7aeae381152b884ca28534f65c848da254772b",
  "hass_configurator/vendor/ace/theme-monokai.js": "824a528ddd5edb6c3ff523ca885567cbe4dc25af",
  "hass_configurator/vendor/ace/theme-dracula.js": "75ad12708e8827f8f50963c5e1c788633a04bfd0",
  "hass_configurator/vendor/ace/theme-tomorrow_night.js": "89d6a631a9826fdcad72ad56d2d69526e4ddb439",
  "hass_configurator/third_party/embedded.json": "0e49d01addb37018268beef7a0d0ce922c4dfb9f"
};
function research(files){
 const check=(v,m)=>{if(!v)throw Error(m)};
 const eq=(a,b,m)=>check(JSON.stringify(a)===JSON.stringify(b),m+": "+JSON.stringify([a,b]));
 const once=(s,a,b)=>{check(s.split(a).length===2,"unique source anchor: "+a);return s.replace(a,b)};
 const between=(s,a,b)=>{check(s.split(a).length===2,"unique start: "+a);const t=s.slice(s.indexOf(a)),e=t.indexOf(b);check(e>0,"end anchor: "+b);return t.slice(0,e)};
 const root="hass_configurator/",vendor=root+"vendor/ace/",prefix="ace/theme/";
 const dev=files[root+"dev.html"],boot=files[root+"ace-bootstrap.js"],core=files[vendor+"ace.js"];
 const profile=s=>JSON.parse(s.match(/\/\* HC_WORKER_PROFILE_BEGIN \*\/\s*([\s\S]*?)\s*\/\* HC_WORKER_PROFILE_END \*\//)[1]);
 const ids=s=>[...between(s,'id="theme">','</select>').matchAll(/<option value="([^"]+)">/g)].map(m=>m[1]);
 const excluded=["kr_theme","kuroir","monokai","dracula"],removed=["monokai","dracula"];
 const fallback=n=>prefix+(n==="kuroir"?"chrome":"tomorrow_night");
 const old=profile(boot),lock=JSON.parse(files["docs/ace-builds-1.45.2-lock.json"]),manifest=JSON.parse(files[root+"vendor/manifest.json"]);
 const all=Object.keys(lock.files_sha256).sort(),baseline=Object.keys(manifest.resources).filter(x=>x.startsWith("vendor/ace/")).map(x=>x.slice(11)).sort();
 const oldRemoved=[...old.excluded,...old.excluded_themes,...old.excluded_snippets],missing=excluded.map(n=>"theme-"+n+".js");
 eq(oldRemoved.length,23,"baseline exclusions");eq(all.length,495,"locked family");eq(baseline,all.filter(x=>!oldRemoved.includes(x)),"manifest/lock partition");
 eq(old.excluded_themes,missing.slice(0,2),"baseline theme exclusions");
 const candidateProfile={...old,excluded_themes:missing},candidate=all.filter(x=>![...old.excluded,...old.excluded_snippets,...missing].includes(x));
 eq(candidate.length,470,"candidate Ace family");eq(baseline.filter(x=>!candidate.includes(x)),["theme-dracula.js","theme-monokai.js"],"only two deletions");
 eq(candidate.filter(x=>x.startsWith("theme-")).length,44,"candidate theme carriers");
 check(files["scripts/ace_worker_profile.py"].includes('name in {"theme-monokai.js", "theme-chrome.js", "theme-textmate.js"}'),"existing validator guard");
 const cd=once(once(dev,'<option value="ace/theme/monokai">Monokai</option>',""),"'dark':  'ace/theme/monokai'","'dark':  'ace/theme/tomorrow_night'");
 eq(ids(dev).length,33,"baseline selector count");eq(ids(cd).length,32,"candidate selector count");eq(ids(cd).filter(x=>x===prefix+"tomorrow_night").length,1,"existing selector unique");
 check(!ids(cd).some(x=>excluded.some(n=>x===prefix+n)),"no excluded UI id");
 let cb=once(boot,'"theme-kr_theme.js", "theme-kuroir.js"','"theme-kr_theme.js", "theme-kuroir.js", "theme-monokai.js", "theme-dracula.js"');
 cb=once(cb,"theme.replace(/^ace\\/theme\\//, '')","theme.replace(/^(?:ace\\/theme\\/|\\.\\/theme\\/)/, '')");
 cb=once(cb,"'ace/theme/monokai'","'ace/theme/tomorrow_night'");
 const loaderAnchor="        if (Array.isArray(name) && name[0] === 'worker') {";
 cb=once(cb,loaderAnchor,`        if (Array.isArray(name) && name[0] === 'theme') {
            name = ['theme', window.hcAceResolveTheme(name[1])];
        } else if (typeof name === 'string' && /^(?:ace\\/theme\\/|\\.\\/theme\\/)/.test(name)) {
            name = window.hcAceResolveTheme(name);
        }
`+loaderAnchor);
 // Strict-mode arguments are not aliased to the parameter name.
 cb=once(cb,"return loadModule.apply(this, arguments);",`var args = Array.prototype.slice.call(arguments);
        args[0] = name;
        return loadModule.apply(this, args);`);
 const hookAnchor="    window.hcAceSupportsWorker = supportsMode;";
 cb=once(cb,hookAnchor,`    var rendererProto = ace.require('ace/virtual_renderer').VirtualRenderer.prototype;
    var setTheme = rendererProto.setTheme;
    rendererProto.setTheme = function (theme, callback) {
        return setTheme.call(this, window.hcAceResolveTheme(theme), callback);
    };
`+hookAnchor);
 eq(profile(cb),candidateProfile,"candidate profile only theme delta");new Function(cb);
 const catalogNames=["ext-themelist.js","ext-options.js","ext-settings_menu.js","ext-textarea.js"],catalogOverlays={},records=[];
 const nameOf=e=>e[1]||e[0].replace(/ /g,"_").toLowerCase();
 for(const file of catalogNames.slice(0,3)){
   const raw=files[vendor+file],m=raw.match(/var r=(\[\["Chrome"\][\s\S]*?\]\]);t\.themesByName/);
   check(m,"catalog anchor "+file);const list=JSON.parse(m[1]),names=list.map(nameOf);
   eq(names.length,43,"catalog baseline "+file);eq(new Set(names).size,names.length,"unique catalog IDs");
   const next=list.filter(e=>!excluded.includes(nameOf(e)));
   eq(next.length,39,"catalog filtered");eq(next.filter(e=>nameOf(e)==="tomorrow_night").length,1,"fallback catalog");
   check(next.every(e=>candidate.includes("theme-"+nameOf(e)+".js")),"catalog references retained modules");
   const over=once(raw,m[1],JSON.stringify(next));new Function(over);
   catalogOverlays[file]=over;records.push({file,before:names.length,after:next.length,removed:names.filter(n=>excluded.includes(n)),added:[]});
 }
 const textarea=files[vendor+"ext-textarea.js"],tm=textarea.match(/theme:\{(clouds:"Clouds"[\s\S]*?)\},showGutter:/);
 check(tm,"textarea catalog anchor");const list=[...tm[1].matchAll(/([a-z_]+):"([^"]+)"/g)].map(m=>[m[1],m[2]]);
 eq(list.length,19,"textarea baseline");eq(list.filter(([k])=>excluded.includes(k)).map(([k])=>k),["kr_theme","monokai"],"textarea stale entries");
 const to=once(once(textarea,'kr_theme:"Kr Theme",',''),'monokai:"Monokai"','tomorrow_night:"Tomorrow Night"');new Function(to);
 const next=list.filter(([k])=>!excluded.includes(k)).concat([["tomorrow_night","Tomorrow Night"]]);
 check(next.every(([k])=>candidate.includes("theme-"+k+".js")),"textarea candidate catalog modules");
 catalogOverlays["ext-textarea.js"]=to;records.push({file:"ext-textarea.js",before:list.length,after:next.length,removed:["kr_theme","monokai"],added:["tomorrow_night"]});
 check(core.includes('i.loadModule("ace/ext/settings_menu"')&&core.includes('Ctrl-,'),"core settings menu reachable");
 check(core.includes('o.loadModule(["theme",r],s)'),"renderer typed path");
 check(!dev.includes('ace/ext/settings_menu')&&!dev.includes('ace/ext/textarea'),"no direct first-party literal references");
 function simulate(source,saved,mode,systemDark){
   const window={},storage=saved===undefined?{}:{pochass:JSON.stringify(saved)};
   const before=storage.pochass,calls=[],posts=[],options={},loads=[],workers=[],events=[];
   let system=systemDark,attr=mode==="auto"?null:mode,listener,selectValue="";
   const themeIds=ids(source.dev),select={tagName:"SELECT",get value(){return selectValue},set value(v){selectValue=themeIds.includes(v)?v:""}};
   const document={documentElement:{getAttribute:()=>attr,setAttribute:(_,v)=>{attr=v},removeAttribute:()=>{attr=null}},getElementById:id=>id==="theme"?select:null};
   window.matchMedia=()=>({matches:system,addEventListener:(_,fn)=>{listener=fn}});
   const rendererProto={setTheme:function(t,cb){calls.push(t);events.push(t);options.theme=t;return ace.config.loadModule(["theme",t],cb)}};
   const renderer=Object.create(rendererProto);
   const ace={config:{loadModule:function(name,callback){loads.push({name,receiver:this===ace.config});if(typeof callback==="function")callback({id:Array.isArray(name)?name[1]:name});return "underlying-return"}},require:n=>{eq(n,"ace/virtual_renderer","renderer require");return {VirtualRenderer:{prototype:rendererProto}}}};
   const editor={setOptions:o=>{Object.assign(options,o);if(Object.hasOwn(o,"theme"))renderer.setTheme(o.theme)},getOptions:()=>({...options}),setTheme:(t,cb)=>renderer.setTheme(t,cb),getSession:()=>({setMode:m=>{options.mode=m}})};
   const $={ajax:o=>{posts.push({url:o.url,type:o.type,body:JSON.parse(o.data)})}},Materialize={toast:()=>{}};
   const guard=between(source.boot,"var excludedSnippetModules = Object.create(null);","    // Saved settings");
   const resolver=between(source.boot,"window.hcAceResolveTheme = function (theme) {","    window.hcAceSupportsWorker");
   const restore=between(source.dev,'if (localStorage.hasOwnProperty("pochass")) {',"    function set_save_prompt");
   const apply=between(source.dev,"function apply_settings() {","    function update_worker_status");
   const management=between(source.dev,"var THEME_MODES =","    function save_ace_settings");
   const save=between(source.dev,"function save_ace_settings() {","    }")+"    }";
   const run=new Function("ace","window","profile","localStorage","editor","document","$","Materialize","checkedWorker",
      "'use strict';\n"+guard+"\n"+resolver+"\n"+restore+"\n"+apply+"\n"+management+"\n"+save+"\nreturn {cycleTheme,save_ace_settings};");
   const api=run(ace,window,profile(source.boot),storage,editor,document,$,Materialize,n=>{workers.push(n);if(n!=="ace/mode/yaml_worker")throw Error("unsupported worker")});
   return {calls,events,loads,workers,posts,options,before,storage,select,window,api,editor,ace,get mode(){return attr||"auto"},os:v=>{system=v;listener()}};
 }
 const legacy={dev,boot},proposed={dev:cd,boot:cb};
 const forms=n=>[n,prefix+n,"./theme/"+n],aliases=excluded.flatMap(forms);
 const inputs=[undefined,{tabSize:3,useWorker:true,mode:"ace/mode/yaml",showInvisibles:true},...aliases.concat([prefix+"github",prefix+"tomorrow_night",prefix+"tomorrow_night_blue",prefix+"unknown"]).map(theme=>({theme,tabSize:3,useWorker:true,mode:"ace/mode/yaml",showInvisibles:true}))];
 const modes=[["auto",false],["auto",true],["light",false],["light",true],["dark",false],["dark",true]];
 const resolve=t=>typeof t==="string"&&excluded.includes(t.replace(/^(?:ace\/theme\/|\.\/theme\/)/,""))?fallback(t.replace(/^(?:ace\/theme\/|\.\/theme\/)/,"")):t;
 let startup=0,rollback=0,resolver=0,loader=0,renderer=0,events=0,worker=0;
 for(const saved of inputs)for(const [mode,os] of modes){
   const s=simulate(proposed,saved,mode,os),final=prefix+((mode==="dark"||(mode==="auto"&&os))?"tomorrow_night":"chrome");
   eq(s.calls.at(-1),final,"startup final");eq(s.select.value,final,"selector");eq(s.mode,mode,"mode");
   eq(s.storage.pochass,s.before,"no read-time storage rewrite");eq(s.posts,[],"no startup POST");eq(s.options.useWorker,false,"worker default");
   if(saved){eq(s.options.tabSize,3,"tab size");eq(s.options.mode,"ace/mode/yaml","language");eq(s.options.showInvisibles,true,"invisibles");if(Object.hasOwn(saved,"theme"))eq(s.calls[0],resolve(saved.theme),"restoration theme")}
   check(!s.loads.some(x=>Array.isArray(x.name)&&aliases.includes(x.name[1])),"no excluded theme dispatched");startup++;
 }
 const s=simulate(proposed,undefined,"auto",false);
 for(const x of [undefined,null,42,{},[],...aliases,prefix+"github",prefix+"tomorrow_night",prefix+"tomorrow_night_blue",prefix+"unknown","monokai-extra","ace/mode/monokai"]){
   eq(s.window.hcAceResolveTheme(x),resolve(x),"resolver");resolver++;
 }
 for(const x of aliases){
   let got;const ret=s.ace.config.loadModule(["theme",x],v=>got=v);
   eq(s.loads.at(-1),{name:["theme",resolve(x)],receiver:true},"typed theme dispatch");eq(got.id,resolve(x),"typed callback");eq(ret,"underlying-return","return value");loader++;
   let callback;s.editor.setTheme(x,v=>callback=v);
   eq(s.events.at(-1),resolve(x),"canonical renderer event");eq(s.options.theme,resolve(x),"canonical renderer ID");eq(callback.id,resolve(x),"renderer callback");renderer++;
 }
 for(const x of aliases.filter(x=>x.includes("/"))){
   let got;s.ace.config.loadModule(x,v=>got=v);eq(s.loads.at(-1).name,resolve(x),"explicit string module");eq(got.id,resolve(x),"string callback");loader++;
 }
 for(const x of ["monokai","dracula","ace/mode/monokai",["mode","dracula"],["theme",prefix+"tomorrow_night_blue"],["theme",prefix+"unknown"]]){
   s.ace.config.loadModule(x,()=>{});eq(s.loads.at(-1).name,x,"unrelated module unchanged");loader++;
 }
 s.ace.config.loadModule(["worker","ace/mode/yaml_worker"],()=>{});eq(s.workers,["ace/mode/yaml_worker"],"worker guard retained");worker++;
 let blocked=false;try{s.ace.config.loadModule(["worker","ace/mode/monokai_worker"],()=>{})}catch{blocked=true}
 check(blocked,"unsupported worker denied");worker++;
 for(const n of ["ace/snippets/abc",["snippets","ace/snippets/abc"]]){
   const len=s.loads.length;let called=false;s.ace.config.loadModule(n,v=>{called=true;eq(v,undefined,"excluded snippet callback")});check(called&&s.loads.length===len,"snippet guard retained");worker++;
 }
 s.os(true);eq(s.calls.at(-1),prefix+"tomorrow_night","auto dark");s.os(false);eq(s.calls.at(-1),prefix+"chrome","auto light");eq(s.posts,[],"no OS POST");events+=2;
 for(const [m,t] of [["light","chrome"],["dark","tomorrow_night"],["auto","chrome"]]){s.api.cycleTheme();eq(s.mode,m,"cycle mode");eq(s.calls.at(-1),prefix+t,"cycle theme");eq(s.posts.at(-1),{url:"api/prefs",type:"POST",body:{ui_theme:m}},"POST schema");events++}
 const explicit=simulate(proposed,undefined,"dark",true);explicit.os(false);eq(explicit.calls.length,1,"explicit dark ignores OS");events++;
 for(const x of removed.concat(["kr_theme","kuroir"]).flatMap(n=>[n,prefix+n])){
   const saved={theme:x,tabSize:3,useWorker:true};
   for(const mode of ["light","dark"]){
     const up=simulate(proposed,saved,mode,false),prior=simulate(legacy,JSON.parse(up.storage.pochass),mode,false);
     eq(up.storage.pochass,JSON.stringify(saved),"untouched rollback identity");eq(prior.calls.at(-1),prefix+(mode==="dark"?"monokai":"chrome"),"rollback UI mode");rollback++;
     up.api.save_ace_settings();const persisted=JSON.parse(up.storage.pochass);
     eq(persisted.theme,prefix+(mode==="dark"?"tomorrow_night":"chrome"),"explicit save persists resolved UI theme");
     const oldSaved=simulate(legacy,persisted,mode,false);eq(oldSaved.calls[0],persisted.theme,"rollback accepts retained selected theme");eq(oldSaved.calls.at(-1),prefix+(mode==="dark"?"monokai":"chrome"),"rollback default");rollback++;
   }
 }
 const emb=JSON.parse(files[root+"third_party/embedded.json"]),dr=emb.components.find(x=>x.id==="ace-theme-dracula");
 eq(dr.locations,[{file:"vendor/ace/theme-dracula.js",marker:"Zeno Rocha"}],"Dracula active component mapping");
 return {report:{status:"research-only",clearance:"not-granted",runtimeChangeAuthorized:false,counts:{startup,resolver,loader,renderer,events,worker,rollback},family:{upstream:all.length,current:baseline.length,candidate:candidate.length,currentExcluded:oldRemoved.length,candidateExcluded:all.length-candidate.length,currentVendor:Object.keys(manifest.resources).length,candidateVendor:Object.keys(manifest.resources).length-2,currentThemes:baseline.filter(x=>x.startsWith("theme-")).length,candidateThemes:candidate.filter(x=>x.startsWith("theme-")).length,currentSelector:ids(dev).length,candidateSelector:ids(cd).length},catalogs:records,blockedCurrentValidator:true,activeComponentDisposition:"ace-theme-dracula only after physical absence; preserve historical MIT evidence",limitations:["In-memory exact first-party snippets with inert synchronous renderer and loader; no actual browser/network/cache/module race or installed artifact acceptance.","Candidate catalog overlay edits only bounded metadata, not approved delivered bytes. Unknown/custom object themes and arbitrary page JS are not a security sandbox.","No runtime, profile, lock, NOTICE, inventory, SBOM, license assignment, or physical exclusion authorized."]},overlays:{"ace-bootstrap.js":cb,"dev.html":cd,...catalogOverlays}};
}
const root=path.resolve(__dirname,'..'),files={};
for(const [name,pin] of Object.entries(pins)){const raw=execFileSync('git',['show','b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c:'+name],{cwd:root,maxBuffer:4*1024*1024});const actual=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');if(actual!==pin)throw Error('pinned source drift: '+name);files[name]=raw.toString('utf8');}
const {report,overlays}=research(files);
report.historicalTree="b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c";report.sourceCheckout=execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim();report.nodeVersion=process.version;report.sourcePins=pins;
report.candidateOverlays=Object.entries(overlays).map(([name,value])=>({name,bytes:Buffer.byteLength(value),sha256:crypto.createHash('sha256').update(value).digest('hex')}));
console.log(JSON.stringify(report,null,2));
