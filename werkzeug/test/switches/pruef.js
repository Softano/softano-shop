const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const out = {};
  for (const pfad of ['de/sw','p/sw','el/sw','de/gpu','el/gpu','de/srv']) {
    const s = await b.newPage(); const kons=[];
    s.on('pageerror', e => kons.push('FEHLER: '+String(e).slice(0,140)));
    await s.goto('http://localhost:8765/'+pfad+'.html', {waitUntil:'networkidle0'});
    await new Promise(r=>setTimeout(r,2500));
    const r = await s.evaluate(async () => {
      const q=x=>document.querySelector(x);
      const kasten = q('.sof-anf'); const kn = q('.sof-anf__knopf');
      const res = { kasten: kasten ? kasten.innerText.replace(/\s+/g,' ').slice(0,260) : null,
                    knopf: kn && kn.textContent, konfig: !!(kn && kn.getAttribute('data-sof-kf')),
                    karte: (q('.grid-product') ? q('.grid-product').innerText.replace(/\s+/g,' ') : ''),
                    trust: [...document.querySelectorAll('[class*="sof-tr"] a')].map(a=>a.textContent.trim()).filter(Boolean).slice(0,8) };
      if (kn && !location.pathname.includes('srv')) kn.click();
      await new Promise(r=>setTimeout(r,500));
      const f = q('.sof-bt');
      res.formular = f ? [...f.querySelectorAll('label')].map(l=>l.textContent.trim()) : null;
      if (f) {
        const set=(n,v)=>{const i=f.querySelector('[data-feld="'+n+'"]'); if(i){i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));}};
        set('anzahl','2'); set('firma','Testfirma'); set('ansprech','Max Test'); set('mail','t@example.com'); set('ziel','R750'); set('frei','Hallo');
        f.querySelector('.sof-bt__knopf').click(); await new Promise(r=>setTimeout(r,500));
        const pk = window.__pakete.map(x=>JSON.parse(x.b)).pop();
        res.paket = pk ? {hersteller:pk.hersteller, modell:pk.modell, gpu:pk.gpu, artikel:pk.artikel, frei:pk.frei, text:pk.text} : null;
        res.danke = (q('.sof-bt__danke')||{}).innerText;
      }
      res.fehler = window.__fehler; return res;
    });
    r.konsole = kons; out[pfad]=r; await s.close();
  }
  console.log(JSON.stringify(out,null,1)); await b.close();
})();
