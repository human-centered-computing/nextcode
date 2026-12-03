const {test}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {JSDOM}=require('jsdom');
test('NextCode-Core shell preserves forms and supports filtered mobile navigation',async()=>{
 const dom=new JSDOM('<html lang="tr"><body><nav id="navbar"><div class="navbar-left"><a id="navbar-logo" href="/nextcode/">Logo</a><a class="item" href="/nextcode/issues">Konular</a></div></nav><main><form id="native"><input name="ref"></form></main></body></html>',{url:'https://nextlife.example/nextcode/',runScripts:'outside-only'});
 const w=dom.window;w.fetch=()=>Promise.resolve({ok:true,json:()=>Promise.resolve({modules:[]})});const form=w.document.querySelector('form'),source=readFileSync(new URL('../custom/public/assets/js/nextlife-shell.js', 'file://' + __filename),'utf8');w.eval(source);w.eval(source);
 assert.equal(w.document.querySelectorAll('#nd-code-sidebar').length,1);assert.ok(form.isConnected);
 assert.equal(w.document.querySelector('#navbar a[href="/nextcode/issues"]').textContent,'Konular');
 const toggle=w.document.querySelector('#nd-code-toggle');toggle.click();assert.equal(toggle.getAttribute('aria-expanded'),'true');
 w.document.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape'}));assert.equal(toggle.getAttribute('aria-expanded'),'false');
 await new Promise(resolve=>setTimeout(resolve,0));
 const filter=w.document.querySelector('#nd-code-sidebar input');filter.value='NextSupport';filter.dispatchEvent(new w.Event('input'));
 assert.deepEqual([...w.document.querySelectorAll('#nd-code-sidebar nav a')].filter(a=>!a.hidden).map(a=>a.textContent),['NextSupport']);dom.window.close();
});
