// Bauteil-/Switch-Formular: Adresszeile, Paketinhalt, Layout (Stergios 19.12.)
const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']}); const out={};
  for (const [pfad,breite] of [['de/gpu',1280],['p/gpu',1280],['el/gpu',1280],['de/sw',1280],['de/gpu',420]]) {
    const s = await b.newPage(); await s.setViewport({width:breite,height:900}); const kons=[];
    s.on('pageerror', e => kons.push('FEHLER: '+String(e).slice(0,160)));
    await s.goto('http://localhost:8765/'+pfad+'.html', {waitUntil:'networkidle0'}); await new Promise(r=>setTimeout(r,2500));
    const r = await s.evaluate(async () => {
      const w=ms=>new Promise(r=>setTimeout(r,ms)); const f=document.querySelector('.sof-bt');
      if(!f) return {fehler:'kein Formular'};
      if(f.hidden){const k=[...document.querySelectorAll('button')].find(x=>/Angebot anfordern|Request a quote|Ζητήστε προσφορά/.test(x.textContent)); k&&k.click(); await w(400);}
      const setz=(k,v)=>{const i=f.querySelector('[data-feld="'+k+'"]'); i.value=v; i.dispatchEvent(new Event('input'));};
      const lab=[...f.querySelectorAll('.sof-bt__feld')].map(l=>{const r=l.getBoundingClientRect(); return l.querySelector('span').textContent+' @'+Math.round(r.left)+','+Math.round(r.top)+' w'+Math.round(r.width)});
      setz('anzahl','2'); setz('firma','Testfirma GmbH'); setz('ansprech','Max Test'); setz('mail','t@example.com');
      setz('strasse','Musterstraße 12'); setz('plz','70173'); setz('ort','Stuttgart'); setz('land','Deutschland');
      const ueber=document.documentElement.scrollWidth>document.documentElement.clientWidth;
      f.querySelector('.sof-bt__knopf').click(); await w(800);
      const pk=(window.__pakete||[]).map(x=>{try{return JSON.parse(x.b)}catch(e){return null}}).filter(Boolean).pop();
      return {lab, ueber, adresse: pk&&pk.adresse, land: pk&&pk.land, textzeile: pk&&pk.text.split('\n').filter(z=>/Adresse|Address|Διεύθυνση/.test(z))};
    });
    r.kons=kons; out[pfad+'@'+breite]=r;
    if(pfad==='de/gpu'&&breite===1280){ /* Bild vom offenen Formular vor dem Absenden */ }
    await s.close(); }
  console.log(JSON.stringify(out,null,1)); await b.close();
})();
