// Druckt Softano-CI-PDFs aus liste.json (A4, Fuß mit Kontakt je Sprache).
// Aufruf: node ci/render.js <ordner> [liste.json]
const puppeteer = require('/opt/npm-tools/node_modules/puppeteer');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = process.argv[2];
  const liste = JSON.parse(fs.readFileSync(path.join(dir, process.argv[3] || 'liste.json')));
  // eigene Schriftkonfiguration, siehe schrift/fonts.conf
  const b = await puppeteer.launch({ args: ['--no-sandbox'],
    env: Object.assign({}, process.env, { FONTCONFIG_FILE: path.join(__dirname, 'schrift', 'fonts.conf') }) });
  const pg = await b.newPage();
  for (const e of liste) {
    await pg.goto('file://' + path.resolve(dir, e.name + '.html'), { waitUntil: 'load' });
    await pg.evaluateHandle('document.fonts.ready');
    await pg.pdf({
      path: path.join(dir, e.name + '.pdf'), format: 'A4', printBackground: true,
      preferCSSPageSize: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: e.fuss
    });
  }
  await b.close();
  console.log(liste.length, 'PDF gedruckt');
})();
