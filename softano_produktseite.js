/* Softano - Hardware-Produktseite zurechtruecken
 *
 * Zwei Eingriffe, beide am 18.12.2026 mit Stergios entschieden:
 *
 * 1. ERSTER BESCHREIBUNGSABSCHNITT OFFEN
 *    Die Beschreibung gliedert sich in acht <details>. Der erste,
 *    "Technische Daten", traegt in der Quelle ein open-Attribut -- nur
 *    kommt es nie beim Kunden an: Ecwid raeumt die Beschreibung beim
 *    Rendern auf und laesst an <details> einzig style stehen (geprueft
 *    mit open UND open="open").
 *    ⚠ Ecwid SCHLIESST den Abschnitt ausserdem wieder, nachdem wir ihn
 *    geoeffnet haben. Drei Anlaeufe scheiterten daran, dass sie nur
 *    einmal zugriffen. Darum wird hier eine halbe Minute lang alle
 *    500 ms nachgesetzt. Aufgehoert wird nur, wenn der KUNDE selbst auf
 *    die Ueberschrift klickt.
 *
 * 2. KERNDATEN NACH OBEN
 *    Die sechs Kacheln (Sockel, Kerne, Speicher, Laufwerke, Bauform,
 *    Garantie) standen erst nach rund 1.600 px. Sie wandern unter das
 *    Produktbild, wo bisher Leerraum war.
 *    ⚠ VERSCHOBEN, NICHT KOPIERT. Die Daten bleiben an einer Stelle
 *    gepflegt -- in der Produktbeschreibung. Eine zweite Quelle im Skript
 *    waere beim naechsten Modellwechsel sofort veraltet.
 *
 * Ausserdem bekommt der Seitenrahmen Klassen, an denen das CSS haengt:
 *   sof-hwseite  auf jeder Hardwareseite
 *   sof-hwflach  nur dort, wo das Geraet FLACH ist
 *
 * ⚠ Die zweite Klasse ist noetig, weil das flache Bildfeld mit
 * object-fit:cover arbeitet: Was ueber 258 px hinausragt, wird
 * abgeschnitten. Bei einem Rack-Server ist das nur leerer Raum, bei
 * einem TOWER waere es das halbe Geraet -- am T330 (50205) live gesehen:
 * Kopf und Fuss fehlten.
 * Entschieden wird am PRODUKTTITEL, nicht an der Bauform-Kachel: die
 * 21 Storage-Geraete fuehren gar keine Bauform-Kachel (am D6020 / 51309
 * live gesehen -- es blieb ohne flaches Feld, obwohl es ein 5U Shelf ist).
 * Der Titel dagegen nennt die Bauform bei jedem Artikel. Gegengeprueft
 * ueber alle 119 Artikel in allen drei Sprachen: 93 flach und 26 Tower,
 * je 0 Fehler.
 */
