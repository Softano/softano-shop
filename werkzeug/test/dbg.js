const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const s = await b.newPage();
  s.on('pageerror', e => console.log('SKRIPTFEHLER:', String(e).slice(0,200)));
  await s.goto('file:///home/claude/kftest/seite.html', {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,2000));
  const st = await s.evaluate(() => {
    const c=document.querySelector('.sof-b-card');
    return {
      card: !!c,
      cardVater: c?(c.parentElement.className||c.parentElement.tagName):'—',
      reiheIrgendwo: !!document.querySelector('.sof-b-reihe'),
      dokuIrgendwo: !!document.querySelector('.sof-d-card'),
      cardInhalt: c?c.innerHTML.slice(0,120):'—'
    };
  });
  console.log(JSON.stringify(st,null,1));
  await b.close();
})();
