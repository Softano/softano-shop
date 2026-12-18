const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const s = await b.newPage();
  const fehler=[];
  s.on('pageerror', e => fehler.push('SKRIPTFEHLER: '+String(e).slice(0,150)));
  s.on('console', m => { if(m.type()==='error' && !/net::ERR|Failed to load/.test(m.text())) fehler.push('KONSOLE: '+m.text().slice(0,110)); });
  await s.goto('file://' + require('path').join(__dirname, 'seite.html'), {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,6000));
  const st = await s.evaluate(() => ({
    adresse: location.pathname.split('/').pop(),
    reihe: !!document.querySelector('.sof-b-reihe'),
    beraterKarte: !!document.querySelector('.sof-b-card'),
    dokuKarte: !!document.querySelector('.sof-d-card'),
    knopfWeg: !document.querySelector('.sof-b-knopf'),
    dbPlatz: !!document.querySelector('.sof-d-dbplatz'),
    dokuZeilen: [].slice.call(document.querySelectorAll('.sof-d-z')).map(a=>a.textContent.trim()),
    dokuZiele: [].slice.call(document.querySelectorAll('.sof-d-z')).map(a=>a.getAttribute('href')),
    reihenfolge: [].slice.call(document.querySelector('.product-details').children).map(c=>(c.className||'').split(' ')[0]),
    fehler: window.__fehler||[]
  }));
  console.log(JSON.stringify({fehler, ...st}, null, 1));
  await b.close();
})();
