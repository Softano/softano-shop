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
 * Ausserdem bekommt der Seitenrahmen die Klasse sof-hwseite. Daran haengt
 * das CSS, das das Bildfeld flach macht -- so greift es NUR auf
 * Hardwareseiten und nicht bei den Softwareartikeln, deren Bilder
 * hochformatig sind.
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
