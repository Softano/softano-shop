/* Softano - Lizenz-Rechner (Seite /license/calculator)
 *
 * Warum es diese Datei gibt
 * -------------------------
 * Die Seite rechnete bis Dezember 2026 mit 130 Preisen, die fest im
 * Seiteninhalt standen. Sie stammten aus dem Juni und lagen im Mittel
 * 26 Prozent neben dem Katalog, in Einzelfaellen 67 Prozent. Gebrauchte
 * Zugriffslizenzen kannte die Tabelle ueberhaupt nicht, deshalb bot der
 * Rechner zu einer Pre-Owned-Empfehlung immer Neu-CALs an.
 *
 * Jetzt kommt alles aus dem Repo: Aufbau, Stile, Texte, Logik - und die
 * Preise aus lizenzpreise.json, derselben Quelle wie beim Hardware-
 * Konfigurator. In Ecwid steht nur noch eine leere Huelle:
 *
 *     <div id="sof-rechner"><\/div>
 *     <script src=".../softano_basis.js"><\/script>
 *     <script src=".../softano_srv.js"><\/script>
 *
 * Damit veraltet die Seite nicht mehr, neue Artikel sind von selbst
 * dabei, und eine Korrektur am Aussehen ist ein Push statt einer
 * Operation am Seiteninhalt.
 *
 * Gezeigt wird derselbe Preis wie im Shop: brutto, mit griechischer MwSt.
 * So nennen Shop, Warenkorb und Rechner dieselbe Zahl. Wer die Steuer
 * abziehen will, schaltet auf Reverse-Charge um; wirksam abgezogen wird
 * sie aber erst in der Kasse, nach Pruefung der USt-IdNr.
 *
 * Aufbau dieser Datei: Huelle und Stile, dann die Bruecke zur Preisdatei,
 * dann die Texte, dann die Oberflaeche. Die Oberflaeche startet erst,
 * wenn die Preise da sind - lieber ein Hinweis als eine falsche Zahl.
 */