(function () {
  "use strict";

  var DAUER = 30000;
  var TAKT = 500;

  function abschnittOffen() {
    var w = document.querySelector(".product-details__product-description");
    if (!w) return;
    var d = w.querySelector("details");
    if (!d) return;
    if (!d.__sofHorcht) {
      d.__sofHorcht = true;
      var s = d.querySelector("summary");
      if (s) s.addEventListener("click", function () { d.__sofKunde = true; });
    }
    if (d.__sofKunde) return;
    if (!d.open) d.open = true;
  }

  function kerndatenHoch() {
    var w = document.querySelector(".product-details__product-description");
    if (!w) return;
    var erste = w.querySelector(".sof-kachel");
    if (!erste) return;
    var gruppe = erste.parentElement;
    if (!gruppe || gruppe.__sofOben) return;

    var galerie = document.querySelector(".product-details__gallery");
    if (!galerie) return;

    gruppe.__sofOben = true;
    gruppe.classList.add("sof-kerndaten-oben");
    // ⚠ IN die Galerie, nicht dahinter: die Galerie ist float:left mit
    // 747 px Breite. Dahinter gesetzt landete die Gruppe NEBEN dem Bild
    // in den restlichen 373 px, wo die Sidebar steht. Innerhalb der
    // Galerie steht sie unter dem Bild und nimmt dessen Breite.
    galerie.appendChild(gruppe);

    var seite = galerie.closest(".product-details") || document.body;
    seite.classList.add("sof-hwseite");

    // flach oder hoch? Der Produkttitel entscheidet.
    var h1 = document.querySelector(".product-details__product-title");
    var titel = (h1 ? h1.textContent : "") + " " + (document.title || "");
    var FLACH = /\d+\s*U\b|Rack|Array|Shelf|Enclosure|Geh\u00e4use|\u03a0\u03b5\u03c1\u03af\u03b2\u03bb\u03b7\u03bc\u03b1|\u03a3\u03c5\u03c3\u03c4\u03bf\u03b9\u03c7/i;
    // Im Zweifel NICHT flach: ein zu hohes Feld ist haesslich, ein
    // abgeschnittenes Geraet ist falsch.
    if (!/Tower/i.test(titel) && FLACH.test(titel)) seite.classList.add("sof-hwflach");

    /* 19.12.2026, Stergios: Bei Switches und Grafikkarten war unter dem Bild
       eine grosse Luecke, und das Serverbild wirkte "zu maechtig".
       - Switches (55xxx) sind alle flach -- ihr Titel nennt aber keine
         Bauform, darum hier an der Artikelnummer. Geprueft: bei allen 16
         liegt das Geraet samt Schein im sichtbaren Mittelstreifen.
       - Grafikkarten (59xxx) liegen schraeg im Bild und passen nicht in
         den 258-px-Streifen; sie bekommen ein mittelhohes Feld (520 px)
         mit object-fit:contain, damit nichts abgeschnitten wird.
       - Server (50xxx/51xxx): Bild um 13 % kleiner. */
    var sku = document.querySelector(".product-details__product-sku");
    var nr = ((sku ? sku.textContent : "").match(/(\d{5})/) || [])[1] || "";
    if (/^55\d{3}$/.test(nr)) { seite.classList.add("sof-hwflach"); seite.classList.add("sof-hwswitch"); }
    if (/^59\d{3}$/.test(nr)) { seite.classList.add("sof-hwflach"); seite.classList.add("sof-hwmittel"); }
    if (/^5[01]\d{3}$/.test(nr)) seite.classList.add("sof-hwserver");
    bildfeldStil();
  }

  function bildfeldStil() {
    if (document.getElementById("sof-bildfeld-stil")) return;
    var st = document.createElement("style");
    st.id = "sof-bildfeld-stil";
    /* Hoehen so gewaehlt, dass Bild + Kacheln links etwa so hoch sind wie
       Preis + offenes Formular rechts (live gemessen 19.12.2026). Switches
       behalten object-fit:cover aus dem flachen Feld -- das Geraet liegt
       bei allen 16 im mittleren Streifen; Karten brauchen contain. */
    function feld(k, h) {
      var M = ".product-details." + k + " ";
      return [M + ".details-gallery__images", M + ".details-gallery__image", M + ".details-gallery__image-wrapper",
              M + ".details-gallery__image-wrapper-inner", M + ".details-gallery__main-image-wrapper",
              M + ".details-gallery__picture"].join(",") + "{height:" + h + "px !important;}";
    }
    var M = ".product-details.sof-hwmittel ";
    st.textContent = feld("sof-hwmittel", 520) + feld("sof-hwswitch", 400) +
      M + ".details-gallery__picture{object-fit:contain !important;}" +
      ".product-details.sof-hwserver .details-gallery__picture{transform:scale(.87);}";
    (document.head || document.documentElement).appendChild(st);
  }

  function versorgen() {
    abschnittOffen();
    kerndatenHoch();
    konfiguratorNachHinten();
    sprungleiste();
    konfigKnopf();
    leisteEinpassen();
    empfTitel();
    kaestenLinks();
    garanHinweis();
  }

  /* 20.12.2026, Stergios: Das EU-Garantielabel (GARAN) gilt bei Artikeln
     „Neu oder Refurbished“ nur fuer Neugeraete. Rechts neben das Label, das
     Ecwid selbst zeichnet, kommt deshalb ein kurzer Hinweis. Nur wenn das
     Label da ist UND der Zustand beides nennt. */
  function garanHinweis() {
    var b = document.querySelector(".product-details__general-info-eu-guarantee-label-button");
    if (!b) return;
    var nach = b.nextElementSibling;
    if (nach && nach.classList.contains("sof-garan-hinweis")) return;
    var werte = [].map.call(document.querySelectorAll(".details-product-attribute__value"),
                            function (e) { return e.textContent; });
    var gemischt = werte.some(function (t) { return /Refurbished/.test(t) && /(Neu|New|Καινούρ)/.test(t); });
    if (!gemischt) return;
    var T = {
      de: "Herstellergarantie \u2013 gilt nur f\u00fcr Neuger\u00e4te. Refurbished Ger\u00e4te erhalten unsere eigene Garantie.",
      en: "Manufacturer\u2019s warranty \u2013 applies to new units only. Refurbished units carry our own warranty.",
      el: "\u0395\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03ba\u03b1\u03c4\u03b1\u03c3\u03ba\u03b5\u03c5\u03b1\u03c3\u03c4\u03ae \u2013 \u03b9\u03c3\u03c7\u03cd\u03b5\u03b9 \u03bc\u03cc\u03bd\u03bf \u03b3\u03b9\u03b1 \u03ba\u03b1\u03b9\u03bd\u03bf\u03cd\u03c1\u03b9\u03b5\u03c2 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ad\u03c2. \u039f\u03b9 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ad\u03c2 refurbished \u03ad\u03c7\u03bf\u03c5\u03bd \u03c4\u03b7 \u03b4\u03b9\u03ba\u03ae \u03bc\u03b1\u03c2 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7."
    };
    b.style.display = "inline-block";
    b.style.verticalAlign = "middle";
    var s = document.createElement("span");
    s.className = "sof-garan-hinweis";
    s.textContent = T[sprache()] || T.en;
    s.style.cssText = "display:inline-block;vertical-align:middle;max-width:560px;margin:8px 0 8px 18px;" +
      "font-size:13px;line-height:1.55;color:#5f6368;text-align:justify;hyphens:auto;-webkit-hyphens:auto;";
    b.parentNode.insertBefore(s, b.nextSibling);
  }

  /* 19.12.2026, Stergios: Bei Switches und Grafikkarten ist rechts das
     Anfrageformular offen und damit hoeher als Bild + Kacheln links.
     Ansprechpartner- und Unterlagen-Kasten (aus softano_trust.js) ruecken
     deshalb dort in die linke Spalte unter die Kacheln, nebeneinander.
     Nur am Computer: auf dem Handy stehen die Spalten untereinander, da
     gehoeren die Kaesten weiter hinter Preis und Formular. */
  function kaestenLinks() {
    var seite = document.querySelector(".product-details.sof-hwswitch, .product-details.sof-hwmittel");
    if (!seite) return;
    if (!(window.matchMedia && window.matchMedia("(min-width: 1000px)").matches)) return;
    var galerie = seite.querySelector(".product-details__gallery");
    var reihe = seite.querySelector(".sof-b-reihe");
    if (!galerie || !reihe || reihe.parentNode === galerie) return;
    galerie.appendChild(reihe);
    function setz(e, k, v) { if (e) e.style.setProperty(k, v, "important"); }
    setz(reihe, "margin-top", "24px"); setz(reihe, "margin-bottom", "0");
    setz(reihe, "display", "flex"); setz(reihe, "flex-wrap", "nowrap"); setz(reihe, "gap", "12px");
    var karte = reihe.querySelector(".sof-b-card"), doku = reihe.querySelector(".sof-d-card");
    setz(karte, "flex", "1 1 auto"); setz(karte, "min-width", "0"); setz(karte, "width", "auto");
    setz(doku, "flex", "0 0 250px"); setz(doku, "width", "250px");
    /* Der Abstand von 92 px unter dem Kasten glich das margin-top:-60px
       der Beschreibung aus; ohne den Kasten davor bekommt sie 0. */
    setz(seite.querySelector(".product-details__description"), "margin-top", "0");
  }

  /* -------------------------------------------------- Sprungleiste
 * Die Seite ist auch nach dem Verschlanken ueber 6.000 px hoch. Mit der
 * Beschreibung vor dem Konfigurator laege der bei rund 5.400 px -- zu weit
 * zum Scrollen. Die Leiste klebt unter dem Kopf und bringt jeden Abschnitt
 * und den Konfigurator in einen Klick.
 *
 * Die Eintraege kommen aus den Abschnitten selbst, nicht aus einer Liste im
 * Skript: so stimmen sie in allen drei Sprachen, ohne dass hier etwas
 * uebersetzt werden muss. Nur das Wort fuer den Konfigurator steht hier.
 */
var KONFIG_WORT = { de: "Konfigurieren", en: "Configure", el: "\u0394\u03b9\u03b1\u03bc\u03cc\u03c1\u03c6\u03c9\u03c3\u03b7" };

/* Kurznamen fuer die Leiste.
 * Die vollen Ueberschriften brauchen zusammen rund 1.380 px -- bei 1.120 px
 * Inhaltsbreite laufen 265 px ueber den Rand, und ausgerechnet
 * "Konfigurieren" stand ganz rechts ausserhalb. Allein
 * "Was Sie bei der Auswahl beachten sollten" misst 200 px.
 * Die Ueberschriften in der Beschreibung bleiben lang -- nur die Leiste
 * kuerzt. Alle acht sind in allen 119 Artikeln wortgleich, deshalb genuegt
 * eine feste Tabelle; eine unbekannte Ueberschrift behaelt ihren vollen Namen.
 */
var KURZ = {
  de: { "Technische Daten": "Technische Daten",
        "\u00dcberblick": "\u00dcberblick",
        "Zustand und Herkunft": "Zustand",
        "Was Sie bei der Auswahl beachten sollten": "Auswahl",
        "Garantie nach Ihrer Wahl": "Garantie",
        "Was erhalten Sie?": "Lieferumfang",
        "Versand und Lieferzeit": "Versand",
        "Ihre Softano-Vorteile": "Vorteile" },
  en: { "Technical specifications": "Specifications",
        "Overview": "Overview",
        "Condition and origin": "Condition",
        "What to consider when choosing": "Choosing",
        "Warranty of your choice": "Warranty",
        "What you receive": "What's included",
        "Shipping and delivery": "Shipping",
        "Your Softano advantages": "Advantages" },
  el: { "\u03a4\u03b5\u03c7\u03bd\u03b9\u03ba\u03ac \u03c7\u03b1\u03c1\u03b1\u03ba\u03c4\u03b7\u03c1\u03b9\u03c3\u03c4\u03b9\u03ba\u03ac": "\u03a7\u03b1\u03c1\u03b1\u03ba\u03c4\u03b7\u03c1\u03b9\u03c3\u03c4\u03b9\u03ba\u03ac",
        "\u0395\u03c0\u03b9\u03c3\u03ba\u03cc\u03c0\u03b7\u03c3\u03b7": "\u0395\u03c0\u03b9\u03c3\u03ba\u03cc\u03c0\u03b7\u03c3\u03b7",
        "\u039a\u03b1\u03c4\u03ac\u03c3\u03c4\u03b1\u03c3\u03b7 \u03ba\u03b1\u03b9 \u03c0\u03c1\u03bf\u03ad\u03bb\u03b5\u03c5\u03c3\u03b7": "\u039a\u03b1\u03c4\u03ac\u03c3\u03c4\u03b1\u03c3\u03b7",
        "\u03a4\u03b9 \u03bd\u03b1 \u03c0\u03c1\u03bf\u03c3\u03ad\u03be\u03b5\u03c4\u03b5 \u03ba\u03b1\u03c4\u03ac \u03c4\u03b7\u03bd \u03b5\u03c0\u03b9\u03bb\u03bf\u03b3\u03ae": "\u0395\u03c0\u03b9\u03bb\u03bf\u03b3\u03ae",
        "\u0395\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03ba\u03b1\u03c4\u2019 \u03b5\u03c0\u03b9\u03bb\u03bf\u03b3\u03ae\u03bd \u03c3\u03b1\u03c2": "\u0395\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7",
        "\u03a4\u03b9 \u03bb\u03b1\u03bc\u03b2\u03ac\u03bd\u03b5\u03c4\u03b5": "\u03a0\u03b5\u03c1\u03b9\u03b5\u03c7\u03cc\u03bc\u03b5\u03bd\u03bf",
        "\u0391\u03c0\u03bf\u03c3\u03c4\u03bf\u03bb\u03ae \u03ba\u03b1\u03b9 \u03c0\u03b1\u03c1\u03ac\u03b4\u03bf\u03c3\u03b7": "\u0391\u03c0\u03bf\u03c3\u03c4\u03bf\u03bb\u03ae",
        "\u03a4\u03b1 \u03c0\u03bb\u03b5\u03bf\u03bd\u03b5\u03ba\u03c4\u03ae\u03bc\u03b1\u03c4\u03b1 \u03c4\u03b7\u03c2 Softano": "\u03a0\u03bb\u03b5\u03bf\u03bd\u03b5\u03ba\u03c4\u03ae\u03bc\u03b1\u03c4\u03b1" }
};

/* Ueberschrift ueber den Produktempfehlungen.
 * Ecwid setzt dort "Das koennte Ihnen auch gefallen" -- eine Zeile aus den
 * Shop-Labels, die fuer ALLE Seiten gilt. Bei Lizenzen passt sie, bei
 * Servern klingt sie nach Geschmacksfrage statt nach technischer
 * Nachbarschaft. Die Labels zu aendern wuerde auch die Softwareseiten
 * treffen, deshalb wird der Text hier nur auf Hardwareseiten ersetzt.
 */
var EMPF_TITEL = {
  de: "\u00c4hnliche Modelle",
  en: "Similar models",
  el: "\u03a0\u03b1\u03c1\u03cc\u03bc\u03bf\u03b9\u03b1 \u03bc\u03bf\u03bd\u03c4\u03ad\u03bb\u03b1"
};

function empfTitel() {
  if (!document.querySelector(".sof-hwseite")) return;   // nur Hardware
  var t = document.querySelector(".ec-related-products__title");
  if (!t || t.__sofTitel) return;
  var neu = EMPF_TITEL[sprache()];
  if (!neu || (t.textContent || "").trim() === neu) return;
  t.__sofTitel = true;
  t.textContent = neu;
}

function kurzname(voll) {
  var tab = KURZ[sprache()] || KURZ.de;
  return tab[voll] || voll;
}

function sprache() {
  var hw = document.querySelector(".sof-hw");
  var l = (hw && hw.getAttribute("lang")) || document.documentElement.lang || "de";
  return KONFIG_WORT[l.slice(0, 2).toLowerCase()] ? l.slice(0, 2).toLowerCase() : "de";
}

/* Wie hoch ist der klebende Shop-Kopf?
 * Die Leiste muss darunter einrasten, sonst verschwindet sie beim Scrollen
 * dahinter -- am 18.12. gemessen: Kopf 120 px, z-index 9991, Leiste bei
 * top:0 komplett verdeckt. Fest eintragen will ich die 120 px nicht: auf
 * schmalen Fenstern ist der Kopf niedriger. Also jedes Mal messen.
 */
function kopfhoehe() {
  /* ⚠ Nicht messen, WO der Kopf gerade steht, sondern wo er einrasten WIRD.
   * Am Seitenanfang sitzt ueber dem Kopf noch das dunkle Band, sein top ist
   * dann 40 und nicht 0 -- eine Pruefung auf "steht schon oben" wirft ihn
   * genau dann weg, wenn gemessen wird. Richtig ist: eingerastete Unterkante
   * = sein CSS-top + seine Hoehe.
   */
  var hoch = 0;
  var alle = document.querySelectorAll("header, .ins-header, [class*='header'], .section__wrapper");
  for (var i = 0; i < alle.length; i++) {
    var e = alle[i];
    var st = window.getComputedStyle(e);
    if (st.position !== "sticky" && st.position !== "fixed") continue;
    var h = e.getBoundingClientRect().height;
    if (h < 10 || h > 260) continue;          // Riesenbloecke sind nicht der Kopf
    var t = parseFloat(st.top);
    if (!isFinite(t) || t > 60) continue;     // rastet nicht oben ein
    if (t + h > hoch) hoch = t + h;
  }
  return Math.round(hoch);
}

function leisteEinpassen() {
  var l = document.querySelector(".sof-sprung");
  if (!l) return;
  var h = kopfhoehe();
  if (l.__sofTop === h) return;
  l.__sofTop = h;
  l.style.setProperty("top", h + "px", "important");
}

function zuKlappen(ziel) {
  // Abschnitt aufklappen, bevor dorthin gesprungen wird -- sonst landet man
  // auf einer zugeklappten Zeile und sieht nicht, warum.
  var d = ziel.tagName === "DETAILS" ? ziel : ziel.closest("details");
  if (d && !d.open) d.open = true;
}

function hinspringen(ziel) {
  zuKlappen(ziel);
  var leiste = document.querySelector(".sof-sprung");
  var hoch = kopfhoehe() + (leiste ? leiste.getBoundingClientRect().height : 0) + 14;
  var y = ziel.getBoundingClientRect().top + window.scrollY - hoch;
  window.scrollTo({ top: y < 0 ? 0 : y, behavior: "smooth" });
}

function sprungleiste() {
  var seite = document.querySelector(".sof-hwseite");
  if (!seite || document.querySelector(".sof-sprung")) return;
  var besch = document.querySelector(".product-details__description");
  var w = document.querySelector(".product-details__product-description");
  if (!besch || !w) return;
  var abschnitte = [].slice.call(w.querySelectorAll("details"));
  if (!abschnitte.length) return;

  var leiste = document.createElement("nav");
  leiste.className = "sof-sprung";
  var innen = document.createElement("div");
  innen.className = "sof-sprung-innen";
  leiste.appendChild(innen);

  abschnitte.forEach(function (d) {
    var s = d.querySelector("summary");
    if (!s) return;
    var t = (s.textContent || "").replace(/\s+/g, " ").trim();
    if (!t) return;
    var a = document.createElement("button");
    a.type = "button";
    a.className = "sof-sprung-knopf";
    a.textContent = kurzname(t);
    a.title = t;                       // voller Name beim Darueberfahren
    a.addEventListener("click", function () { hinspringen(d); });
    innen.appendChild(a);
  });

  /* Hinter den Titelblock, nicht davor: Vor der Beschreibung klebte die
   * Leiste unmittelbar ueber "DELL POWEREDGE / R320" -- 22 px Abstand.
   * Jetzt steht erst der Titel mit Band, dann die Leiste. Beim Scrollen
   * rastet sie trotzdem oben ein, der Titel wandert darunter weg.
   */
  var kopf = document.querySelector(".sof-hw");
  var band = kopf ? kopf.firstElementChild : null;   // Titelblock mit Zustandsband
  if (band && band.parentElement) {
    band.parentElement.insertBefore(leiste, band.nextSibling);
  } else {
    besch.parentElement.insertBefore(leiste, besch);
  }
  konfigKnopf();
}

/* Der Konfigurator-Eintrag steht NICHT im scrollenden Teil: Bei neun
 * Abschnitten laufen rund 260 px ueber den Rand, und er stuende als letzter
 * ganz rechts -- also unsichtbar. Dabei ist er der einzige Eintrag, der zu
 * einer Handlung fuehrt. Darum sitzt er fest am rechten Rand, waehrend die
 * Abschnitte links davon scrollen.
 */

/* Der Konfigurator wird spaeter aufgebaut als die Beschreibung. Beim ersten
 * Takt fehlt er oft noch, und weil die Leiste nur einmal gebaut wird, fehlte
 * sein Eintrag dann fuer immer. Also wird er nachgetragen, sobald er da ist.
 */
function konfigKnopf() {
  var leiste = document.querySelector(".sof-sprung");
  var kf = document.querySelector(".sof-kf");
  if (!leiste || !kf || leiste.querySelector(".sof-sprung-tat")) return;
  var b = document.createElement("button");
  b.type = "button";
  b.className = "sof-sprung-knopf sof-sprung-tat";
  b.textContent = KONFIG_WORT[sprache()] + " \u2192";
  b.addEventListener("click", function () { hinspringen(document.querySelector(".sof-kf")); });
  leiste.appendChild(b);   // neben den scrollenden Teil, nicht hinein
}

/* --------------------------------------- Konfigurator hinter die Beschreibung
 * Der Konfigurator fragt nach CPU, Speicher und Platten -- was dabei moeglich
 * ist, steht in der Beschreibung. Also erst lesen, dann konfigurieren.
 * Erreichbar bleibt er ueber die Sprungleiste und den Knopf oben rechts.
 *
 * ⚠ KEINE Merkung "schon verschoben": Ecwid stellt die urspruengliche
 * Reihenfolge nach dem ersten Rendern wieder her -- derselbe Fall wie beim
 * Aufklappen der technischen Daten. Eine Merkung sperrt den zweiten Versuch
 * aus, und dann steht der Konfigurator wieder vorn. Der Taktgeber prueft
 * deshalb jedes Mal neu; das kostet nichts.
 */
function konfiguratorNachHinten() {
  var kf = document.querySelector(".sof-kf");
  var besch = document.querySelector(".product-details__description");
  if (!kf || !besch || kf.parentElement !== besch.parentElement) return;
  // schon hinten? DOCUMENT_POSITION_PRECEDING heisst: besch steht vor kf
  if (kf.compareDocumentPosition(besch) & Node.DOCUMENT_POSITION_PRECEDING) return;
  // Nicht verschieben, waehrend jemand im Konfigurator tippt -- das Feld
  // verloere sonst den Fokus mitten im Wort.
  if (kf.contains(document.activeElement)) return;
  besch.parentElement.insertBefore(kf, besch.nextSibling);
}

function start() {
  window.addEventListener("resize", leisteEinpassen, { passive: true });
  // Manche Themes verkleinern den Kopf beim Scrollen -- einmal nachziehen,
  // gedrosselt, damit das Scrollen nicht ruckelt.
  var wartet = false;
  window.addEventListener("scroll", function () {
    if (wartet) return;
    wartet = true;
    window.requestAnimationFrame(function () { wartet = false; leisteEinpassen(); });
  }, { passive: true });
    versorgen();
    var bis = Date.now() + DAUER;
    var takt = setInterval(function () {
      versorgen();
      if (Date.now() > bis) clearInterval(takt);
    }, TAKT);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
