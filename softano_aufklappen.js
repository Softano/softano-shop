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
 * Kaufentscheidung.
 *
 * Geoeffnet wird NUR der erste Abschnitt. Alle acht offen ergaeben eine
 * sehr lange Seite, auf der nichts mehr hervorsticht.
 *
 * Eigene Datei und nicht in softano_datenblatt.js: jenes Skript kennt nur
 * 83 der 119 Hardware-Artikel (Lenovo und Fujitsu fehlen in seiner Liste),
 * das Aufklappen soll aber ueberall greifen.
 *
 * ⚠ ZWEI ANLAEUFE WAREN NOETIG, beide am Zeitpunkt gescheitert:
 *   1. Eine Kennung aus Pfad und Kinderzahl -- sie blieb gleich, wenn
 *      Ecwid die Beschreibung neu rendert, und sperrte den zweiten
 *      Versuch aus.
 *   2. Ein MutationObserver allein -- er griff nicht; Ecwid baut die
 *      Produktseite in Schritten auf, und der Beobachter stand entweder
 *      zu frueh oder meldete nichts mehr.
 * Darum jetzt BEIDES: ein Taktgeber, der eine halbe Minute lang alle
 * 500 ms nachsieht, UND der Beobachter fuer spaetere Neuaufbauten. Der
 * Taktgeber hoert auf, sobald er einmal gegriffen hat.
 *
 * ⚠ Gemerkt wird das ELEMENT (WeakSet), nicht die Adresse: ein neu
 * gerendertes Element kennt es nicht und oeffnet es, ein vom Kunden
 * zugeklapptes kennt es und laesst es zu.
 */
(function () {
  "use strict";

  // Spur zum Nachsehen im Browser: window.__sofAuf
  var spur = { geladen: Date.now(), start: 0, versuche: 0, treffer: 0, letzterGrund: "" };
  try { window.__sofAuf = spur; } catch (e) {}

  var gesehen = (typeof WeakSet === "function") ? new WeakSet() : null;

  function auf() {
    var w = document.querySelector(".product-details__product-description");
    if (!w) { spur.letzterGrund = "kein Wrapper"; return false; }
    var d = w.querySelector("details");
    if (!d) { spur.letzterGrund = "kein details"; return false; }
    if (gesehen) {
      if (gesehen.has(d)) { spur.letzterGrund = "schon gesehen"; return false; }
      gesehen.add(d);
    }
    if (!d.open) d.open = true;
    spur.treffer++;
    spur.letzterGrund = "geoeffnet";
    return true;
  }

  function start() {
    spur.start = Date.now();
    auf();

    var versuche = 0;
    var takt = setInterval(function () {
      versuche++;
      spur.versuche = versuche;
      if (auf() || versuche > 60) clearInterval(takt);   // 60 x 500 ms = 30 s
    }, 500);

    if (typeof MutationObserver === "function" && document.body) {
      new MutationObserver(function () { auf(); })
        .observe(document.body, { childList: true, subtree: true });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