(function () {
  "use strict";

  var BASIS = "https://cdn.jsdelivr.net/gh/Softano/softano-shop@4e7c0aa/lizenzen/";
  var WURZEL = "sof-rechner";

  /* ================================================================
     Stile, die nur dieser Rechner braucht. Alles Gemeinsame steht in
     softano_basis.js; hier steht nur, was die zwei Spalten, die
     Empfehlung und die Vergleichskacheln ausmacht.
     ================================================================ */
  var STIL = [
    '#sof-rechner{display:block;padding:4px 0 40px;container-type:inline-size;container-name:rx;'
    + 'max-width:1280px;margin-left:auto;margin-right:auto;}',

    /* ---- Kopf ---- */
    '#sof-rechner .rx-kopf{margin:0 0 22px;}',
    '#sof-rechner .rx-schritte{list-style:none;display:grid;gap:10px;margin:20px 0 0;padding:0;',
    '  grid-template-columns:repeat(auto-fit,minmax(210px,1fr));}',
    /* Die drei Schritte tragen den Kunden durch die Seite, also duerfen
       sie nicht fluestern: gefuellte Ziffer, kraeftigere Ueberschrift. */
    '#sof-rechner .rx-schritte li{display:flex;gap:12px;align-items:flex-start;',
    '  background:var(--weiss);border:1px solid var(--linie);border-radius:var(--radius-klein);',
    '  padding:14px 15px;box-shadow:var(--schatten);}',
    '#sof-rechner .rx-schritte b{display:flex;align-items:center;justify-content:center;',
    '  flex:0 0 26px;height:26px;border-radius:50%;background:var(--tuerkis);',
    '  color:var(--weiss);font-size:13px;font-weight:700;line-height:1;}',
    '#sof-rechner .rx-schritte .rx-s-text{min-width:0;}',
    '#sof-rechner .rx-schritte strong{display:block;font-size:14.5px;font-weight:700;',
    '  color:var(--blau);margin-bottom:3px;}',
    '#sof-rechner .rx-schritte span{font-size:12.5px;color:var(--grau);line-height:1.5;}',
    /* Der letzte Schritt ist das Ziel: er bekommt die Markenfarbe. */
    '#sof-rechner .rx-schritte li:last-child{border-color:rgba(35,184,166,.42);',
    '  background:var(--tuerkis-hell);}',
    /* Abschnittsueberschriften in den Kaesten etwas kraeftiger. */
    '#sof-rechner .sx-karte>.sx-kopf .sx-auge{font-size:11.5px;font-weight:700;',
    '  color:var(--blau);}',
    '#sof-rechner .rx-legende{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;}',
    '#sof-rechner .rx-legende span{display:inline-flex;align-items:center;gap:6px;font-size:12px;',
    '  color:var(--grau);}',
    '#sof-rechner .rx-legende i{width:8px;height:8px;border-radius:50%;flex:0 0 8px;}',
    '#sof-rechner .rx-l-csp i{background:var(--blau);}',
    '#sof-rechner .rx-l-oem i{background:var(--grau-hell);}',
    '#sof-rechner .rx-l-vol i{background:var(--tuerkis);}',

    /* ---- zwei Spalten ---- */
    '#sof-rechner .rx-spalten{display:grid;gap:18px;align-items:start;',
    '  grid-template-columns:minmax(0,7fr) minmax(0,5fr);}',
    '#sof-rechner .rx-rechts{position:sticky;top:16px;}',

    /* ---- Serverkarten ---- */
    '#sof-rechner #servers{display:grid;gap:12px;}',
    '#sof-rechner .srv{position:relative;background:var(--flaeche);border:1px solid var(--linie);',
    '  border-radius:var(--radius-klein);padding:13px 13px 14px;}',
    '#sof-rechner .srv .tag{font-size:11px;font-weight:600;letter-spacing:.07em;',
    '  text-transform:uppercase;color:var(--grau);margin-bottom:9px;}',
    '#sof-rechner .srv .fields{display:grid;gap:11px;align-items:end;',
    '  grid-template-columns:repeat(auto-fit,minmax(118px,1fr));}',
    '#sof-rechner .srv .f{display:flex;flex-direction:column;gap:5px;min-width:0;}',
    '#sof-rechner .srv .f label{font-size:11.5px;font-weight:500;color:var(--grau);line-height:1.3;min-height:2.6em;display:flex;align-items:flex-end;}',
    '#sof-rechner .srv .rm{position:absolute;top:9px;right:9px;font:inherit;font-size:12px;',
    '  cursor:pointer;background:transparent;border:0;color:var(--grau-hell);padding:3px 6px;',
    '  border-radius:6px;}',
    '#sof-rechner .srv .rm:hover{background:var(--weiss);color:#C0392B;}',

    /* ---- Zugriff und SQL ---- */
    '#sof-rechner .rx-zeile{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));}',
    '#sof-rechner .rx-trenner{height:1px;background:var(--linie);margin:14px 0;}',
    '#sof-rechner .hide{display:none !important;}',

    /* ---- Empfehlung ---- */
    '#sof-rechner .rx-ergebnis{padding:0;overflow:hidden;}',
    '#sof-rechner .rx-e-kopf{padding:15px 17px 0;}',
    '#sof-rechner #resultBody{padding:0 17px 17px;}',
    '#sof-rechner .empty{color:var(--grau);font-size:14px;padding:10px 0 14px;}',
    '#sof-rechner .rec{text-align:left;padding:12px 0 16px;border-bottom:1px solid var(--linie);',
    '  margin-bottom:14px;}',
    '#sof-rechner .rec .lab{display:inline-block;font-size:10.5px;font-weight:700;letter-spacing:.1em;',
    '  text-transform:uppercase;color:var(--tuerkis-dunkel);background:var(--tuerkis-hell);',
    '  padding:4px 9px;border-radius:999px;margin-bottom:9px;}',
    '#sof-rechner .rec .big{font-size:34px;line-height:1.1;font-weight:700;letter-spacing:-.02em;',
    '  font-variant-numeric:tabular-nums;margin-bottom:6px;}',
    '#sof-rechner .rec .verdict{font-size:13px;color:var(--grau);line-height:1.45;}',
    '#sof-rechner .save-badge{display:inline-block;margin-top:10px;font-size:12px;font-weight:600;',
    '  color:var(--tuerkis-dunkel);background:var(--tuerkis-hell);padding:5px 11px;border-radius:999px;}',

    /* ---- Bloecke der Aufstellung ---- */
    '#sof-rechner .block{padding:12px 0;border-bottom:1px solid var(--linie);}',
    '#sof-rechner .block:last-of-type{border-bottom:0;}',
    '#sof-rechner .block h3{display:flex;align-items:baseline;justify-content:space-between;gap:10px;',
    '  margin:0 0 9px;font-size:13.5px;font-weight:600;}',
    '#sof-rechner .block h3 .mono{font-variant-numeric:tabular-nums;white-space:nowrap;}',
    '#sof-rechner .li{display:flex;align-items:baseline;justify-content:space-between;gap:10px;',
    '  padding:4px 0;font-size:13px;}',
    '#sof-rechner .li .n{color:var(--blau-tief);min-width:0;}',
    '#sof-rechner .li a.n,#sof-rechner a.plink{color:var(--blau);text-decoration:none;',
    '  border-bottom:1px solid transparent;}',
    '#sof-rechner .li a.n:hover,#sof-rechner a.plink:hover{border-bottom-color:currentColor;}',
    '#sof-rechner .ext{font-size:11px;opacity:.6;}',
    '#sof-rechner .li .q{color:var(--grau);white-space:nowrap;font-variant-numeric:tabular-nums;}',
    '#sof-rechner .verdict{color:var(--grau);}',

    /* ---- Kanalvergleich ---- */
    '#sof-rechner .cmp{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;margin-top:11px;}',
    '#sof-rechner .cmp>div{text-align:center;padding:9px 5px;border:1px solid var(--linie);',
    '  border-radius:var(--radius-klein);background:var(--weiss);}',
    '#sof-rechner .cmp .t{font-size:10.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;',
    '  color:var(--grau);margin-bottom:3px;}',
    '#sof-rechner .cmp .v{font-size:13.5px;font-weight:600;font-variant-numeric:tabular-nums;}',
    '#sof-rechner .cmp .win{background:var(--tuerkis);border-color:var(--tuerkis);}',
    '#sof-rechner .cmp .win .t{color:rgba(255,255,255,.82);}',
    '#sof-rechner .cmp .win .v{color:var(--weiss);}',

    /* ---- Steuer, Summe, Abschluss ---- */
    '#sof-rechner .taxsel{display:inline-flex;padding:3px;gap:3px;background:var(--flaeche);',
    '  border:1px solid var(--linie);border-radius:var(--radius-klein);margin:14px 0 10px;}',
    '#sof-rechner .taxsel button{font:inherit;font-size:12.5px;font-weight:500;cursor:pointer;',
    '  padding:6px 12px;border:0;border-radius:7px;background:transparent;color:var(--grau);}',
    '#sof-rechner .taxsel button.on{background:var(--weiss);color:var(--blau-tief);font-weight:600;',
    '  box-shadow:0 1px 3px rgba(30,58,138,.12);}',
    '#sof-rechner .gt{display:flex;align-items:baseline;justify-content:space-between;gap:10px;',
    '  padding-top:11px;border-top:1px solid var(--linie);font-size:15px;font-weight:700;}',
    '#sof-rechner .gt .mono{font-variant-numeric:tabular-nums;}',
    '#sof-rechner .cta{display:block;width:100%;margin-top:14px;font:inherit;font-size:15px;',
    '  font-weight:600;cursor:pointer;padding:13px 18px;border:0;border-radius:var(--radius-klein);',
    '  background:var(--tuerkis);color:var(--weiss);transition:background .15s;}',
    '#sof-rechner .cta:hover{background:var(--tuerkis-dunkel);}',

    /* ---- Warenkorb: Pre-Owned gross, die Neulizenzen klein daneben ---- */
    /* ---- Fuss der linken Spalte: ruhig, damit er nicht ablenkt ---- */
    /* Die Empfehlung rechts waechst schneller als die Eingaben links, also
       bleibt links unten Platz - und zwar mehr, je mehr Server es werden.
       Die linke Spalte wird deshalb auf die volle Zeilenhoehe gezogen und
       die drei Kaesten ans untere Ende geheftet: beide Spalten enden auf
       derselben Linie, das Ganze bleibt ein Rechteck. Die rechte Spalte
       bleibt unberuehrt, damit sie weiter klebend mitlaeuft. */
    '#sof-rechner .rx-links{align-self:stretch;display:flex;flex-direction:column;}',
    '#sof-rechner .rx-fuss{margin-top:auto;padding-top:16px;display:flex;',
    '  flex-direction:column;gap:12px;}',
    '#sof-rechner .rx-hilfe,#sof-rechner .rx-po{padding:15px 16px;',
    '  border:1px solid var(--linie);border-radius:var(--radius);background:var(--weiss);',
    '  box-shadow:var(--schatten);}',
    '#sof-rechner .rx-hilfe-t,#sof-rechner .rx-po-t{display:block;font-size:13.5px;',
    '  font-weight:700;color:var(--blau);margin-bottom:4px;}',
    '#sof-rechner .rx-fuss p{margin:0;font-size:12.5px;line-height:1.6;color:var(--grau);}',
    /* Die Nummern wie im Beratungskasten der Startseite: Hoerer im
       tuerkisen Feld, darueber das Land, darunter die Nummer und zuletzt
       die Kostenangabe. Der deutsche Kunde soll auf einen Blick sehen,
       welche Nummer seine ist - und der griechische ebenso. */
    '#sof-rechner .rx-tel{display:grid;gap:14px 22px;margin:13px 0 0;',
    '  grid-template-columns:repeat(auto-fit,minmax(226px,1fr));}',
    '#sof-rechner .rx-tel-k{display:flex;gap:11px;align-items:flex-start;min-width:0;}',
    '#sof-rechner .rx-tel-i{flex:0 0 36px;height:36px;border-radius:var(--radius-klein);',
    '  background:var(--tuerkis-hell);color:var(--tuerkis-dunkel);display:flex;',
    '  align-items:center;justify-content:center;}',
    '#sof-rechner .rx-tel-i svg{width:19px;height:19px;display:block;}',
    '#sof-rechner .rx-tel-t{min-width:0;}',
    '#sof-rechner .rx-tel-l{display:block;font-size:10.5px;font-weight:700;',
    '  letter-spacing:.07em;text-transform:uppercase;color:var(--grau-hell);}',
    '#sof-rechner .rx-tel-n{display:block;margin:1px 0 1px;text-decoration:none;',
    '  color:var(--blau);font-size:16px;font-weight:700;',
    '  font-variant-numeric:tabular-nums;white-space:nowrap;}',
    '#sof-rechner .rx-tel-n:hover{color:var(--tuerkis-dunkel);}',
    '#sof-rechner .rx-tel-h{display:block;font-size:11.5px;color:var(--grau);',
    '  line-height:1.4;}',
    '#sof-rechner .rx-fuss .rx-hilfe-zeit{margin-top:7px;font-size:11.5px;}',
    '#sof-rechner .rx-vertrauen{list-style:none;margin:0;padding:0 2px;display:flex;',
    '  flex-wrap:wrap;gap:6px 16px;font-size:11.5px;color:var(--grau);}',
    '#sof-rechner .rx-vertrauen li{display:flex;align-items:center;gap:5px;}',
    '#sof-rechner .rx-vertrauen li::before{content:"";width:5px;height:5px;',
    '  border-radius:50%;background:var(--tuerkis);flex:none;}',
    /* ---- Blocksatz wie im uebrigen Shop -----------------------------
       Dort stehen Fliesstexte im Blocksatz mit automatischer Silben-
       trennung; Griechisch ist ausdrucklich ausgenommen, weil Browser
       dort kaum trennen und der Satz sonst Loecher bekommt.

       Angewandt nur auf die breiten Absaetze. In den schmalen Schritt-
       karten bliebe der Blocksatz wirkungslos oder haesslich: zu wenig
       Zeichen je Zeile, dafuer grosse Wortabstaende. */
    '#sof-rechner .sx-seitenkopf-unter,',
    '#sof-rechner .korb-note,',
    '#sof-rechner .rx-fuss p,',
    '#sof-rechner .disc{text-align:justify;hyphens:auto;-webkit-hyphens:auto;',
    /* Dieselben Grenzen wie im uebrigen Shop: Trennung erst ab sechs
       Buchstaben, mindestens drei vor und drei nach dem Strich. Ohne das
       entstehen Trennungen wie "ein-e". */
    '  hyphenate-limit-chars:6 3 3;-webkit-hyphenate-limit-before:3;',
    '  -webkit-hyphenate-limit-after:3;}',
    '#sof-rechner[lang="el"] .sx-seitenkopf-unter,',
    '#sof-rechner[lang="el"] .korb-note,',
    '#sof-rechner[lang="el"] .rx-fuss p,',
    '#sof-rechner[lang="el"] .disc,',
    '#sof-rechner .sx-seitenkopf-unter:lang(el),',
    '#sof-rechner .korb-note:lang(el),',
    '#sof-rechner .rx-fuss p:lang(el),',
    '#sof-rechner .disc:lang(el){text-align:left;hyphens:none;-webkit-hyphens:none;}',
    '#sof-rechner .cmp-lab{margin:10px 0 4px;font-size:10.5px;font-weight:700;',
    '  letter-spacing:.07em;text-transform:uppercase;color:var(--grau-hell);}',
    '#sof-rechner .korb-umfang{display:block;font-size:10.5px;font-weight:700;',
    '  letter-spacing:.07em;text-transform:uppercase;color:var(--tuerkis-dunkel);',
    '  margin-top:2px;}',
    /* gehoben: der einzige Kasten auf dieser Seite, der gedrueckt
       werden soll. Deshalb traegt nur er die hohe Stufe. */
    '#sof-rechner .korb{margin-top:16px;padding:14px 15px 13px;border-radius:var(--radius);',
    '  background:var(--tuerkis-hell);border:1px solid rgba(35,184,166,.28);',
    '  box-shadow:var(--schatten-hoch);}',
    '#sof-rechner .korb-kopf{font-size:13.5px;font-weight:700;color:var(--blau);',
    '  margin-bottom:5px;}',
    '#sof-rechner .korb-note{margin:0 0 11px;font-size:11.5px;line-height:1.55;',
    '  color:var(--grau);}',
    '#sof-rechner .korb-note b{color:var(--tuerkis-dunkel);font-weight:700;}',
    '#sof-rechner .kgr{display:flex;align-items:center;justify-content:space-between;',
    '  gap:10px;width:100%;font:inherit;font-size:15px;font-weight:700;cursor:pointer;',
    '  padding:14px 17px;border:0;border-radius:var(--radius-klein);text-align:left;',
    '  background:var(--tuerkis);color:var(--weiss);transition:background .15s;}',
    '#sof-rechner .kgr:hover:not(:disabled){background:var(--tuerkis-dunkel);}',
    '#sof-rechner .kgr-p{font-variant-numeric:tabular-nums;white-space:nowrap;}',
    '#sof-rechner .korb-klein{display:flex;gap:8px;margin-top:8px;}',
    '#sof-rechner .kkl{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px;',
    '  font:inherit;font-size:12.5px;font-weight:700;cursor:pointer;padding:9px 10px;',
    '  border:1px solid rgba(35,184,166,.45);border-radius:var(--radius-klein);',
    '  background:var(--weiss);color:var(--blau);transition:border-color .15s;}',
    '#sof-rechner .kkl:hover:not(:disabled){border-color:var(--tuerkis-dunkel);}',
    '#sof-rechner .kkl span{font-weight:500;font-size:12px;color:var(--grau);',
    '  font-variant-numeric:tabular-nums;}',
    '#sof-rechner .kgr:disabled,#sof-rechner .kkl:disabled{opacity:.5;cursor:default;}',
    '#sof-rechner .korb-brutto{margin:9px 0 0;font-size:11.5px;line-height:1.5;',
    '  color:var(--grau);}',
    '#sof-rechner .korb-zu{margin-top:8px;font-size:11.5px;font-weight:600;',
    '  color:var(--grau);}',
    '#sof-rechner .korb-zu:empty{display:none;}',
    '#sof-rechner .korb-stand{margin-top:8px;font-size:11.5px;font-weight:600;min-height:0;}',
    '#sof-rechner .korb-stand.an{color:var(--grau);}',
    '#sof-rechner .korb-stand.gut{color:var(--tuerkis-dunkel);}',
    '#sof-rechner .korb-stand.fehler{color:#C0392B;}',
    /* Die Angebotsanfrage bleibt, tritt aber hinter den Warenkorb zurueck. */
    '#sof-rechner .cta.cta-leise{background:transparent;color:var(--tuerkis-dunkel);',
    '  border:1px solid var(--linie);font-weight:600;font-size:13.5px;padding:10px 16px;}',
    '#sof-rechner .cta.cta-leise:hover{background:var(--tuerkis-hell);}',
    '#sof-rechner .disc{margin:9px 0 0;font-size:11.5px;color:var(--grau-hell);line-height:1.5;}',

    /* ---- Leiste auf dem Telefon ---- */
    '#sof-rechner .rx-leiste{display:none;position:sticky;bottom:0;z-index:30;',
    '  align-items:center;justify-content:space-between;gap:12px;margin-top:16px;',
    '  background:var(--blau-tief);color:var(--weiss);padding:11px 14px;',
    '  border-radius:var(--radius-klein);box-shadow:var(--schatten-hoch);}',
    '#sof-rechner .rx-leiste .rx-l-summe{font-size:17px;font-weight:700;',
    '  font-variant-numeric:tabular-nums;}',
    '#sof-rechner .rx-leiste .rx-l-wort{font-size:11px;opacity:.72;display:block;}',
    '#sof-rechner .rx-leiste button{font:inherit;font-size:14px;font-weight:600;cursor:pointer;',
    '  padding:10px 16px;border:0;border-radius:9px;background:var(--tuerkis);color:var(--weiss);}',

    /* ---- Anfragedialog ---- */
    '#leadDlg .rx-d-innen{padding:20px;}',
    '#leadDlg h3{margin:0 0 4px;font-size:18px;font-weight:700;}',
    '#leadDlg .rx-d-schliessen{position:absolute;top:12px;right:14px;font:inherit;font-size:20px;',
    '  line-height:1;cursor:pointer;background:transparent;border:0;color:#8494A6;padding:4px;}',
    '#leadDlg .fields{display:grid;gap:11px;grid-template-columns:1fr 1fr;margin-top:14px;}',
    '#leadDlg .f{display:flex;flex-direction:column;gap:5px;min-width:0;}',
    '#leadDlg .f label{font-size:12px;font-weight:500;color:#64748B;}',
    '#leadDlg .f--breit{grid-column:1/-1;}',

    /* ---- Breiten ----
       Diese Abfragen muessen GANZ UNTEN stehen. Eine Container-Abfrage hebt
       die Spezifitaet nicht an: steht sie vor der Grundregel, gewinnt die
       Grundregel und die Abfrage bleibt wirkungslos.
       Eine engere Zwischenstufe fuer Laptops hatte ich versucht und wieder
       verworfen: die rechte Spalte gewann etwas Platz, dafuer brach das
       Serverfeld in zwei Zeilen um. 7fr/5fr traegt bis zum Umbruchpunkt.
       Gefragt wird nach der Breite des Kastens, nicht des Fensters - der
       Rechner kann in einem schmalen Bereich stehen, auch wenn das Fenster
       breit ist. Die Medienabfrage bleibt als Rueckfall daneben. */
    '@container rx (min-width:1180px){#sof-rechner .rx-spalten{gap:22px;}}',

    /* ---- schmal ----
       Zwei Abfragen mit demselben Inhalt. Die Container-Abfrage greift nach
       der Breite des Kastens und ist die richtige: der Rechner kann in einem
       schmalen Bereich stehen, auch wenn das Fenster breit ist. Die Medien-
       abfrage bleibt als Rueckfall fuer aeltere Browser daneben. */
    '@container rx (max-width:880px){',
    '  #sof-rechner .rx-spalten{grid-template-columns:minmax(0,1fr);}',
    '  #sof-rechner .rx-rechts{position:static;}',
    '  #sof-rechner .rx-leiste{display:flex;}',
    '}',
    '@media (max-width:900px){',
    '  #sof-rechner .rx-spalten{grid-template-columns:minmax(0,1fr);}',
    '  #sof-rechner .rx-rechts{position:static;}',
    '  #sof-rechner .rx-leiste{display:flex;}',
    '  #leadDlg .fields{grid-template-columns:1fr;}',
    '}'
  ].join('\n');

  /* ================================================================
     Die Huelle. Jede Kennung hier wird von der Oberflaeche unten
     gesucht - wer sie umbenennt, muss sie dort mit umbenennen.
     ================================================================ */
  function huelleBauen(wurzel) {
    wurzel.className = (wurzel.className ? wurzel.className + ' ' : '') + 'sx sx-seite';
    wurzel.innerHTML = [
      /* Der Seitenkopf kommt aus der gemeinsamen Grundlage, damit jede
         weitere Infoseite denselben bekommt. Fehlt sie, bleibt der
         bisherige Titel stehen - der Rechner faellt nicht aus. */
      (window.SofBasis && window.SofBasis.seitenkopf
        ? window.SofBasis.seitenkopf({ kleinKey: 'kicker', grossKey: 'title', unterKey: 'sub' })
        : '<h1 class="sx-titel" data-i18n="title"></h1><p class="sx-unter" data-i18n="sub"></p>'),
      '<header class="rx-kopf">',
      '  <ol class="rx-schritte">',
      '    <li><b>1</b><span class="rx-s-text"><strong data-i18n="hiw1_t"></strong>',
      '        <span data-i18n="hiw1_d"></span></span></li>',
      '    <li><b>2</b><span class="rx-s-text"><strong data-i18n="hiw2_t"></strong>',
      '        <span data-i18n="hiw2_d"></span></span></li>',
      '    <li><b>3</b><span class="rx-s-text"><strong data-i18n="hiw3_t"></strong>',
      '        <span data-i18n="hiw3_d"></span></span></li>',
      '  </ol>',
      '  <div class="rx-legende">',
      '    <span class="rx-l-vol"><i></i><span data-i18n="leg_vol"></span></span>',
      '    <span class="rx-l-oem"><i></i><span data-i18n="leg_oem"></span></span>',
      '    <span class="rx-l-csp"><i></i><span data-i18n="leg_csp"></span></span>',
      '  </div>',
      '</header>',

      '<div class="rx-spalten">',
      '  <div class="rx-links">',

      '    <section class="sx-karte">',
      '      <div class="sx-kopf"><div><span class="sx-auge" data-i18n="s_server"></span>',
      '        <p data-i18n="s_server_d"></p></div></div>',
      '      <div id="servers"></div>',
      '      <button type="button" id="addServer" class="sx-knopf sx-knopf--leise"',
      '              style="margin-top:12px" data-i18n="addServer"></button>',
      '    </section>',

      '    <section class="sx-karte">',
      '      <div class="sx-kopf"><div><span class="sx-auge" data-i18n="s_access"></span>',
      '        <p data-i18n="s_access_d"></p></div></div>',
      '      <div class="rx-zeile">',
      '        <div class="sx-feld"><label data-i18n="users"></label>',
      '          <input type="number" min="0" id="users" value="25"></div>',
      '        <div class="sx-feld"><label data-i18n="devices"></label>',
      '          <input type="number" min="0" id="devices" value="30"></div>',
      '      </div>',
      '      <div class="rx-trenner"></div>',
      '      <label class="sx-schalter"><input type="checkbox" id="rds"><i></i>',
      '        <span data-i18n="rds"></span></label>',
      '    </section>',

      '    <section class="sx-karte">',
      '      <div class="sx-kopf"><div><span class="sx-auge" data-i18n="s_sql"></span>',
      '        <p data-i18n="s_sql_d"></p></div></div>',
      '      <label class="sx-schalter"><input type="checkbox" id="sqlEnable"><i></i>',
      '        <span data-i18n="sqlEnable"></span></label>',
      '      <div id="sqlFields" class="hide">',
      '        <div class="rx-trenner"></div>',
      '        <div class="rx-zeile">',
      '          <div class="sx-feld"><label data-i18n="version"></label>',
      '            <select id="sqlVersion"><option>2025</option><option>2022</option>',
      '              <option>2019</option></select></div>',
      '          <div class="sx-feld"><label data-i18n="edition"></label>',
      '            <select id="sqlEdition"><option>Standard</option><option>Enterprise</option>',
      '            </select></div>',
      '          <div class="sx-feld"><label data-i18n="cpus"></label>',
      '            <input type="number" min="1" id="sqlCpus" value="1"></div>',
      '          <div class="sx-feld"><label data-i18n="sqlCores"></label>',
      '            <input type="number" min="0" id="sqlCores" value="8"></div>',
      '          <div class="sx-feld"><label data-i18n="sqlUsers"></label>',
      '            <input type="number" min="0" id="sqlUsers" value="0"></div>',
      '          <div class="sx-feld"><label data-i18n="sqlDevices"></label>',
      '            <input type="number" min="0" id="sqlDevices" value="0"></div>',
      '        </div>',
      '      </div>',
      '    </section>',

      /* Bei einer einzelnen Serverzeile ist die linke Spalte viel kuerzer
         als die Empfehlung rechts; darunter blieb ein totes Feld stehen.
         Diese drei Kaesten haengen am Ende der Spalte: bei einem Server
         fuellen sie die Luecke, bei mehreren rutschen sie nach unten und
         stoeren nichts. Kein Umschalten, keine Sonderfaelle. */
      '    <div class="rx-fuss">',
      '      <section class="rx-hilfe">',
      '        <span class="rx-hilfe-t" data-i18n="helpTitle"></span>',
      '        <p data-i18n="helpText"></p>',
      '        <div class="rx-tel">',
      '          <div class="rx-tel-k"><span class="rx-tel-i"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 10 1.3.2 2.5.6 3.6.1.4 0 .8-.2 1l-2.2 2.2Z"/></svg></span>',
      '            <div class="rx-tel-t"><span class="rx-tel-l" data-i18n="telDeL"></span>',
      '              <a class="rx-tel-n" href="tel:+498005885522">0800 588 55 22</a>',
      '              <span class="rx-tel-h" data-i18n="telDeH"></span></div></div>',
      '          <div class="rx-tel-k"><span class="rx-tel-i"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.2.4 2.4.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 10 1.3.2 2.5.6 3.6.1.4 0 .8-.2 1l-2.2 2.2Z"/></svg></span>',
      '            <div class="rx-tel-t"><span class="rx-tel-l" data-i18n="telGrL"></span>',
      '              <a class="rx-tel-n" href="tel:+302311768203">+30 2311 768203</a>',
      '              <span class="rx-tel-h" data-i18n="telGrH"></span></div></div>',
      '        </div>',
      '        <p class="rx-hilfe-zeit" data-i18n="helpHours"></p>',
      '      </section>',
      '      <section class="rx-po">',
      '        <span class="rx-po-t" data-i18n="poTitle"></span>',
      '        <p data-i18n="poText"></p>',
      '      </section>',
      '      <ul class="rx-vertrauen">',
      '        <li data-i18n="trust1"></li>',
      '        <li data-i18n="trust2"></li>',
      '        <li data-i18n="trust3"></li>',
      '        <li data-i18n="trust4"></li>',
      '        <li data-i18n="trust5"></li>',
      '      </ul>',
      '    </div>',

      '  </div>',

      '  <aside class="rx-rechts">',
      '    <section class="sx-karte rx-ergebnis">',
      '      <div class="rx-e-kopf"><span class="sx-auge" data-i18n="s_result"></span></div>',
      '      <div id="resultBody"><div class="empty" data-i18n="empty"></div></div>',
      '    </section>',
      '  </aside>',
      '</div>',

      '<div class="rx-leiste">',
      '  <div><span class="rx-l-wort" data-i18n="grandTotal"></span>',
      '    <span class="rx-l-summe" id="mbarTotal">—</span></div>',
      '  <button type="button" id="mbarCta"></button>',
      '</div>',

      '<dialog id="leadDlg" class="sx-dialog sx">',
      '  <div class="rx-d-innen">',
      '    <button type="button" id="leadClose" class="rx-d-schliessen"',
      '            aria-label="Schließen">×</button>',
      '    <h3 data-i18n="leadTitle"></h3>',
      '    <p class="sx-notiz" data-i18n="leadIntro"></p>',
      '    <div id="leadForm">',
      '      <div class="fields">',
      '        <div class="f"><label data-i18n="leadName"></label><input type="text" id="lName"></div>',
      '        <div class="f"><label data-i18n="leadCompany"></label><input type="text" id="lCompany"></div>',
      '        <div class="f"><label data-i18n="leadEmail"></label><input type="email" id="lEmail"></div>',
      '        <div class="f"><label data-i18n="leadPhone"></label><input type="text" id="lPhone"></div>',
      '        <div class="f"><label data-i18n="leadVat"></label><input type="text" id="lVat"></div>',
      '        <div class="f"><label data-i18n="leadCountry"></label><input type="text" id="lCountry"></div>',
      '        <div class="f f--breit"><label data-i18n="leadMessage"></label>',
      '          <textarea id="lMessage" rows="3"></textarea></div>',
      '      </div>',
      '      <div id="leadErr" class="hide"',
      '           style="color:#C0392B;font-size:12.5px;margin:10px 0 0"></div>',
      '      <button type="button" id="leadSend" class="sx-knopf sx-knopf--breit"',
      '              style="margin-top:14px" data-i18n="leadSend"></button>',
      '    </div>',
      '    <div id="leadDone" class="hide"',
      '         style="padding:22px 0;text-align:center;color:#0F7D70;font-weight:600"',
      '         data-i18n="leadDone"></div>',
      '  </div>',
      '</dialog>'
    ].join('\n');
  }

  /* ================================================================
     Bruecke zur Preisdatei
     ================================================================ */
  var KANAL = { "Volume": "Volumen", "OEM": "OEM", "CSP": "CSP" };

  function rolle(b) {
    var f = b.familie, a = b.art;
    if (f === "Windows Server") {
      if (a === "kern" && b.menge)
        return [b.edition, (b.zusatz ? "addon" : "base") + b.menge, b.menge, null];
      if (a === "server" && b.edition === "Essentials")
        return ["Essentials", "essentials", null, null];
      return null;
    }
    if (f === "Windows Server CAL")
      return ["CAL", a === "cal_nutzer" ? "cal_user" : "cal_device", null, b.menge];
    if (f === "Windows Server RDS CAL")
      return ["CAL", a === "cal_nutzer" ? "rds_user" : "rds_device", null, b.menge];
    if (f === "SQL Server") {
      if (a === "server")                             return ["SQL", "sql_std", null, null];
      if (a === "kern" && b.edition === "Enterprise") return ["SQL", "sql_ent2", null, null];
      if (a === "kern")                               return ["SQL", "sql_std2", null, null];
      return null;                                    /* z. B. das Retail-Buendel */
    }
    if (f === "SQL Server CAL")
      return ["SQL", a === "cal_nutzer" ? "sql_cal_user" : "sql_cal_device", null, null];
    return null;
  }

  function bauen(datei) {
    var liste = [], slug = {}, nachCSP = {};
    (datei.bausteine || []).forEach(function (b) {
      var typ = KANAL[b.kanal], r = rolle(b);
      if (!typ || !r || b.preis == null) return;
      var schluessel = b.version + "|" + r[0] + "|" + r[1] + "|" + typ + (r[3] ? "|p" + r[3] : "");
      liste.push({
        engine_key: schluessel, version: b.version, edition: r[0], rolle: r[1], typ: typ,
        cores: r[2], pack: r[3], preis: b.preis,
        neupreis: b.streichpreis != null ? b.streichpreis : null, sku: b.sku,
        /* Die interne Ecwid-Nummer. Ecwid.Cart.addProduct() verlangt sie. */
        id: b.id
      });
      if (b.pfad) slug[schluessel] = b.pfad.replace(/^\/products\//, "");
      if (typ === "CSP") nachCSP[b.version + "|" + r[0] + "|" + r[1]] = b.preis;
    });
    /* Ohne eigenen Streichpreis dient der CSP-Neupreis als Vergleich -
       davon lebt die Zeile "Sie sparen X %". */
    liste.forEach(function (e) {
      if (e.neupreis == null && e.typ !== "CSP")
        e.neupreis = nachCSP[e.version + "|" + e.edition + "|" + e.rolle] || null;
    });
    return { liste: liste, slug: slug };
  }

  function hinweisZeigen(wurzel) {
    var sprache = (document.documentElement.lang || "de").slice(0, 2).toLowerCase();
    var worte = {
      de: "Die Preise lassen sich gerade nicht laden. Bitte laden Sie die Seite neu oder "
        + "schreiben Sie uns an support@softano.eu — wir rechnen es für Sie.",
      en: "Prices cannot be loaded right now. Please reload the page or write to "
        + "support@softano.eu — we will work it out for you.",
      el: "Οι τιμές δεν μπορούν "
        + "να φορτωθούν αυτή τη "
        + "στιγμή. Δοκιμάστε ξανά "
        + "ή γράψτε μας στο support@softano.eu."
    };
    wurzel.className = (wurzel.className || "") + " sx";
    wurzel.innerHTML = '<div class="sx-warnung" style="max-width:60ch"></div>';
    wurzel.firstChild.textContent = worte[sprache] || worte.de;
  }

  function los() {
    var wurzel = document.getElementById(WURZEL);
    if (!wurzel) return;
    if (window.SofBasis && window.SofBasis.stilSetzen) window.SofBasis.stilSetzen(document);
    if (!document.getElementById("sof-rechner-stil")) {
      var s = document.createElement("style");
      s.id = "sof-rechner-stil";
      s.textContent = STIL;
      (document.head || document.documentElement).appendChild(s);
    }
    huelleBauen(wurzel);

    fetch(BASIS + "lizenzpreise.json", { cache: "no-cache" })
      .then(function (a) { if (!a.ok) throw new Error("HTTP " + a.status); return a.json(); })
      .then(function (datei) {
        var g = bauen(datei);
        if (!g.liste.length) throw new Error("Preisdatei ohne brauchbare Bausteine");
        window.__SRV_CATALOG = g.liste;
        window.__SRV_EKSLUG  = g.slug;
        window.SRV_MWST      = (datei.mwst != null ? datei.mwst : 0.24);
        window.__SRV_STAND   = datei.stand || "";
        if (typeof window.__SRV_START === "function") window.__SRV_START();
      })
      .catch(function (f) {
        /* Lieber keine Zahl als eine falsche. */
        if (window.console) console.error("[Softano Lizenzrechner]", f);
        hinweisZeigen(wurzel);
      });
  }

  if (document.getElementById(WURZEL)) los();
  else document.addEventListener("DOMContentLoaded", los);
})();

/* ---------- Texte der Seite (dreisprachig) ---------- */

/* ------------------------------------------------------------- Warenkorb
   Der Kunde soll die fertige Zusammenstellung mit einem Druck bestellen
   koennen, statt sie im Shop Posten fuer Posten zusammenzusuchen.

   Je Kanal ein eigener Korb: dafuer laeuft derselbe Rechenkern dreimal,
   jeweils mit einem auf einen Kanal gefilterten Katalog. So faellt fuer
   jeden Kanal eine in sich stimmige Loesung an - mit der Edition, die in
   diesem Kanal am guenstigsten ist - statt die empfohlene Variante
   nachtraeglich umzuetikettieren.

   Pre-Owned steht gross und farbig, OEM und CSP klein daneben: der Kunde
   sieht den Preisunterschied, und die Angebotsanfrage bleibt als ruhiger
   Weg daneben bestehen. Fehlt einem Kanal ein Baustein, wird sein Knopf
   abgeschaltet statt einen halben Korb anzubieten.
*/
window.__SRV_KORB = (function () {
  "use strict";
  var KANAELE = ["Volumen", "OEM", "CSP"];
  var letzte = null;

  function posten(ergebnis, karte) {
    var raus = [], fehlt = false;
    function dazu(items) {
      (items || []).forEach(function (it) {
        var k = karte[it.engine_key];
        if (!k || !k.id) { fehlt = true; return; }
        raus.push({ id: k.id, qty: it.qty, preis: it.preis, engine_key: it.engine_key });
      });
    }
    (ergebnis.servers || []).forEach(function (sv) { dazu(sv.recommended.items); });
    if (ergebnis.cals) {
      dazu(ergebnis.cals.accessCals && ergebnis.cals.accessCals.items);
      dazu(ergebnis.cals.rds && ergebnis.cals.rds.items);
    }
    if (ergebnis.sql && ergebnis.sql.gewaehlt) {
      var g = ergebnis.sql.gewaehlt;
      if (g.modell === "per_core") dazu([{ engine_key: g.engine_key, qty: g.packs, preis: g.preisJe }]);
      else {
        dazu([{ engine_key: g.engine_key, qty: 1, preis: g.server }]);
        if (g.calCount > 0) dazu([{ engine_key: g.calEngineKey, qty: g.calCount, preis: g.calPrice }]);
      }
    }
    /* Gleiche Nummer mehrfach -> eine Zeile. Sonst legt Ecwid sie
       nacheinander ein und die zweite Zeile ueberschreibt die erste. */
    var fasst = {};
    raus.forEach(function (x) {
      if (fasst[x.id]) fasst[x.id].qty += x.qty;
      else fasst[x.id] = { id: x.id, qty: x.qty, preis: x.preis };
    });
    return { posten: Object.keys(fasst).map(function (k) { return fasst[k]; }), vollstaendig: !fehlt };
  }

  /* Der Rechenkern setzt fehlende Bausteine stillschweigend auf 0: fehlen
     einem Kanal z. B. die Zugriffslizenzen, kommt ein billiger, aber halber
     Korb heraus. Deshalb wird vor jedem Knopf geprueft, ob der Kanal die
     Anforderung wirklich deckt. Deckt er sie nicht, wird er abgeschaltet. */
  function deckt(eingabe, ergebnis) {
    function summe(items) {
      return (items || []).reduce(function (a, i) { return a + (i.cores || 0) * i.qty; }, 0);
    }
    var serverOk = (ergebnis.servers || []).every(function (sv) {
      var r = sv.recommended;
      return r && r.items && r.items.length && summe(r.items) >= r.coresNeeded;
    });
    if (!serverOk || !(ergebnis.servers || []).length) return false;

    var calsNoetig = eingabe.cals
      ? (+eingabe.cals.users || 0) + (+eingabe.cals.devices || 0) : 0;
    if (calsNoetig > 0) {
      var c = ergebnis.cals;
      if (!c || !c.accessCals || summe(c.accessCals.items) < c.count) return false;
      if (eingabe.cals.rds && (!c.rds || summe(c.rds.items) < c.rds.count)) return false;
    }
    if (eingabe.sql && eingabe.sql.enabled
        && !(ergebnis.sql && ergebnis.sql.gewaehlt)) return false;
    return true;
  }

  function koerbe() {
    var M = window.__SRV_ENGINE;
    if (!M) return null;
    var eingabe = M.eingabe(), raus = {};
    KANAELE.forEach(function (kanal) {
      var katalog = M.katalog.filter(function (x) { return x.typ === kanal; });
      if (!katalog.length) { raus[kanal] = null; return; }
      /* SQL waehlt seinen Kanal ueber die Eingabe, nicht ueber den Katalog. */
      var e = JSON.parse(JSON.stringify(eingabe));
      if (e.sql) e.sql.typ = kanal;
      var ergebnis;
      try { ergebnis = M.rechnen(e, katalog); } catch (x) { raus[kanal] = null; return; }
      if (!ergebnis || !(ergebnis.grandTotal > 0)) { raus[kanal] = null; return; }
      if (!deckt(e, ergebnis)) { raus[kanal] = null; return; }
      var p = posten(ergebnis, M.karte);
      raus[kanal] = p.vollstaendig
        ? { summe: ergebnis.grandTotal, posten: p.posten }
        : null;
    });
    return raus;
  }

  function block() {
    var M = window.__SRV_ENGINE;
    if (!M) return "";
    var w = M.worte(), geld = M.geld;
    letzte = koerbe();
    if (!letzte || !letzte.Volumen) return "";
    var v = letzte.Volumen;
    var klein = ["OEM", "CSP"].map(function (kanal) {
      var k = letzte[kanal];
      if (!k) return '<button type="button" class="kkl" disabled>' + kanal +
                     '<span>' + w.cartUnavailable + '</span></button>';
      return '<button type="button" class="kkl" data-korb="' + kanal + '">' + kanal +
             '<span class="mono">' + geld(k.summe) + '</span></button>';
    }).join("");
    return '<div class="korb">' +
      '<div class="korb-kopf">' + w.cartTitle +
        '<span class="korb-umfang">' + w.cartScope + '</span></div>' +
      '<p class="korb-note">' + w.cartNote + '</p>' +
      '<button type="button" class="kgr" data-korb="Volumen">' +
        '<span class="kgr-t">' + w.cartVolume + '</span>' +
        '<span class="kgr-p mono">' + geld(v.summe) + '</span></button>' +
      '<div class="korb-klein">' + klein + '</div>' +
      /* In der Netto-Ansicht zeigt die Gesamtsumme netto, der Knopf aber
         brutto - denn brutto landet im Warenkorb. Ohne Erklaerung sieht
         das wie ein Rechenfehler aus. */
      (M.zustand && M.zustand.netto
        ? '<p class="korb-brutto">' + w.cartGrossNote + '</p>' : '') +
      '<div class="korb-zu" id="korbZu"></div>' +
      '<div class="korb-stand" id="korbStand"></div></div>';
  }

  /* ---- Gedaechtnis: was haben WIR zuletzt eingelegt? ----------------
     Ohne das legt jeder Klick nur obendrauf: wer von OEM auf Pre-Owned
     wechselt, haette beide Saetze im Korb und bestellte das Doppelte.
     Gemerkt wird im Browser, damit das Ersetzen auch nach einem
     Neuladen greift. */
  var SCHLUESSEL = "softano_rechner_korb";

  function gemerkt() {
    try { return JSON.parse(localStorage.getItem(SCHLUESSEL)) || []; }
    catch (e) { return []; }
  }
  function merken(posten) {
    try {
      localStorage.setItem(SCHLUESSEL, JSON.stringify(
        posten.map(function (p) { return { id: p.id, qty: p.qty }; })));
    } catch (e) { /* privater Modus o.ae. - dann eben ohne Gedaechtnis */ }
  }

  /* Entfernt die Positionen, die wir zuletzt eingelegt haben. Eine
     Position, deren Menge der Kunde seither geaendert hat, bleibt stehen:
     seine Aenderung wiegt schwerer als unsere Aufraeumerei. Von hinten
     nach vorn, weil removeProduct die nachfolgenden Indizes verschiebt. */
  function altesEntfernen(fertig) {
    var merk = gemerkt();
    if (!merk.length || typeof Ecwid === "undefined" || !Ecwid.Cart || !Ecwid.Cart.get)
      return fertig(0);
    var mengen = {};
    merk.forEach(function (x) { mengen[x.id] = x.qty; });
    var abgebrochen = false;
    var notbremse = setTimeout(function () { abgebrochen = true; fertig(0); }, 6000);
    Ecwid.Cart.get(function (korb) {
      if (abgebrochen) return;
      var raus = [];
      ((korb && korb.items) || []).forEach(function (it, i) {
        var pid = it && it.product && it.product.id;
        if (pid != null && mengen[pid] != null && it.quantity === mengen[pid]) raus.push(i);
      });
      raus.sort(function (a, b) { return b - a; });
      var n = raus.length;
      (function weiter() {
        if (abgebrochen) return;
        if (!raus.length) { clearTimeout(notbremse); return fertig(n); }
        Ecwid.Cart.removeProduct(raus.shift(), function () { weiter(); });
      })();
    });
  }

  function einlegen(liste, fertig) {
    if (typeof Ecwid === "undefined" || !Ecwid.Cart) return fertig(true);
    var i = 0;
    (function weiter() {
      if (i >= liste.length) return fertig(false);
      var p = liste[i++];
      Ecwid.Cart.addProduct({ id: p.id, quantity: p.qty, callback: function (ok) {
        if (!ok) return fertig(true);
        weiter();
      } });
    })();
  }

  /* Ein Weg fuer beide Ausloeser: die Knoepfe im Rechner und die feste
     Leiste auf dem Telefon. Gibt false zurueck, wenn der Kanal gerade
     keinen vollstaendigen Korb hat - dann faellt die Leiste auf die
     Angebotsanfrage zurueck. */
  function ausloesen(kanal) {
    var M = window.__SRV_ENGINE;
    if (!M) return false;
    if (!letzte) letzte = koerbe();
    var korb = letzte && letzte[kanal];
    if (!korb) return false;
    var w = M.worte(), stand = document.getElementById("korbStand");
    var alle = function (an) {
      Array.prototype.forEach.call(document.querySelectorAll("[data-korb]"),
        function (x) { x.disabled = !an; });
      var leiste = document.getElementById("mbarCta");
      if (leiste) leiste.disabled = !an;
    };
    alle(false);
    if (stand) { stand.textContent = w.cartAdding; stand.className = "korb-stand an"; }
    altesEntfernen(function (entfernt) {
      einlegen(korb.posten, function (fehler) {
        if (!fehler) merken(korb.posten);
        alle(true);
        if (stand) {
          stand.textContent = fehler ? w.cartErr
            : (entfernt ? w.cartDone + " " + w.cartReplaced : w.cartDone);
          stand.className = "korb-stand " + (fehler ? "fehler" : "gut");
        }
        if (!fehler && typeof Ecwid !== "undefined" && Ecwid.openPage) Ecwid.openPage("cart");
      });
    });
    return true;
  }

  function moeglich() {
    return typeof Ecwid !== "undefined" && !!Ecwid.Cart;
  }

  /* Ecwid laedt verzoegert. Einmal pruefen reicht deshalb nicht: die
     Knoepfe wuerden auf einer voellig gesunden Seite ausgrauen, nur weil
     der Warenkorb eine Sekunde spaeter da ist. Also wiederholt nachsehen
     und freischalten, sobald er auftaucht. Bleibt er aus - der Shop ist
     geschlossen - stehen die Knoepfe grau mit einer Erklaerung, statt den
     Kunden ins Leere klicken zu lassen. */
  var uhr = null;
  function pruefen(versuche) {
    var M = window.__SRV_ENGINE;
    if (!M) return;
    var kn = document.querySelectorAll("[data-korb]"),
        hin = document.getElementById("korbZu"), da = moeglich();
    Array.prototype.forEach.call(kn, function (b) {
      var eigen = b.getAttribute("data-korb");
      var hatKorb = !!(letzte && letzte[eigen]);
      b.disabled = !hatKorb || !da;
    });
    if (hin) hin.textContent = da ? "" : M.worte().cartClosed;
    if (!da && versuche > 0) {
      clearTimeout(uhr);
      uhr = setTimeout(function () { pruefen(versuche - 1); }, 600);
    }
  }

  function binden() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-korb]"), function (kn) {
      kn.onclick = function () { ausloesen(kn.getAttribute("data-korb")); };
    });
    clearTimeout(uhr);
    pruefen(10);                       /* bis zu sechs Sekunden Geduld */
    /* Die Leiste legt den Pre-Owned-Korb an; fehlt er, oeffnet sie wie
       bisher die Angebotsanfrage. Ihre Beschriftung folgt dem mit. */
    var leiste = document.getElementById("mbarCta"), M = window.__SRV_ENGINE;
    if (leiste && M) {
      var geht = !!(letzte && letzte.Volumen);
      leiste.textContent = geht ? M.worte().cartBar : M.worte().cta;
      leiste.disabled = false;
    }
  }

  return { block: block, binden: binden, koerbe: koerbe, ausloesen: ausloesen,
           hatKorb: function (k) { return !!(letzte && letzte[k || "Volumen"]); } };
})();


