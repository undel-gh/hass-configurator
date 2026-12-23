'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {execFileSync}=require('node:child_process');
const pins={
  "dRoot": [
    "dracula/dracula-theme",
    "11241987b4a1f1c378ea2d81b0038a7d453758c3",
    "LICENSE",
    "dcaf6d7f61eea6f51ad273171a53458f4be58f36"
  ],
  "dSublime": [
    "dracula/sublime",
    "8d2df907bd83da857fb850e491b748918a35f1cc",
    "Dracula.tmTheme",
    "6c70256e28a9b282af5f8cfa1550307af80b5f0f"
  ],
  "dSublimeLicense": [
    "dracula/sublime",
    "8d2df907bd83da857fb850e491b748918a35f1cc",
    "LICENSE",
    "f9105d5248a808b5494d0e1259c8c202b7da91d0"
  ],
  "dTextmate": [
    "dracula/textmate",
    "fce318cab3e2c778ba0cfd63def11e95d516cf42",
    "Dracula.tmTheme",
    "b45d2f988b3798ed55fd15919a5ca6b88fa9d15e"
  ],
  "dTextmateLicense": [
    "dracula/textmate",
    "fce318cab3e2c778ba0cfd63def11e95d516cf42",
    "LICENSE",
    "dcaf6d7f61eea6f51ad273171a53458f4be58f36"
  ],
  "dInitial": [
    "ajaxorg/ace",
    "3f3faa50800f19f395de95b64be6789cc7665a64",
    "lib/ace/theme/dracula.css",
    "17d7df82f626314e7ffafecb96f61e61d61c6373"
  ],
  "dWrapper": [
    "ajaxorg/ace",
    "3f3faa50800f19f395de95b64be6789cc7665a64",
    "lib/ace/theme/dracula.js",
    "24b0e5dc57fcd1ec6eba070642a366058eb6b08b"
  ],
  "dFix": [
    "ajaxorg/ace",
    "f1278da4eb1247ce50be5fedce3b749106879d15",
    "lib/ace/theme/dracula.css",
    "30365c14e92c14e5ec04aa60b3df8cc64b913ec6"
  ],
  "dActive": [
    "ajaxorg/ace",
    "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
    "src/theme/dracula.css.js",
    "ff467e926e173a3be791988a081dc27a0d3da9ce"
  ],
  "dCurrent": [
    "ajaxorg/ace",
    "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
    "src/theme/dracula-css.js",
    "ff467e926e173a3be791988a081dc27a0d3da9ce"
  ],
  "dCurrentWrapper": [
    "ajaxorg/ace",
    "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
    "src/theme/dracula.js",
    "7e65097388ef6b048859f71073b2db07acd85004"
  ],
  "tOriginal": [
    "chriskempson/tomorrow-theme",
    "6061abf9bc3bd70a48eacb3d19a9cede74279971",
    "TextMate/Tomorrow-Night.tmTheme",
    "bb1efaf06ae1687ff138243935dbeed4f3dbc8c9"
  ],
  "tJs11": [
    "chriskempson/tomorrow-theme",
    "6061abf9bc3bd70a48eacb3d19a9cede74279971",
    "Ace/tomorrow-night.js",
    "288c26cff7a3ceadcde9de4de941467372545ac4"
  ],
  "tJs13": [
    "chriskempson/tomorrow-theme",
    "a98826687357397088c4ed3d41edcb7f12c0d0d7",
    "Ace/tomorrow-night.js",
    "288c26cff7a3ceadcde9de4de941467372545ac4"
  ],
  "tLicense13": [
    "chriskempson/tomorrow-theme",
    "a98826687357397088c4ed3d41edcb7f12c0d0d7",
    "LICENSE.md",
    "073782a9e42fedfb9654cc65f63aaaff1786ca18"
  ],
  "tJs22": [
    "chriskempson/tomorrow-theme",
    "ccf6666d888198d341b26b3a99d0bc96500ad503",
    "Ace/tomorrow-night.js",
    "288c26cff7a3ceadcde9de4de941467372545ac4"
  ],
  "tLicense22": [
    "chriskempson/tomorrow-theme",
    "ccf6666d888198d341b26b3a99d0bc96500ad503",
    "LICENSE.md",
    "0e689d0a004eb37155ef430fe615a6e27209d30f"
  ],
  "tImport": [
    "ajaxorg/ace",
    "527e625380df6a06ad23316c2954f080d5d53153",
    "tool/tmthemes/Tomorrow-Night.tmTheme",
    "bb1efaf06ae1687ff138243935dbeed4f3dbc8c9"
  ],
  "tPlist": [
    "ajaxorg/ace",
    "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
    "tool/tmthemes/Tomorrow-Night.tmTheme",
    "bb1efaf06ae1687ff138243935dbeed4f3dbc8c9"
  ],
  "tGuide12": [
    "ajaxorg/ace",
    "4a8ead5c7b021d4e5d226178761b3b1ff17ad2b9",
    "lib/ace/theme/tomorrow_night.css",
    "137e35d8698e228df5d729d5c70a6d3b44cf12ec"
  ],
  "tGuide13": [
    "ajaxorg/ace",
    "0c1a22b3db602536878724f2a66963192f248ec7",
    "lib/ace/theme/tomorrow_night.css",
    "686b5ea37e800b8ab9a32a92b1dd81caecabda90"
  ],
  "tActive22": [
    "ajaxorg/ace",
    "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
    "src/theme/tomorrow_night.css.js",
    "c07322a42f93fe2f2fcbc9b53273b8d0df5c339f"
  ],
  "tActive23": [
    "ajaxorg/ace",
    "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
    "src/theme/tomorrow_night.css.js",
    "abea28029c47b8023f658160c4eaed4cad44e729"
  ],
  "mActive23": [
    "ajaxorg/ace",
    "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
    "src/theme/monokai.css.js",
    "26b925e3f929baa0a7dd74cc8340c2316bc16146"
  ],
  "tCurrent": [
    "ajaxorg/ace",
    "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
    "src/theme/tomorrow_night-css.js",
    "abea28029c47b8023f658160c4eaed4cad44e729"
  ],
  "tWrapper": [
    "ajaxorg/ace",
    "68d7fd1c0f5ac50cdb610bf06b86074eab3be652",
    "src/theme/tomorrow_night.js",
    "caa3c8f040e826a8b83202c056b0909957c6400a"
  ],
  "aceLicense17": [
    "ajaxorg/ace",
    "f1278da4eb1247ce50be5fedce3b749106879d15",
    "LICENSE",
    "4760be2a6220cf545129b233e20574f2a7bb630e"
  ],
  "aceLicense22": [
    "ajaxorg/ace",
    "f1f6517a30d6819d1c8ca045744cdeb2925ccf0a",
    "LICENSE",
    "4760be2a6220cf545129b233e20574f2a7bb630e"
  ],
  "aceLicense23": [
    "ajaxorg/ace",
    "7f0ed13e2be33f9a238c5fb985e6a7b6f60ff12a",
    "LICENSE",
    "4760be2a6220cf545129b233e20574f2a7bb630e"
  ]
};
const local={
  "d": [
    "hass_configurator/vendor/ace/theme-dracula.js",
    "75ad12708e8827f8f50963c5e1c788633a04bfd0"
  ],
  "t": [
    "hass_configurator/vendor/ace/theme-tomorrow_night.js",
    "89d6a631a9826fdcad72ad56d2d69526e4ddb439"
  ],
  "m": [
    "hass_configurator/vendor/ace/theme-monokai.js",
    "824a528ddd5edb6c3ff523ca885567cbe4dc25af"
  ],
  "dNotice": [
    "hass_configurator/third_party/licenses/embedded/dracula-theme-mit.txt",
    "31dfc8c94d094ab3a2d272c3d937207e0fc3da22"
  ],
  "tNotice": [
    "hass_configurator/third_party/licenses/embedded/tomorrow-theme-mit.txt",
    "0e689d0a004eb37155ef430fe615a6e27209d30f"
  ]
};

