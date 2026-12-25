/**
 * Softano Bestellautomatik: Zahlungserinnerung, Stornierung, Nachfrage zur Aktivierung.
 * Laeuft einmal am Tag (Trigger "taeglich"). Eigenes Projekt, getrennt von der Anfrage-Annahme.
 *
 * SCHALTER: Projekteinstellungen > Skripteigenschaften
 *   MODUS        aus | probe | live   (fehlt der Eintrag, ist die Automatik aus)
 *                probe = alle Mails gehen nur an INTERN, an den Bestellungen aendert sich nichts
 *   ECWID_TOKEN  Zugangsschluessel des Shops (traegt Stergios selbst ein)
 *   BANK_NAME, BANK_IBAN, BANK_BIC   ohne diese Angaben geht im Modus live keine Erinnerung raus
 *   INTERN       Empfaenger fuer Probe-Mails und Hinweise, leer = Google-Konto dieses Skripts
 *   QR_DIENST    Adresse des GiroCode-Dienstes, leer = Mail ohne QR-Code
 *
 * VON HAND EINGREIFEN: private Notiz an der Bestellung im Ecwid-Backend
 *   Frist: 20.01.2027     verlaengert die Zahlungsfrist bis zu diesem Tag
 *   Automatik aus         die Automatik laesst diese Bestellung in Ruhe
 */
var SHOP_ID = '123703327';
var ANTWORT = 'support@softano.eu';
var NAME = 'Softano.eu';
var TAGE_ERINNERUNG = 5;                 // Tage nach der Bestellung
var TAGE_FRIST = 14;                     // Zahlungsziel laut Mail
var MIN_NACH_ERINNERUNG = 7;             // so viele Tage bleiben nach der Erinnerung mindestens
var PUFFER_WERKTAGE = 3;                 // Bankweg: erst danach wird storniert
var TAGE_NACHFRAGE = 7;                  // nach "Lizenz geliefert"
var STATUS_GELIEFERT = 'CUSTOM_FULFILLMENT_STATUS_2';
var UEBERWEISUNG = /(berweisung|bank\s*transfer|έμβασμα)/i;
var ZONE = 'Europe/Athens';
var BLATT = 'Bestellautomatik';
var KOPF = ['Zeit', 'Bestellung', 'Aktion', 'Modus', 'Ergebnis', 'Frist', 'Empfaenger'];
var LINK = {
  konto: { de: 'https://softano.eu/de/products/account', en: 'https://softano.eu/products/account', el: 'https://softano.eu/el/products/account' },
  shop: { de: 'https://softano.eu/de', en: 'https://softano.eu', el: 'https://softano.eu/el' }
};
var MONATE = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

/* ---------- Tageslauf ---------- */

function taeglich() {
  var modus = eigenschaft('MODUS').toLowerCase();
  if (modus !== 'probe' && modus !== 'live') { console.log('Automatik ist aus.'); return; }
  var sperre = LockService.getScriptLock();
  if (!sperre.tryLock(1000)) { console.log('Laeuft schon.'); return; }
  var fehler = [];
  try {
    var heute = tag(new Date());
    var offen = bestellungen('paymentStatus=AWAITING_PAYMENT');
    var fertig = bestellungen('paymentStatus=PAID&fulfillmentStatus=' + STATUS_GELIEFERT);
    var log = logLesen();
    offen.forEach(function (b) { sicher(b, fehler, function () { zahlungPruefen(b, heute, modus, log); }); });
    fertig.forEach(function (b) { sicher(b, fehler, function () { nachfragePruefen(b, heute, modus, log); }); });
  } catch (e) {
    fehler.push('Tageslauf: ' + e);
  } finally {
    sperre.releaseLock();
  }
  if (fehler.length) {
    MailApp.sendEmail(intern(), 'Softano Bestellautomatik: bitte ansehen', fehler.join('\n\n'), { name: NAME });
  }
}

function sicher(b, fehler, f) {
  try { f(); } catch (e) { fehler.push('Bestellung ' + b.id + ': ' + e); }
}

/* ---------- Zahlung ---------- */

