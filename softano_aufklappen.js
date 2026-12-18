/* Softano - erster Beschreibungsabschnitt offen
 *
 * Die Produktbeschreibung der Hardware gliedert sich in acht <details>-
 * Abschnitte. Der erste, "Technische Daten", traegt in der Quelle ein
 * open-Attribut -- nur kommt es nie beim Kunden an: Ecwid raeumt die
 * Beschreibung beim Rendern auf und laesst an <details> einzig style
 * stehen. Gemessen am 18.12.2026 am R760: von allen Attributen blieb nur
 * style uebrig, bei open UND bei open="open".
 *
 * Darum wird hier nachgeholfen. Ein Kunde, der wissen will, welche
 * Prozessoren passen oder wie viel Speicher hineingeht, soll das sehen,
 * ohne vorher klicken zu muessen -- bei einem Server, der nach
 * Konfiguration verkauft wird, ist das die Kaufentscheidung.
 *
 * Geoeffnet wird NUR der erste Abschnitt. Alle acht offen ergaeben eine
 * sehr lange Seite, auf der nichts mehr hervorsticht.
 *
 * Eigene Datei und nicht in softano_datenblatt.js: jenes Skript kennt nur
 * 83 der 119 Hardware-Artikel (Lenovo und Fujitsu fehlen in seiner Liste),
 * das Aufklappen soll aber ueberall greifen.
 *
 * ⚠ Nur EINMAL je Seitenaufruf. Wer den Abschnitt von Hand zuklappt, soll
 * ihn zu behalten -- ein Beobachter, der immer wieder oeffnet, waere eine
 * Falle statt einer Hilfe.
 */
(function () {
  "use strict";

  var getan = {};

  function auf() {
    var w = document.querySelector(".product-details__product-description");
    if (!w) return;
    var d = w.querySelector("details");
    if (!d) return;
    // je Produktseite nur ein Mal
    var kennung = (location.pathname || "") + "#" + w.children.length;
    if (getan[kennung]) return;
    getan[kennung] = true;
    if (!d.open) d.open = true;
  }

  function start() {
    auf();
    var b = new MutationObserver(function () { auf(); });
    b.observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