const root=path.resolve(__dirname,'..'), f={}, witnesses={};
function check(v,m){if(!v)throw Error(m);}
function verify(key,raw,pin,metadata){
  const blob=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
  check(blob===pin,'Git blob drift '+key+' '+blob);
  f[key]=raw.toString('utf8');
  witnesses[key]={...metadata,blob,sha256:crypto.createHash('sha256').update(raw).digest('hex'),size:raw.length};
}
for(const [key,[repo,commit,file,pin]] of Object.entries(pins)){
  const url='https://raw.githubusercontent.com/'+repo+'/'+commit+'/'+file.split('/').map(encodeURIComponent).join('/');
  verify(key,execFileSync('curl',['--fail','--silent','--show-error','--location','--retry','2','--max-time','60',url],{maxBuffer:2*1024*1024}),pin,{repo,commit,file});
}
for(const [key,[file,pin]] of Object.entries(local))verify(key,execFileSync('git',['show','b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c:'+file],{cwd:root,maxBuffer:4*1024*1024}),pin,{file,historicalTree:'b9be1af89fc0a9fce1bd4380adc8cff1e29d8f1c'});
const sourceCss=s=>{const m=s.match(/^module\.exports = `([\s\S]*)`;\s*$/);check(m,'source wrapper');return m[1]};
const delivered=s=>{const m=s.match(/n\.exports=(["'])(.*?)\1\}\),ace\.define/);check(m,'delivered carrier');return m[2].replace(/\\u([0-9a-f]{4})/gi,(_,h)=>String.fromCharCode(parseInt(h,16))).replaceAll("\\n","\n").replaceAll('\\"','"')};
const d=delivered(f.d),t=delivered(f.t),m=delivered(f.m);
check(d===sourceCss(f.dCurrent)&&t===sourceCss(f.tCurrent),'complete CSS source/delivered mismatch');
const header=s=>s.match(/^\/\*[\s\S]*?\*\//)?.[0];
check([f.dInitial,f.dFix,d].every(s=>header(s)===f.dNotice.trimEnd()),'Dracula MIT notice lineage');
check(f.tLicense22===f.tNotice,'Tomorrow notice exact');
check(f.tOriginal===f.tImport&&f.tImport===f.tPlist,'Tomorrow original plist exact');
check(f.tJs11===f.tJs13&&f.tJs13===f.tJs22,'Tomorrow historical port exact');
check(f.tLicense13.includes('Base16 Builder is released under the MIT License')&&f.tLicense22.includes('Tomorrow Theme is released under the MIT License'),'scope correction');
check(f.dWrapper.includes('Distributed under the BSD license'),'Dracula wrapper');
check(f.aceLicense17===f.aceLicense22&&f.aceLicense22===f.aceLicense23,'Ace BSD witness');
const colors=s=>[...new Set((s.match(/#[0-9a-f]{6}\b/gi)||[]).map(x=>x.toLowerCase()))].sort();
const overlap=(a,b)=>{const x=colors(a),y=colors(b);return {total:x.length,shared:x.filter(v=>y.includes(v)),unmatched:x.filter(v=>!y.includes(v))}};
const palette={draculaSublime:overlap(d,f.dSublime),draculaTextmate:overlap(d,f.dTextmate),tomorrowOriginal:overlap(t,f.tOriginal)};
check(palette.draculaSublime.shared.length===13&&palette.draculaTextmate.shared.length===13&&palette.tomorrowOriginal.shared.length===18,'palette witness drift');
const png=s=>[...s.matchAll(/data:image\/png;base64,([A-Za-z0-9+/=]+)/g)].map(x=>x[1]);
const dp=png(d),tp=png(t),mp=png(m),old=png(f.tGuide12),normal=png(f.tGuide13),da=png(f.dActive),ta=png(f.tActive22),tn=png(f.tActive23),mn=png(f.mActive23);
check([dp,tp,mp,da,ta,tn,mn].every(a=>a.length===2)&&old.length===1&&normal.length===1&&png(f.dInitial).length===0&&png(f.dFix).length===1,'image census');
check(old[0]!==normal[0]&&normal[0]===png(f.dFix)[0]&&normal[0]===dp[0]&&normal[0]===tp[0],'ordinary guide chain');
check(da[1]===dp[1]&&ta[1]!==tn[1]&&tn[1]===tp[1]&&mn[1]===mp[1]&&tp[1]===mp[1]&&dp[1]!==tp[1],'active guide chain');
const digest=a=>crypto.createHash('sha256').update(Buffer.from(a,'base64')).digest('hex');
console.log(JSON.stringify({sourceCheckout:execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim(),status:'research-only',clearance:'not-granted',witnesses,palette,exact:{sourceDeliveredCss:true,notices:true,tomorrowOriginalPlist:true,tomorrowAuthorPort2011_2013_2022:true,aceLicense2017_2022_2023:true},guides:{normal2012:digest(old[0]),normal2013DraculaTomorrow:digest(dp[0]),draculaActive2022:digest(dp[1]),tomorrowActive2022:digest(ta[1]),tomorrowMonokaiActive2023:digest(tp[1])},limitations:['Exact byte/role witnesses, not complete copyright ownership or original author clearance.','2013 Tomorrow LICENSE names Base16 Builder; explicit Tomorrow MIT text in 2022.','No runtime, notice, inventory or license assignment.']},null,2));
