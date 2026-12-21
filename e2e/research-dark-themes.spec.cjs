/** R5.9a.5.4 retained Tomorrow Night regression; historical three-theme matrix remains in reviewed tree. */
const {test,expect}=require('@playwright/test');
const {createHash}=require('node:crypto');
const {execFileSync}=require('node:child_process');
const fs=require('node:fs'), path=require('node:path');
const server=process.env.EDITOR_URL||'http://127.0.0.1:3218', origin=new URL(server).origin;
const themePins={tomorrow_night:'89d6a631a9826fdcad72ad56d2d69526e4ddb439'};
const backgrounds={monokai:'rgb(39, 40, 34)',dracula:'rgb(40, 42, 54)',tomorrow_night:'rgb(29, 31, 33)'};
const comments={monokai:'rgb(117, 113, 94)',dracula:'rgb(98, 114, 164)',tomorrow_night:'rgb(150, 152, 150)'};
const fixtures={
 yaml:['# Synthetic Home Assistant automation','automation:','  - alias: "Research light"','    trigger:','      - platform: state','        entity_id: binary_sensor.demo','    action:','      - service: light.turn_on','        data:','          brightness_pct: 75'],
 json:['{','  "name": "Research light",','  "enabled": true,','  "threshold": 75,','  "entities": [','    {"id": "light.demo", "active": false},','    {"id": "sensor.demo", "value": null}','  ]','}'],
 python:['# Synthetic configuration helper','def brightness(value: int) -> int:','    limit = 75','    if value > limit:','        return limit','    return value','','result = brightness(100)','print("Brightness", result)'],
 html:['<!-- Synthetic interface -->','<section class="panel" lang="en">','  <h2>Research light</h2>','  <button type="button" disabled>','    Turn on','  </button>','  <div data-value="75">','    <span>Demo</span>','  </div>','</section>'],
 css:['/* Synthetic interface */','.panel {','  color: #abcdef;','  display: grid;','  padding: 12px;','  background-color: rgb(40, 42, 54);','}','.panel:hover {','  opacity: 0.75;','}']
};
const sha=b=>createHash('sha256').update(b).digest('hex');
const blob=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const out=path.join(__dirname,'artifacts','dark-theme-research');
for(const variant of ['direct','ingress'])for(const [mode,lines] of Object.entries(fixtures)){
 test('Ace dark fallback research '+variant+' '+mode,async({page,browser},testInfo)=>{
  test.setTimeout(60000);
  const external=[],errors=[],bad=[],responses=[],reads=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('response',r=>{
   const u=new URL(r.url());
   if(u.origin!==origin||!u.pathname.includes('/vendor/ace/'))return;
   if(r.status()>=400)bad.push({path:u.pathname,status:r.status()});
   const match=u.pathname.match(/\/theme-(monokai|dracula|tomorrow_night)\.js$/);
   if(match&&r.status()===200){
    const row={theme:match[1],path:u.pathname,status:r.status()};responses.push(row);
    reads.push(r.body().then(b=>{row.blob=blob(b);row.sha256=sha(b)}).catch(e=>{row.error=String(e)}));
   }
  });
  await page.setViewportSize({width:1280,height:900});
  await page.addInitScript(()=>{
   window.hcDarkThemeViolations=[];
   document.addEventListener('securitypolicyviolation',e=>{if(e.disposition==='enforce')window.hcDarkThemeViolations.push(e.effectiveDirective)});
  });
  await page.route('**/*',async route=>{
   const u=new URL(route.request().url());
   if(u.origin!==origin){external.push(u.origin);return route.abort('blockedbyclient')}
   if(variant==='ingress'&&/^\/ingress\/test\//.test(u.pathname)){
    u.pathname=u.pathname.replace(/^\/ingress\/test\//,'/');
    return route.fulfill({response:await route.fetch({url:u.toString()})});
   }
   return route.continue();
  });
  await page.goto(server+(variant==='ingress'?'/ingress/test/':'/'),{waitUntil:'domcontentloaded'});
  await expect.poll(()=>page.evaluate(()=>Boolean(window.editor&&window.ace&&editor.session))).toBe(true);
  await expect(page.locator('.preloader-background')).toBeHidden();
  await expect(page.locator('.preloader-wrapper')).toBeHidden();
  await expect(page.locator('#editor')).toBeVisible();
  const value=lines.join('\n');
  await page.evaluate(({mode,value,lines})=>{
   const e=editor,s=e.session,Range=ace.require('ace/range').Range;
   s.setUseWorker(false);s.setMode('ace/mode/'+mode);
   e.setOptions({showGutter:true,displayIndentGuides:true,highlightActiveLine:true,showInvisibles:true,tabSize:2,useSoftTabs:true,fontSize:14,showPrintMargin:false,wrap:false});
   e.setValue(value,-1);s.getUndoManager().reset();
   s.insert({row:lines.length-1,column:lines.at(-1).length},' ');
   e.focus();e.selection.setSelectionRange(new Range(2,0,2,lines[2].length));
   s.setAnnotations([{row:2,column:0,text:'Synthetic warning',type:'warning'},{row:3,column:0,text:'Synthetic error',type:'error'}]);
   e.renderer.updateFull(true);
  },{mode,value,lines});
  await expect.poll(()=>page.evaluate(()=>editor.session.getMode().$id)).toBe('ace/mode/'+mode);
  await expect.poll(()=>page.evaluate(()=>editor.session.getUndoManager().hasUndo())).toBe(true);
  const baseline=await page.evaluate(()=>({value:editor.getValue(),selected:editor.getSelectedText(),annotations:editor.session.getAnnotations(),range:{start:editor.getSelectionRange().start,end:editor.getSelectionRange().end}}));
  expect(baseline.value).toBe(value+' ');expect(baseline.selected).toBe(lines[2]);expect(baseline.annotations).toHaveLength(2);
  const rows=[];fs.mkdirSync(out,{recursive:true});
  for(const name of Object.keys(themePins)){
   const cls='ace-'+name.replaceAll('_','-');
   await page.evaluate(name=>{editor.setTheme('ace/theme/'+name);editor.renderer.updateFull(true)},name);
   await expect.poll(()=>page.evaluate(({name,cls})=>editor.getTheme()==='ace/theme/'+name&&editor.container.classList.contains(cls),{name,cls})).toBe(true);
   await expect.poll(()=>page.evaluate(()=>getComputedStyle(editor.container).backgroundColor)).toBe(backgrounds[name]);
   // Check switch invariants before asking Ace to repaint the synthetic fixture.
   expect(await page.evaluate(()=>({value:editor.getValue(),selected:editor.getSelectedText(),range:{start:editor.getSelectionRange().start,end:editor.getSelectionRange().end}}))).toEqual({value:baseline.value,selected:baseline.selected,range:baseline.range});
   await page.evaluate(({start,end})=>{const e=editor,R=ace.require('ace/range').Range;e.clearSelection();e.moveCursorTo(0,0);e.selection.setSelectionRange(new R(start.row,start.column,end.row,end.column));e.session.setScrollTop(0);e.session.setScrollLeft(0);e.renderer.updateFull(true);e.renderer.updateBackMarkers();e.renderer.updateFrontMarkers()},baseline.range);
   await expect.poll(()=>page.evaluate(()=>editor.container.querySelectorAll('.ace_text-layer .ace_line').length),'all fixture rows: '+name).toBeGreaterThanOrEqual(lines.length);
   await expect.poll(()=>page.evaluate(()=>!!editor.container.querySelector('.ace_selection')),'selection marker: '+name).toBe(true);
   // Ace intentionally suppresses active-line highlighting with a nonempty
   // selection when the loaded theme declares $selectionColorConflict.
   const selectionConflict=await page.evaluate(()=>Boolean(editor.renderer.theme.$selectionColorConflict));
   expect(selectionConflict).toBe(name==='dracula');
   await expect.poll(()=>page.evaluate(()=>!!editor.container.querySelector('.ace_active-line')),'selected active-line policy: '+name).toBe(!selectionConflict);
   await expect.poll(()=>page.evaluate(()=>editor.container.querySelectorAll('.ace_gutter-cell.ace_warning,.ace_gutter-cell.ace_error').length)).toBeGreaterThanOrEqual(2);
   if(mode!=='json')await expect.poll(()=>page.evaluate(()=>[...editor.container.querySelectorAll('.ace_text-layer .ace_comment')].map(e=>getComputedStyle(e).color))).toContain(comments[name]);
   await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   const evidence=await page.evaluate(()=>{
    const e=editor,r=e.container;
    const style=el=>{const s=getComputedStyle(el);return{color:s.color,background:s.backgroundColor,backgroundImage:s.backgroundImage,border:s.borderColor,fontStyle:s.fontStyle,opacity:s.opacity}};
    const rgb=s=>{const m=s.match(/^rgb\((\d+),\s*(\d+),\s*(\d+)\)$/);return m?m.slice(1).map(Number):null};
    const lum=v=>v.map(x=>x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0);
    const ratio=(a,b)=>{const x=rgb(a),y=rgb(b);if(!x||!y)return null;const p=[lum(x),lum(y)].sort((a,b)=>b-a);return +((p[0]+.05)/(p[1]+.05)).toFixed(3)};
    const background=style(r).background, sel=s=>{const el=r.querySelector(s);return el?style(el):null};
    const markers=[...r.querySelectorAll('.ace_selection,.ace_active-line')].map(el=>({kind:el.className,rect:el.getBoundingClientRect(),...style(el)}));
    const overlap=(a,b)=>a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top;
    const tokens=[],walker=document.createTreeWalker(r.querySelector('.ace_text-layer'),NodeFilter.SHOW_TEXT);
    while(walker.nextNode()){
     const n=walker.currentNode,el=n.parentElement;if(!n.nodeValue.trim())continue;
     const range=document.createRange();range.selectNodeContents(n);const rect=range.getBoundingClientRect();if(!rect.width||!rect.height)continue;
     const s=style(el),bg=rgb(s.background)?s.background:background;
     tokens.push({text:n.nodeValue,classes:el.className,color:s.color,ownBackground:s.background,baseContrast:ratio(s.color,bg),markerOverlaps:markers.filter(m=>overlap(rect,m.rect)).map(m=>({kind:m.kind,background:m.background,contrastAgainstMarker:ratio(s.color,m.background)}))});
    }
    const guides=[];for(const c of ['ace_indent-guide','ace_indent-guide-active']){const p=document.createElement('span');p.className=c;r.appendChild(p);try{guides.push({className:c,style:style(p)})}finally{p.remove()}}
    return {theme:e.getTheme(),mode:e.session.getMode().$id,value:e.getValue(),selected:e.getSelectedText(),annotations:e.session.getAnnotations(),range:{start:e.getSelectionRange().start,end:e.getSelectionRange().end},worker:e.session.getUseWorker(),undo:e.session.getUndoManager().hasUndo(),background,tokens,editor:style(r),gutter:sel('.ace_gutter'),cursor:sel('.ace_cursor'),selection:sel('.ace_selection'),activeLine:sel('.ace_active-line'),activeGutter:sel('.ace_gutter-active-line'),guides,actualGuideCount:r.querySelectorAll('.ace_indent-guide').length,foldWidgetCount:r.querySelectorAll('.ace_fold-widget').length,diagnosticCount:r.querySelectorAll('.ace_gutter-cell.ace_warning,.ace_gutter-cell.ace_error').length};
   });
   expect(evidence.value).toBe(baseline.value);expect(evidence.selected).toBe(baseline.selected);expect(evidence.range).toEqual(baseline.range);expect(evidence.annotations).toEqual(baseline.annotations);
   expect(evidence.mode).toBe('ace/mode/'+mode);expect(evidence.worker).toBe(false);expect(evidence.undo).toBe(true);expect(evidence.tokens.length).toBeGreaterThan(5);
   await expect(page.locator('.preloader-background')).toBeHidden();await expect(page.locator('.preloader-wrapper')).toBeHidden();
   const file=variant+'-'+mode+'-'+name+'.png',png=await page.locator('#editor').screenshot({animations:'disabled',caret:'hide'});
   fs.writeFileSync(path.join(out,file),png);await testInfo.attach(file,{body:png,contentType:'image/png'});
   // Inspect the active-line state separately; do not require mutually
   // exclusive markers to coexist in Dracula.
   await page.evaluate(()=>{editor.clearSelection();editor.renderer.updateFull(true);editor.renderer.updateBackMarkers();editor.renderer.updateFrontMarkers()});
   await expect.poll(()=>page.evaluate(()=>!!editor.container.querySelector('.ace_selection')),'cleared selection: '+name).toBe(false);
   await expect.poll(()=>page.evaluate(()=>!!editor.container.querySelector('.ace_active-line')),'unselected active line: '+name).toBe(true);
   const unselected=await page.evaluate(()=>{const el=editor.container.querySelector('.ace_active-line'),s=getComputedStyle(el);return{background:s.backgroundColor,color:s.color,selectionEmpty:editor.selection.isEmpty()}});
   expect(unselected.selectionEmpty).toBe(true);
   await page.evaluate(({start,end})=>{const e=editor,R=ace.require('ace/range').Range;e.selection.setSelectionRange(new R(start.row,start.column,end.row,end.column));e.renderer.updateFull(true)},baseline.range);
   await expect.poll(()=>page.evaluate(()=>editor.getSelectedText())).toBe(baseline.selected);
   // Exercise real fold API on a known multiline range, independent of mode policy.
   await page.evaluate(()=>{const s=editor.session,R=ace.require('ace/range').Range;window.hcResearchFold=s.addFold('...',new R(4,0,6,0));editor.renderer.updateFull(true)});
   await expect.poll(()=>page.evaluate(()=>editor.session.getAllFolds().length)).toBe(1);
   await expect.poll(()=>page.evaluate(()=>!!editor.container.querySelector('.ace_fold'))).toBe(true);
   const fold=await page.evaluate(()=>{const el=editor.container.querySelector('.ace_fold'),s=getComputedStyle(el);return {color:s.color,background:s.backgroundColor,border:s.borderColor,value:editor.getValue()}});
   expect(fold.value).toBe(baseline.value);
   await page.evaluate(({start,end})=>{editor.session.removeFold(window.hcResearchFold);delete window.hcResearchFold;const R=ace.require('ace/range').Range;editor.selection.setSelectionRange(new R(start.row,start.column,end.row,end.column));editor.renderer.updateFull(true)},baseline.range);
   await expect.poll(()=>page.evaluate(()=>editor.session.getAllFolds().length)).toBe(0);
   rows.push({name,evidence,selectionConflict,unselectedActiveLine:unselected,fold,screenshot:{file,sha256:sha(png)}});
  }
  await page.evaluate(()=>editor.undo());await expect.poll(()=>page.evaluate(()=>editor.getValue())).toBe(value);
  await Promise.all(reads);
  expect(responses.filter(r=>r.theme!=="tomorrow_night")).toEqual([]);
  for(const [name,pin] of Object.entries(themePins)){
   const rr=responses.filter(r=>r.theme===name);expect(rr.length,'loaded theme '+name).toBeGreaterThan(0);
   for(const r of rr){expect(r.error).toBeUndefined();expect(r.blob).toBe(pin);if(variant==='ingress')expect(r.path).toMatch(/^\/ingress\/test\//)}
  }
  const violations=await page.evaluate(()=>window.hcDarkThemeViolations);
  expect(external).toEqual([]);expect(errors).toEqual([]);expect(violations).toEqual([]);expect(bad).toEqual([]);
  const result={schema:1,sourceCheckout:execFileSync('git',['rev-parse','HEAD'],{cwd:__dirname,encoding:'utf8'}).trim(),browser:browser.version(),variant,mode,fixture:lines,themeResponses:responses,rows,undoRestored:true,external,errors,violations,bad,limitations:['Manual annotations, not actual worker diagnostics.','Computed opaque pair contrast and marker overlap, not full pixel composite/WCAG conformance.','Checkout app direct/simulated Ingress, not installed or real HAOS migration.']};
  const json=JSON.stringify(result,null,2);fs.writeFileSync(path.join(out,variant+'-'+mode+'.json'),json);await testInfo.attach('rendered-evidence.json',{body:Buffer.from(json),contentType:'application/json'});
 });
}
