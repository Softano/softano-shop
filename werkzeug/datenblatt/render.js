// Druckt die HTML-Datenblätter aus liste.json zu PDF (A4, Seitenzahl unten rechts).
// Aufruf: node render.js <ordner>
const puppeteer = require('/opt/npm-tools/node_modules/puppeteer');
const fs = require('fs'), path = require('path');
const SEITE = { de: 'Seite', en: 'Page', el: 'Σελίδα' };
(async () => {
  const dir = process.argv[2];
  const liste = JSON.parse(fs.readFileSync(path.join(dir, 'liste.json')));
  const b = await puppeteer.launch({ args: ['--no-sandbox'] });
  const pg = await b.newPage();
  for (const e of liste) {
    await pg.goto('file://' + path.resolve(dir, e.name + '.html'), { waitUntil: 'load' });
    await pg.evaluateHandle('document.fonts.ready');
    await pg.pdf({
      path: path.join(dir, e.name + '.pdf'), format: 'A4', printBackground: true,
      preferCSSPageSize: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="width:100%;font-family:Inter,sans-serif;font-size:7px;' +
        'color:#8792a0;text-align:right;padding:0 15mm;">softano.eu &nbsp;·&nbsp; ' +
        SEITE[e.lang] + ' <span class="pageNumber"></span> / <span class="totalPages"></span></div>'
    });
  }
  await b.close();
  console.log(liste.length, 'PDF gedruckt');
})();
