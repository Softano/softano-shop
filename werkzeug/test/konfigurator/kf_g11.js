// Prueft die 9 Gen11-Modelle: Konfigurator laedt, alle Felder mit Auswahl, Zustand "neu" -> Herstellergarantie
const p = require('/opt/npm-tools/node_modules/puppeteer');
const SKUS = process.argv[2].split(','), SPR = process.argv[3].split(',');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']}); const out={};
  for (const L of SPR) for (const sku of SKUS) {
    const s = await b.newPage(); const kons=[];
    s.on('pageerror', e => kons.push('FEHLER: '+String(e).slice(0,160)));
    s.on('console', m => { if(/Modell|nicht in den Daten|Fehler/i.test(m.text())) kons.push('LOG: '+m.text().slice(0,160)); });
    await s.setRequestInterception(true);
    s.on('request', rq => { const m=rq.url().match(/softano-shop@[^/]+\/lizenzen\/([\w.]+)/);
      if(m){ rq.respond({status:200, contentType:'application/json', headers:{'Access-Control-Allow-Origin':'*'}, body:require('fs').readFileSync('/home/claude/softano-shop/lizenzen/'+m[1])}); }
      else if(/^http:\/\/localhost/.test(rq.url())) rq.continue(); else rq.abort(); });
    await s.goto('http://localhost:8765/'+L+'/g11_'+sku+'.html', {waitUntil:'networkidle0'});
    await new Promise(r=>setTimeout(r,2500));
    const r = await s.evaluate(async () => {
      const w=ms=>new Promise(r=>setTimeout(r,ms));
      const felder=()=>[...document.querySelectorAll('.sof-kf__feld')].filter(f=>f.offsetParent);
      const lab=f=>((f.querySelector('label')||{}).textContent||'').trim();
      const res={felder:{}, url:location.pathname};
      for(let i=0;i<6 && !felder().some(f=>/^(Zustand|Condition|Κατάσταση)$/.test(lab(f)));i++){
        const wei=[...document.querySelectorAll('button')].find(x=>/Genau konfigurieren|Configure in detail|Αναλυτική|Weiter|Next|Επόμενο/.test(x.textContent));
        if(!wei) break; wei.click(); await w(700);
      }
      const zf=felder().find(f=>/^(Zustand|Condition|Κατάσταση)$/.test(lab(f)));
      if(!zf) return {...res, fehler:'kein Zustandsfeld', text:(document.querySelector('.sof-kf')||document.body).innerText.slice(0,300)};
      const zs=zf.querySelector('select'); zs.value=zs.options[3].value; zs.dispatchEvent(new Event('change')); await w(300);
      res.zustand=zs.options[zs.selectedIndex].text;
      for(let i=0;i<5;i++){
        for(const f of felder()){ const sel=f.querySelector('select'); const fest=f.querySelector('.sof-kf__fest');
          res.felder[lab(f)] = sel ? [...sel.options].map(o=>o.text).filter(t=>t!=='—') : (fest?'FEST: '+fest.textContent:'(Eingabe)'); }
        const k=[...document.querySelectorAll('.sof-kf button')].find(x=>x.offsetParent&&/Weiter|Next|Επόμενο/.test(x.textContent)); if(!k) break; k.click(); await w(600);
      }
      return res;
    });
    r.kons=kons; out[L+'/'+sku]=r; await s.close();
  }
  console.log(JSON.stringify(out,null,1)); await b.close();
})();
