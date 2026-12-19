const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => { const b = await p.launch({args:['--no-sandbox']});
 for (const u of ['de/products/switches/','de/products/dell-poweredge-rack-servers/','el/products/gpus-and-accelerators/']) {
  const s = await b.newPage(); const e=[]; s.on('pageerror',x=>e.push(String(x)));
  await s.goto('http://localhost:8765/'+u,{waitUntil:'networkidle0'}); await new Promise(r=>setTimeout(r,1500));
  console.log(u, JSON.stringify(await s.evaluate(()=>({box:(document.querySelector('.sof-t-text')||{}).textContent, kreise:document.querySelectorAll('.sof-t-av').length, namen:(document.querySelector('.sof-t-avs')||{innerText:''}).innerText.replace(/\s+/g,' ')}))), e);
  await s.close(); }
 await b.close(); })();
