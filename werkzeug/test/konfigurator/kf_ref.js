const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const out={};
  for (const pfad of ['de/srv2','p/srv2','el/srv2']) {
  const s = await b.newPage(); const kons=[];
  s.on('pageerror', e => kons.push('FEHLER: '+String(e).slice(0,160)));
  await s.setRequestInterception(true);
  s.on('request', rq => { const m=rq.url().match(/softano-shop@[^/]+\/lizenzen\/([\w.]+)/);
    if(m){ rq.respond({status:200, contentType:'application/json', headers:{'Access-Control-Allow-Origin':'*'}, body:require('fs').readFileSync('/home/claude/softano-shop/lizenzen/'+m[1])}); }
    else if(/^http:\/\/localhost/.test(rq.url())) rq.continue(); else rq.abort(); });
  await s.goto('http://localhost:8765/'+pfad+'.html', {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,2500));
  const r = await s.evaluate(async () => {
    const q=x=>document.querySelector(x); const w=ms=>new Promise(r=>setTimeout(r,ms));
    await w(1500);
    const felder=()=>[...document.querySelectorAll('.sof-kf__feld')];
    const feld=t=>felder().find(f=>{const l=f.querySelector('label');return l&&l.textContent.trim()===t});
    const res={schritte:[]};
    // bis zum Feld Zustand weiterklicken
    for(let i=0;i<6 && !feld('Zustand')&&!feld('Condition')&&!feld('Κατάσταση');i++){
      const wei=[...document.querySelectorAll('button')].find(x=>/Genau konfigurieren|Configure in detail|Αναλυτική|Weiter|Next|Επόμενο/.test(x.textContent));
      res.schritte.push(wei?wei.textContent.trim():'kein Weiter'); if(!wei) break; wei.click(); await w(700);
    }
    const zf=feld('Zustand')||feld('Condition')||feld('Κατάσταση'); if(!zf) return {...res, fehlt:'Zustand', labels:felder().map(f=>f.textContent.slice(0,30)), kf:[...document.querySelectorAll('[class*=sof-kf]')].slice(0,15).map(e=>e.tagName+'.'+e.className), btn:[...document.querySelectorAll('button')].map(b=>b.textContent.trim()).slice(0,12)};
    const zs=zf.querySelector('select');
    const gar=()=>{const g=felder().filter(f=>/Garantie|Warranty|εγγύησης/i.test((f.querySelector('label')||{}).textContent||''));return g.map(f=>f.querySelector('label').textContent+': '+(f.querySelector('select')?'[Auswahl '+[...f.querySelector('select').options].map(o=>o.text).join('/')+']':f.querySelector('.sof-kf__fest').textContent))};
    res.vorher=gar();
    zs.value=zs.options[3].value; zs.dispatchEvent(new Event('change')); await w(300);
    res.neu=gar();
    zs.value=zs.options[1].value; zs.dispatchEvent(new Event('change')); await w(300);
    res.zurueck=gar();
    zs.value=zs.options[1].value; zs.dispatchEvent(new Event('change')); await w(300);
    if(1===1){const g=felder().find(f=>/Garantielaufzeit|Warranty term|Διάρκεια εγγύησης/.test((f.querySelector('label')||{}).textContent||'')).querySelector('select'); g.value=g.options[3].value; g.dispatchEvent(new Event('change'));}
    res.weiter=[];
    for(let i=0;i<4;i++){ const wei=[...document.querySelectorAll('.sof-kf button')].filter(x=>x.offsetParent).map(x=>x.textContent.trim()); res.weiter.push(wei.join(' | ').slice(0,160));
      const k=[...document.querySelectorAll('.sof-kf button')].find(x=>x.offsetParent&&/Weiter|Next|Επόμενο|Zusammenfassung|Summary|Σύνοψη/.test(x.textContent)); if(!k) break; k.click(); await w(600);}
    const txt=(q('.sof-kf')||{}).innerText||''; 
    const setz=(re,v)=>{const f=felder().find(f=>re.test((f.querySelector('label')||{}).textContent||''));const i=f&&f.querySelector('input,textarea');if(i){i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));}return !!i};
    res.gesetzt=[setz(/Firma|Company|Εταιρεία|Επωνυμία|Εταιρ/,'Testfirma'),setz(/Ansprechpartner|Contact|Υπεύθυνος|Όνομα/,'Max Test'),setz(/E-Mail|Email|email/i,'t@example.com')];
    const ab=[...document.querySelectorAll('.sof-kf button')].find(x=>x.offsetParent&&/absenden|Send|Αποστολή/.test(x.textContent)); if(ab){ab.click(); await w(800);}
    const pk=(window.__pakete||[]).map(x=>{try{return JSON.parse(x.b)}catch(e){return null}}).filter(Boolean).pop();
    res.paket=pk?JSON.stringify(pk).match(/"(garantie|service|zustand)[^"]*":"[^"]*"/g):'kein Paket'; const i=txt.search(/Herstellergarantie|Manufacturer’s warranty|Εγγύηση κατασκευαστή/);
    res.zusammenfassung=i<0?'nicht gefunden':txt.slice(Math.max(0,i-120),i+60).replace(/\s+/g,' ');
    return res;
  });
  r.kons=kons; out[pfad]=r; await s.close(); }
  console.log(JSON.stringify(out,null,1)); await b.close();
})();
