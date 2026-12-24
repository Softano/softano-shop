// GiroCode fuer die Bestellbestaetigung (Cloudflare Worker). Aufruf: /girocode.png?n=<Bestellnummer>&b=<Betrag>
// Empfaenger, IBAN und BIC stehen NUR in den Worker-Variablen (NAME, IBAN, BIC), nie in der Adresse:
// Wer die Adresse veraendert, kann das Geld also nicht umleiten.
import qrcode from 'qrcode-generator';

export function betrag(t) {            // "1.234,56 €", "€1,234.56", "675.73" -> "1234.56"
  let s = String(t || '').replace(/[^\d.,]/g, '');
  const m = s.match(/^(.*?)(?:[.,](\d{2}))?$/);
  const g = m[1];
  if (g && !/^\d+$/.test(g) && !/^\d{1,3}([.,]\d{3})+$/.test(g)) return null;
  const n = Number((g.replace(/[.,]/g, '') || '0') + '.' + (m[2] || '00'));
  return n >= 0.01 && n <= 999999999.99 ? n.toFixed(2) : null;
}
export function ibanOk(i) {
  i = String(i || '').replace(/\s/g, '').toUpperCase();
  if (!/^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/.test(i)) return false;
  let r = 0;
  for (const c of i.slice(4) + i.slice(0, 4)) for (const d of String(parseInt(c, 36))) r = (r * 10 + +d) % 97;
  return r === 1;
}
export function nutzlast(env, n, b) {  // EPC069-12, Fassung 002
  return ['BCD', '002', '1', 'SCT', env.BIC || '', env.NAME.slice(0, 70), env.IBAN.replace(/\s/g, ''), 'EUR' + b, '', '', n].join('\n');
}
function crc(d) { let c = ~0; for (const x of d) { c ^= x; for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1; } return ~c >>> 0; }
async function png(m, s, rand) {
  const N = m.getModuleCount(), w = (N + 2 * rand) * s, z = Math.ceil(w / 8) + 1, roh = new Uint8Array(z * w);
  for (let y = 0; y < w; y++) for (let x = 0; x < w; x++) {
    const r = Math.floor(y / s) - rand, c = Math.floor(x / s) - rand;
    if (r >= 0 && c >= 0 && r < N && c < N && m.isDark(r, c)) roh[y * z + 1 + (x >> 3)] |= 128 >> (x & 7);
  }
  const idat = new Uint8Array(await new Response(new Blob([roh]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer());
  const teil = (t, d) => { const o = new Uint8Array(12 + d.length), v = new DataView(o.buffer); v.setUint32(0, d.length); for (let i = 0; i < 4; i++) o[4 + i] = t.charCodeAt(i); o.set(d, 8); v.setUint32(8 + d.length, crc(o.subarray(4, 8 + d.length))); return o; };
  const ihdr = new Uint8Array(13), v = new DataView(ihdr.buffer); v.setUint32(0, w); v.setUint32(4, w); ihdr[8] = 1; ihdr[9] = 3;
  return new Blob([new Uint8Array([137, 80, 78, 71, 13, 10, 26, 10]), teil('IHDR', ihdr), teil('PLTE', new Uint8Array([255, 255, 255, 30, 58, 138])), teil('IDAT', idat), teil('IEND', new Uint8Array())]);
}
export default {
  async fetch(req, env) {
    const u = new URL(req.url), n = u.searchParams.get('n') || '', b = betrag(u.searchParams.get('b'));
    if (u.pathname !== '/girocode.png' || !/^[A-Za-z0-9-]{1,35}$/.test(n) || !b || !env.NAME || !ibanOk(env.IBAN)) return new Response('', { status: 404 });
    const q = qrcode(0, 'M'); q.addData(unescape(encodeURIComponent(nutzlast(env, n, b))), 'Byte'); q.make();
    return new Response(await png(q, 6, 4), { headers: { 'content-type': 'image/png', 'cache-control': 'public, max-age=86400', 'x-robots-tag': 'noindex' } });
  }
};
