// Live-Pruefung der Dell-16G-Seiten: Name, Konfigurator, Sprungleiste, 4 Aehnliche, keine Vorlagenreste, keine Skriptfehler
const p = require('/opt/npm-tools/node_modules/puppeteer');
const soll = JSON.parse(require('fs').readFileSync(process.argv[2]));
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']}); const out = [];
  for (const e of soll) {
    const s = await b.newPage(); const fehler = [];
    s.on('pageerror', x => fehler.push(String(x).slice(0,120)));
    await s.setViewport({width:1280, height:900});
    try { await s.goto(e.url, {waitUntil:'networkidle2', timeout:60000}); } catch(x) { fehler.push('LADEN '+x); }
    await new Promise(r=>setTimeout(r,6000));
    const r = await s.evaluate((verboten) => {
      const h1 = (document.querySelector('h1')||{}).textContent||'';
      const txt = (document.querySelector('.product-details__product-description')||document.body).innerText;
      const rel = document.querySelectorAll('.product-details__related-products .grid-product, .related-products .grid-product, [class*=related] .grid-product').length;
      return { h1: h1.trim(), kf: !!document.querySelector('.sof-kf'), sprung: !!document.querySelector('.sof-sprung'),
               rel, reste: verboten.filter(v => txt.includes(v)) };
    }, e.verboten);
    r.sku = e.sku; r.lang = e.lang; r.nameOk = r.h1 === e.name; r.fehler = fehler; out.push(r); await s.close();
  }
  console.log(JSON.stringify(out)); await b.close();
})();
