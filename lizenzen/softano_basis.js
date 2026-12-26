/* Softano - gemeinsame Gestaltungsgrundlage fuer die Werkzeuge
 *
 * Wofuer das gut ist
 * ------------------
 * Der Lizenzrechner und der Hardware-Konfigurator sind zwei Seiten, die
 * dasselbe tun: etwas konfigurieren, einen Preis zeigen, zur Anfrage
 * fuehren. Haetten beide eigene Stile, wuerde der Shop an zwei Stellen
 * verschieden aussehen und ich muesste jede Korrektur doppelt machen.
 * Deshalb liegen Farben, Abstaende, Felder, Karten und Knoepfe hier.
 *
 * Die Werte stammen nicht aus dem Gefuehl, sondern aus dem Shop selbst:
 * Tuerkis #23B8A6, Dunkelblau #1E3A8A, Roboto, Radien 10-14 px und der
 * Schatten 0 1px 8px rgba(30,58,138,.05) sind dieselben, die auf den
 * Produktseiten stehen.
 *
 * Alles ist unter .sx eingesperrt, damit nichts in den uebrigen Shop
 * ausblutet. Wer es benutzt, setzt .sx auf seinen aeussersten Kasten.
 */
(function (global) {
  "use strict";

  var MARKE = "sof-basis-stil";

  /* ---- Schatten: drei Stufen, und nur drei ------------------------
     Schatten ordnet nur, wenn er ungleich ist. Traegt alles denselben,
     fuehrt er das Auge nirgendwohin.

       flach            Seitenstruktur: Baender, Trennflaechen,
                        Hintergruende. Gar kein Schatten.
       --schatten       Inhaltskarten. Die Grundstufe, die fast alles
                        traegt.
       --schatten-hoch  Genau EIN Element je Bildschirm: das, was der
                        Kunde anfassen soll. Zwei gehobene Elemente
                        nebeneinander heben sich gegenseitig auf.

     Nicht mitgezaehlt werden Dinge, die ueber der Seite schweben statt
     auf ihr zu liegen: Dialoge und die feste Leiste am unteren Rand.
     Die duerfen staerker sein, ohne die Regel zu brechen.

     Wer eine neue Seite baut, haelt sich daran - sonst zerfaellt die
     Ordnung wieder in Geschmacksfragen. */

  var STIL = [
    /* ---------------------------------------------------- Grundwerte */
    '.sx{',
    '  --tuerkis:#23B8A6; --tuerkis-dunkel:#0F7D70; --tuerkis-hell:#E8F6F9;',
    '  --blau:#1E3A8A; --blau-tief:#1E2B3D; --bernstein:#F59E0B;',
    '  --grau:#64748B; --grau-hell:#8494A6; --linie:#E0ECF1; --flaeche:#F6F8FB;',
    '  --weiss:#fff; --radius:14px; --radius-klein:10px;',
    '  --schatten:0 1px 8px rgba(30,58,138,.05);',
    '  --schatten-hoch:0 4px 18px rgba(30,58,138,.10);',
    '  --ring:0 0 0 3px rgba(35,184,166,.18);',
    '  font-family:Roboto,system-ui,-apple-system,"Segoe UI",sans-serif;',
    '  color:var(--blau-tief); font-size:15px; line-height:1.55;',
    '  -webkit-font-smoothing:antialiased;',
    '}',
    '.sx *,.sx *::before,.sx *::after{box-sizing:border-box;}',

    /* ---------------------------------------------------- Textstufen */
    '.sx .sx-auge{display:block;font-size:11px;font-weight:600;letter-spacing:.09em;',
    '  text-transform:uppercase;color:var(--grau);margin-bottom:6px;}',
    '.sx .sx-titel{font-size:27px;line-height:1.2;font-weight:700;margin:0 0 6px;',
    '  letter-spacing:-.015em;text-wrap:balance;}',
    '.sx .sx-unter{margin:0;color:var(--grau);font-size:15px;max-width:62ch;}',
    '.sx .sx-zahl{font-variant-numeric:tabular-nums;font-feature-settings:"tnum" 1;}',

    /* ---------------------------------------------------- Karte */
    '.sx .sx-karte{background:var(--weiss);border:1px solid var(--linie);',
    '  border-radius:var(--radius);box-shadow:var(--schatten);padding:18px 18px 20px;}',
    '.sx .sx-karte+.sx-karte{margin-top:14px;}',
    '.sx .sx-kopf{display:flex;align-items:baseline;justify-content:space-between;',
    '  gap:12px;margin-bottom:14px;}',
    '.sx .sx-kopf h3{margin:0;font-size:16px;font-weight:600;letter-spacing:-.01em;}',
    '.sx .sx-kopf p{margin:2px 0 0;font-size:13px;color:var(--grau);}',

    /* ---------------------------------------------------- Felder */
    '.sx .sx-felder{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));}',
    '.sx .sx-feld{display:flex;flex-direction:column;gap:5px;min-width:0;}',
    '.sx .sx-felder{align-items:end;}',
    '.sx .sx-feld>label{font-size:12px;font-weight:500;color:var(--grau);line-height:1.3;}',
    '.sx input[type=number],.sx input[type=text],.sx input[type=email],.sx select,.sx textarea{',
    '  width:100%;min-width:0;font:inherit;font-size:15px;color:inherit;background:var(--weiss);',
    '  border:1px solid var(--linie);border-radius:var(--radius-klein);padding:9px 11px;',
    '  transition:border-color .15s,box-shadow .15s;}',
    /* Der Pfeil muss in EINER Zeile stehen: ein Umbruch in url() macht die */
    /* ganze Regel ungueltig, und das Feld haette dann gar keinen Pfeil mehr. */
    '.sx select{appearance:none;-webkit-appearance:none;background-repeat:no-repeat;background-position:right 11px center;padding-right:30px;background-image:url("data:image/svg+xml;charset=utf8,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'12\' height=\'8\'%3E%3Cpath d=\'M1 1l5 5 5-5\' stroke=\'%2364748B\' stroke-width=\'1.6\' fill=\'none\' stroke-linecap=\'round\'/%3E%3C/svg%3E");}',
    '.sx input:focus,.sx select:focus,.sx textarea:focus{outline:none;',
    '  border-color:var(--tuerkis);box-shadow:var(--ring);}',

    /* ---------------------------------------------------- Schalter */
    '.sx .sx-schalter{display:flex;align-items:center;gap:10px;cursor:pointer;',
    '  font-size:14px;user-select:none;}',
    '.sx .sx-schalter input{position:absolute;opacity:0;pointer-events:none;}',
    '.sx .sx-schalter i{flex:0 0 auto;width:38px;height:22px;border-radius:11px;',
    '  background:#D7E2EC;position:relative;transition:background .18s;}',
    '.sx .sx-schalter i::after{content:"";position:absolute;top:3px;left:3px;width:16px;height:16px;',
    '  border-radius:50%;background:var(--weiss);box-shadow:0 1px 3px rgba(30,58,138,.25);',
    '  transition:transform .18s;}',
    '.sx .sx-schalter input:checked+i{background:var(--tuerkis);}',
    '.sx .sx-schalter input:checked+i::after{transform:translateX(16px);}',
    '.sx .sx-schalter input:focus-visible+i{box-shadow:var(--ring);}',

    /* ---------------------------------------------------- Knoepfe */
    '.sx .sx-knopf{display:inline-flex;align-items:center;justify-content:center;gap:7px;',
    '  font:inherit;font-size:15px;font-weight:600;line-height:1;cursor:pointer;',
    '  padding:12px 18px;border-radius:var(--radius-klein);border:1px solid transparent;',
    '  background:var(--tuerkis);color:var(--weiss);transition:background .15s,box-shadow .15s;}',
    '.sx .sx-knopf:hover{background:var(--tuerkis-dunkel);}',
    '.sx .sx-knopf:focus-visible{outline:none;box-shadow:var(--ring);}',
    '.sx .sx-knopf[disabled]{opacity:.55;cursor:default;}',
    '.sx .sx-knopf--breit{width:100%;}',
    '.sx .sx-knopf--leise{background:var(--weiss);color:var(--blau);border-color:var(--linie);',
    '  font-weight:500;font-size:14px;padding:10px 14px;}',
    '.sx .sx-knopf--leise:hover{background:var(--flaeche);border-color:var(--tuerkis);}',

    /* ---------------------------------------------------- Pillen */
    '.sx .sx-pille{display:inline-flex;align-items:center;gap:5px;font-size:12px;font-weight:500;',
    '  padding:5px 11px;border-radius:999px;background:var(--weiss);color:var(--grau);',
    '  border:1px solid var(--linie);}',
    '.sx .sx-pille--an{background:var(--tuerkis);border-color:var(--tuerkis);color:var(--weiss);',
    '  font-weight:600;}',
    '.sx .sx-pille--spar{background:var(--tuerkis-hell);border-color:transparent;',
    '  color:var(--tuerkis-dunkel);font-weight:600;}',

    /* ---------------------------------------------------- Segmentwahl */
    '.sx .sx-segment{display:inline-flex;padding:3px;gap:3px;background:var(--flaeche);',
    '  border:1px solid var(--linie);border-radius:var(--radius-klein);}',
    '.sx .sx-segment button{font:inherit;font-size:13px;font-weight:500;cursor:pointer;',
    '  padding:7px 13px;border:0;border-radius:7px;background:transparent;color:var(--grau);',
    '  transition:background .15s,color .15s;}',
    '.sx .sx-segment button.on{background:var(--weiss);color:var(--blau-tief);font-weight:600;',
    '  box-shadow:0 1px 3px rgba(30,58,138,.12);}',
    '.sx .sx-segment button:focus-visible{outline:none;box-shadow:var(--ring);}',

    /* ---------------------------------------------------- Hinweiszeile */
    '.sx .sx-notiz{font-size:12.5px;color:var(--grau);margin:0;}',
    '.sx .sx-warnung{display:flex;gap:9px;align-items:flex-start;font-size:13px;',
    '  background:#FFF8EC;border:1px solid rgba(245,158,11,.35);border-radius:var(--radius-klein);',
    '  padding:11px 13px;color:#7A5212;}',

    /* ---------------------------------------------------- Verweise */
    '.sx a.sx-verweis{color:var(--blau);text-decoration:none;border-bottom:1px solid transparent;}',
    '.sx a.sx-verweis:hover{border-bottom-color:currentColor;}',

    /* ---------------------------------------------------- Dialog */
    '.sx-dialog{border:0;padding:0;border-radius:var(--radius,14px);max-width:460px;width:calc(100% - 32px);',
    '  box-shadow:0 18px 50px rgba(30,58,138,.22);}',
    '.sx-dialog::backdrop{background:rgba(30,43,61,.45);}',


    /* ------------------------------------------------- Seitenkopf
       Dieselbe Gestaltung wie die Baender der uebrigen Infoseiten
       (tuerkise Kleinzeile, blaue Ueberschrift, Unterzeile), aber
       flach: auf Werkzeugseiten muss das Werkzeug sichtbar bleiben.
       Das Netzmotiv ist als Vektor gezeichnet, nicht als Bilddatei -
       so haengt die Seite an keiner fremden Adresse. */
    '.sx-seite{padding-top:34px;}',
    /* flach: der Kopf ist Struktur, keine Inhaltskarte */
    '.sx-seitenkopf{display:grid;grid-template-columns:260px 1fr;overflow:hidden;',
    '  border-radius:var(--radius);margin-bottom:28px;background:var(--flaeche);}',
    '.sx-seitenkopf-bild{position:relative;min-height:158px;background:var(--blau-tief);}',
    '.sx-seitenkopf-bild svg{position:absolute;inset:0;width:100%;height:100%;}',
    '.sx-seitenkopf-text{padding:26px 30px;display:flex;flex-direction:column;',
    '  justify-content:center;gap:5px;min-width:0;}',
    '.sx-seitenkopf-klein{font-size:11.5px;font-weight:700;letter-spacing:.09em;',
    '  text-transform:uppercase;color:var(--tuerkis-dunkel);}',
    '.sx-seitenkopf-gross{margin:0;font-size:27px;line-height:1.2;font-weight:700;',
    '  color:var(--blau);letter-spacing:-.01em;}',
    '.sx-seitenkopf-unter{margin:0;font-size:14px;line-height:1.55;color:var(--grau);',
    '  max-width:62ch;}',

    /* ---------------------------------------------------- schmal */
    '@media (max-width:720px){',
    '  .sx .sx-titel{font-size:23px;}',
    '  .sx .sx-seite{padding-top:22px;}',
    '  .sx .sx-seitenkopf{grid-template-columns:1fr;}',
    '  .sx .sx-seitenkopf-bild{min-height:72px;}',
    '  .sx .sx-seitenkopf-text{padding:20px 18px;}',
    '  .sx .sx-seitenkopf-gross{font-size:22px;}',
    '  .sx .sx-karte{padding:15px 14px 17px;}',
    '}'
  ].join('\n');

  /* ---- Seitenbreite aller Infoseiten (Stergios, 26.12.2026) --------
     Jede Infoseite endet links und rechts genau dort, wo oben das Menue
     endet. Die Raender sind am Shop-Kopf (.ins-header__wrap) gemessen:
     16 / 24 / 32 / 40 / 48 px. Aussen um den Seiteninhalt gehoert deshalb
     <div class="sx-breite">, keine eigene max-width.
     Eigenes Stilelement: Es greift auch, wenn eine aeltere Fassung dieser
     Datei ihren Stil schon gesetzt hat. */
  var BREITE = '.sx .sx-breite{width:100%;max-width:none;margin:0;padding:22px 16px 40px;}' +
    '@media (min-width:640px){.sx .sx-breite{padding-left:24px;padding-right:24px;}}' +
    '@media (min-width:768px){.sx .sx-breite{padding:30px 32px 56px;}}' +
    '@media (min-width:1024px){.sx .sx-breite{padding-left:40px;padding-right:40px;}}' +
    '@media (min-width:1280px){.sx .sx-breite{padding-left:48px;padding-right:48px;}}';
  function breiteSetzen(doc) {
    doc = doc || document;
    if (doc.getElementById('sof-breite-stil')) return;
    var b = doc.createElement('style'); b.id = 'sof-breite-stil'; b.textContent = BREITE; doc.head.appendChild(b);
  }

  function stilSetzen(dok) {
    dok = dok || document;
    if (dok.getElementById(MARKE)) return;          /* nur einmal je Seite */
    var s = dok.createElement('style');
    s.id = MARKE;
    s.textContent = STIL;
    (dok.head || dok.documentElement).appendChild(s);
  }

  /* Kleine Helfer, damit beide Werkzeuge gleich bauen statt gleich aussehen
     zu wollen. el("div", {class:"x"}, kind, kind) */
  function el(was, eigen, kinder) {
    var k = document.createElement(was);
    if (eigen) Object.keys(eigen).forEach(function (n) {
      if (n === 'text') k.textContent = eigen[n];
      else if (n === 'html') k.innerHTML = eigen[n];
      else if (eigen[n] != null) k.setAttribute(n, eigen[n]);
    });
    [].slice.call(arguments, 2).forEach(function (c) {
      if (c == null) return;
      k.appendChild(typeof c === 'string' ? document.createTextNode(c) : c);
    });
    return k;
  }

  /* Geld immer gleich: deutsche Trennzeichen, englisch ohne, Euro dahinter */
  function geld(betrag, sprache) {
    if (betrag == null || isNaN(betrag)) return '—';
    return new Intl.NumberFormat(sprache === 'en' ? 'en-US' : 'de-DE',
      { style: 'currency', currency: 'EUR' }).format(betrag);
  }


  /* Der Seitenkopf, den jede Infoseite bekommt. Drei Zeilen, wie auf den
     uebrigen Seiten des Shops: Seitenname klein und tuerkis, darunter die
     Ueberschrift, darunter ein Satz. Gibt Markup zurueck, damit die Seiten
     es dort einsetzen koennen, wo sie es brauchen.
     seitenkopf({klein:"Lizenzberater", gross:"Server-Lizenzrechner",
                 unter:"..."})  */
  var NETZ =
    '<svg viewBox="0 0 260 160" preserveAspectRatio="xMidYMid slice" aria-hidden="true">' +
      '<g stroke="#23B8A6" stroke-width="1" fill="none" opacity=".45">' +
        '<path d="M18 128 L62 96 L54 44 L104 28 L148 58 L132 112 L186 132 L232 92"/>' +
        '<path d="M62 96 L104 28"/><path d="M62 96 L132 112"/>' +
        '<path d="M148 58 L232 92"/><path d="M54 44 L18 128"/>' +
        '<path d="M186 132 L148 58"/><path d="M104 28 L232 92"/>' +
      '</g>' +
      '<g fill="#23B8A6">' +
        '<circle cx="18" cy="128" r="3.5"/><circle cx="62" cy="96" r="4.5"/>' +
        '<circle cx="54" cy="44" r="3"/><circle cx="104" cy="28" r="4"/>' +
        '<circle cx="148" cy="58" r="5"/><circle cx="132" cy="112" r="3.5"/>' +
        '<circle cx="186" cy="132" r="4"/><circle cx="232" cy="92" r="3"/>' +
      '</g>' +
      '<g fill="#fff" opacity=".9">' +
        '<circle cx="148" cy="58" r="2"/><circle cx="62" cy="96" r="1.8"/>' +
      '</g>' +
    '</svg>';

  function sicher(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /* Statt fester Texte koennen auch Uebersetzungsmarken uebergeben werden
     (kleinKey/grossKey/unterKey). Dann bleibt der Kopf leer und die Seite
     fuellt ihn beim Sprachwechsel selbst - so wie ihre uebrigen Texte. */
  function seitenkopf(o) {
    o = o || {};
    var marke = function (k) { return k ? ' data-i18n="' + sicher(k) + '"' : ''; };
    var hat = function (f, k) { return o[f] != null || o[k] != null; };
    return '<header class="sx-seitenkopf">' +
      '<div class="sx-seitenkopf-bild">' + NETZ + '</div>' +
      '<div class="sx-seitenkopf-text">' +
        (hat('klein', 'kleinKey')
          ? '<span class="sx-seitenkopf-klein"' + marke(o.kleinKey) + '>' + sicher(o.klein) + '</span>' : '') +
        '<h1 class="sx-seitenkopf-gross"' + marke(o.grossKey) + '>' + sicher(o.gross) + '</h1>' +
        (hat('unter', 'unterKey')
          ? '<p class="sx-seitenkopf-unter"' + marke(o.unterKey) + '>' + sicher(o.unter) + '</p>' : '') +
      '</div></header>';
  }

  global.SofBasis = { stilSetzen: stilSetzen, el: el, geld: geld, marke: MARKE,
                      stil: STIL, seitenkopf: seitenkopf,
                      breiteSetzen: breiteSetzen };
})(typeof window !== 'undefined' ? window : this);
