/* Softano - erster Beschreibungsabschnitt offen
 *
 * Die Produktbeschreibung der Hardware gliedert sich in acht <details>-
 * Abschnitte. Der erste, "Technische Daten", traegt in der Quelle ein
 * open-Attribut -- nur kommt es nie beim Kunden an: Ecwid raeumt die
 * Beschreibung beim Rendern auf und laesst an <details> einzig style
 * stehen. Am 18.12.2026 am R760 gemessen, bei open UND bei open="open".
 *
 * Ein Kunde, der wissen will, welche Prozessoren passen oder wie viel
 * Speicher hineingeht, soll das sehen, ohne vorher klicken zu muessen --
 * bei einem Server, der nach Konfiguration verkauft wird, ist das die
 * Kaufentscheidung. Geoeffnet wird NUR der erste Abschnitt; alle acht
 * offen ergaeben eine sehr lange Seite, auf der nichts hervorsticht.
 *
 * Eigene Datei und nicht in softano_datenblatt.js: jenes Skript kennt nur
 * 83 der 119 Hardware-Artikel (Lenovo und Fujitsu fehlen in seiner Liste).
 *
 * ⚠ DREI ANLAEUFE, und der Grund war jedes Mal derselbe: ECWID SCHLIESST
 * DEN ABSCHNITT NACH DEM OEFFNEN WIEDER.
 *   1. Kennung aus Pfad und Kinderzahl -- sperrte den zweiten Versuch aus.
 *   2. MutationObserver allein -- Ecwid ersetzt das Element gar nicht,
 *      es schliesst nur, also meldete der Beobachter nichts.
 *   3. WeakSet der Elemente -- die Spur zeigte: ein Treffer, danach
 *      "schon gesehen", und das Element trotzdem zu.
 * Erst eine Messung mit eingebauter Spur hat das gezeigt. Von Hand
 * geoeffnet blieb es offen -- aber nur, weil Ecwids Aufbau da laengst
 * durch war. Wer zu spaet misst, misst das Falsche.
 *
 * ⚠ Darum jetzt: eine halbe Minute lang ALLE 500 ms oeffnen, ohne
 * aufzuhoeren. Aufgehoert wird nur, wenn der KUNDE selbst klickt -- dann
 * ist sein Wille staerker als unsere Voreinstellung.
 */
(function () {
  "use strict";

  var DAUER = 30000;   // so lange halten wir dagegen
  var TAKT = 500;

  function versorgen() {
    var w = document.querySelector(".product-details__product-description");
    if (!w) return;
    var d = w.querySelector("details");
    if (!d) return;

    // Hat der Kunde selbst geklickt? Dann nie wieder anfassen.
    if (!d.__sofHorcht) {
      d.__sofHorcht = true;
      var s = d.querySelector("summary");
      if (s) {
        s.addEventListener("click", function () { d.__sofKunde = true; });
      }
    }
    if (d.__sofKunde) return;
    if (!d.open) d.open = true;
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