function zahlungPruefen(b, heute, modus, log) {
  if (!UEBERWEISUNG.test(b.paymentMethod || '') || b.paymentModule || !(b.total > 0)) { return; }
  if (/automatik\s+aus/i.test(b.privateAdminNotes || '')) { return; }
  var bestellt = tag(bestellDatum(b));
  var eigene = fristAusNotiz(b.privateAdminNotes);
  var erinnert = eintrag(log, b.id, 'Erinnerung', modus);

  if (!erinnert) {
    if (heute < plus(bestellt, TAGE_ERINNERUNG)) { return; }
    var frist = eigene || spaeter(plus(bestellt, TAGE_FRIST), plus(heute, MIN_NACH_ERINNERUNG));
    if (eigene && heute > eigene) { frist = plus(heute, MIN_NACH_ERINNERUNG); }
    if (modus === 'live' && !(eigenschaft('BANK_NAME') && eigenschaft('BANK_IBAN') && eigenschaft('BANK_BIC'))) {
      throw new Error('Erinnerung nicht verschickt, die Bankdaten fehlen (BANK_NAME, BANK_IBAN, BANK_BIC).');
    }
    kundenmail('Erinnerung', 'erinnerung', b, frist, modus, log);
    return;
  }

  var ende = spaeter(eigene || erinnert.frist, plus(erinnert.zeit, MIN_NACH_ERINNERUNG));
  if (eigene) { ende = eigene; }
  if (heute <= ende) { return; }
  var stornoAb = werktagePlus(ende, PUFFER_WERKTAGE);

  if (!eintrag(log, b.id, 'Hinweis ' + iso(ende), modus)) {
    var id = b.id;
    MailApp.sendEmail(intern(), 'Bitte Konto pruefen: Bestellung ' + id + ' wird am ' + datum(stornoAb, 'de') + ' storniert',
      'Fuer die Bestellung ' + id + ' (' + geld(b.total, 'de') + ', ' + (kunde(b) || b.email) + ') ist bis zum ' + datum(ende, 'de') + ' keine Zahlung eingetragen.\n\n' +
      'Ist das Geld da? Dann bitte die Bestellung in Ecwid auf "Bezahlt" setzen.\n' +
      'Mehr Zeit geben? Dann in die private Notiz der Bestellung schreiben: Frist: ' + datum(plus(heute, 7), 'de') + '\n' +
      'Gar nichts automatisch? Dann in die private Notiz schreiben: Automatik aus\n\n' +
      'Sonst storniert die Automatik am ' + datum(stornoAb, 'de') + ' und schreibt dem Kunden.', { name: NAME });
    schreiben(log, b.id, 'Hinweis ' + iso(ende), modus, 'gesendet', ende, intern());
    return;
  }
  if (heute < stornoAb || eintrag(log, b.id, 'Stornierung', modus)) { return; }

  // Unmittelbar vorher noch einmal frisch nachsehen
  var frisch = ecwid('get', '/orders/' + encodeURIComponent(b.id));
  if (frisch.paymentStatus !== 'AWAITING_PAYMENT' || (frisch.privateAdminNotes || '') !== (b.privateAdminNotes || '')) { return; }
  if (modus === 'live') {
    var r = ecwid('put', '/orders/' + encodeURIComponent(b.id), {
      paymentStatus: 'CANCELLED', fulfillmentStatus: 'WILL_NOT_DELIVER', disableAllCustomerNotifications: true,
      privateAdminNotes: ((frisch.privateAdminNotes || '') + '\n' + datum(heute, 'de') + ' automatisch storniert, keine Zahlung bis ' + datum(ende, 'de')).trim()
    });
    if (r.updateCount !== 1 || ecwid('get', '/orders/' + encodeURIComponent(b.id)).paymentStatus !== 'CANCELLED') {
      throw new Error('Stornierung hat nicht geklappt, der Kunde wurde nicht benachrichtigt.');
    }
  }
  kundenmail('Stornierung', 'storno', b, ende, modus, log);
}

/* ---------- Nachfrage eine Woche nach der Lieferung ---------- */

function nachfragePruefen(b, heute, modus, log) {
  if (/automatik\s+aus/i.test(b.privateAdminNotes || '') || eintrag(log, b.id, 'Nachfrage', modus)) { return; }
  var da = eintrag(log, b.id, 'Geliefert', modus);
  if (!da) { schreiben(log, b.id, 'Geliefert', modus, 'gesehen', null, ''); return; }
  if (heute < plus(da.zeit, TAGE_NACHFRAGE)) { return; }
  kundenmail('Nachfrage', 'nachfrage', b, null, modus, log);
}

/* ---------- Mail ---------- */

