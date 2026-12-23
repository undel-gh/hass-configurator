/** D5 production migration, actual Ace APIs and optional catalogs. */
const {test, expect} = require('@playwright/test');
const {createBufferedIngressProxy} = require('./ingress-proxy.cjs');
const server = process.env.EDITOR_URL || 'http://127.0.0.1:3218';
const origin = new URL(server).origin;
const excluded = ['monokai', 'dracula', 'kr_theme', 'kuroir'];
const canonical = 'ace/theme/tomorrow_night';
for (const variant of ['direct', 'ingress']) {
  test('Ace curated theme D5 migration and catalog reachability ' + variant, async ({page}) => {
    test.setTimeout(120000);
    const ingress = createBufferedIngressProxy();
    const forbidden = [], external = [], errors = [], posts = [];
    page.on('pageerror', err => errors.push(err.message));
    page.on('request', req => {
      const url = new URL(req.url());
      if (url.origin !== origin) external.push(url.origin);
      if (excluded.some(name => url.pathname.endsWith('/theme-' + name + '.js'))) forbidden.push(url.pathname);
      if (req.method() === 'POST' && url.pathname.endsWith('/api/prefs')) posts.push(req.postData());
    });
    let raceRelease;
    const raceGate = new Promise(resolve => {raceRelease = resolve;});
    let raceRequested = false;
    await page.route('**/*', async route => {
      const url = new URL(route.request().url());
      if (url.origin !== origin) return route.abort();
      if (url.pathname.endsWith('/theme-tomorrow_night_blue.js') && !raceRequested) {
        raceRequested = true;
        await raceGate;
      }
      if (variant === 'ingress' && url.pathname.startsWith('/ingress/test/')) {
        url.pathname = url.pathname.replace(/^\/ingress\/test\//, '/');
        return ingress.fulfill(route, url.toString());
      }
      return route.continue();
    });
    const saved = {theme: variant === 'direct' ? 'monokai' : './theme/dracula', tabSize: 3,
      mode: 'ace/mode/yaml', useWorker: true, showInvisibles: true};
    await page.addInitScript(saved => {
      localStorage.setItem('pochass', JSON.stringify(saved));
      window.d5Violations = [];
      document.addEventListener('securitypolicyviolation', e => {
        if (e.disposition === 'enforce') window.d5Violations.push(e.effectiveDirective);
      });
    }, saved);
    await page.emulateMedia({colorScheme:'dark'});
    await page.goto(server + (variant === 'ingress' ? '/ingress/test/' : '/'), {waitUntil:'domcontentloaded'});
    await expect.poll(() => page.evaluate(() => Boolean(window.editor && editor.session))).toBe(true);
    await expect(page.locator('.preloader-background')).toBeHidden();
    await expect(page.locator('.preloader-wrapper')).toBeHidden();
    // Existing server theme takes precedence over restored custom Ace option.
    await page.evaluate(() => applyTheme('auto', false));
    const rendered = async theme => {
      await expect.poll(() => page.evaluate(theme => ({
        id: editor.getTheme(), applied: editor.container.classList.contains('ace-' + theme.split('/').pop().replaceAll('_','-'))
      }), theme)).toEqual({id: theme, applied:true});
    };
    await rendered(canonical);
    expect(await page.evaluate(() => ({tab:editor.session.getTabSize(), mode:editor.session.getMode().$id,
      worker:editor.session.getUseWorker(), invisibles:editor.getOption('showInvisibles')})))
      .toEqual({tab:3, mode:'ace/mode/yaml', worker:false, invisibles:true});
    expect(await page.evaluate(() => JSON.parse(localStorage.pochass))).toEqual(saved);
    expect(posts).toEqual([]);
    const offered = await page.locator('#theme option').evaluateAll(options => options.map(o=>o.value));
    expect(offered).toHaveLength(32);
    expect(offered.filter(x => x===canonical)).toHaveLength(1);
    expect(offered.filter(x => excluded.includes(x.split('/').pop()))).toEqual([]);

    await page.evaluate(() => {
      editor.setValue('example: true\n', -1);
      editor.session.getUndoManager().reset();
      editor.session.insert({row:0,column:0}, '# ');
      editor.selection.setSelectionRange(new (ace.require('ace/range').Range)(0,0,0,2));
    });
    await expect.poll(()=>page.evaluate(()=>editor.session.getUndoManager().hasUndo())).toBe(true);
    const result = await page.evaluate(async ({excluded,canonical}) => {
      const eventIds = [], results = [];
      editor.renderer.on('themeChange', e => eventIds.push(e.theme));
      const original = {value:editor.getValue(),selected:editor.getSelectedText()};
      for (const id of excluded) for (const prefix of ['', 'ace/theme/', './theme/']) {
        const input = prefix+id, expected = id === 'kuroir' ? 'ace/theme/chrome' : canonical;
        const css = expected === canonical ? 'ace-tomorrow-night' : 'ace-chrome';
        const loaded = await new Promise(resolve=>ace.config.loadModule(['theme',input],resolve));
        results.push(loaded.cssClass===css);
        if (prefix) {
          const loadedString = await new Promise(resolve=>ace.config.loadModule(input,resolve));
          results.push(loadedString.cssClass===css);
        }
        await new Promise(resolve=>editor.renderer.setTheme(input,resolve));
        results.push(editor.getTheme()===expected && editor.container.classList.contains(css));
        editor.setOption('theme',input);
        results.push(editor.getTheme()===expected);
      }
      return {results, eventIds, original, after:{value:editor.getValue(),selected:editor.getSelectedText()},
        mode:editor.session.getMode().$id, undo:editor.session.getUndoManager().hasUndo(), worker:editor.session.getUseWorker()};
    }, {excluded,canonical});
    expect(result.results.every(Boolean)).toBe(true);
    expect(result.eventIds.length).toBeGreaterThanOrEqual(12);
    expect(result.eventIds.every(id=>[canonical,'ace/theme/chrome'].includes(id))).toBe(true);
    expect(result.after).toEqual(result.original);
    expect(result.mode).toBe('ace/mode/yaml'); expect(result.undo).toBe(true); expect(result.worker).toBe(false);

    // Reordered real network load: a late old request must not override canonical migration.
    await page.evaluate(() => {
      window.d5Callbacks = 0;
      editor.renderer.setTheme('ace/theme/tomorrow_night_blue',()=>window.d5Callbacks++);
    });
    try {
      await expect.poll(()=>raceRequested).toBe(true);
      await page.evaluate(()=>editor.renderer.setTheme('ace/theme/dracula',()=>window.d5Callbacks++));
      await rendered(canonical);
    } finally { raceRelease(); }
    await expect.poll(()=>page.evaluate(()=>window.d5Callbacks)).toBe(2);
    await rendered(canonical);
    await page.emulateMedia({colorScheme:'light'});
    await rendered('ace/theme/chrome');
    await page.emulateMedia({colorScheme:'dark'});
    await rendered(canonical);
    await page.evaluate(()=>save_ace_settings());
    expect(await page.evaluate(()=>JSON.parse(localStorage.pochass).theme)).toBe(canonical);
    expect(posts).toEqual([]);

    // Exercise both module orders before the options snapshot is consumed.
    const load = name => page.evaluate(name => new Promise(resolve=>ace.config.loadModule(name,()=>resolve(true))), name);
    if (variant === 'ingress') {
      await load('ace/ext/themelist');
      await load('ace/ext/options');
    }
    await page.evaluate(()=>{editor.focus(); editor.execCommand('showSettingsMenu');});
    await expect(page.locator('#ace_settingsmenu')).toBeVisible();
    const settingsThemes = await page.locator('#ace_settingsmenu option').evaluateAll(options=>
      options.map(o=>o.value).filter(x=>x.startsWith('ace/theme/')));
    expect(settingsThemes).toHaveLength(39);
    expect(settingsThemes.filter(x=>excluded.includes(x.split('/').pop()))).toEqual([]);
    expect(settingsThemes.filter(x=>x===canonical)).toHaveLength(1);
    await load('ace/ext/themelist');
    await load('ace/ext/options');
    await load('ace/ext/settings_menu');
    const catalog = await page.evaluate(async ()=>{
      const rows=ace.require('ace/ext/themelist').themes.map(x=>x.theme);
      const classes=await Promise.all(rows.map(name=>new Promise(resolve=>ace.config.loadModule(['theme',name],m=>resolve(m && m.cssClass)))));
      return {rows,classes};
    });
    expect(catalog.rows).toHaveLength(39);
    expect(catalog.classes.every(Boolean)).toBe(true);
    expect(catalog.rows.filter(x=>excluded.includes(x.split('/').pop()))).toEqual([]);
    await load('ace/ext/textarea');
    const textareaThemes = await page.evaluate(()=>{
      const fixture=document.createElement('div'), t=document.createElement('textarea');
      fixture.id='d5-textarea-fixture'; fixture.appendChild(t); document.body.appendChild(fixture);
      const e=ace.require('ace/ext/textarea').transformTextarea(t);
      try {
        e.setOption('theme','monokai');
        return {id:e.getTheme(), values:[...fixture.querySelectorAll('select[title="theme"] option')].map(o=>o.value)};
      } finally {
        e.session.setUseWorker(false);
        e.destroy();
        fixture.remove();
      }
    });
    expect(textareaThemes.id).toBe(canonical);
    expect(textareaThemes.values).toHaveLength(18);
    expect(textareaThemes.values.filter(x=>excluded.includes(x))).toEqual([]);
    expect(textareaThemes.values.filter(x=>x==='tomorrow_night')).toHaveLength(1);
    await ingress.drain();
    expect(external).toEqual([]); expect(forbidden).toEqual([]); expect(errors).toEqual([]);
    expect(await page.evaluate(()=>window.d5Violations)).toEqual([]);
    // Explicit 404 probes are deliberately after all automatic-request checks.
    expect(await page.evaluate(async names=>Promise.all(names.map(async n=>
      (await fetch(new URL('theme-'+n+'.js',ace.config.get('themePath')))).status)), excluded)).toEqual([404,404,404,404]);
    await ingress.drain();
    expect(forbidden.map(path => path.split('/').pop()).sort()).toEqual(excluded.map(n => 'theme-'+n+'.js').sort());
    expect(external).toEqual([]); expect(errors).toEqual([]);
    expect(await page.evaluate(()=>window.d5Violations)).toEqual([]);
  });
}

// Actual startup, not only direct resolver invocation: every formerly saved
// ID form, on both browser-visible routes. The server preference is untouched.
for (const variant of ['direct','ingress']) {
  test('Ace curated theme D5 all saved aliases at startup ' + variant, async ({page}) => {
    test.setTimeout(120000);
    const ingress = createBufferedIngressProxy();
    const forbidden = [], errors = [], posts = [], external = [];
    page.on('pageerror', e=>errors.push(e.message));
    page.on('request', req=>{
      const url = new URL(req.url());
      if (url.origin !== origin) external.push(url.origin);
      if (excluded.some(n=>url.pathname.endsWith('/theme-'+n+'.js'))) forbidden.push(url.pathname);
      if (req.method()==='POST' && url.pathname.endsWith('/api/prefs')) posts.push(req.postData());
    });
    await page.route('**/*', async route=>{
      const url = new URL(route.request().url());
      if (url.origin!==origin) return route.abort();
      if (variant==='ingress' && url.pathname.startsWith('/ingress/test/')) {
        url.pathname=url.pathname.replace(/^\/ingress\/test\//,'/');
        return ingress.fulfill(route, url.toString());
      }
      return route.continue();
    });
    await page.addInitScript(()=>{
      const theme=new URL(location.href).searchParams.get('d5_saved');
      if (theme) localStorage.setItem('pochass',JSON.stringify({theme,tabSize:3,useWorker:true,mode:'ace/mode/yaml'}));
    });
    for (const id of excluded) for (const prefix of ['', 'ace/theme/', './theme/']) {
      const saved=prefix+id, scheme=prefix==='ace/theme/'?'light':'dark';
      await page.emulateMedia({colorScheme:scheme});
      const url=new URL(server+(variant==='ingress'?'/ingress/test/':'/'));
      url.searchParams.set('d5_saved',saved);
      await page.goto(url.href,{waitUntil:'domcontentloaded'});
      await expect(page.locator('.preloader-background')).toBeHidden();
      await expect(page.locator('.preloader-wrapper')).toBeHidden();
      const resolved=await page.evaluate(()=>document.documentElement.getAttribute('data-theme')||'auto');
      const expected=resolved==='dark'||(resolved==='auto'&&scheme==='dark')?canonical:'ace/theme/chrome';
      await expect.poll(()=>page.evaluate(()=>window.editor && editor.getTheme())).toBe(expected);
      await expect.poll(()=>page.evaluate(expected=>editor.container.classList.contains('ace-'+expected.split('/').pop().replaceAll('_','-')),expected)).toBe(true);
      expect(await page.evaluate(()=>({mode:editor.session.getMode().$id, tab:editor.session.getTabSize(),worker:editor.session.getUseWorker(),saved:JSON.parse(localStorage.pochass).theme})))
        .toEqual({mode:'ace/mode/yaml',tab:3,worker:false,saved});
    }
    await ingress.drain();
    expect(forbidden).toEqual([]);expect(errors).toEqual([]);expect(posts).toEqual([]);expect(external).toEqual([]);
  });
}
