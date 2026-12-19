const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => { const b = await p.launch({args:['--no-sandbox']});
 for (const u of ['de/sw','p/sw','el/sw','de/gpu','de/office','p/office','el/office']) {
  const s = await b.newPage(); await s.setViewport({width:1280,height:900}); const e=[]; s.on('pageerror',x=>e.push(String(x)));
  await s.goto('http://localhost:8765/'+u+'.html',{waitUntil:'networkidle0'}); await new Promise(r=>setTimeout(r,2500));
  console.log(u, await s.evaluate(()=>{const c=document.querySelector('.sof-b-card'); return c? c.innerText.replace(/\s+/g,' '):'keine Karte'}), e); await s.close(); }
 await b.close(); })();
