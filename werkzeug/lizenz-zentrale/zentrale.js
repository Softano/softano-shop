/* Oberflaeche der Lizenz-Zentrale, Probefassung. Die Bestellungen unten sind erfunden.
   Spaeter liefert der Server Bestellungen und Register, der Rest bleibt gleich. */
{
  const $ = i => document.getElementById(i), esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const SP = { de: 'Deutsch', en: 'Englisch', el: 'Griechisch' }, heute = new Date();
  const vor = n => new Date(heute.getFullYear(), heute.getMonth(), heute.getDate() - n);
  const BEST = [
    { nr: 'PROBE-1001', am: vor(0), l: 'de', mobil: '+49 170 0000001', k: { firma: 'Weber Maschinenbau GmbH', ansprech: 'Thomas Weber', strasse: 'Musterstraße 1', plz: '70173', ort: 'Stuttgart', land: 'Deutschland' }, z: [['33100', 1], ['33290', 10]] },
    { nr: 'PROBE-1002', am: vor(0), l: 'el', mobil: '+30 690 0000002', k: { firma: 'Παπαδόπουλος Τεχνική Α.Ε.', ansprech: 'Νικόλαος Παπαδόπουλος', strasse: 'Οδός Δείγματος 5', plz: '546 24', ort: 'Θεσσαλονίκη', land: 'Ελλάδα' }, z: [['11010', 3]] },
    { nr: 'PROBE-1003', am: vor(1), l: 'en', mobil: '+353 80 0000003', k: { firma: 'Collins & Partners Ltd', ansprech: 'Sarah Collins', strasse: 'Sample Street 12', plz: 'D02 XY45', ort: 'Dublin', land: 'Ireland' }, z: [['21002', 5]] },
    { nr: 'PROBE-1004', am: vor(1), l: 'de', mobil: '', k: { firma: 'Kanzlei Berger', ansprech: 'Julia Berger', strasse: 'Beispielweg 8', plz: '20095', ort: 'Hamburg', land: 'Deutschland' }, z: [['33200', 1]] },
    { nr: 'PROBE-1005', am: vor(2), l: 'de', mobil: '+49 170 0000005', k: { firma: 'Hansen Logistik GmbH', ansprech: 'Ole Hansen', strasse: 'Musterkai 3', plz: '28195', ort: 'Bremen', land: 'Deutschland' }, z: [['64400', 1], ['31440', 5]] },
    { nr: 'PROBE-1006', am: vor(3), l: 'el', mobil: '+30 690 0000006', k: { firma: 'Ιωάννου Λογιστική', ansprech: 'Μαρία Ιωάννου', strasse: 'Οδός Δείγματος 21', plz: '106 71', ort: 'Αθήνα', land: 'Ελλάδα' }, z: [['20101', 2]] }];
  const REG = []; let A = {}, akt = 0, W = null, letzteHerkunft = null;
  const FALL = { A: 'Neu mit Key', B: 'Pre-Owned mit Key', C: 'Neu ohne Key', D: 'Pre-Owned ohne Key', E: 'CSP, Admin Center', F: 'Key mit Laufzeit', G: 'Herstellerportal' };
  const HAKEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#23B8A6"/><path d="M6.8 12.4l3.6 3.6 7-7.4" fill="none" stroke="#fff" stroke-width="2.6"/></svg>';
  const UNTERL = [['re', 'Rechnung und Lieferschein'], ['ve', 'Vernichtungserklärung'], ['nu', 'Übertragung der Nutzungsrechte']];
  BEST.forEach(b => { b.z = b.z.map(([sku, m]) => ({ sku, m, roh: '', datei: '', von: iso(b.am), jahre: 1, h: { art: 'lieferant', von: '', re: false, ve: false, nu: false, dat: [] } })); });
  function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  const tag = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const art = (sku, l) => { const a = A[sku], t = v => typeof v === 'string' ? v : v[l]; return { ...a, produkt: t(a.produkt), ausf: t(a.ausf) }; };
  const dt = d => d.toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' });
  const brauchtKey = z => 'ABF'.includes(A[z.sku].fall) && A[z.sku].akt !== 'datei';

  /* Keys aus beliebigem Text holen: auch eine ganze Lieferanten-Mail darf hinein. */
  function keys(z) {
    const t = z.roh.toUpperCase();
    if (A[z.sku].akt !== 'key') return { k: t.match(/(?<![A-Z0-9-])[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}(?![A-Z0-9-])/g) || [], rest: /\S/.test(t) };
    return { k: z.roh.split(/\n/).map(s => s.trim()).filter(s => s.length >= 8), rest: /\S/.test(t) };
  }
  function pruefe(b, z) {
    const a = A[z.sku];
    if (a.akt === 'datei') return z.datei ? { ok: 1, t: 'Datei ausgewählt: ' + z.datei } : { ok: 0, t: 'Bitte die Aktivierungsdatei des Lieferanten auswählen.' };
    if (!brauchtKey(z)) return { ok: 1, t: 'Hier ist nichts einzugeben.' };
    const { k, rest } = keys(z), n = k.length;
    if (!n) return { ok: 0, t: rest ? 'Noch kein vollständiger Key erkannt. Erwartet: ' + (a.akt === 'key' ? 'mindestens 8 Zeichen je Zeile.' : 'fünf Blöcke mit je fünf Zeichen.') : '', schlecht: rest };
    if (new Set(k).size < n) return { ok: 0, t: 'Ein Key steht doppelt im Feld.', schlecht: 1 };
    const alt = REG.find(r => r.keys.some(x => k.includes(x))); if (alt) return { ok: 0, t: 'Dieser Key wurde schon ausgeliefert (' + alt.nr + ').', schlecht: 1 };
    const mit = b.z.concat(...BEST.filter(x => x !== b && !x.erg).map(x => x.z)).find(x => x !== z && brauchtKey(x) && keys(x).k.some(q => k.includes(q))); if (mit) return { ok: 0, t: 'Dieser Key steht schon bei einer anderen Position.', schlecht: 1 };
    if (n === z.m) return { ok: 1, t: n === 1 ? 'Key erkannt, Format stimmt.' : n + ' von ' + z.m + ' Keys erkannt.' };
    if (n === 1 && a.kanal === 'Volume') return { ok: 1, t: 'Ein Volumen-Key für alle ' + z.m + ' Lizenzen. So steht es auch im Zertifikat.' };
    return { ok: 0, t: n + ' von ' + z.m + ' Keys erkannt' + (n > z.m ? ', das sind zu viele.' : '. Es fehlen noch ' + (z.m - n) + '.'), schlecht: n > z.m };
  }
  const herkOk = z => UNTERL.every(u => z.h[u[0]]);

  function liste() {
    $('liste').innerHTML = BEST.map((b, i) => `<button data-b="${i}" aria-current="${i === akt}"><span class="st ${b.erg ? 'ok' : ''}">${b.erg ? 'Geliefert' : 'Bezahlt'}</span><b>${esc(b.nr)}</b><br>${esc(b.k.firma)}<br><span class="leise">${dt(b.am)} · ${b.z.length === 1 ? '1 Position' : b.z.length + ' Positionen'} · ${SP[b.l]}</span></button>`).join('');
  }
  function eingabe(b, z, i) {
    const a = A[z.sku];
    if (a.akt === 'datei') return `<div class="feld"><span class="lab">Aktivierungsdatei</span><div class="reihe"><input type="file" id="ad${i}" data-ad="${i}" style="flex:1 1 240px"><button data-pd="${i}">Probe-Datei</button></div></div>`;
    if (!brauchtKey(z)) return '';
    const lz = a.laufzeit ? `<div class="feld reihe"><div style="flex:1 1 170px"><label class="lab" for="v${i}">Laufzeit ab</label><input type="date" id="v${i}" data-v="${i}" value="${z.von}"></div><div style="flex:1 1 170px"><label class="lab" for="j${i}">Dauer</label><select id="j${i}" data-j="${i}">${[1, 3, 5].map(n => `<option value="${n}" ${n === z.jahre ? 'selected' : ''}>${n === 1 ? '1 Jahr' : n + ' Jahre'}</option>`).join('')}</select></div></div>` : '';
    return `<div class="feld"><label for="k${i}">${z.m === 1 ? (a.akt === 'key' ? 'Lizenzschlüssel' : 'Product Key') : 'Product Keys, je Zeile einer'}</label><textarea id="k${i}" data-k="${i}" rows="${Math.min(6, Math.max(1, z.m))}" spellcheck="false" autocomplete="off" placeholder="${a.akt === 'key' ? 'Schlüssel hier einfügen' : 'XXXXX-XXXXX-XXXXX-XXXXX-XXXXX'}">${esc(z.roh)}</textarea></div>${lz}`;
  }
  function intern(z, i) {
    if (A[z.sku].zustand !== 'po') return '';
    return `<details class="intern" ${z.auf === false ? '' : 'open'} data-det="${i}"><summary>Herkunft, nur intern <span id="hs${i}" style="font-weight:400"></span></summary><p style="font-size:14px;color:var(--gelbt)">Erscheint auf keinem Dokument, in keiner Mail und nicht auf der Prüfseite.</p>
    <div class="g"><div><label class="lab" for="ha${i}">Gekauft</label><select id="ha${i}" data-ha="${i}"><option value="lieferant" ${z.h.art === 'lieferant' ? 'selected' : ''}>vom Lieferanten</option><option value="insolvenz" ${z.h.art === 'insolvenz' ? 'selected' : ''}>direkt, aus einer Insolvenz</option><option value="firma" ${z.h.art === 'firma' ? 'selected' : ''}>direkt, von einer Firma</option></select></div><div><label class="lab" for="hv${i}">Verkäufer oder Notiz</label><input type="text" id="hv${i}" data-hv="${i}" value="${esc(z.h.von)}" placeholder="freiwillig"></div>
    <div>${UNTERL.map(u => `<label class="h"><input type="checkbox" id="${u[0]}${i}" data-h="${u[0]}" data-i="${i}" ${z.h[u[0]] ? 'checked' : ''}>${u[1]}</label>`).join('')}</div>
    <div><label class="lab" for="hf${i}">Unterlagen ablegen (freiwillig)</label><input type="file" multiple id="hf${i}" data-hf="${i}" style="max-width:100%"><div class="dat" id="hd${i}"></div><div class="reihe" style="margin-top:10px"><button data-alle="${i}">Alles abhaken</button>${letzteHerkunft ? `<button data-wie="${i}">Wie zuletzt</button>` : ''}</div></div></div></details>`;
  }
  function dokliste(z) { const a = A[z.sku], g = 'EG'.includes(a.fall); return [[g ? 'Bereitstellungsbestätigung' : 'Lizenzzertifikat', 'z']].concat(a.zustand === 'po' ? [['Löschungszertifikat', 'l']] : []); }
  function detail() {
    const b = BEST[akt];
    $('detail').innerHTML = `<div class="kopf"><div><h2>${esc(b.k.firma)}</h2><p class="leise">${esc(b.nr)} · bestellt am ${dt(b.am)} · bezahlt</p></div><div class="leise"><b>${esc(b.k.ansprech)}</b><br>${esc(b.k.plz + ' ' + b.k.ort)}<br>Dokumente auf ${SP[b.l]}</div></div>` + (b.erg ? fertig(b) :
      b.z.map((z, i) => { const a = A[z.sku]; return `<div class="pos"><div class="oben"><h3>${z.m} × ${esc(a.name.replace(/ 64-Bit.*$/, ''))}</h3><span class="art ${a.zustand}">${FALL[a.fall]}</span></div>${eingabe(b, z, i)}<p class="meld" id="m${i}" aria-live="polite"></p><div class="geht"><span class="leise">Der Kunde bekommt:</span>${dokliste(z).map(d => `<button data-an="${i}" data-w="${d[1]}">${d[0]} ansehen</button>`).join('')}<span class="leise">+ Rechnung und Anleitung</span>${brauchtKey(z) ? `<button data-pk="${i}">Probe-Key einsetzen</button>` : ''}</div>${intern(z, i)}</div>`; }).join('') +
      `${mobilFeld(b)}<div class="schluss"><p id="sm" class="leise" aria-live="polite" style="flex:1 1 260px"></p><button class="haupt" id="los">Ausliefern</button></div>`);
    if (!b.erg) stand();
  }
  function brauchtSms(b) { return b.z.some(brauchtKey); }
  function mobilFeld(b) { return brauchtSms(b) ? `<div class="feld" style="max-width:420px"><label for="mob">Handynummer für das Passwort (SMS)</label><input type="text" inputmode="tel" id="mob" value="${esc(b.mobil)}" placeholder="+49 …"></div>` : ''; }
  function stand() {
    const b = BEST[akt]; let fehl = [], warn = 0;
    b.z.forEach((z, i) => { const p = pruefe(b, z), m = $('m' + i); m.textContent = p.t; m.className = 'meld ' + (p.ok ? 'gut' : p.schlecht ? 'schlecht' : ''); if (!p.ok) fehl.push(A[z.sku].akt === 'datei' ? 'Aktivierungsdatei fehlt' : 'Key fehlt');
      if (A[z.sku].zustand === 'po') { const o = herkOk(z), n = UNTERL.filter(u => z.h[u[0]]).length; $('hs' + i).textContent = o ? '· vollständig' : '· ' + n + ' von 3 abgehakt'; $('hd' + i).textContent = z.h.dat.join(', '); if (!o) warn++; } });
    if (brauchtSms(b) && !/^\+[1-9][\d ]{7,17}$/.test(b.mobil.trim())) fehl.push('Handynummer fehlt');
    fehl = [...new Set(fehl)]; $('los').disabled = !!fehl.length;
    $('sm').textContent = fehl.length ? 'Noch offen: ' + fehl.join(', ') + '.' : warn ? 'Bereit. Hinweis: Bei der Herkunft sind noch nicht alle Häkchen gesetzt.' : 'Alles bereit.';
  }
  function smsText(b) { return { de: `Softano.eu: Ihr Passwort für das Lizenzzertifikat zur Bestellung ${b.nr}: ${b.erg.pw}`, en: `Softano.eu: Your password for the licence certificate, order ${b.nr}: ${b.erg.pw}`, el: `Softano.eu: Ο κωδικός για το πιστοποιητικό άδειας χρήσης, παραγγελία ${b.nr}: ${b.erg.pw}` }[b.l]; }
  function fertig(b) {
    const e = b.erg;
    return `<div class="fertig"><h3>Ausgeliefert in der Probe</h3><ol>
    <li>${HAKEN}<div><b>${e.dok.length} ${e.dok.length === 1 ? 'Dokument' : 'Dokumente'} gebaut</b><div class="geht">${e.dok.map((d, i) => `<button data-er="${i}">${esc(d.titel)} ${esc(d.nr)}</button>`).join('')}</div></div></li>
    <li>${HAKEN}<div><b>Mail „Lizenz geliefert“ an ${esc(b.k.ansprech)}</b><br><span class="leise">Auf ${SP[b.l]}, mit ${e.dok.length === 1 ? 'diesem Dokument' : 'diesen Dokumenten'}, Rechnung und Anleitung. In der Probe nicht verschickt.</span></div></li>
    ${e.pw ? `<li>${HAKEN}<div><b>SMS mit dem Passwort an ${esc(b.mobil)}</b><div class="sms">${esc(smsText(b))}</div></div></li>` : ''}
    <li>${HAKEN}<div><b>Im Register eingetragen, Status „Lizenz geliefert“</b><br><span class="leise">In einer Woche geht von selbst die Nachfrage zur Aktivierung raus.</span></div></li></ol>
    <div class="geht" style="margin-top:18px"><button data-zur="1">Probe zurücksetzen</button></div></div>`;
  }

  async function werkzeuge() {
    if (W) return W; const L = n => fetch(n).then(r => { if (!r.ok) throw new Error(n); return r.arrayBuffer(); }).then(x => new Uint8Array(x));
    const [regular, semibold, bold, logoHell, logoDunkel, kopf] = await Promise.all(['SofRoboto-Regular.ttf', 'SofRoboto-SemiBold.ttf', 'SofRoboto-Bold.ttf', 'logo-hell.png', 'logo-dunkel.png', 'kopf.jpg'].map(L));
    const muster = { de: window.hyphenationPatternsDe1996, en: window.hyphenationPatternsEnGb, el: window.hyphenationPatternsElMonoton }, H = {};
    for (const l in muster) H[l] = createHyphenator(muster[l], { hyphenChar: '\u00AD' });
    return W = { PDFLib, fontkit: window.fontkit.default || window.fontkit, qrcode, trenne: (l, t) => H[l](t), dateien: { regular, semibold, bold, logoHell, logoDunkel, kopf } };
  }
  function daten(b, z, nr, pw) {
    const ks = brauchtKey(z) ? keys(z).k : [], d = { sprache: b.l, bestellnr: b.nr, bestelldatum: b.am, datum: heute, nummer: nr.z, nummerL: nr.l, kunde: b.k, artikel: art(z.sku, b.l), menge: z.m, probe: true, passwort: ks.length ? pw : '', keys: ks, datei: A[z.sku].akt === 'datei' ? z.datei || 'Aktivierungsdatei.pkg' : '' };
    if (A[z.sku].laufzeit) { d.von = tag(z.von || iso(heute)); d.bis = new Date(d.von.getFullYear() + z.jahre, d.von.getMonth(), d.von.getDate() - 1); }
    return d;
  }
  async function zeige(bytes, titel, notiz, pw) {
    $('dt').textContent = titel; $('dn').textContent = notiz; $('blatt').textContent = ''; $('dlg').showModal();
    pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
    const p = await pdfjsLib.getDocument({ data: bytes.slice(), password: pw || undefined }).promise;
    for (let i = 1; i <= p.numPages; i++) { const s = await p.getPage(i), v = s.getViewport({ scale: 2.2 }), c = document.createElement('canvas'); c.width = v.width; c.height = v.height; c.setAttribute('aria-label', titel + ', Seite ' + i); $('blatt').append(c); await s.render({ canvasContext: c.getContext('2d'), viewport: v }).promise; }
  }
  async function vorschau(i, w) {
    const b = BEST[akt], z = b.z[i], v = { ...z }; if (brauchtKey(z) && !keys(z).k.length) v.roh = Array.from({ length: Math.min(z.m, 40) }, (_, n) => probeKey(z, n)).join('\n');
    const d = daten(b, v, { z: 'SOF-VORS-CHAU', l: 'LOE-VORS-CHAU' }, ''), t = SofDok.texte[b.l];
    await zeige(await SofDok[w === 'l' ? 'loeschung' : 'zertifikat'](d, await werkzeuge()), dokliste(z).find(x => x[1] === w)[0], 'Vorschau auf ' + SP[b.l] + '. Die Nummer entsteht erst beim Ausliefern.');
  }
  function probeKey(z, n) { const c = 'BCDFGHJKMPQRTVWXY2346789', r = () => Array.from(crypto.getRandomValues(new Uint8Array(5)), x => c[x % c.length]).join(''); return A[z.sku].akt === 'key' ? 'PROBE-' + r() + r() + '-' + (n + 1) : ['PROBE', r(), r(), r(), r()].join('-'); }
  async function liefern() {
    const b = BEST[akt], kn = $('los'); kn.disabled = true; kn.textContent = 'Dokumente werden gebaut …';
    try {
      const w = await werkzeuge(), pw = brauchtSms(b) ? SofDok.neuesPasswort() : '', dok = [], neu = [];
      for (const z of b.z) {
        const nr = SofDok.neueNummer(), d = daten(b, z, nr, pw); dok.push({ titel: dokliste(z)[0][0], nr: nr.z, pw: d.passwort, bytes: await SofDok.zertifikat(d, w) });
        if (A[z.sku].zustand === 'po') dok.push({ titel: 'Löschungszertifikat', nr: nr.l, pw: '', bytes: await SofDok.loeschung(d, w) });
        neu.push({ nr: nr.z, nrl: A[z.sku].zustand === 'po' ? nr.l : '', b, am: heute, sku: z.sku, m: z.m, keys: d.keys, h: A[z.sku].zustand === 'po' ? { ...z.h } : null });
        if (A[z.sku].zustand === 'po') letzteHerkunft = { ...z.h };
      }
      b.erg = { pw, dok }; REG.unshift(...neu); liste(); detail(); register(); $('detail').scrollIntoView({ block: 'start' });
    } catch (f) { kn.textContent = 'Ausliefern'; kn.disabled = false; $('sm').textContent = 'Das hat nicht geklappt: ' + f.message; }
  }
  const HA = { lieferant: 'Lieferant', insolvenz: 'Insolvenz', firma: 'Firma, direkt' };
  function register() {
    const q = $('suche').value.trim().toLowerCase(), r = REG.filter(x => !q || [x.nr, x.nrl, x.b.nr, x.b.k.firma, x.b.k.ansprech, A[x.sku].name, x.sku].join(' ').toLowerCase().includes(q));
    $('tab').innerHTML = !REG.length ? '<p>Noch nichts ausgeliefert. Liefere unter „Bestellungen“ eine Probe aus, dann erscheint sie hier.</p>' : !r.length ? '<p>Nichts gefunden.</p>' :
      `<table class="stack"><thead><tr><th>Zertifikat</th><th>Kunde</th><th>Produkt</th><th>Key endet auf</th><th class="i">Herkunft, nur intern</th></tr></thead><tbody>${r.map(x => `<tr><td data-l="Zertifikat"><b>${x.nr}</b>${x.nrl ? '<br>' + x.nrl : ''}<br><span class="leise">${dt(x.am)}</span></td><td data-l="Kunde">${esc(x.b.k.firma)}<br><span class="leise">${x.b.nr}</span></td><td data-l="Produkt">${x.m} × ${esc(art(x.sku, 'de').produkt)}, ${esc(art(x.sku, 'de').ausf)}</td><td data-l="Key endet auf">${x.keys.length ? esc(SofDok.schluss(x.keys[0])) + (x.keys.length > 1 ? ' + ' + (x.keys.length - 1) : '') : '–'}</td><td class="i" data-l="Herkunft">${x.h ? HA[x.h.art] + (x.h.von ? ': ' + esc(x.h.von) : '') + '<br><span class="leise">' + (UNTERL.every(u => x.h[u[0]]) ? 'Unterlagen vollständig' : 'Häkchen offen') + (x.h.dat.length ? ', ' + x.h.dat.length + (x.h.dat.length === 1 ? ' Datei' : ' Dateien') : '') + '</span>' : 'Neuware'}</td></tr>`).join('')}</tbody></table>`;
  }
  function echt() {
    const n = $('pnr').value.trim().toUpperCase(), x = REG.find(r => r.nr === n || (r.nrl && r.nrl === n));
    $('perg').innerHTML = !n ? '' : x ? `<div class="karte"><h3>Das Zertifikat ist gültig</h3><dl><dt>Nummer</dt><dd>${n}</dd><dt>Dokument</dt><dd>${n === x.nr ? 'Lizenzzertifikat' : 'Löschungszertifikat'}</dd><dt>Produkt</dt><dd>${esc(art(x.sku, 'de').produkt)}, ${esc(art(x.sku, 'de').ausf)}</dd><dt>Menge</dt><dd>${x.m}</dd><dt>Ausgestellt am</dt><dd>${dt(x.am)}</dd></dl></div>` : '<p style="margin-top:20px"><b>Diese Nummer kennen wir nicht.</b> Bitte prüfen Sie die Eingabe oder rufen Sie uns an.</p>';
  }
  function reiter(t) { for (const x of ['best', 'reg', 'pruef']) { $(x).hidden = x !== t; $('t-' + x).setAttribute('aria-selected', x === t); } if (t === 'pruef' && !$('pnr').value && REG[0]) { $('pnr').value = REG[0].nr; echt(); } }

  document.addEventListener('click', e => {
    const k = e.target.closest('button'); if (!k) return; const d = k.dataset, b = BEST[akt];
    if (d.t) reiter(d.t); else if (d.b) { akt = +d.b; liste(); detail(); } else if (d.an) vorschau(+d.an, d.w).catch(f => { $('dn').textContent = 'Vorschau nicht möglich: ' + f.message; });
    else if (d.pk) { const z = b.z[+d.pk]; z.roh = Array.from({ length: z.m }, (_, n) => probeKey(z, n)).join('\n'); $('k' + d.pk).value = z.roh; stand(); }
    else if (d.pd) { b.z[+d.pd].datei = 'Microsoft_Office_LTSC_2024_VL_Serializer.pkg'; stand(); }
    else if (d.alle) { UNTERL.forEach(u => { b.z[+d.alle].h[u[0]] = true; $(u[0] + d.alle).checked = true; }); stand(); }
    else if (d.wie) { Object.assign(b.z[+d.wie].h, letzteHerkunft); detail(); }
    else if (d.er) { const x = b.erg.dok[+d.er]; zeige(x.bytes, x.titel + ' ' + x.nr, x.pw ? 'Verschlüsselt. Hier mit dem Passwort aus der SMS geöffnet.' : 'Ohne Key, deshalb ohne Passwort.', x.pw); }
    else if (d.zur) { for (let i = REG.length; i--;) if (REG[i].b === b) REG.splice(i, 1); delete b.erg; liste(); detail(); register(); }
    else if (k.id === 'los') liefern(); else if (k.id === 'dz') $('dlg').close(); else if (k.id === 'pgo') echt();
  });
  document.addEventListener('input', e => { const t = e.target, d = t.dataset, b = BEST[akt];
    if (d.k) b.z[+d.k].roh = t.value; else if (d.v) b.z[+d.v].von = t.value; else if (d.j) b.z[+d.j].jahre = +t.value; else if (d.ha) b.z[+d.ha].h.art = t.value; else if (d.hv) b.z[+d.hv].h.von = t.value; else if (d.h) b.z[+d.i].h[d.h] = t.checked;
    else if (d.hf) b.z[+d.hf].h.dat = [...t.files].map(f => f.name); else if (d.ad) b.z[+d.ad].datei = t.files[0] ? t.files[0].name : ''; else if (t.id === 'mob') b.mobil = t.value; else if (t.id === 'suche') return register(); else return; stand(); });
  $('pnr').addEventListener('keydown', e => { if (e.key === 'Enter') echt(); });
  function start(s) { if (s && BEST[s.akt]) akt = s.akt; liste(); detail(); register(); reiter(s && s.t || 'best'); }
  window.claude?.hot?.snapshot(() => ({ akt, t: ['best', 'reg', 'pruef'].find(x => !$(x).hidden) }));
  fetch('artikel.json').then(r => r.json()).then(j => { j.forEach(a => A[a.sku] = a); const h = window.claude?.hot; h?.ready ? h.ready(start) : start(h?.data); }).catch(f => { $('detail').textContent = 'Die Artikelliste konnte nicht geladen werden: ' + f.message; });
}
