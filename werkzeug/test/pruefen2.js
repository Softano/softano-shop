const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const s = await b.newPage();
  const konsole=[];
  s.on('pageerror', e => konsole.push('SKRIPTFEHLER: '+String(e).slice(0,160)));
  s.on('console', m => { if(m.type()==='error') konsole.push('KONSOLE: '+m.text().slice(0,120)); });
  await s.goto('file://' + require('path').join(__dirname, 'seite.html'), {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,4000));
  const vorher = await s.evaluate(() => location.pathname.split('/').pop());
  await s.evaluate(() => { const k=document.querySelector('.sof-anf__knopf'); if(k) k.click(); });
  await new Promise(r=>setTimeout(r,5000));
  const stand = await s.evaluate(() => ({
    adresse: location.pathname.split('/').pop(),
    reihenfolge: [].slice.call(document.querySelector('.product-details').children).map(c=>(c.className||'').split(' ')[0]),
    konfigKnopfInLeiste: !!document.querySelector('.sof-sprung-tat'),
    fehler: window.__fehler||[]
  }));
  // nochmal warten: schiebt ordnen() zurueck?
  await new Promise(r=>setTimeout(r,5000));
  const spaeter = await s.evaluate(() => [].slice.call(document.querySelector('.product-details').children).map(c=>(c.className||'').split(' ')[0]));
  console.log(JSON.stringify({vorher, konsole, ...stand, nach5WeiterenSekunden: spaeter,
    stabil: JSON.stringify(stand.reihenfolge)===JSON.stringify(spaeter)}, null, 1));
  await b.close();
})();
