const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => { const b = await p.launch({args:['--no-sandbox']});
 for (const [u,w] of [['de/sw',1280],['de/gpu',1280]]) {
  const s = await b.newPage(); await s.setViewport({width:w,height:900}); const e=[]; s.on('pageerror',x=>e.push(String(x)));
  await s.goto('http://localhost:8765/'+u+'.html',{waitUntil:'networkidle0'}); await new Promise(r=>setTimeout(r,2500));
  const r = await s.evaluate(()=>{const f=document.querySelector('.sof-bt'), k=document.querySelector('.sof-anf__knopf');
    return {form: f? (f.hidden?'zu':'offen'):'keins', knopf: k? getComputedStyle(k).display:'keiner', klassen:[...document.querySelector('.product-details').classList].filter(c=>c.startsWith('sof')).join(' '), stil:!!document.getElementById('sof-bildfeld-stil')}});
  console.log(u, w, JSON.stringify(r), e); await s.close(); }
 await b.close(); })();