window.__SRV_I18N={de:{title:"Server-Lizenzrechner",kicker:"Lizenzberater",helpTitle:"Unsicher bei der Lizenzierung?",helpText:"Rufen Sie an oder senden Sie uns Ihre Konfiguration \u2014 wir pr\u00fcfen sie und erstellen Ihr Angebot.",telDeL:"Deutschland",telDeH:"Kostenfrei aus dem deutschen Festnetz",telGrL:"Griechenland & international",telGrH:"Griechische Festnetzkosten",helpHours:"Deutschsprachig Mo\u2013Fr 9:00\u201317:00 Uhr, englisch- und griechischsprachig Mo\u2013Fr 10:00\u201318:00 Uhr",poTitle:"Warum Pre-Owned?",poText:"Gepr\u00fcfte Volumenlizenzen aus zweiter Hand. In der EU rechtm\u00e4\u00dfig handelbar, dauerhaft nutzbar und technisch identisch mit Neulizenzen \u2014 nur deutlich g\u00fcnstiger.",trust1:"EU-konforme Rechnung",trust2:"Schnelle digitale Lieferung",trust3:"Autorisierter Partner",trust4:"Lizenznachweis inklusive",trust5:"Beratung auf Deutsch, Englisch, Griechisch",sub:"Die passende und günstigste Lizenzierung für Windows Server, SQL Server und Zugriffslizenzen — nach den Regeln von Microsoft.",hiw1_t:"Konfigurieren",hiw1_d:"Server (Version, CPUs, Kerne), Benutzer-/Geräte-CALs, RDS, optional SQL Server angeben.",hiw2_t:"Vergleichen",hiw2_d:"Empfohlene Variante prüfen und die Preise für Volume, OEM und CSP direkt nebeneinander sehen.",hiw3_t:"In den Warenkorb",hiw3_d:"Die komplette Zusammenstellung mit einem Klick in den Warenkorb legen — oder unverbindlich ein Angebot anfragen.",leg_csp:"CSP = Neulizenz von Microsoft",leg_oem:"OEM = Neulizenz (Systembuilder)",leg_vol:"Volume = geprüfte Pre-Owned-Lizenz",s_server:"Server",s_server_d:"Physische Server, die lizenziert werden.",addServer:"+ Server hinzufügen",removeServer:"Entfernen",version:"Version",cpus:"Prozessoren (CPUs)",cps:"Kerne pro CPU",vms:"Virtuelle Maschinen (VMs)",serverN:"Server",s_access:"Zugriffslizenzen (CALs)",s_access_d:"Je Benutzer oder Gerät, netzwerkweit gültig.",users:"Benutzer",devices:"Geräte",rds:"Remote-Desktop-Zugriff (RDS)",s_sql:"SQL Server",s_sql_d:"Optional. SQL Server wird getrennt lizenziert.",sqlEnable:"SQL Server hinzufügen",edition:"Edition",sqlCores:"SQL-Kerne (gesamt)",sqlUsers:"SQL-Benutzer",sqlDevices:"SQL-Geräte",s_result:"Ihre Empfehlung",recommended:"Empfohlen",grandTotal:"Gesamtsumme (inkl. MwSt.)",grandTotalNet:"Gesamtsumme (netto)",save:"Sie sparen",vsNew:"gegenüber dem Neupreis",pct:" %",viewProduct:"Zum Produkt im Shop",access:"Zugriffslizenzen",sql:"SQL Server",cta:"Angebot anfragen",cartTitle:"Alles zusammen bestellen",cmpLabel:"Serverlizenz im Vergleich",cartScope:"Gesamter Warenkorb",cartBar:"In den Warenkorb",cartNote:"Legen Sie die komplette Zusammenstellung mit einem Klick in den Warenkorb. <b>Pre-Owned</b> sind gepr\u00fcfte Volumenlizenzen aus zweiter Hand \u2014 rechtlich vollwertig, dauerhaft nutzbar und deutlich g\u00fcnstiger. <b>OEM</b> und <b>CSP</b> sind Neulizenzen.",cartVolume:"Pre-Owned in den Warenkorb",cartUnavailable:"hier nicht verf\u00fcgbar",cartClosed:"Bestellung derzeit nicht m\u00f6glich \u2014 der Shop ist vor\u00fcbergehend geschlossen.",cartReplaced:"Ihre vorherige Zusammenstellung wurde ersetzt.",cartGrossNote:"Im Warenkorb gelten Bruttopreise \u2014 die MwSt. wird im Bestellvorgang abgezogen, sobald eine g\u00fcltige USt-IdNr. vorliegt.",cartAdding:"Wird eingelegt \u2026",cartDone:"Im Warenkorb \u2014 wir \u00f6ffnen ihn f\u00fcr Sie.",cartErr:"Das hat nicht funktioniert. Bitte versuchen Sie es erneut.",qty:"Stk",disclaimer:"Unverbindliche Einschätzung nach den Lizenzregeln von Microsoft. Bei komplexen Szenarien (Failover/HA, Virtualisierung mit Software Assurance) beraten wir Sie gern.",taxInclBtn:"inkl. 24 % MwSt.",taxNetBtn:"netto (Reverse-Charge)",taxInclLine:"darin enthalten: 24 % MwSt.",taxRemovedLine:"abzüglich 24 % MwSt.",taxNoteIncl:"Alle Preise verstehen sich inklusive 24 % griechischer MwSt. — dieselben Preise wie im Shop. Geschäftskunden aus anderen EU-Ländern geben im Bestellvorgang ihre USt-IdNr. ein; die Steuer wird dann abgezogen (Reverse-Charge).",taxNoteNet:"Nettopreise für Geschäftskunden aus anderen EU-Ländern. Abgezogen wird die Steuer im Bestellvorgang, sobald eine gültige USt-IdNr. vorliegt. Kunden in Griechenland zahlen die griechische MwSt.",empty:"Geben Sie Ihre Server-Daten ein, um die Empfehlung zu sehen.",leadTitle:"Angebot anfragen",leadName:"Name",leadCompany:"Firma",leadEmail:"E-Mail",leadSend:"Anfrage senden",leadVat:"USt-IdNr.",leadCountry:"Land",leadPhone:"Telefon (optional)",leadMessage:"Nachricht (optional)",leadIntro:"Ihre Konfiguration wird automatisch mitgesendet.",leadSending:"Wird gesendet …",leadError:"Bitte geben Sie Ihre Firma und eine gültige E-Mail-Adresse an.",leadDone:"Vielen Dank — Ihre Konfiguration ist bei uns eingegangen.",reasons:{STANDARD_CHEAPER_LOW_VM:"Standard mit Stacking ist hier günstiger als Datacenter.",DATACENTER_CHEAPER_HIGH_VM:"Datacenter ist bei dieser VM-Anzahl günstiger (unbegrenzte VMs).",USER_CAL_CHEAPER:"User-CALs sind in dieser Konfiguration günstiger als Device-CALs.",DEVICE_CAL_CHEAPER:"Device-CALs sind in dieser Konfiguration günstiger als User-CALs.",SQL_PERCORE_CHEAPER:"Die Core-Lizenzierung ist hier günstiger als Server+CAL.",SQL_SERVERCAL_CHEAPER:"Server+CAL ist hier günstiger als die Core-Lizenzierung."},frag:{base:"Basislizenz",addon:"Zusatzlizenz",packSuffix:"er-Pack",typ:{CSP:"CSP",OEM:"OEM",Volumen:"Volume · Pre-Owned"},cal:{cal_user:"User-CAL",cal_device:"Device-CAL",rds_user:"RDS-User-CAL",rds_device:"RDS-Device-CAL"},sqledition:{sql_std:"Standard Edition",sql_std2:"Standard 2-Core",sql_ent2:"Enterprise 2-Core",sql_cal_user:"User-CAL",sql_cal_device:"Device-CAL"}}},en:{title:"Server license calculator",kicker:"License advisor",helpTitle:"Unsure about licensing?",helpText:"Call us or send us your configuration \u2014 we check it and prepare your quote.",telDeL:"Germany",telDeH:"Toll-free from German landlines",telGrL:"Greece & international",telGrH:"Greek landline rates",helpHours:"German Mon\u2013Fri 9:00\u201317:00, English and Greek Mon\u2013Fri 10:00\u201318:00",poTitle:"Why pre-owned?",poText:"Verified second-hand volume licenses. Lawfully tradable within the EU, perpetual and technically identical to new licenses \u2014 only considerably cheaper.",trust1:"EU-compliant invoice",trust2:"Fast digital delivery",trust3:"Authorized partner",trust4:"Proof of license included",trust5:"Advice in German, English and Greek",sub:"The right, lowest-cost licensing for Windows Server, SQL Server and client access — in line with Microsoft rules.",hiw1_t:"Configure",hiw1_d:"Enter servers (version, CPUs, cores), user/device CALs, RDS and optionally SQL Server.",hiw2_t:"Compare",hiw2_d:"Review the recommended option and compare Volume, OEM and CSP prices side by side.",hiw3_t:"Add to cart",hiw3_d:"Add the complete configuration to your cart with one click — or request a non-binding quote.",leg_csp:"CSP = new license from Microsoft",leg_oem:"OEM = new license (system builder)",leg_vol:"Volume = verified pre-owned license",s_server:"Servers",s_server_d:"Physical servers to be licensed.",addServer:"+ Add server",removeServer:"Remove",version:"Version",cpus:"Processors (CPUs)",cps:"Cores per CPU",vms:"Virtual machines (VMs)",serverN:"Server",s_access:"Client access licenses (CALs)",s_access_d:"Per user or device, valid network-wide.",users:"Users",devices:"Devices",rds:"Remote Desktop access (RDS)",s_sql:"SQL Server",s_sql_d:"Optional. SQL Server is licensed separately.",sqlEnable:"Add SQL Server",edition:"Edition",sqlCores:"SQL cores (total)",sqlUsers:"SQL users",sqlDevices:"SQL devices",s_result:"Your recommendation",recommended:"Recommended",grandTotal:"Grand total (incl. VAT)",grandTotalNet:"Grand total (net)",save:"You save",vsNew:"compared with buying new",pct:"%",viewProduct:"View product in shop",access:"Client access",sql:"SQL Server",cta:"Request a quote",cartTitle:"Order the whole configuration",cmpLabel:"Server license compared",cartScope:"Complete cart",cartBar:"Add to cart",cartNote:"Add the complete configuration to your cart with one click. <b>Pre-Owned</b> are verified second-hand volume licenses \u2014 legally equivalent, perpetual and considerably cheaper. <b>OEM</b> and <b>CSP</b> are new licenses.",cartVolume:"Add pre-owned to cart",cartUnavailable:"not available here",cartClosed:"Ordering is currently unavailable — the shop is temporarily closed.",cartReplaced:"Your previous configuration was replaced.",cartGrossNote:"Cart prices include VAT — it is deducted at checkout once a valid VAT ID has been entered.",cartAdding:"Adding \u2026",cartDone:"In your cart \u2014 opening it now.",cartErr:"That did not work. Please try again.",qty:"qty",disclaimer:"Non-binding assessment based on Microsoft licensing rules. For complex scenarios (failover/HA, virtualization with Software Assurance) we are happy to advise you.",taxInclBtn:"incl. 24 % VAT",taxNetBtn:"net (reverse charge)",taxInclLine:"of which 24 % VAT",taxRemovedLine:"less 24 % VAT",taxNoteIncl:"All prices include 24 % Greek VAT — the same prices as in the shop. Business customers from other EU countries enter their VAT ID at checkout; the VAT is then deducted (reverse charge).",taxNoteNet:"Net prices for business customers from other EU countries. The deduction is applied at checkout once a valid VAT ID has been entered. Customers in Greece pay Greek VAT.",empty:"Enter your server details to see the recommendation.",leadTitle:"Request a quote",leadName:"Name",leadCompany:"Company",leadEmail:"Email",leadSend:"Send request",leadVat:"VAT ID",leadCountry:"Country",leadPhone:"Phone (optional)",leadMessage:"Message (optional)",leadIntro:"Your configuration is sent along automatically.",leadSending:"Sending …",leadError:"Please enter your company and a valid email address.",leadDone:"Thank you — we have received your configuration.",reasons:{STANDARD_CHEAPER_LOW_VM:"Standard with stacking is cheaper here than Datacenter.",DATACENTER_CHEAPER_HIGH_VM:"Datacenter is cheaper at this VM count (unlimited VMs).",USER_CAL_CHEAPER:"User CALs are the cheaper option for this configuration.",DEVICE_CAL_CHEAPER:"Device CALs are the cheaper option for this configuration.",SQL_PERCORE_CHEAPER:"Per-core licensing is cheaper here than Server+CAL.",SQL_SERVERCAL_CHEAPER:"Server+CAL is cheaper here than per-core licensing."},frag:{base:"base license",addon:"add-on license",packSuffix:"-pack",typ:{CSP:"CSP",OEM:"OEM",Volumen:"Volume · Pre-Owned"},cal:{cal_user:"User CAL",cal_device:"Device CAL",rds_user:"RDS User CAL",rds_device:"RDS Device CAL"},sqledition:{sql_std:"Standard Edition",sql_std2:"Standard 2-Core",sql_ent2:"Enterprise 2-Core",sql_cal_user:"User CAL",sql_cal_device:"Device CAL"}}},el:{title:"Υπολογιστής αδειών χρήσης διακομιστών",kicker:"Σύμβουλος αδειών",helpTitle:"Έχετε αμφιβολίες για την αδειοδότηση;",helpText:"Καλέστε μας ή στείλτε μας τη διαμόρφωσή σας — την ελέγχουμε και ετοιμάζουμε την προσφορά σας.",telDeL:"Γερμανία",telDeH:"Χωρίς χρέωση από γερμανικό σταθερό",telGrL:"Ελλάδα & διεθνώς",telGrH:"Χρέωση ελληνικού σταθερού",helpHours:"Γερμανικά Δευ–Παρ 9:00–17:00, Αγγλικά και Ελληνικά Δευ–Παρ 10:00–18:00",poTitle:"Γιατί Pre-Owned;",poText:"Ελεγμένες μεταχειρισμένες άδειες Volume. Νόμιμα εμπορεύσιμες εντός της ΕΕ, μόνιμης διάρκειας και τεχνικά ταυτόσημες με τις νέες — απλώς σημαντικά πιο οικονομικές.",trust1:"Τιμολόγιο σύμφωνο με την ΕΕ",trust2:"Γρήγορη ψηφιακή παράδοση",trust3:"Εξουσιοδοτημένος συνεργάτης",trust4:"Με αποδεικτικό άδειας",trust5:"Υποστήριξη στα Γερμανικά, Αγγλικά και Ελληνικά",sub:"Η σωστή και πιο οικονομική αδειοδότηση για Windows Server, SQL Server και άδειες πρόσβασης (CAL) — σύμφωνα με τους κανόνες της Microsoft.",hiw1_t:"Διαμορφώστε",hiw1_d:"Καταχωρίστε διακομιστές (έκδοση, CPU, πυρήνες), CAL χρηστών/συσκευών, RDS και προαιρετικά SQL Server.",hiw2_t:"Συγκρίνετε",hiw2_d:"Ελέγξτε την προτεινόμενη επιλογή και συγκρίνετε δίπλα-δίπλα τις τιμές Volume, OEM και CSP.",hiw3_t:"Στο καλάθι",hiw3_d:"Προσθέστε όλη τη διαμόρφωση στο καλάθι με ένα κλικ — ή ζητήστε μη δεσμευτική προσφορά.",leg_csp:"CSP = νέα άδεια της Microsoft",leg_oem:"OEM = νέα άδεια (system builder)",leg_vol:"Volume = ελεγμένη άδεια Pre-Owned",s_server:"Διακομιστές",s_server_d:"Φυσικοί διακομιστές προς αδειοδότηση.",addServer:"+ Προσθήκη διακομιστή",removeServer:"Αφαίρεση",version:"Έκδοση",cpus:"Επεξεργαστές (CPU)",cps:"Πυρήνες ανά CPU",vms:"Εικονικές μηχανές (VM)",serverN:"Διακομιστής",s_access:"Άδειες πρόσβασης (CAL)",s_access_d:"Ανά χρήστη ή συσκευή, με ισχύ σε όλο το δίκτυο.",users:"Χρήστες",devices:"Συσκευές",rds:"Πρόσβαση απομακρυσμένης επιφάνειας (RDS)",s_sql:"SQL Server",s_sql_d:"Προαιρετικά. Ο SQL Server αδειοδοτείται ξεχωριστά.",sqlEnable:"Προσθήκη SQL Server",edition:"Έκδοση",sqlCores:"Πυρήνες SQL (σύνολο)",sqlUsers:"Χρήστες SQL",sqlDevices:"Συσκευές SQL",s_result:"Η πρότασή σας",recommended:"Προτεινόμενο",grandTotal:"Γενικό σύνολο (με ΦΠΑ)",grandTotalNet:"Γενικό σύνολο (καθαρό)",save:"Εξοικονομείτε",vsNew:"έναντι της τιμής νέας άδειας",pct:"%",viewProduct:"Προβολή προϊόντος",access:"Άδειες πρόσβασης",sql:"SQL Server",cta:"Αίτημα προσφοράς",cartTitle:"Παραγγελία όλων μαζί",cmpLabel:"Σύγκριση άδειας διακομιστή",cartScope:"Συνολικό καλάθι",cartBar:"Στο καλάθι",cartNote:"Προσθέστε όλη τη διαμόρφωση στο καλάθι με ένα κλικ. Οι <b>Pre-Owned</b> είναι ελεγμένες μεταχειρισμένες άδειες Volume — πλήρως νόμιμες, μόνιμης διάρκειας και σημαντικά πιο οικονομικές. Οι <b>OEM</b> και <b>CSP</b> είναι νέες άδειες.",cartVolume:"Προσθήκη Pre-Owned στο καλάθι",cartUnavailable:"μη διαθέσιμο εδώ",cartClosed:"Η παραγγελία δεν είναι προς το παρόν δυνατή — το κατάστημα είναι προσωρινά κλειστό.",cartReplaced:"Η προηγούμενη διαμόρφωσή σας αντικαταστάθηκε.",cartGrossNote:"Στο καλάθι ισχύουν τιμές με ΦΠΑ — αφαιρείται κατά την παραγγελία, μόλις καταχωριστεί έγκυρο VAT ID.",cartAdding:"Προστίθεται …",cartDone:"Στο καλάθι — το ανοίγουμε.",cartErr:"Δεν ήταν δυνατή η προσθήκη. Προσπαθήστε ξανά.",qty:"τεμ.",disclaimer:"Μη δεσμευτική εκτίμηση βάσει των κανόνων αδειοδότησης της Microsoft. Για σύνθετα σενάρια (failover/HA, εικονικοποίηση με Software Assurance) είμαστε στη διάθεσή σας.",taxInclBtn:"με ΦΠΑ 24 %",taxNetBtn:"καθαρή τιμή (reverse charge)",taxInclLine:"εκ των οποίων ΦΠΑ 24 %",taxRemovedLine:"μείον ΦΠΑ 24 %",taxNoteIncl:"Όλες οι τιμές περιλαμβάνουν ελληνικό ΦΠΑ 24 % — οι ίδιες τιμές με το κατάστημα. Οι επιχειρήσεις από άλλες χώρες της ΕΕ καταχωρούν το VAT ID τους κατά την παραγγελία και ο ΦΠΑ αφαιρείται (reverse charge).",taxNoteNet:"Καθαρές τιμές για επιχειρήσεις από άλλες χώρες της ΕΕ. Η αφαίρεση γίνεται κατά την παραγγελία, μόλις καταχωριστεί έγκυρο VAT ID. Οι πελάτες στην Ελλάδα πληρώνουν ελληνικό ΦΠΑ.",empty:"Εισαγάγετε τα στοιχεία του διακομιστή για να δείτε την πρόταση.",leadTitle:"Αίτημα προσφοράς",leadName:"Όνομα",leadCompany:"Εταιρεία",leadEmail:"Email",leadSend:"Αποστολή αιτήματος",leadVat:"ΑΦΜ / VAT",leadCountry:"Χώρα",leadPhone:"Τηλέφωνο (προαιρετικό)",leadMessage:"Μήνυμα (προαιρετικό)",leadIntro:"Η διαμόρφωσή σας αποστέλλεται αυτόματα.",leadSending:"Αποστολή …",leadError:"Συμπληρώστε την εταιρεία σας και μια έγκυρη διεύθυνση email.",leadDone:"Σας ευχαριστούμε — λάβαμε τη διαμόρφωσή σας.",reasons:{STANDARD_CHEAPER_LOW_VM:"Η Standard με stacking είναι εδώ φθηνότερη από τη Datacenter.",DATACENTER_CHEAPER_HIGH_VM:"Η Datacenter είναι φθηνότερη σε αυτόν τον αριθμό VM (απεριόριστες VM).",USER_CAL_CHEAPER:"Οι User CAL είναι η πιο οικονομική επιλογή για αυτή τη διαμόρφωση.",DEVICE_CAL_CHEAPER:"Οι Device CAL είναι η πιο οικονομική επιλογή για αυτή τη διαμόρφωση.",SQL_PERCORE_CHEAPER:"Η αδειοδότηση ανά πυρήνα είναι εδώ πιο οικονομική από το Server+CAL.",SQL_SERVERCAL_CHEAPER:"Το Server+CAL είναι εδώ πιο οικονομικό από την αδειοδότηση ανά πυρήνα."},frag:{base:"άδεια βάσης",addon:"πρόσθετη άδεια",packSuffix:" τεμ.",typ:{CSP:"CSP",OEM:"OEM",Volumen:"Volume · Pre-Owned"},cal:{cal_user:"User CAL",cal_device:"Device CAL",rds_user:"RDS User CAL",rds_device:"RDS Device CAL"},sqledition:{sql_std:"Standard Edition",sql_std2:"Standard 2-Core",sql_ent2:"Enterprise 2-Core",sql_cal_user:"User CAL",sql_cal_device:"Device CAL"}}}};
/* ---------- Oberflaeche und Ablauf der Seite ---------- */
window.__SRV_START=function(){"use strict";const e=window.__SRV_CATALOG,s=window.__SRV_EKSLUG,t=window.__SRV_I18N;var n=(document.documentElement.lang||"de").slice(0,2).toLowerCase();"en"!==n&&"el"!==n&&(n="de");const r=e=>e%2==0?e:e+1;function a(e,s,t){return[...new Set(e.filter(e=>e.version===s&&e.edition===t&&(String(e.rolle).startsWith("base")||String(e.rolle).startsWith("addon"))).map(e=>e.typ))]}function o(e,s){if(e<=0||!s.length)return{cost:0,items:[]};const t=new Array(e+1).fill(1/0),n=new Array(e+1).fill(null);t[0]=0;for(let r=1;r<=e;r++)for(const e of s){const s=Math.max(0,r-e.cores);t[s]+e.preis<t[r]&&(t[r]=t[s]+e.preis,n[r]=e)}const r={};let a=e;for(;a>0&&n[a];){const e=n[a];r[e.cores]=r[e.cores]||{...e,qty:0},r[e.cores].qty++,a=Math.max(0,a-e.cores)}const o=Object.values(r).sort((e,s)=>s.cores-e.cores),l=o.reduce((e,s)=>e+s.cores*s.qty,0);return{cost:Math.round(100*t[e])/100,items:o,coversCores:l}}function l(e,s,t,n){const r=e.filter(e=>e.version===s&&e.edition===t&&e.typ===n&&null!=e.preis&&null!=e.cores),a=[],o=[];for(const e of r){const s={cores:e.cores,preis:e.preis,rolle:e.rolle,engine_key:e.engine_key,neupreis:e.neupreis};String(e.rolle).startsWith("base")?a.push(s):String(e.rolle).startsWith("addon")&&o.push(s)}return{bases:a,addons:o}}function i(e,s){if(e<=0||!s.length)return{cost:0,items:[]};const t=[...s].sort((e,s)=>s.cores-e.cores),n=new Array(e+1).fill(1/0),r=new Array(e+1).fill(null);n[0]=0;for(let s=1;s<=e;s++)for(const e of t){const t=Math.max(0,s-e.cores);n[t]+e.preis<n[s]&&(n[s]=n[t]+e.preis,r[s]=e)}const a={};let o=e;for(;o>0&&r[o];){const e=r[o];a[e.cores]=a[e.cores]||{...e,qty:0},a[e.cores].qty++,o=Math.max(0,o-e.cores)}return{cost:n[e],items:Object.values(a).sort((e,s)=>s.cores-e.cores)}}function c(e,s,t){let n=null;for(const r of s){const s=i(Math.max(0,e-r.cores),t),a=Math.round(100*(r.preis+s.cost))/100,o=[{...r,qty:1},...s.items],l=r.cores+s.items.reduce((e,s)=>e+s.cores*s.qty,0);(!n||a<n.cost)&&(n={cost:a,items:o,coversCores:l})}if(!n){const s=i(e,t);n={cost:Math.round(100*s.cost)/100,items:s.items,coversCores:e}}return n}function d(e,s){const t=s.version||"2025",n=Math.max(1,s.vms||1),o=function(e){const s=e.cpus||1,t=null!=e.totalCores?e.totalCores:s*(e.coresPerCpu||0);return r(Math.max(16,t,8*s))}(s),i=Math.max(1,Math.ceil(n/2)),d=o*i,u=o,p=[];for(const s of["Standard","Datacenter"]){const n="Standard"===s?d:u;for(const r of a(e,t,s)){const{bases:a,addons:o}=l(e,t,s,r),d=c(n,a,o);d.cost>0&&p.push({edition:s,typ:r,coresNeeded:n,cost:d.cost,items:d.items,stdSets:"Standard"===s?i:null})}}p.sort((e,s)=>e.cost-s.cost);const v=p[0],m=e=>p.filter(s=>s.edition===e).sort((e,s)=>e.cost-s.cost)[0]||null,g=v.edition,f=p.find(e=>e.edition===g&&"Volumen"===e.typ),h=p.find(e=>e.edition===g&&"CSP"===e.typ),y=f&&h&&h.cost>0?{absolute:Math.round(100*(h.cost-f.cost))/100,prozent:Math.round(100*(1-f.cost/h.cost))}:null;return{licensedCores:o,vms:n,stdSets:i,reasonKey:"Datacenter"===v.edition?"DATACENTER_CHEAPER_HIGH_VM":"STANDARD_CHEAPER_LOW_VM",recommended:v,alternatives:p.slice(1),editionCompare:{Standard:m("Standard"),Datacenter:m("Datacenter")},preOwnedSavings:y}}function u(e,s,t,k){const _a=e.filter(e=>e.version===s&&"CAL"===e.edition&&e.rolle===t&&null!=e.preis&&e.pack),_b=k?_a.filter(e=>e.typ===k):_a;return (_b.length?_b:_a).map(e=>({cores:e.pack,preis:e.preis,rolle:e.rolle,engine_key:e.engine_key})).sort((e,s)=>s.cores-e.cores)}function p(e,s,t,n){return e.find(e=>e.version===s&&"SQL"===e.edition&&e.rolle===t&&e.typ===n)||null}function v(e,s){const t=(e.servers||[]).map(e=>({input:e,...d(s,e)})),n=Math.round(100*t.reduce((e,s)=>e+s.recommended.cost,0))/100;let a=null;e.cals&&(e.cals.users||e.cals.devices)&&(a=function(e,{version:s="2025",users:t=0,devices:n=0,rds:r=!1,typ:k=""}){const a=o(t,u(e,s,"cal_user",k)),l=o(n,u(e,s,"cal_device",k)),i=a.cost<=l.cost&&t>0||0===n?"user":"device",c="user"===i?a:l,d="user"===i?t:n;let p=null;r&&(p={count:d,...o(d,u(e,s,"user"===i?"rds_user":"rds_device",k))});const v=Math.round(100*(c.cost+(p?p.cost:0)))/100;return{basis:i,reasonKey:"user"===i?"USER_CAL_CHEAPER":"DEVICE_CAL_CHEAPER",count:d,accessCals:c,rds:p,compare:{user:a.cost,device:l.cost},cost:v}}(s,Object.assign({},e.cals,{typ:(t[0]&&t[0].recommended&&t[0].recommended.typ)||""})));let l=null;return e.sql&&e.sql.enabled&&(l=function(e,{version:s="2025",edition:t="Standard",cpus:n=1,totalCores:a=0,users:o=0,devices:l=0,typ:i="Volumen"}){const c=r(Math.max(4*n,a)),d=p(e,s,"Enterprise"===t?"sql_ent2":"sql_std2",i),u=d?{cores:c,packs:Math.ceil(c/2),preisJe:d.preis,cost:Math.round(Math.ceil(c/2)*d.preis*100)/100,neupreis:d.neupreis,engine_key:d.engine_key}:null;let v=null;if("Standard"===t){const t=p(e,s,"sql_std",i),n=p(e,s,"sql_cal_user",i),r=p(e,s,"sql_cal_device",i);if(t&&n&&r){const e=o>0&&(o<=l||0===l)?"user":"device",s="user"===e?o:l,a="user"===e?n.preis:r.preis,i=Math.round(100*(t.preis+s*a))/100;v={server:t.preis,calBasis:e,calCount:s,calPrice:a,cost:i,engine_key:t.engine_key,calEngineKey:"user"===e?n.engine_key:r.engine_key}}}const m=[];return u&&m.push({modell:"per_core",...u}),v&&m.push({modell:"server_cal",...v}),m.sort((e,s)=>e.cost-s.cost),{edition:t,typ:i,gewaehlt:m[0]||null,alternativen:m.slice(1),reasonKey:m[0]?"per_core"===m[0].modell?"SQL_PERCORE_CHEAPER":"SQL_SERVERCAL_CHEAPER":"SQL_NO_OPTION"}}(s,e.sql)),{servers:t,serverTotal:n,cals:a,sql:l,grandTotal:Math.round(100*(n+(a?a.cost:0)+(l&&l.gewaehlt?l.gewaehlt.cost:0)))/100}}function m(e){const t=s[e];return t?"https://softano.eu"+("en"===f.lang?"":"/"+f.lang)+"/products/"+t:null}const g={};e.forEach(e=>g[e.engine_key]=e);const f={lang:n,netto:!1,servers:[{version:"2025",cpus:2,coresPerCpu:8,vms:2}],last:null},h=e=>document.querySelector(e),y=e=>[...document.querySelectorAll(e)],C=()=>t[f.lang],$=e=>null==e?"—":new Intl.NumberFormat("en"===f.lang?"en-US":"de-DE",{style:"currency",currency:"EUR"}).format(e);function q(e){const s=C().frag,t=e.version,n=e.edition,r=e.typ,a=e.rolle,o=(s.typ[r]||"").split(" · ")[0];if("CAL"===n){const n=e.pack>1?` ${e.pack}${s.packSuffix}`:"";return`Windows Server ${t} ${s.cal[a]}${n}`}if("SQL"===n)return`SQL Server ${t} ${s.sqledition[a]||a} ${o}`;if("Essentials"===n)return`Windows Server ${t} Essentials ${o}`;const l=a.startsWith("addon")?" Add-On":"";return`Windows Server ${t} ${n} ${e.cores}-Core${l} ${o}`}function _(e,s){const t=C();return`<div class="srv" data-i="${s}">\n  ${f.servers.length>1?`<button class="rm" data-rm="${s}">${t.removeServer}</button>`:""}\n  <div class="tag">${t.serverN} ${s+1}</div>\n  <div class="fields">\n   <div class="f"><label>${t.version}</label><select data-k="version">${["2025","2022","2019"].map(s=>`<option ${e.version==s?"selected":""}>${s}</option>`).join("")}</select></div>\n   <div class="f"><label>${t.vms}</label><input type="number" min="1" data-k="vms" value="${e.vms}"></div>\n   <div class="f"><label>${t.cpus}</label><input type="number" min="1" data-k="cpus" value="${e.cpus}"></div>\n   <div class="f"><label>${t.cps}</label><input type="number" min="1" data-k="coresPerCpu" value="${e.coresPerCpu}"></div>\n  </div></div>`}function E(){const e=h("#sqlEnable").checked?{enabled:!0,version:h("#sqlVersion").value,edition:h("#sqlEdition").value,cpus:+h("#sqlCpus").value||1,totalCores:+h("#sqlCores").value||0,users:+h("#sqlUsers").value||0,devices:+h("#sqlDevices").value||0,typ:"Volumen"}:null;return{servers:f.servers.map(e=>({version:e.version,cpus:+e.cpus||1,coresPerCpu:+e.coresPerCpu||1,vms:+e.vms||1})),cals:{version:f.servers[0]?.version||"2025",users:+h("#users").value||0,devices:+h("#devices").value||0,rds:h("#rds").checked},sql:e}}function S(e){return e.map(e=>{const s=g[e.engine_key]||e,t=m(e.engine_key);return`<div class="li">${t?`<a class="n plink" href="${t}" target="_blank" rel="noopener" title="${C().viewProduct}">${q(s)} <span class="ext">↗</span></a>`:`<span class="n">${q(s)}</span>`}<span class="q mono">${e.qty}&times; ${$(e.preis)}</span></div>`}).join("")}function b(){const s=C(),t=E(),n=v(t,e);f.last={inp:t,r:n};let r="";const a=n.servers[0];if(r+=`<div class="rec"><span class="lab">${s.recommended}</span>\n   <div class="big mono">${$(n.grandTotal)}</div>\n   <div class="verdict">${s.reasons[a.reasonKey]||""}</div>\n   ${a.preOwnedSavings?`<span class="save-badge">${s.save} ${a.preOwnedSavings.prozent}${s.pct} ${s.vsNew}</span>`:""}\n </div>`,n.servers.forEach((e,t)=>{const n=e.recommended;r+=`<div class="block"><h3><span>${s.serverN} ${t+1}: ${n.edition} · ${C().frag.typ[n.typ]}</span><span class="mono">${$(n.cost)}</span></h3>\n    ${S(n.items)}\n    <div class="cmp-lab">${C().cmpLabel}</div><div class="cmp">${["Volumen","OEM","CSP"].map(s=>{e.editionCompare[n.edition];const t=[e.recommended,...e.alternatives].find(e=>e.edition===n.edition&&e.typ===s);return t?`<div class="${s===n.typ?"win":""}"><div class="t">${C().frag.typ[s].split(" ")[0]}</div><div class="v mono">${$(t.cost)}</div></div>`:""}).join("")}</div>\n  </div>`}),n.cals&&(r+=`<div class="block"><h3><span>${s.access} · ${"user"===n.cals.basis?s.users:s.devices}</span><span class="mono">${$(n.cals.cost)}</span></h3>\n   <div class="verdict" style="font-size:12px;margin-bottom:6px">${s.reasons[n.cals.reasonKey]}</div>\n   ${S(n.cals.accessCals.items)}${n.cals.rds?S(n.cals.rds.items):""}</div>`),n.sql&&n.sql.gewaehlt){const e=n.sql.gewaehlt,t=m(e.engine_key),a="server_cal"===e.modell?[{engine_key:e.engine_key,qty:1,preis:e.server}].concat(e.calCount>0?[{engine_key:e.calEngineKey,qty:e.calCount,preis:e.calPrice}]:[]):[{engine_key:e.engine_key,qty:e.packs,preis:e.preisJe}];r+=`<div class="block"><h3>${t?`<a class="plink" href="${t}" target="_blank" rel="noopener" title="${s.viewProduct}">${s.sql} · ${n.sql.edition} <span class="ext">↗</span></a>`:`<span>${s.sql} · ${n.sql.edition}</span>`}<span class="mono">${$(e.cost)}</span></h3>\n   ${S(a)}\n   <div class="verdict" style="font-size:12px">${s.reasons[n.sql.reasonKey]}</div></div>`}/* Der Shop fuehrt Bruttopreise, also zeigt der Rechner brutto. Daneben laesst sich einblenden, was davon Steuer ist - abgezogen wird sie aber erst in der Kasse, nach Pruefung der USt-IdNr. */const brutto=n.grandTotal,steuer=Math.round(brutto*SRV_MWST/(1+SRV_MWST)*100)/100,netto=Math.round((brutto-steuer)*100)/100,zeigen=f.netto?netto:brutto;r+=`<div class="taxsel"><button id="taxBrutto" class="${f.netto?"":"on"}">${s.taxInclBtn}</button><button id="taxNetto" class="${f.netto?"on":""}">${s.taxNetBtn}</button></div>`,r+=`<div class="gt"><span>${f.netto?s.grandTotalNet:s.grandTotal}</span><span class="mono">${$(zeigen)}</span></div>`,r+=`<div class="gt" style="font-weight:500;font-size:13px;border-top:0;margin-top:4px;padding-top:4px"><span>${f.netto?s.taxRemovedLine:s.taxInclLine}</span><span class="mono">${f.netto?"\u2212 ":""}${$(steuer)}</span></div>`,r+=`<p class="disc" style="margin-top:6px;font-size:11px;opacity:.85">${f.netto?s.taxNoteNet:s.taxNoteIncl}</p>\n   ${window.__SRV_KORB?window.__SRV_KORB.block():""}<button class="cta cta-leise" id="ctaBtn">${s.cta}</button>\n   <p class="disc">${s.disclaimer}</p>`,h("#resultBody").innerHTML=r,h("#mbarTotal").textContent=$(zeigen),h("#ctaBtn").onclick=k,window.__SRV_KORB&&window.__SRV_KORB.binden()}function k(){h("#leadForm").classList.remove("hide"),h("#leadDone").classList.add("hide");const e=h("#leadErr");e&&(e.textContent="",e.classList.add("hide")),h("#leadDlg").showModal()}function x(){const s=C(),t=f.last&&f.last.inp||E(),n=f.last&&f.last.r||v(t,e),r=[...new Set(t.servers.map(e=>e.version))].join(", "),a=t.servers.map(e=>(+e.cpus||1)*(+e.coresPerCpu||1)).join(", "),o=[...new Set(n.servers.map(e=>e.recommended.edition))].join(", ");let l=[];n.servers.forEach((e,s)=>{const t=e.recommended;l.push("Server "+(s+1)+": "+t.edition+" · "+C().frag.typ[t.typ]+" — "+$(t.cost)),t.items.forEach(e=>{const s=g[e.engine_key]||e;l.push("   "+e.qty+"× "+q(s)+" ("+$(e.preis)+")")})}),n.cals&&(l.push("Zugriff ("+("user"===n.cals.basis?s.users:s.devices)+") — "+$(n.cals.cost)),[...n.cals.accessCals&&n.cals.accessCals.items||[],...n.cals.rds&&n.cals.rds.items||[]].forEach(e=>{const s=g[e.engine_key]||e;l.push("   "+e.qty+"× "+q(s)+" ("+$(e.preis)+")")})),n.sql&&n.sql.gewaehlt&&l.push("SQL Server "+n.sql.edition+" — "+$(n.sql.gewaehlt.cost)),l.push("Gesamt (brutto, inkl. MwSt.): "+$(n.grandTotal)),l.push("Richtpreis bei 10 % Nachlass: "+$(function(e){const s=e=>Math.round(20*(parseFloat(e)||0))/20,t=e=>s(.9*(+e||0)),n=e=>{const s=g[e];return s?s.preis:0};let r=0;if(e.servers.forEach(e=>e.recommended.items.forEach(e=>{r+=e.qty*t(n(e.engine_key))})),e.cals&&[...e.cals.accessCals&&e.cals.accessCals.items||[],...e.cals.rds&&e.cals.rds.items||[]].forEach(e=>{r+=e.qty*t(n(e.engine_key))}),e.sql&&e.sql.gewaehlt){const s=e.sql.gewaehlt;"per_core"===s.modell?r+=s.packs*t(n(s.engine_key)):(r+=1*t(n(s.engine_key)),s.calCount>0&&(r+=s.calCount*t(n(s.calEngineKey))))}return s(r)}(n)));const i=h("#lMessage")?h("#lMessage").value.trim():"",c=(i?i+"\n\n":"")+"— Konfiguration (Serverrechner) —\n"+l.join("\n");return{action:"submitRequest",name:h("#lName").value.trim(),company:h("#lCompany").value.trim(),email:h("#lEmail").value.trim(),vat:h("#lVat")?h("#lVat").value.trim():"",country:h("#lCountry")?h("#lCountry").value.trim():"",phone:h("#lPhone")?h("#lPhone").value.trim():"",servers:t.servers.length,coresPerServer:a,serverEdition:o,serverVersion:r,users:t.cals?t.cals.users:"",devices:t.cals?t.cals.devices:"",remoteDesktop:t.cals&&t.cals.rds?"Ja":"Nein",rdsUsers:t.cals&&t.cals.rds&&(t.cals.users||t.cals.devices)||"",sqlServer:t.sql?"Ja":"Nein",sqlEdition:t.sql?t.sql.edition:"",sqlVersion:t.sql?t.sql.version:"",sqlCores:t.sql?t.sql.totalCores:"",sqlUsers:t.sql?t.sql.users:"",sqlDevices:t.sql?t.sql.devices:"",message:c,language:f.lang}}function w(){h("#servers").innerHTML=f.servers.map(_).join(""),y("[data-i18n]").forEach(e=>{const s=C()[e.dataset.i18n];"string"==typeof s&&(e.textContent=s)}),y(".langs button").forEach(e=>e.classList.toggle("on",e.dataset.lang===f.lang)),(function(w){w&&w.setAttribute("lang",f.lang)})(h("#sof-rechner")),b()}function L(){w()}document.addEventListener("input",e=>{const s=e.target.closest(".srv");if(s){const t=+s.dataset.i,n=e.target.dataset.k;if(n)return f.servers[t][n]=e.target.value,void b()}["users","devices","sqlCores","sqlCpus","sqlUsers","sqlDevices"].includes(e.target.id)&&b()}),document.addEventListener("change",e=>{if(e.target.dataset.k){const s=e.target.closest(".srv");f.servers[+s.dataset.i][e.target.dataset.k]=e.target.value,b()}"rds"===e.target.id&&b(),"sqlEnable"===e.target.id&&(h("#sqlFields").classList.toggle("hide",!e.target.checked),b()),["sqlVersion","sqlEdition"].includes(e.target.id)&&b()}),document.addEventListener("click",e=>{"addServer"===e.target.id&&(f.servers.push({version:"2025",cpus:2,coresPerCpu:8,vms:2}),w()),null!=e.target.dataset.rm&&(f.servers.splice(+e.target.dataset.rm,1),w()),e.target.dataset.lang&&(f.lang=e.target.dataset.lang,w()),"taxBrutto"===e.target.id&&(f.netto=!1,b()),"taxNetto"===e.target.id&&(f.netto=!0,b()),"leadClose"===e.target.id&&h("#leadDlg").close(),"mbarCta"===e.target.id&&(window.__SRV_KORB&&window.__SRV_KORB.ausloesen("Volumen")||k()),"leadSend"===e.target.id&&function(){const e=C(),s=h("#lEmail").value.trim(),t=h("#lCompany").value.trim(),n=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s),r=h("#leadErr");if(!t||!n)return void(r&&(r.textContent=e.leadError,r.classList.remove("hide")));r&&(r.textContent="",r.classList.add("hide"));const a=h("#leadSend");a.disabled=!0;const o=a.textContent;a.textContent=e.leadSending,fetch("https://script.google.com/macros/s/AKfycbzfwHHT_mcwVDmQvL5wl2U-j1dS5_CAmr5hiiQWe2nGqO13PPzexukEk-ZZl2plfJxH/exec",{method:"POST",mode:"no-cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(x())}).then(()=>{h("#leadForm").classList.add("hide"),h("#leadDone").classList.remove("hide")}).catch(()=>{r&&(r.textContent=e.leadError,r.classList.remove("hide"))}).finally(()=>{a.disabled=!1,a.textContent=o})}()}),window.__SRV_ENGINE={rechnen:v,katalog:e,karte:g,name:q,pfad:m,geld:$,worte:C,zustand:f,eingabe:E,neu:b};document.getElementById("servers")?L():document.addEventListener("DOMContentLoaded",L)};
