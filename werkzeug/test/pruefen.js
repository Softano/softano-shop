const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const s = await b.newPage();
  const konsole=[];
  s.on('pageerror', e => konsole.push('SKRIPTFEHLER: '+String(e).slice(0,140)));
  s.on('console', m => { if(m.type()==='error') konsole.push('KONSOLE: '+m.text().slice(0,120)); });
  await s.goto('file://' + require('path').join(__dirname, 'seite.html'), {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,5000));
  const stand = await s.evaluate(() => ({
    adresse: location.pathname.split('/').pop(),
    reihenfolge: [].slice.call(document.querySelector('.product-details').children).map(c=>(c.className||'').split(' ')[0]),
    leiste: !!document.querySelector('.sof-sprung'),
    knoepfe: [].slice.call(document.querySelectorAll('.sof-sprung-knopf')).map(x=>x.textContent),
    fehler: window.__fehler || []
  }));
  console.log(JSON.stringify({konsole, ...stand}, null, 1));
  await b.close();
})();