function kundenmail(aktion, vorlage, b, frist, modus, log) {
  var lg = MAILS[vorlage][b.lang] ? b.lang : 'en';
  var an = modus === 'live' ? b.email : intern();
  if (!an) { throw new Error('keine E-Mail-Adresse'); }
  var m = mailBauen(vorlage, lg, b, frist);
  // Erst eintragen, dann senden: Bricht etwas ab, geht die Mail nie doppelt raus.
  var zeile = schreiben(log, b.id, aktion, modus, 'begonnen', frist, an);
  MailApp.sendEmail({ to: an, subject: (modus === 'live' ? '' : '[PROBE] ') + m.betreff, body: m.text, htmlBody: m.html, name: NAME, replyTo: ANTWORT });
  ergebnis(zeile, 'gesendet');
}

function mailBauen(vorlage, lg, b, frist) {
  var v = MAILS[vorlage][lg], qr = eigenschaft('QR_DIENST');
  var w = {
    nr: b.id, anrede: anrede(b, lg), betrag: geld(b.total, lg), datum: datum(tag(bestellDatum(b)), lg), frist: frist ? datum(frist, lg) : '',
    bank_name: eigenschaft('BANK_NAME') || '[Bankdaten fehlen]', bank_iban: eigenschaft('BANK_IBAN') || '[IBAN fehlt]', bank_bic: eigenschaft('BANK_BIC') || '[BIC fehlt]',
    konto: LINK.konto[lg], shop: LINK.shop[lg],
    qr: qr ? qr + '?b=' + encodeURIComponent(Number(b.total).toFixed(2)) + '&n=' + encodeURIComponent(b.id) : ''
  };
  var html = qr ? v.html.replace(/<!--\/?QR-->/g, '') : v.html.replace(/<!--QR-->[\s\S]*?<!--\/QR-->/g, '');
  html = html.replace(/\{\{(\w+)\}\}/g, function (x, k) { return schutz(w[k]); });
  var betreff = v.betreff.replace(/\{\{(\w+)\}\}/g, function (x, k) { return w[k]; });
  if (/\{\{|undefined|null</.test(html)) { throw new Error('Platzhalter in der Mail nicht ersetzt.'); }
  return { betreff: betreff, html: html, text: alsText(html) };
}

function alsText(h) {
  return h.replace(/<head[\s\S]*?<\/head>/i, '').replace(/<br\s*\/?>/gi, '\n').replace(/<\/(tr|div|p|table)>/gi, '\n').replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&#10003;/g, '✓').replace(/&middot;/g, '·').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&')
    .replace(/[ \t]+/g, ' ').replace(/ ?\n ?/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
}

function schutz(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function kunde(b) { return ((b.billingPerson && b.billingPerson.name) || (b.shippingPerson && b.shippingPerson.name) || '').trim(); }

function anrede(b, lg) {
  var n = kunde(b);
  if (lg === 'el') { return 'Αξιότιμε πελάτη,'; }
  if (lg === 'de') { return 'Guten Tag' + (n ? ' ' + n : '') + ','; }
  return (n ? 'Dear ' + n : 'Hello') + ',';
}

function geld(n, lg) {
  var t = Number(n).toFixed(2).split('.'), en = lg === 'en';
  var g = t[0].replace(/\B(?=(\d{3})+$)/g, en ? ',' : '.');
  return en ? '€' + g + '.' + t[1] : g + ',' + t[1] + ' €';
}

/* ---------- Datum: alles als Tag um 12 Uhr UTC, damit Zeitumstellung nicht stoert ---------- */

function tag(d) { var p = Utilities.formatDate(d, ZONE, 'yyyy-MM-dd').split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2], 12)); }
function plus(d, n) { return new Date(tag(d).getTime() + n * 86400000); }
function spaeter(a, b) { return a > b ? a : b; }
function werktagePlus(d, n) { while (n > 0) { d = plus(d, 1); if (d.getUTCDay() % 6) { n--; } } return d; }
function iso(d) { return d.toISOString().slice(0, 10); }
function datum(d, lg) {
  var p = iso(d).split('-');
  return lg === 'en' ? (+p[2]) + ' ' + MONATE[p[1] - 1] + ' ' + p[0] : p[2] + '.' + p[1] + '.' + p[0];
}
function bestellDatum(b) { return b.createTimestamp ? new Date(b.createTimestamp * 1000) : new Date(String(b.createDate).replace(' ', 'T').replace(' +0000', 'Z')); }
function fristAusNotiz(s) {
  var m = /frist:\s*(\d{1,2})\.(\d{1,2})\.(\d{4})/i.exec(s || '');
  return m ? new Date(Date.UTC(+m[3], m[2] - 1, +m[1], 12)) : null;
}

/* ---------- Ecwid ---------- */

function ecwid(methode, pfad, inhalt) {
  var t = eigenschaft('ECWID_TOKEN');
  if (!t) { throw new Error('ECWID_TOKEN fehlt in den Skripteigenschaften.'); }
  var o = { method: methode, headers: { Authorization: 'Bearer ' + t }, muteHttpExceptions: true };
  if (inhalt) { o.contentType = 'application/json'; o.payload = JSON.stringify(inhalt); }
  var r = UrlFetchApp.fetch('https://app.ecwid.com/api/v3/' + SHOP_ID + pfad, o), c = r.getResponseCode();
  if (c !== 200) { throw new Error('Ecwid antwortet mit ' + c + ' (' + methode + ' ' + pfad.split('?')[0] + ')'); }
  return JSON.parse(r.getContentText());
}

function bestellungen(filter) {
  var alle = [], ab = 0, r;
  do {
    r = ecwid('get', '/orders?limit=100&offset=' + ab + '&' + filter);
    alle = alle.concat(r.items); ab += r.count;
  } while (r.count && ab < r.total);
  return alle;
}

/* ---------- Protokoll (Google-Tabelle) ---------- */

function eigenschaft(n) { return (PropertiesService.getScriptProperties().getProperty(n) || '').trim(); }

function intern() { return eigenschaft('INTERN') || Session.getEffectiveUser().getEmail(); }

function blatt() {
  var p = PropertiesService.getScriptProperties(), id = p.getProperty('TABELLE'), t;
  if (id) { t = SpreadsheetApp.openById(id); } else {
    t = SpreadsheetApp.create('Softano Bestellautomatik'); p.setProperty('TABELLE', t.getId());
  }
  var b = t.getSheetByName(BLATT);
  if (!b) { b = t.insertSheet(BLATT); b.appendRow(KOPF); b.setFrozenRows(1); }
  return b;
}

function logLesen() {
  var b = blatt(), n = b.getLastRow();
  return n < 2 ? [] : b.getRange(2, 1, n - 1, KOPF.length).getValues().map(function (z) {
    return { zeit: new Date(z[0]), nr: String(z[1]), aktion: String(z[2]), modus: String(z[3]), ergebnis: String(z[4]), frist: z[5] ? new Date(z[5]) : null };
  });
}

function eintrag(log, nr, aktion, modus) {
  for (var i = 0; i < log.length; i++) {
    var e = log[i];
    if (e.nr === String(nr) && e.aktion === aktion && e.modus === modus) {
      if (e.ergebnis === 'begonnen') { throw new Error(aktion + ' wurde begonnen, aber nicht abgeschlossen. Bitte im Postausgang nachsehen und in der Tabelle "gesendet" eintragen.'); }
      return e;
    }
  }
  return null;
}

function schreiben(log, nr, aktion, modus, erg, frist, an) {
  var b = blatt(), jetzt = new Date();
  b.appendRow([jetzt, "'" + nr, aktion, modus, erg, frist || '', an]);
  SpreadsheetApp.flush();
  log.push({ zeit: jetzt, nr: String(nr), aktion: aktion, modus: modus, ergebnis: 'gesendet', frist: frist });
  return b.getLastRow();
}

function ergebnis(zeile, text) { blatt().getRange(zeile, 5).setValue(text); SpreadsheetApp.flush(); }

/* ---------- Einrichten und Ansehen ---------- */

/** Einmal ausfuehren: legt Tabelle und Tagestrigger (9 bis 10 Uhr) an. Der Modus bleibt aus. */
function einrichten() {
  blatt();
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'taeglich') { ScriptApp.deleteTrigger(t); } });
  ScriptApp.newTrigger('taeglich').timeBased().everyDays(1).atHour(9).inTimezone(ZONE).create();
  console.log('Eingerichtet. Modus: ' + (eigenschaft('MODUS') || 'aus') + ' | Tabelle: ' + eigenschaft('TABELLE'));
}

/** Schickt alle neun Mails mit Beispieldaten an die interne Adresse. Braucht keinen Zugang zum Shop. */
function musterSenden() {
  var h = tag(new Date());
  ['erinnerung', 'storno', 'nachfrage'].forEach(function (v) {
    ['de', 'en', 'el'].forEach(function (lg) {
      var m = mailBauen(v, lg, { id: 'MUSTER1', total: 1234.5, createTimestamp: plus(h, -5).getTime() / 1000, billingPerson: { name: 'Thomas Weber' } }, plus(h, 9));
      MailApp.sendEmail({ to: intern(), subject: '[MUSTER] ' + m.betreff, body: m.text, htmlBody: m.html, name: NAME, replyTo: ANTWORT });
    });
  });
}
