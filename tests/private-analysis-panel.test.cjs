const {test}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {JSDOM}=require('jsdom');
const shell=require('../custom/public/assets/js/nextlife-shell.js');
const scope={institution:'fixture-a',workspace:'fixture-repository'};
const source=readFileSync(new URL('../custom/public/assets/js/nextlife-shell.js','file://' + __filename),'utf8');
const record={...scope,kind:'record',revision:2,phase:'in-review',title:'Plain analysis',body:'Private analysis text'};

test('unwired scope is disabled and another workspace cannot provide a record',()=>{
 assert.deepEqual(shell.viewModel(null,null),{kind:'disabled'});
 for(const result of [null, {...record, institution:'fixture-b'}, {...record,workspace:'other'},
                      {...record,revision:0},{...record,phase:'verified'},{...record,body:'x'.repeat(32769)}]){
   assert.deepEqual(shell.viewModel(scope,result),{kind:'unavailable'});
 }
 assert.deepEqual(shell.viewModel({...scope,workspace:'x\n'},{...record,workspace:'x\n'}),{kind:'unavailable'});
 assert.equal(shell.viewModel(scope,record).kind,'record');
});

test('the scoped fixture renders plain text only and leaves native actions intact',()=>{
 const dom=new JSDOM('<main id="repo"><form id="native"><input name="ref"></form></main>');
 const doc=dom.window.document, area=doc.querySelector('main'), form=area.querySelector('form');
 const html='<img src=x onerror=alert(123)><script>throw new Error()</script>';
 const first=shell.mount(area,scope,{...record,title:html,body:html},'tr');
 assert.equal(first.querySelector('h2').textContent,html);
 assert.equal(first.querySelector('pre').textContent,html);
 assert.equal(first.querySelector('script, img'),null);
 assert.equal(first.querySelectorAll('a,input,button').length,0);
 assert.equal(form.isConnected,true);
 assert.equal(shell.mount(area,scope,{...record,workspace:'other'},'tr').querySelector('pre'),null);
 assert.equal(area.querySelectorAll('[data-nextcode-private-analysis]').length,1);
 dom.window.close();
});

test('the actual browser shell inserts a collapsed disabled section on a native file workspace only',async()=>{
 for (const workspace of [true,false]) {
   const cls=workspace?'page-content repository file list':'page-content repository settings';
   const dom=new JSDOM('<html lang="tr"><body><nav id="navbar"></nav><main class="'+cls+'"><form id="native"></form></main></body></html>',
     {url:'https://nextlife.example/nextcode/test/repository',runScripts:'outside-only'});
   const w=dom.window, calls=[];
   w.fetch=(...args)=>{calls.push(args);return Promise.resolve({ok:true,json:()=>Promise.resolve({modules:[]})});};
   w.sessionStorage.setItem('nextcode-private-analysis',JSON.stringify(record));
   w.eval(source);w.eval(source);
   const panel=w.document.querySelector('[data-nextcode-private-analysis]');
   assert.equal(Boolean(panel),workspace);
   if(panel){
     assert.equal(panel.open,false);
     assert.match(panel.textContent,/henüz yapılandırılmadı/);
     assert.doesNotMatch(panel.textContent,/Private analysis text/);
     assert.equal(panel.querySelectorAll('a,button,input,pre').length,0);
   }
   assert.deepEqual(calls.map(args=>args[0]),['/api/modules']);
   assert.equal(w.document.querySelectorAll('#native').length,1);
   await new Promise(resolve=>setTimeout(resolve,0));
   dom.window.close();
 }
});
