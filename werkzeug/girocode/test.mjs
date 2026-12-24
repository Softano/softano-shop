import d, { betrag, ibanOk } from '/tmp/giro/dienst.bundle.mjs'; import fs from 'fs';
const f = { '675,73 €': '675.73', '€675.73': '675.73', '1.234,56 €': '1234.56', '€1,234.56': '1234.56', '€12,345.00': '12345.00', '15.000,00 €': '15000.00', '15.000 €': '15000.00', '0,00 €': null, 'abc': null, '1.2.3': null };
for (const [k, v] of Object.entries(f)) if (betrag(k) !== v) throw Error(k + ' -> ' + betrag(k));
if (!ibanOk('GR16 0110 1250 0000 0001 2300 695') || ibanOk('GR17 0110 1250 0000 0001 2300 695')) throw Error('IBAN');
const env = { NAME: 'Muster Empfänger IKE', IBAN: 'GR16 0110 1250 0000 0001 2300 695', BIC: '' };  // Muster-IBAN aus der IBAN-Liste
const g = (p, e = env) => d.fetch(new Request('https://x.test' + p), e);
const r = await g('/girocode.png?n=SOF-10023&b=' + encodeURIComponent('1.234,56 €')); fs.writeFileSync('/tmp/giro/t.png', Buffer.from(await r.arrayBuffer()));
console.log(r.status, r.headers.get('content-type'));
for (const p of ['/girocode.png?n=SOF-1&b=0', '/girocode.png?n=a%0Ab&b=5,00', '/x']) if ((await g(p)).status !== 404) throw Error(p);
if ((await g('/girocode.png?n=SOF-1&b=5,00', { NAME: 'x', IBAN: '' })).status !== 404) throw Error('ohne IBAN');
console.log('alle Faelle ok');
