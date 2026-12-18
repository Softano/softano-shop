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
  }

  function versorgen() {
    abschnittOffen();
    kerndatenHoch();
  }

  function start() {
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
