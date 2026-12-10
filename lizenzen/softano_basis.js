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

    /* ---------------------------------------------------- schmal */
    '@media (max-width:720px){',
    '  .sx .sx-titel{font-size:23px;}',
    '  .sx .sx-karte{padding:15px 14px 17px;}',
    '}'
  ].join('\n');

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

  global.SofBasis = { stilSetzen: stilSetzen, el: el, geld: geld, marke: MARKE, stil: STIL };
})(typeof window !== 'undefined' ? window : this);
