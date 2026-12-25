/* Oberflaeche der Lizenz-Zentrale, Probefassung 2. Alle Bestellungen, Kunden, Keys und Einkaeufe unten sind erfunden.
   Spaeter liefert der Server BEST, REG und EK, der Rest bleibt gleich. */
{
  const $ = i => document.getElementById(i), esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
  const SP = { de: 'Deutsch', en: 'Englisch', el: 'Griechisch' }, heute = new Date();
  const vor = n => new Date(heute.getFullYear(), heute.getMonth(), heute.getDate() - n);
  const iso = d => d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
  const tag = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const dt = d => d.toLocaleDateString('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }), zeit = d => dt(d) + ', ' + d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
  const liz = n => n + (n === 1 ? ' Lizenz' : ' Lizenzen'), norm = s => String(s ?? '').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/ς/g, 'σ');
  const ALTKEY = 'PROBE-VKEYB-7QTRM-4HWXC-9KD3P';
  const K = {
    weber: { firma: 'Weber Maschinenbau GmbH', ansprech: 'Thomas Weber', strasse: 'Musterstraße 1', plz: '70173', ort: 'Stuttgart', land: 'Deutschland' },
    papa: { firma: 'Παπαδόπουλος Τεχνική Α.Ε.', ansprech: 'Νικόλαος Παπαδόπουλος', strasse: 'Οδός Δείγματος 5', plz: '546 24', ort: 'Θεσσαλονίκη', land: 'Ελλάδα' },
    coll: { firma: 'Collins & Partners Ltd', ansprech: 'Sarah Collins', strasse: 'Sample Street 12', plz: 'D02 XY45', ort: 'Dublin', land: 'Ireland' },
    berg: { firma: 'Kanzlei Berger', ansprech: 'Julia Berger', strasse: 'Beispielweg 8', plz: '20095', ort: 'Hamburg', land: 'Deutschland' },
    hans: { firma: 'Hansen Logistik GmbH', ansprech: 'Ole Hansen', strasse: 'Musterkai 3', plz: '28195', ort: 'Bremen', land: 'Deutschland' },
    ioan: { firma: 'Ιωάννου Λογιστική', ansprech: 'Μαρία Ιωάννου', strasse: 'Οδός Δείγματος 21', plz: '106 71', ort: 'Αθήνα', land: 'Ελλάδα' },
    vogt: { firma: 'Vogt Metallbau GmbH', ansprech: 'Anna Vogt', strasse: 'Probeallee 14', plz: '90402', ort: 'Nürnberg', land: 'Deutschland' } };
  const BEST = [['1001', 0, 'de', '+49 170 0000001', 'weber', [['33100', 1], ['33290', 10]]], ['1002', 0, 'el', '+30 690 0000002', 'papa', [['11010', 3]]], ['1003', 1, 'en', '+353 80 0000003', 'coll', [['21002', 5]]], ['1004', 1, 'de', '', 'berg', [['33200', 1]]],
    ['1005', 2, 'de', '+49 170 0000005', 'hans', [['64400', 1], ['31440', 5]]], ['1006', 3, 'el', '+30 690 0000006', 'ioan', [['20101', 2]]], ['1007', 3, 'de', '+49 170 0000007', 'vogt', [['33100', 3]]]]
    .map(([nr, t, l, mobil, k, z]) => ({ nr: 'PROBE-' + nr, am: vor(t), l, mobil, k: K[k], z: z.map(([sku, m]) => ({ sku, m, roh: '', datei: '', von: iso(vor(t)), jahre: 1, ek: '', ges: '', gesT: false, bereit: false, einzel: false })) }));
  const UNTERL = [['re', 'Rechnung und Lieferschein'], ['ve', 'Vernichtungserklärung'], ['nu', 'Übertragung der Nutzungsrechte']], HA = { lieferant: 'Vom Lieferanten', insolvenz: 'Direkt, aus einer Insolvenz', firma: 'Direkt, von einer Firma' };
  const UNT = e => e.ware === 'neu' ? UNTERL.slice(0, 1) : UNTERL;
  const EK = [{ id: 'EK-003', ware: 'neu', rnr: 'R-PROBE-4711', name: 'Probe-Distributor (erfunden)', art: 'lieferant', datum: iso(vor(5)), notiz: '', ok: { re: true, ve: false, nu: false }, dat: [{ f: 're', name: 'Rechnung_R-PROBE-4711_Muster.pdf', muster: UNTERL[0][1] }] }, { id: 'EK-002', ware: 'po', rnr: '', name: 'Insolvenz Nordlicht Handel (erfunden)', art: 'insolvenz', datum: iso(vor(40)), notiz: 'Großer Altbestand: Server, CALs, Office', ok: { re: true, ve: true, nu: true }, dat: UNTERL.map(u => ({ f: u[0], name: u[1].replace(/ /g, '_') + '_Muster.pdf', muster: u[1] })) },
    { id: 'EK-001', ware: 'po', rnr: 'L-PROBE-118', name: 'Lieferung Dezember, Probe-Lieferant', art: 'lieferant', datum: iso(vor(12)), notiz: '', ok: { re: true, ve: false, nu: true }, dat: [{ f: 're', name: 'Rechnung_Muster.pdf', muster: UNTERL[0][1] }] }];
  const REG = [], VORRAT = { [ALTKEY]: 20 }; let A = {}, akt = 0, W = null, STIL = 'C', filter = 'alle', akte = null, E = null, eZiel = null, ohneEk = false; const ZULETZT = {}, GESPERRT = {};
  const FALL = { A: 'Neu mit Key', B: 'Pre-Owned mit Key', C: 'Neu ohne Key', D: 'Pre-Owned ohne Key', E: 'CSP', F: 'Key mit Laufzeit', G: 'Herstellerportal' };
  const TUN = { A: 'Neue Lizenz. Füge den Key aus der Mail deines Lieferanten ein. Mit dem Einkauf darunter weißt du später, woher sie kam.', B: 'Gebrauchte Volumenlizenz. Füge den Key ein und wähle darunter den Einkauf, aus dem die Lizenz stammt.', C: 'Diese Lizenz hat keinen Key. Hier ist nichts zu tun, der Kunde bekommt das Zertifikat als Nachweis.', D: 'Gebrauchte Lizenz ohne Key. Wähle nur den Einkauf, aus dem sie stammt.', E: 'Lege die Lizenz zuerst im Microsoft-Konto des Kunden an. Setze danach hier das Häkchen.', F: 'Füge den Schlüssel des Herstellers ein und prüfe die Laufzeit. Beides steht im Zertifikat.', G: 'Lege die Lizenz zuerst im Portal des Herstellers für den Kunden an. Setze danach hier das Häkchen.', datei: 'Gebrauchte Volumenlizenz für Mac. Statt eines Keys wählst du die Aktivierungsdatei deines Lieferanten aus, dann den Einkauf.' };
  const HAKEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#23B8A6"/><path d="M6.8 12.4l3.6 3.6 7-7.4" fill="none" stroke="#fff" stroke-width="2.6"/></svg>';
  const art = (sku, l) => { const a = A[sku], t = v => typeof v === 'string' ? v : v[l]; return { ...a, produkt: t(a.produkt), ausf: t(a.ausf) }; }, prod = sku => { const a = art(sku, 'de'); return a.produkt + (a.ausf ? ', ' + a.ausf : ''); };
  const po = z => A[z.sku].zustand === 'po', brauchtKey = z => 'ABF'.includes(A[z.sku].fall) && A[z.sku].akt !== 'datei', brauchtSms = b => b.z.some(brauchtKey), einkauf = id => EK.find(e => e.id === id), ekOk = e => !!e && UNT(e).every(u => e.ok[u[0]]), ware = sku => A[sku].zustand === 'po' ? 'po' : 'neu';
  const mobilOk = b => /^\+[1-9][\d ]{7,17}$/.test(b.mobil.trim());

  /* ---- Keys und Vorrat je Volumen-Key ---- */
  function keys(z) {
    const t = z.roh.toUpperCase();
    if (A[z.sku].akt !== 'key') return { k: t.match(/(?<![A-Z0-9-])[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}(?![A-Z0-9-])/g) || [], rest: /\S/.test(t) };
    return { k: z.roh.split(/\n/).map(s => s.trim()).filter(s => s.length >= 8), rest: /\S/.test(t) };
  }
  const mitKey = k => REG.filter(r => r.keys.includes(k)), vergeben = k => mitKey(k).reduce((s, r) => s + (r.keys.length === 1 ? r.m : 1), 0);
  const volKey = z => { const k = brauchtKey(z) && A[z.sku].kanal === 'Volume' ? keys(z).k : []; return k.length === 1 ? k[0] : ''; };
  const gesamt = z => z.gesT ? parseInt(z.ges, 10) || 0 : VORRAT[volKey(z)] || 0, werHat = k => mitKey(k).map(r => r.b.k.firma + ' (' + r.m + ')').join(', ');
  function pruefe(b, z) {
    const a = A[z.sku], nein = (t, s = 1) => ({ ok: 0, t, schlecht: s });
    if ('EG'.includes(a.fall)) return z.bereit ? { ok: 1, t: '' } : { ok: 0, t: '', was: 'Häkchen „bereitgestellt“' };
    if (a.akt === 'datei') return z.datei ? { ok: 1, t: 'Datei ausgewählt: ' + z.datei } : { ok: 0, t: '', was: 'Aktivierungsdatei' };
    if (!brauchtKey(z)) return { ok: 1, t: '' };
    const { k, rest } = keys(z), n = k.length;
    if (!n) return rest ? nein('Noch kein vollständiger Key erkannt. Erwartet: ' + (a.akt === 'key' ? 'mindestens 8 Zeichen je Zeile.' : 'fünf Blöcke mit je fünf Zeichen.')) : { ok: 0, t: '' };
    if (new Set(k).size < n) return nein('Ein Key steht doppelt im Feld.');
    const zu = k.find(q => GESPERRT[q]); if (zu) return nein('Dieser Key ist gesperrt. Er wurde bei ' + GESPERRT[zu] + ' ersetzt, weil er nicht mehr funktionierte.');
    if (b.z.some(x => x !== z && brauchtKey(x) && keys(x).k.some(q => k.includes(q)))) return nein('Dieser Key steht schon bei einer anderen Position dieser Bestellung.');
    const alt = k.map(q => mitKey(q)[0]).find(Boolean);
    if (alt && alt.sku !== z.sku) return nein('Dieser Key gehört laut Register zu einem anderen Produkt: ' + prod(alt.sku) + '.');
    if (alt && a.kanal !== 'Volume') return nein('Dieser Key wurde schon ausgeliefert (' + alt.nr + ', ' + alt.b.k.firma + '). ' + (a.kanal === 'Abo' || a.kanal === 'Dauer' ? 'Hersteller-Keys' : a.kanal + '-Keys') + ' gelten nur einmal.');
    if (n === 1 && a.kanal === 'Volume') {
      const v = vergeben(k[0]), g = gesamt(z), soll = v + z.m;
      if (g && g < soll) return nein(`Zum Key gehören laut deiner Angabe ${g} Lizenzen, mit dieser Bestellung wären es ${soll}. Hast du mehr Rechte, erhöhe unten die Zahl.`);
      if (v) return { ok: 1, t: 'Key erkannt. Denselben Volumen-Key hat schon: ' + werHat(k[0]) + '. Das ist in Ordnung.' + (g ? ` Danach sind noch ${g - soll} von ${g} frei.` : '') };
      return { ok: 1, t: z.m > 1 ? 'Ein Volumen-Key für alle ' + z.m + ' Lizenzen.' : 'Key erkannt, Format stimmt.' };
    }
    if (alt && k.some(q => VORRAT[q] && vergeben(q) + 1 > VORRAT[q])) return nein('Einer dieser Keys ist schon vollständig vergeben.');
    if (n === z.m) return { ok: 1, t: n === 1 ? 'Key erkannt, Format stimmt.' : n + ' von ' + z.m + ' Keys erkannt.' };
    return nein(n + ' von ' + z.m + ' Keys erkannt' + (n > z.m ? ', das sind zu viele.' : '. Es fehlen noch ' + (z.m - n) + '.'), n > z.m);
  }
  function vorratStand(z) { const v = vergeben(volKey(z)), g = gesamt(z); return [`${v} schon vergeben, ${z.m} jetzt` + (g ? `, ${Math.max(0, g - v - z.m)} danach frei` : ''), g ? Math.min(100, 100 * (v + z.m) / g) : 0]; }
  function vorratFeld(z, i) {
    const k = volKey(z); if (!k) return ''; const [t, p] = vorratStand(z);
    return `<div class="gelbk" style="margin-top:12px"><label class="lab" for="g${i}">Gekaufte Lizenzen zu diesem Volumen-Key (freiwillig)</label><div class="reihe"><input type="text" inputmode="numeric" id="g${i}" data-g="${i}" value="${z.gesT ? esc(z.ges) : VORRAT[k] || ''}" placeholder="z. B. 50" style="width:110px"><span id="gt${i}" class="leise">${t}</span></div><div class="frei" id="gf${i}" ${p ? '' : 'hidden'}><b id="gb${i}" style="width:${p}%"></b></div><p class="erk">Du kannst denselben Volumen-Key an beliebig viele Kunden schicken. Trägst du die gekaufte Menge ein, zählt das System mit und warnt dich, bevor du mehr verkaufst als du hast.</p></div>`;
  }

  /* ---- Bestellungen ---- */
  function liste() {
    const z = { alle: BEST.length, offen: BEST.filter(b => !b.erg).length }; z.fertig = z.alle - z.offen;
    $('filter').innerHTML = [['alle', 'Alle'], ['offen', 'Offen'], ['fertig', 'Geliefert']].map(f => `<button data-f="${f[0]}" aria-pressed="${filter === f[0]}">${f[1]} ${z[f[0]]}</button>`).join('');
    $('liste').innerHTML = BEST.map((b, i) => filter === 'alle' || (filter === 'fertig') === !!b.erg ? `<button data-b="${i}" aria-current="${i === akt}"><span class="st ${b.erg ? 'ok' : ''}">${b.erg ? 'Geliefert' : 'Bezahlt'}</span><b>${esc(b.nr)}</b><br>${esc(b.k.firma)}<br><span class="leise">${dt(b.am)} · ${b.z.length === 1 ? '1 Position' : b.z.length + ' Positionen'} · ${SP[b.l]}</span></button>` : '').join('') || '<p class="leise">Hier ist gerade nichts.</p>';
  }
  function eingabe(b, z, i) {
    const a = A[z.sku];
    if ('EG'.includes(a.fall)) return `<label class="h feld"><input type="checkbox" id="be${i}" data-be="${i}" ${z.bereit ? 'checked' : ''}>${a.fall === 'E' ? 'Im Microsoft-Konto des Kunden bereitgestellt' : 'Im Herstellerportal bereitgestellt'}</label>`;
    if (a.akt === 'datei') return `<div class="feld"><span class="lab">Aktivierungsdatei</span><div class="reihe"><input type="file" id="ad${i}" data-ad="${i}" style="flex:1 1 240px"><button data-pd="${i}">Probe-Datei</button></div></div>`;
    if (!brauchtKey(z)) return '';
    const lz = a.laufzeit ? `<div class="feld reihe"><div style="flex:1 1 170px"><label class="lab" for="v${i}">Laufzeit ab</label><input type="date" id="v${i}" data-v="${i}" value="${z.von}"></div><div style="flex:1 1 170px"><label class="lab" for="j${i}">Dauer</label><select id="j${i}" data-j="${i}">${[1, 3, 5].map(n => `<option value="${n}" ${n === z.jahre ? 'selected' : ''}>${n === 1 ? '1 Jahr' : n + ' Jahre'}</option>`).join('')}</select></div></div>` : '';
    return `<div class="feld"><label for="k${i}">${z.m === 1 ? (a.akt === 'key' ? 'Lizenzschlüssel' : 'Product Key') : a.kanal === 'Volume' ? 'Product Key (einer für alle oder je Zeile einer)' : 'Product Keys, je Zeile einer'}</label><textarea id="k${i}" data-k="${i}" rows="${a.kanal === 'Volume' ? 1 : Math.min(6, Math.max(1, z.m))}" spellcheck="false" autocomplete="off" placeholder="${a.akt === 'key' ? 'Schlüssel hier einfügen' : 'XXXXX-XXXXX-XXXXX-XXXXX-XXXXX'}">${esc(z.roh)}</textarea></div>${lz}`;
  }
  const ekWahl = (sku, wert) => `<option value="">Einkauf wählen …</option>${EK.filter(x => x.ware === ware(sku)).map(x => `<option value="${x.id}" ${x.id === wert ? 'selected' : ''}>${x.id} · ${esc(x.name)}${x.rnr ? ' · ' + esc(x.rnr) : ''}</option>`).join('')}`;
  function intern(z, i) {
    const e = einkauf(z.ek), zl = ZULETZT[z.sku], p = po(z);
    return `<div class="gelbk" style="margin-top:16px"><h3>${p ? 'Herkunft' : 'Lieferant und Rechnung'}, nur intern</h3><p class="erk">${p ? 'Bei Pre-Owned nötig: Rechnung, Vernichtungserklärung und Nutzungsrechte müssen vorliegen.' : 'Freiwillig, aber nützlich: So findest du später zu jeder Lizenz den Lieferanten und die Rechnung.'} Der Kunde sieht davon nichts.</p><div class="reihe" style="margin-top:10px"><select id="ek${i}" data-eks="${i}" aria-label="Einkauf" style="flex:1 1 260px;width:auto">${ekWahl(z.sku, z.ek)}</select><button data-ekneu="${i}">Neuer Einkauf</button>${zl && zl !== z.ek ? `<button data-wie="${i}">Wie zuletzt: ${zl}</button>` : ''}</div>${e ? `<div style="margin-top:12px">${UNT(e).map(u => `<div class="reihe" style="gap:8px;padding:3px 0"><b style="color:${e.ok[u[0]] ? '#0B5F55' : 'var(--rot)'}">${e.ok[u[0]] ? '✓' : '✕'}</b>${u[1]}${e.ok[u[0]] ? '' : ' fehlt noch'}</div>`).join('')}<button class="link" style="margin-top:6px" data-ekauf="${e.id}">Einkauf öffnen und ergänzen</button></div>` : ''}</div>`;
  }
  const einzelFeld = (z, i) => z.m < 2 ? '' : `<div class="feld" style="max-width:460px"><label for="ei${i}">Zertifikate für ${z.m} Lizenzen</label><select id="ei${i}" data-ei="${i}"><option value="">Ein Zertifikat über ${z.m} Lizenzen</option><option value="1" ${z.einzel ? 'selected' : ''}>${z.m} einzelne, je Lizenz eines</option></select><p class="erk">Einzelne Zertifikate haben je eine eigene Nummer, auch bei gleichem Key. Der Kunde bekommt sie zusammen in einer Datei mit einem Passwort.</p></div>`;
  const dokliste = sku => [['EG'.includes(A[sku].fall) ? 'Bereitstellungsbestätigung' : 'Lizenzzertifikat', 'z']].concat(A[sku].zustand === 'po' ? [['Löschungszertifikat', 'l']] : []);
  function detail() {
    const b = BEST[akt];
    $('detail').innerHTML = `<div class="kopf"><div><h2>${esc(b.k.firma)}</h2><p class="leise">${esc(b.nr)} · bestellt am ${dt(b.am)} · bezahlt</p></div><div class="leise"><b>${esc(b.k.ansprech)}</b><br>${esc(b.k.plz + ' ' + b.k.ort)}<br>Dokumente auf ${SP[b.l]}</div></div>` + (b.erg ? fertig(b) : '<ol class="weg" id="weg"></ol>' +
      b.z.map((z, i) => { const a = A[z.sku]; return `<div class="pos"><div class="oben"><h3>${z.m} × ${esc(a.name.replace(/ 64-Bit.*$/, ''))}</h3><span class="art ${a.zustand}">${FALL[a.fall]}</span></div><p class="erk">${TUN[a.akt === 'datei' ? 'datei' : a.fall]}</p>${eingabe(b, z, i)}${brauchtKey(z) ? `<div class="geht" style="margin-top:8px"><button data-pk="${i}">Probe-Key einsetzen</button></div>` : ''}<p class="meld" id="m${i}" aria-live="polite"></p><div id="vf${i}"></div>${einzelFeld(z, i)}${intern(z, i)}<div class="geht"><span class="leise">Der Kunde bekommt:</span>${dokliste(z.sku).map(d => `<button data-an="${i}" data-w="${d[1]}">${d[0]} ansehen</button>`).join('')}<span class="leise">+ Rechnung und Anleitung</span></div></div>`; }).join('') +
      `${brauchtSms(b) ? `<div class="feld" style="max-width:460px"><label for="mob">Handynummer für das Passwort (SMS)</label><input type="text" inputmode="tel" id="mob" value="${esc(b.mobil)}" placeholder="+49 …"><p class="erk">Kommt aus der Bestellung, mit Landesvorwahl. Das Zertifikat mit dem Key ist verschlüsselt, das Passwort geht nur an diese Nummer.</p></div>` : ''}<div class="schluss"><p id="sm" class="leise" aria-live="polite" style="flex:1 1 260px"></p><button class="haupt" id="los">Ausliefern</button></div>`);
    if (!b.erg) { b.z.forEach((z, i) => { $('vf' + i).innerHTML = vorratFeld(z, i); }); stand(); }
  }
  function stand() {
    const b = BEST[akt], fehl = new Set(); let kOk = true, eOk = true, neuOhne = false;
    b.z.forEach((z, i) => { const p = pruefe(b, z), m = $('m' + i); m.textContent = p.t; m.className = 'meld ' + (p.ok ? 'gut' : p.schlecht ? 'schlecht' : ''); m.hidden = !p.t; if (!p.ok) { kOk = false; fehl.add(p.was || 'Key'); }
      if (po(z)) { const e = einkauf(z.ek); if (!e) { eOk = false; fehl.add('Einkauf'); } else if (!ekOk(e)) { eOk = false; UNT(e).filter(u => !e.ok[u[0]]).forEach(u => fehl.add(u[1] + ' bei ' + e.id)); } } else if (!z.ek) neuOhne = true; });
    if (brauchtSms(b) && !mobilOk(b)) fehl.add('Handynummer');
    const s = []; if (b.z.some(z => !'CD'.includes(A[z.sku].fall))) s.push([b.z.some(brauchtKey) ? 'Key einfügen' : b.z.some(z => A[z.sku].akt === 'datei') ? 'Datei auswählen' : 'Bereitstellen', kOk]); s.push(b.z.some(po) ? ['Einkauf wählen', eOk && !neuOhne, eOk] : ['Einkauf (freiwillig)', !neuOhne, true]); if (brauchtSms(b)) s.push(['Handynummer', mobilOk(b)]); s.push(['Ausliefern', false]);
    const j = s.findIndex(x => !x[1] && !x[2]); $('weg').innerHTML = s.map((x, i) => `<li class="${x[1] ? 'ok' : i === j ? 'jetzt' : ''}"><i>${x[1] ? '✓' : i + 1}</i>${x[0]}</li>`).join('');
    $('los').disabled = !!fehl.size; $('sm').textContent = fehl.size ? 'Es fehlt noch: ' + [...fehl].join(', ') + '.' : neuOhne ? 'Bereit. Bei der neuen Lizenz ist noch kein Einkauf gewählt, das kannst du auch später nachtragen.' : 'Alles bereit. Ein Klick, der Rest läuft von selbst.';
  }
  const smsText = (l, nr, pw) => ({ de: `Softano.eu: Ihr Passwort für das Lizenzzertifikat zur Bestellung ${nr}: ${pw}`, en: `Softano.eu: Your password for the licence certificate, order ${nr}: ${pw}`, el: `Softano.eu: Ο κωδικός για το πιστοποιητικό άδειας χρήσης, παραγγελία ${nr}: ${pw}` })[l];
  const dokName = (r, d) => r.teile ? r.teile.length + ' × ' + d[0] + ', ab ' + (d[1] === 'l' ? r.nrl : r.nr) : d[0] + ' ' + (d[1] === 'l' ? r.nrl : r.nr);
  const dokKnoepfe = r => dokliste(r.sku).map(d => `<button data-dok="${r.nr}" data-w="${d[1]}">${dokName(r, d)}</button>`).join('');
  function fertig(b) {
    const n = b.erg.reduce((s, r) => s + dokliste(r.sku).length * (r.teile ? r.teile.length : 1), 0), pw = b.erg.map(r => r.pw).find(Boolean);
    return `<div class="fertig"><h3>Ausgeliefert in der Probe</h3><ol><li>${HAKEN}<div><b>${n === 1 ? '1 Dokument' : n + ' Dokumente'} gebaut</b><div class="geht">${b.erg.map(dokKnoepfe).join('')}</div></div></li><li>${HAKEN}<div><b>Mail „Lizenz geliefert“ an ${esc(b.k.ansprech)}</b><br><span class="leise">Auf ${SP[b.l]}, mit Dokumenten, Rechnung und Anleitung. In der Probe nicht verschickt.</span></div></li>${pw ? `<li>${HAKEN}<div><b>SMS mit dem Passwort an ${esc(b.mobil)}</b><div class="sms">${esc(smsText(b.l, b.nr, pw))}</div></div></li>` : ''}<li>${HAKEN}<div><b>Im Register abgelegt, Status „Lizenz geliefert“</b><br><span class="leise">In einer Woche geht von selbst die Nachfrage zur Aktivierung raus.</span><div class="geht">${b.erg.map(r => `<button data-akte="${r.nr}">Akte ${r.nr} öffnen</button>`).join('')}</div></div></li></ol></div>`;
  }

  /* ---- Dokumente ---- */
  async function werkzeuge() {
    if (W) return W; const L = n => fetch(n).then(r => { if (!r.ok) throw new Error(n); return r.arrayBuffer(); }).then(x => new Uint8Array(x));
    const [regular, semibold, bold, logoHell, logoDunkel, kopf] = await Promise.all(['SofRoboto-Regular.ttf', 'SofRoboto-SemiBold.ttf', 'SofRoboto-Bold.ttf', 'logo-hell.png', 'logo-dunkel.png', 'kopf.jpg'].map(L));
    const muster = { de: window.hyphenationPatternsDe1996, en: window.hyphenationPatternsEnGb, el: window.hyphenationPatternsElMonoton }, H = {}; for (const l in muster) H[l] = createHyphenator(muster[l], { hyphenChar: '\u00AD' });
    return W = { PDFLib, fontkit: window.fontkit.default || window.fontkit, qrcode, trenne: (l, t) => H[l](t), dateien: { regular, semibold, bold, logoHell, logoDunkel, kopf } };
  }
  /* Herkunft gehoert absichtlich nicht zu diesen Daten. */
  function daten(b, z, nr, pw, am) {
    const ks = brauchtKey(z) ? keys(z).k : [], d = { sprache: b.l, bestellnr: b.nr, bestelldatum: b.am, datum: am || heute, nummer: nr.z, nummerL: nr.l, kunde: b.k, artikel: art(z.sku, b.l), menge: z.m, probe: true, passwort: ks.length ? pw : '', keys: ks, datei: A[z.sku].akt === 'datei' ? z.datei || 'Aktivierungsdatei.pkg' : '' };
    if (z.einzel && z.m > 1) d.teile = Array.from({ length: z.m }, (_, i) => { const n = i ? SofDok.neueNummer() : nr; return { nr: n.z, nrl: n.l }; });
    if (A[z.sku].laufzeit) { d.von = tag(z.von || iso(heute)); d.bis = new Date(d.von.getFullYear() + z.jahre, d.von.getMonth(), d.von.getDate() - 1); }
    return d;
  }
  async function dokBytes(r, w) { const c = STIL + w; r.bytes ??= {}; return r.bytes[c] ??= await SofDok[w === 'l' ? 'loeschung' : 'zertifikat']({ ...r.d, stil: STIL }, await werkzeuge()); }
  function auf(titel, notiz) { $('dt').textContent = titel; $('dn').textContent = notiz; $('blatt').textContent = ''; $('dlg').showModal(); }
  async function pdf(bytes, pw, titel) {
    pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
    const p = await pdfjsLib.getDocument({ data: bytes.slice(), password: pw || undefined }).promise;
    for (let i = 1; i <= Math.min(p.numPages, 30); i++) { const s = await p.getPage(i), v = s.getViewport({ scale: 1300 / s.getViewport({ scale: 1 }).width }), c = document.createElement('canvas'); c.width = v.width; c.height = v.height; c.setAttribute('aria-label', titel + ', Seite ' + i); $('blatt').append(c); await s.render({ canvasContext: c.getContext('2d'), viewport: v }).promise; }
  }
  async function vorschau(i, w) {
    const b = BEST[akt], z = b.z[i], v = { ...z }; if (brauchtKey(z) && !keys(z).k.length) v.roh = Array.from({ length: A[z.sku].kanal === 'Volume' ? 1 : Math.min(z.m, 40) }, (_, n) => probeKey(z, n)).join('\n');
    const t = dokliste(z.sku).find(x => x[1] === w)[0]; auf(t, 'Vorschau auf ' + SP[b.l] + '. Die Nummer entsteht erst beim Ausliefern.');
    await pdf(await SofDok[w === 'l' ? 'loeschung' : 'zertifikat']({ ...daten(b, v, { z: 'SOF-VORS-CHAU', l: 'LOE-VORS-CHAU' }, ''), stil: STIL }, await werkzeuge()), '', t);
  }
  async function zeigDok(r, w) { const x = dokliste(r.sku).find(x => x[1] === w), t = x[0], z = w === 'z' && r.pw; auf(dokName(r, x), z ? 'Verschlüsselt. Hier mit dem Passwort aus der SMS geöffnet.' : 'Ohne vollen Key, deshalb ohne Passwort.'); await pdf(await dokBytes(r, w), z ? r.pw : '', t); }
  async function zeigDatei(f) {
    auf(f.name, 'Interne Unterlage');
    if (f.muster) { const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 900; c.height = 620; g.fillStyle = '#fff'; g.fillRect(0, 0, 900, 620); g.fillStyle = '#243734'; g.font = '700 38px Sof,Arial'; g.fillText(f.muster, 60, 110); g.font = '400 24px Sof,Arial'; g.fillText('Muster. Hier erscheint später die Datei, die du abgelegt hast.', 60, 165); $('blatt').append(c); }
    else if (/^image\//.test(f.typ)) { const i = new Image(); i.src = f.url; i.alt = f.name; $('blatt').append(i); }
    else if (/pdf$/i.test(f.typ) || /\.pdf$/i.test(f.name)) await pdf(new Uint8Array(await f.blob.arrayBuffer()), '', f.name);
    else if (/^text\//.test(f.typ)) { const p = document.createElement('pre'); p.textContent = await f.blob.text(); $('blatt').append(p); }
    else $('dn').textContent = 'Abgelegt. Für dieses Format gibt es hier keine Ansicht, in der echten Fassung kannst du die Datei herunterladen.';
  }
  function probeKey(z, n) { const c = 'BCDFGHJKMPQRTVWXY2346789', r = () => Array.from(crypto.getRandomValues(new Uint8Array(5)), x => c[x % c.length]).join(''); return A[z.sku].akt === 'key' ? 'PROBE-' + r() + r() + '-' + (n + 1) : ['PROBE', r(), r(), r(), r()].join('-'); }

  /* ---- Ausliefern und Register ---- */
  async function eintrag(b, z, pw, ersetzt) {
    const nr = SofDok.neueNummer(), d = Object.assign(daten(b, z, nr, pw), { ersetzt }), jetzt = new Date(), r = { nr: nr.z, nrl: po(z) ? nr.l : '', b, am: jetzt, sku: z.sku, m: z.m, keys: d.keys, datei: d.datei, ek: z.ek, teile: d.teile, d, pw: d.passwort, st: 'ok', notiz: '', log: [] };
    for (const x of dokliste(z.sku)) await dokBytes(r, x[1]);
    r.log.push([jetzt, 'Ausgeliefert'], [jetzt, (ersetzt ? 'Mail „Ersatz-Key“ an ' : 'Mail „Lizenz geliefert“ an ') + b.k.ansprech]); if (r.pw) r.log.push([jetzt, 'SMS mit Passwort an ' + b.mobil]);
    return r;
  }
  const merkeVorrat = z => { const k = volKey(z); if (k && z.gesT) { if (gesamt(z)) VORRAT[k] = gesamt(z); else delete VORRAT[k]; } };
  async function liefern() {
    const b = BEST[akt], kn = $('los'); kn.disabled = true; kn.textContent = 'Dokumente werden gebaut …';
    try { const pw = brauchtSms(b) ? SofDok.neuesPasswort() : '', neu = []; for (const z of b.z) neu.push(await eintrag(b, z, pw)); REG.unshift(...neu); b.z.forEach(z => { merkeVorrat(z); if (z.ek) ZULETZT[z.sku] = z.ek; }); b.erg = neu; liste(); detail(); register(); $('detail').scrollIntoView({ block: 'start' }); }
    catch (f) { kn.textContent = 'Ausliefern'; kn.disabled = false; $('sm').textContent = 'Das hat nicht geklappt: ' + f.message; }
  }
  function register() {
    const q = norm($('suche').value.trim()), n0 = REG.filter(x => !x.ek && x.st === 'ok').length; if (!n0) ohneEk = false; $('ohne').hidden = !n0; $('ohne').textContent = 'Ohne Einkauf: ' + n0; $('ohne').setAttribute('aria-pressed', ohneEk);
    const r = REG.filter(x => (!ohneEk || (!x.ek && x.st === 'ok')) && (!q || norm([x.nr, x.nrl, x.b.nr, x.b.k.firma, x.b.k.ansprech, x.b.k.ort, A[x.sku].name, x.sku, x.keys.map(SofDok.schluss).join(' '), x.ek, (einkauf(x.ek) || {}).name, (einkauf(x.ek) || {}).rnr, (x.teile || []).map(t => t.nr + ' ' + t.nrl).join(' '), x.notiz].join(' ')).includes(q)));
    $('tab').innerHTML = !r.length ? '<p>Nichts gefunden.</p>' : `<table class="stack"><thead><tr><th>Zertifikat</th><th>Kunde</th><th>Produkt</th><th>Key endet auf</th><th class="i">Herkunft, nur intern</th></tr></thead><tbody>${r.map(x => `<tr class="klick" data-akte="${x.nr}"><td data-l="Zertifikat"><button class="link" data-akte="${x.nr}">${x.nr}</button>${x.st === 'ok' ? '' : '<br><span class="st weg2" style="float:none">ersetzt</span>'}${x.teile ? '<br><span class="leise">' + x.teile.length + ' einzelne</span>' : ''}<br><span class="leise">${dt(x.am)}</span></td><td data-l="Kunde">${esc(x.b.k.firma)}<br><span class="leise">${x.b.nr}</span></td><td data-l="Produkt">${x.m} × ${esc(prod(x.sku))}</td><td data-l="Key endet auf">${x.keys.length ? esc(SofDok.schluss(x.keys[0])) + (x.keys.length > 1 ? ' + ' + (x.keys.length - 1) : '') : x.datei ? 'Datei' : '–'}</td><td class="i" data-l="Herkunft">${x.ek ? x.ek + '<br><span class="leise">' + esc(einkauf(x.ek).name) + '</span>' : '<span class="leise">noch kein Einkauf</span>'}</td></tr>`).join('')}</tbody></table>`;
  }
  const reg = nr => REG.find(r => r.nr === nr), dateiKnoepfe = e => e.dat.map((f, i) => `<button data-dat="${e.id}" data-n="${i}">${esc(f.name)}</button>`).join('') || '<span class="leise">Keine Dateien abgelegt.</span>';
  function zeigAkte() {
    const r = akte && reg(akte); $('regl').hidden = !!r; $('akte').hidden = !r; if (!r) return; const e = einkauf(r.ek), vk = A[r.sku].kanal === 'Volume' && r.keys.length === 1 ? r.keys[0] : '', andere = vk ? mitKey(vk).filter(x => x !== r) : [], z = r.neu;
    $('akte').innerHTML = `<button data-zurueck="">← Zum Register</button><div class="kopf" style="margin-top:18px"><div><h2>${r.nr} ${r.st === 'ok' ? '<span class="st ok" style="float:none;vertical-align:middle">gültig</span>' : '<span class="st weg2" style="float:none;vertical-align:middle">ersetzt</span>'}</h2><p class="leise">${r.m} × ${esc(prod(r.sku))} · Artikel ${r.sku}</p>${r.d.ersetzt ? `<p>Ersatz für <button class="link" data-akte="${r.d.ersetzt}">${r.d.ersetzt}</button></p>` : ''}${r.durch ? `<p>Ersetzt durch <button class="link" data-akte="${r.durch}">${r.durch}</button></p>` : ''}</div><div class="leise"><b>${esc(r.b.k.firma)}</b><br>${esc(r.b.k.ansprech)}, ${esc(r.b.k.ort)}<br>${r.b.nr} · ${dt(r.am)}</div></div>
    <div class="akte"><div><h3>An den Kunden geschickt</h3><p class="leise">Mail auf ${SP[r.b.l]}, dazu Rechnung und Anleitung</p><div class="geht">${dokKnoepfe(r)}</div>${r.pw ? `<p style="margin-top:14px">SMS an ${esc(r.b.mobil)}, Passwort: <span class="mono">${r.offen ? esc(r.pw) : '••••••••••'}</span></p>` : ''}${r.st === 'ok' ? `<div class="geht"><button data-noch="mail">Mail noch einmal senden</button>${r.pw ? '<button data-noch="sms">SMS noch einmal senden</button>' : ''}</div>` : ''}</div>
    <div><h3>${r.datei ? 'Aktivierungsdatei' : r.keys.length > 1 ? 'Gesendete Keys' : 'Gesendeter Key'}</h3>${r.keys.length ? `<p class="mono">${r.keys.map(k => r.offen ? esc(k) : '•••••-…-' + esc(SofDok.schluss(k))).join('<br>')}</p><div class="geht"><button data-auge="">${r.offen ? 'Verbergen' : 'Key und Passwort anzeigen'}</button>${r.st === 'ok' ? `<button data-ers="">${z ? 'Doch nicht ersetzen' : 'Key ersetzen'}</button>` : ''}</div><p class="erk">Jedes Anzeigen steht unten im Verlauf, mit Uhrzeit.</p>` : `<p>${r.datei ? esc(r.datei) : 'Diese Lizenz hat keinen Key.'}</p>`}
    ${z ? `<div class="feld"><label for="ke">Neuer Key</label><textarea id="ke" rows="1" spellcheck="false">${esc(z.roh)}</textarea><p class="meld" id="kem"></p><label class="h"><input type="checkbox" id="kes" ${z.sperr ? 'checked' : ''}>Alten Key sperren, er funktioniert nicht mehr</label><div class="geht"><button id="keg" class="haupt">Ersetzen und neu senden</button><button data-kep="">Probe-Key einsetzen</button></div></div>` : ''}
    ${vk ? `<p style="margin-top:14px"><b>Dieser Volumen-Key:</b> ${vergeben(vk)}${VORRAT[vk] ? ' von ' + VORRAT[vk] : ''} vergeben</p>${VORRAT[vk] ? `<div class="frei"><b style="width:${Math.min(100, 100 * vergeben(vk) / VORRAT[vk])}%"></b></div>` : ''}${andere.length ? '<p class="leise">Auch bei: ' + andere.map(x => `<button class="link" data-akte="${x.nr}">${esc(x.b.k.firma)}</button> (${x.m})`).join(', ') + '</p>' : ''}` : ''}${r.keys.some(k => GESPERRT[k]) ? '<p class="meld schlecht">Dieser Key ist gesperrt.' + (andere.filter(x => x.st === 'ok').length ? ' Bitte prüfe, ob er bei den anderen Kunden noch läuft.' : '') + '</p><button data-frei="">Wieder freigeben</button>' : ''}</div>
    <div class="gelbk breit"><h3>Herkunft, nur intern</h3>${e ? `<p style="margin-top:4px"><b>${e.id} · ${esc(e.name)}</b><br><span class="leise">${HA[e.art]}, ${dt(tag(e.datum))}${e.rnr ? ' · Rechnung ' + esc(e.rnr) : ''}${e.notiz ? ' · ' + esc(e.notiz) : ''}</span></p><div class="geht">${dateiKnoepfe(e)}</div><button class="link" style="margin-top:10px" data-ekauf="${e.id}">Einkauf öffnen</button>` : `<div class="reihe" style="margin-top:8px"><select id="nach" aria-label="Einkauf nachtragen" style="flex:1 1 260px;width:auto">${ekWahl(r.sku, '')}</select><button data-ekneu="akte">Neuer Einkauf</button></div>`}<div class="feld"><label for="an">Notiz zu dieser Lieferung</label><input type="text" id="an" value="${esc(r.notiz)}" placeholder="freiwillig"></div></div>
    <div class="breit"><h3>Verlauf</h3><ul class="log">${r.log.slice().reverse().map(l => `<li><span>${zeit(l[0])}</span> · ${esc(l[1])}</li>`).join('')}</ul></div></div>`;
    if (z) kePruef();
  }
  function kePruef() { const r = reg(akte), p = r.neu.roh.trim() ? pruefe({ z: [r.neu] }, r.neu) : { ok: 0, t: 'Der alte Eintrag bleibt erhalten und steht danach auf „ersetzt“.' }, gleich = keys(r.neu).k.some(k => r.keys.includes(k)); $('kem').textContent = gleich ? 'Das ist der alte Key.' : p.t; $('kem').className = 'meld ' + (gleich || p.schlecht ? 'schlecht' : p.ok ? 'gut' : ''); $('keg').disabled = gleich || !p.ok; }
  async function ersetze() {
    const r = reg(akte); $('keg').disabled = true; const n = await eintrag(r.b, r.neu, SofDok.neuesPasswort(), r.nr); n.log[0][1] = 'Ersatz für ' + r.nr; if (r.neu.sperr) r.keys.forEach(k => { GESPERRT[k] = r.b.k.firma; }); REG.splice(REG.indexOf(r), 0, n); merkeVorrat(r.neu); r.st = 'ersetzt'; r.durch = n.nr; r.neu = null; r.log.push([new Date(), 'Key ersetzt' + (r.keys.some(k => GESPERRT[k]) ? ' und gesperrt' : '') + ', neues Zertifikat ' + n.nr]);
    if (r.b.erg) r.b.erg = r.b.erg.map(x => x === r ? n : x); akte = n.nr; liste(); detail(); register(); zeigAkte();
  }

  /* ---- Einkaeufe ---- */
  function einkaeufe() {
    $('ekl').innerHTML = EK.map(e => { const r = REG.filter(x => x.ek === e.id && x.st === 'ok'), m = r.reduce((s, x) => s + x.m, 0), v = [...new Set(r.filter(x => A[x.sku].kanal === 'Volume' && x.keys.length === 1).map(x => x.keys[0]))];
      return `<div class="pos"><div class="oben"><h3>${e.id} · ${esc(e.name)}</h3><span class="st ${ekOk(e) ? 'ok' : 'weg2'}">${ekOk(e) ? 'Unterlagen vollständig' : 'Unterlagen fehlen'}</span></div><p class="leise">${e.ware === 'neu' ? 'Neue Lizenzen' : 'Pre-Owned'} · ${HA[e.art]} · ${dt(tag(e.datum))}${e.rnr ? ' · Rechnung ' + esc(e.rnr) : ''}${e.notiz ? ' · ' + esc(e.notiz) : ''}</p><div class="geht">${dateiKnoepfe(e)}</div><p style="margin-top:12px">${m ? liz(m) + ' ausgeliefert: ' + r.map(x => `<button class="link" data-akte="${x.nr}">${esc(x.b.k.firma)}</button>`).join(', ') : 'Noch nichts daraus ausgeliefert.'}</p>${v.map(k => `<p class="leise" style="margin-top:6px">Volumen-Key …${esc(SofDok.schluss(k))}, ${esc(prod(mitKey(k)[0].sku))}: ${VORRAT[k] ? `noch ${VORRAT[k] - vergeben(k)} von ${VORRAT[k]} frei` : vergeben(k) + ' vergeben, Menge nicht eingetragen'}</p>`).join('')}<div class="geht"><button data-ekauf="${e.id}">Bearbeiten</button></div></div>`; }).join('');
  }
  function ekForm() {
    $('et').textContent = E.neu ? 'Neuer Einkauf' : E.id + ' bearbeiten';
    $('ef').innerHTML = `<div class="feld"><label for="ew">Was hast du gekauft?</label><select id="ew" ${E.fest ? 'disabled' : ''}><option value="neu" ${E.ware === 'neu' ? 'selected' : ''}>Neue Lizenzen</option><option value="po" ${E.ware === 'po' ? 'selected' : ''}>Pre-Owned-Lizenzen</option></select></div><div class="feld"><label for="en">Lieferant oder Verkäufer</label><input type="text" id="en" list="lief" value="${esc(E.name)}" autocomplete="off"><datalist id="lief">${[...new Set(EK.map(x => x.name))].map(x => `<option value="${esc(x)}">`).join('')}</datalist></div><div class="reihe" style="gap:14px"><div class="feld" style="flex:1 1 170px"><label for="er">Rechnungsnummer</label><input type="text" id="er" value="${esc(E.rnr)}"></div><div class="feld" style="flex:1 1 220px" ${E.ware === 'neu' ? 'hidden' : ''}><label for="ea">Gekauft</label><select id="ea">${Object.entries(HA).map(h => `<option value="${h[0]}" ${h[0] === E.art ? 'selected' : ''}>${h[1]}</option>`).join('')}</select></div><div class="feld" style="flex:1 1 170px"><label for="ed">Datum</label><input type="date" id="ed" value="${E.datum}"></div></div>
    <div class="feld"><span class="lab">Welche Unterlagen liegen vor?</span><p class="erk" style="margin:0 0 8px">Das Häkchen heißt: Ich habe das Dokument. Die Datei hier abzulegen ist freiwillig, dann findest du sie später direkt bei der Lizenz.</p>${UNT(E).map(u => `<div style="border-top:1px solid var(--linie);padding:8px 0"><div class="reihe" style="justify-content:space-between"><label class="h"><input type="checkbox" id="eo${u[0]}" data-eo="${u[0]}" ${E.ok[u[0]] ? 'checked' : ''}>${u[1]}</label><button data-ehol="${u[0]}">Datei ablegen</button><input type="file" multiple hidden data-ef="${u[0]}" aria-label="${u[1]} ablegen"></div>${E.dat.map((f, i) => f.f === u[0] ? `<div class="reihe dat"><button class="link" data-esieh="${i}">${esc(f.name)}</button><button class="link" style="color:var(--rot)" data-eweg="${i}">entfernen</button></div>` : '').join('')}</div>`).join('')}</div><div class="feld"><label for="eno">Notiz</label><input type="text" id="eno" value="${esc(E.notiz)}" placeholder="freiwillig"></div><div class="geht" style="margin-top:18px"><button class="haupt" data-espeich="">Speichern</button><span class="meld schlecht" id="em"></span></div>`;
  }
  function ekOeffne(id, ziel) { const e = einkauf(id); E = e ? { ...e, ok: { ...e.ok }, dat: e.dat.slice() } : { neu: true, id: 'EK-' + ('00' + (EK.length + 1)).slice(-3), ware: ziel === null ? 'neu' : ware(ziel === 'akte' ? reg(akte).sku : BEST[akt].z[ziel].sku), rnr: '', name: '', art: 'lieferant', datum: iso(heute), notiz: '', ok: { re: false, ve: false, nu: false }, dat: [] }; eZiel = ziel; E.fest = ziel !== null || REG.some(x => x.ek === E.id) || BEST.some(b => b.z.some(z => z.ek === E.id)); ekForm(); $('dlgE').showModal(); }
  function ekLies() { E.name = $('en').value.trim(); E.rnr = $('er').value.trim(); E.ware = $('ew').value; E.art = E.ware === 'neu' ? 'lieferant' : $('ea').value; E.datum = $('ed').value || iso(heute); E.notiz = $('eno').value.trim(); }
  function ekSpeichern() { ekLies(); if (!E.name) { $('em').textContent = 'Bitte den Lieferanten oder Verkäufer eintragen.'; return; } const neu = E.neu; delete E.neu; if (neu) EK.unshift(E); else Object.assign(einkauf(E.id), E); delete E.fest; if (eZiel === 'akte') { const x = reg(akte); x.ek = E.id; x.log.push([new Date(), 'Einkauf ' + E.id + ' nachgetragen']); } else if (eZiel !== null && !BEST[akt].erg) BEST[akt].z[eZiel].ek = E.id; $('dlgE').close(); detail(); einkaeufe(); register(); zeigAkte(); }

  function echt() {
    const n = $('pnr').value.trim().toUpperCase(), x = REG.find(r => r.nr === n || (r.nrl && r.nrl === n) || (r.teile || []).some(t => t.nr === n || (r.nrl && t.nrl === n))), ti = x && x.teile ? x.teile.findIndex(t => t.nr === n || t.nrl === n) : -1;
    $('perg').innerHTML = !n ? '' : x ? `<div class="karte" ${x.st === 'ok' ? '' : 'style="background:#5B4A2E"'}><h3>${x.st === 'ok' ? 'Das Zertifikat ist gültig' : 'Dieses Zertifikat wurde ersetzt'}</h3>${x.st === 'ok' ? '' : '<p style="margin-top:8px">Bitte verwenden Sie das neuere Zertifikat aus unserer letzten E-Mail.</p>'}<dl><dt>Nummer</dt><dd>${n}</dd><dt>Dokument</dt><dd>${n.startsWith('SOF') ? dokliste(x.sku)[0][0] : 'Löschungszertifikat'}</dd><dt>Produkt</dt><dd>${esc(prod(x.sku))}</dd><dt>Menge</dt><dd>${ti < 0 ? x.m : `1 (${ti + 1} von ${x.m})`}</dd><dt>Ausgestellt am</dt><dd>${dt(x.am)}</dd></dl></div>` : '<p style="margin-top:20px"><b>Diese Nummer kennen wir nicht.</b> Bitte prüfen Sie die Eingabe oder rufen Sie uns an.</p>';
  }
  const REITER = ['best', 'reg', 'ek', 'pruef', 'hilfe'];
  function reiter(t) { for (const x of REITER) { $(x).hidden = x !== t; $('t-' + x).setAttribute('aria-selected', x === t); } if (t === 'reg') { register(); zeigAkte(); } if (t === 'ek') einkaeufe(); if (t === 'pruef' && !$('pnr').value && REG[0]) { $('pnr').value = REG[0].nr; echt(); } }
  function stil(s) { STIL = s; document.querySelectorAll('[data-stil]').forEach(k => k.setAttribute('aria-pressed', k.dataset.stil === s)); }
  function erklaer(an) { document.body.classList.toggle('mit', an); $('erk').checked = an; try { localStorage.setItem('lz-erk', an ? '1' : '0'); } catch { } }
  const fang = f => { $('dn').textContent = 'Ansicht nicht möglich: ' + f.message; };

  document.addEventListener('click', e => {
    const k = e.target.closest('button,tr[data-akte]'); if (!k) return; const d = k.dataset, b = BEST[akt], hat = n => n in d;
    if (d.t) { if (d.t === 'reg') akte = null; reiter(d.t); } else if (d.stil) stil(d.stil); else if (d.f) { filter = d.f; liste(); } else if (d.b) { akt = +d.b; liste(); detail(); }
    else if (d.an) vorschau(+d.an, d.w).catch(fang); else if (d.dok) zeigDok(reg(d.dok), d.w).catch(fang); else if (d.dat) zeigDatei(einkauf(d.dat).dat[+d.n]).catch(fang);
    else if (d.pk) { const z = b.z[+d.pk]; z.roh = b.nr === 'PROBE-1007' ? ALTKEY : Array.from({ length: A[z.sku].kanal === 'Volume' ? 1 : z.m }, (_, n) => probeKey(z, n)).join('\n'); z.ges = ''; z.gesT = false; $('k' + d.pk).value = z.roh; $('vf' + d.pk).innerHTML = vorratFeld(z, +d.pk); stand(); }
    else if (d.pd) { b.z[+d.pd].datei = 'Microsoft_Office_LTSC_2024_VL_Serializer.pkg'; stand(); } else if (d.wie) { b.z[+d.wie].ek = ZULETZT[b.z[+d.wie].sku]; detail(); }
    else if (hat('ekneu')) ekOeffne('', d.ekneu === '' ? null : d.ekneu === 'akte' ? 'akte' : +d.ekneu); else if (d.ekauf) ekOeffne(d.ekauf, null); else if (hat('ezu')) $('dlgE').close(); else if (hat('espeich')) ekSpeichern();
    else if (d.ehol) document.querySelector(`[data-ef="${d.ehol}"]`).click(); else if (d.eweg) { ekLies(); E.dat.splice(+d.eweg, 1); ekForm(); } else if (d.esieh) zeigDatei(E.dat[+d.esieh]).catch(fang);
    else if (d.akte) { akte = d.akte; reiter('reg'); $('akte').scrollIntoView({ block: 'start' }); } else if (hat('frei')) { const r = reg(akte); r.keys.forEach(q => delete GESPERRT[q]); r.log.push([new Date(), 'Key wieder freigegeben']); zeigAkte(); } else if (k.id === 'ohne') { ohneEk = !ohneEk; register(); } else if (hat('zurueck')) { akte = null; zeigAkte(); }
    else if (hat('auge')) { const r = reg(akte); r.offen = !r.offen; if (r.offen) r.log.push([new Date(), 'Key und Passwort angezeigt']); zeigAkte(); } else if (d.noch) { const r = reg(akte); r.log.push([new Date(), d.noch === 'mail' ? 'Mail noch einmal gesendet (Probe)' : 'SMS noch einmal gesendet (Probe)']); zeigAkte(); }
    else if (hat('ers')) { const r = reg(akte); r.neu = r.neu ? null : { sku: r.sku, m: r.m, roh: '', datei: '', von: r.d.von ? iso(r.d.von) : iso(heute), jahre: r.d.bis ? Math.max(1, Math.round((r.d.bis - r.d.von) / 31557600000)) : 1, ek: r.ek, ges: '', gesT: false, einzel: !!r.teile, sperr: true }; zeigAkte(); } else if (hat('kep')) { const r = reg(akte); r.neu.roh = Array.from({ length: r.keys.length }, (_, n) => probeKey(r.neu, n)).join('\n'); $('ke').value = r.neu.roh; kePruef(); } else if (k.id === 'keg') ersetze().catch(f => { $('kem').textContent = f.message; });
    else if (k.id === 'los') liefern(); else if (k.id === 'dz') $('dlg').close(); else if (k.id === 'pgo') echt();
  });
  document.addEventListener('input', e => { const t = e.target, d = t.dataset, b = BEST[akt];
    if (d.k) { const z = b.z[+d.k], v = volKey(z); z.roh = t.value; if (volKey(z) !== v) { z.ges = ''; z.gesT = false; $('vf' + d.k).innerHTML = vorratFeld(z, +d.k); } }
    else if (d.g) { const z = b.z[+d.g]; z.ges = t.value.replace(/\D/g, ''); z.gesT = true; const [x, p] = vorratStand(z); $('gt' + d.g).textContent = x; $('gb' + d.g).style.width = p + '%'; $('gf' + d.g).hidden = !p; }
    else if (d.v) b.z[+d.v].von = t.value; else if (d.j) b.z[+d.j].jahre = +t.value; else if (d.be) b.z[+d.be].bereit = t.checked; else if (d.ei) b.z[+d.ei].einzel = !!t.value; else if (d.eks) { b.z[+d.eks].ek = t.value; return detail(); }
    else if (d.eo) { E.ok[d.eo] = t.checked; return; } else if (d.ef) { ekLies(); for (const f of t.files) E.dat.push({ f: d.ef, name: f.name, typ: f.type, blob: f, url: URL.createObjectURL(f) }); if (t.files.length) E.ok[d.ef] = true; return ekForm(); }
    else if (d.ad) b.z[+d.ad].datei = t.files[0] ? t.files[0].name : ''; else if (t.id === 'mob') b.mobil = t.value; else if (t.id === 'suche') return register(); else if (t.id === 'erk') return erklaer(t.checked); else if (t.id === 'ke') { reg(akte).neu.roh = t.value; return kePruef(); } else if (t.id === 'kes') { reg(akte).neu.sperr = t.checked; return; } else if (t.id === 'nach') { const x = reg(akte); x.ek = t.value; if (x.ek) x.log.push([new Date(), 'Einkauf ' + x.ek + ' nachgetragen']); return zeigAkte(); } else if (t.id === 'ew') { ekLies(); return ekForm(); } else if (t.id === 'an') { reg(akte).notiz = t.value; return; } else return;
    if (!b.erg) stand(); });
  $('pnr').addEventListener('keydown', e => { if (e.key === 'Enter') echt(); });

  function start(s) {
    const alt = (nr, t, l, k, mobil, sku, m, key, n) => { const b = { nr, am: vor(t), l, k: K[k], mobil }, z = { sku, m, roh: key, datei: '', von: '', jahre: 1, ek: 'EK-002', ges: '' }, d = daten(b, z, n, 'probe23456', vor(t - 1)), am = new Date(vor(t - 1).getTime() + 36e6); REG.push({ nr: n.z, nrl: n.l, b, am, sku, m, keys: d.keys, datei: '', ek: 'EK-002', d, pw: d.passwort, st: 'ok', notiz: '', log: [[am, 'Ausgeliefert'], [am, 'Mail „Lizenz geliefert“ an ' + b.k.ansprech]].concat(d.passwort ? [[am, 'SMS mit Passwort an ' + mobil]] : []) }); };
    alt('PROBE-0998', 9, 'de', 'hans', '+49 170 0000005', '33100', 5, ALTKEY, { z: 'SOF-H7RM-2KQD', l: 'LOE-T4VX-9PCB' }); alt('PROBE-0991', 21, 'el', 'papa', '+30 690 0000002', '33290', 15, '', { z: 'SOF-W3NC-8JFA', l: 'LOE-K6YD-5RGE' });
    if (s && BEST[s.akt]) akt = s.akt; let an = '1'; try { an = localStorage.getItem('lz-erk') ?? '1'; } catch { } erklaer(an === '1'); stil(s?.stil || 'C'); liste(); detail(); register(); einkaeufe(); reiter(s && REITER.includes(s.t) ? s.t : 'best');
  }
  window.claude?.hot?.snapshot(() => ({ akt, stil: STIL, t: REITER.find(x => !$(x).hidden) }));
  fetch('artikel.json').then(r => r.json()).then(j => { j.forEach(a => A[a.sku] = a); const h = window.claude?.hot; h?.ready ? h.ready(start) : start(h?.data); }).catch(f => { $('detail').textContent = 'Die Artikelliste konnte nicht geladen werden: ' + f.message; });
}
