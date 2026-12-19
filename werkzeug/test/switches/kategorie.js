const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => { const b = await p.launch({args:['--no-sandbox']});
 for (const u of ['de/products/switches/','el/products/gpus-and-accelerators/','products/server-components/','de/products/dell-poweredge-rack-servers/']) {
  const s = await b.newPage(); const e=[]; s.on('pageerror',x=>e.push(String(x)));
  await s.goto('http://localhost:8765/'+u,{waitUntil:'networkidle0'}); await new Promise(r=>setTimeout(r,1500));
  console.log(u, JSON.stringify(await s.evaluate(()=>({box:(document.querySelector('.sof-t-text')||{}).textContent, bar:(document.querySelector('.sof-f-bar')||{innerText:''}).innerText.replace(/\s+/g,' ')}))), e);
  await s.close(); }
 await b.close(); })();
