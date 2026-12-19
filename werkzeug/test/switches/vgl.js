const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  for (const pfad of ['de/srv','de/alt_srv','de/gpu','de/alt_gpu']) {
    const s = await b.newPage(); const kons=[];
    s.on('pageerror', e => kons.push('FEHLER: '+String(e).slice(0,140)));
    s.on('framenavigated', f => kons.push('NAV: '+f.url()));
    await s.goto('http://localhost:8765/'+pfad+'.html', {waitUntil:'networkidle0'});
    await new Promise(r=>setTimeout(r,2500));
    const html = await s.evaluate(()=>document.body.innerHTML.replace(/<script[\s\S]*?<\/script>/g,'').replace(/\s+/g,' '));
    console.log(pfad, kons.slice(0,4), html.length, require('crypto').createHash('md5').update(html.replace(/SICHERUNG_softano_(\w+)_vor_switches/g,'softano_$1')).digest('hex').slice(0,10));
    await s.close();
  }
  await b.close();
})();
