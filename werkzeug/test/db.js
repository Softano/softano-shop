const p = require('/opt/npm-tools/node_modules/puppeteer');
(async () => {
  const b = await p.launch({args:['--no-sandbox','--disable-gpu']});
  const s = await b.newPage();
  await s.goto('file:///home/claude/kftest/seite.html', {waitUntil:'networkidle0'});
  await new Promise(r=>setTimeout(r,7000));
  console.log(JSON.stringify(await s.evaluate(() => {
    const d=document.querySelector('.sof-db');
    const pl=document.querySelector('.sof-d-dbplatz');
    return {dbDa:!!d, imDokuKasten: !!(d && d.closest('.sof-d-card')),
      klasse:d?d.className:'—', text:d?d.textContent.trim().slice(0,40):'—',
      ziel:d?(d.querySelector('a')||{}).href||'—':'—',
      platzLeer: pl? pl.children.length===0 : null,
      zeilenImKasten: document.querySelectorAll('.sof-d-card a').length};
  }),null,1));
  await b.close();
})();
