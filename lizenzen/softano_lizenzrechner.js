/* Softano - Lizenzrechner
 *
 * Reine Rechnung, kein DOM, keine Netzzugriffe. Bekommt die Preisdatei und
 * eine Anforderung, gibt die guenstigste gueltige Zusammenstellung zurueck.
 *
 * Zwei Regeln von Microsoft, die hier gelten:
 *   - Windows Server und SQL Server werden nach Kernen lizenziert, mindestens
 *     16 Kerne je Server, danach in Zweierschritten.
 *   - Ein Lizenzstapel bleibt in EINEM Kanal und EINEM Zustand: zu einer
 *     gebrauchten Volumen-Grundlizenz gehoeren gebrauchte Volumen-Add-Ons.
 *     Mischen waere billiger gerechnet, aber nicht lizenzierbar.
 *
 * Nichts ist an Artikelnummern festgemacht. Kommen spaeter gebrauchte
 * Zugriffslizenzen dazu, werden sie allein ueber ihre Merkmale gefunden.
 */
(function (global) {
  "use strict";

  function runde(x) { return Math.round(x * 100) / 100; }

  /* Der Laden fuehrt Bruttopreise (griechische MwSt. ist eingerechnet).
     Gerechnet und ausgewiesen wird netto - das ist der Betrag einer
     B2B-Lieferung mit Reverse-Charge. Aeltere Preisdateien ohne
     preis_netto werden weiter bedient, damit nichts stehenbleibt. */
  function netto(b) {
    return (b && b.preis_netto !== undefined && b.preis_netto !== null)
             ? b.preis_netto : (b ? b.preis : 0);
  }

  /* Preis einer Zeile: Rabatt auf den Einzelpreis, dann runden, dann
     malnehmen. Sonst geht die Rechnung beim Nachaddieren nicht auf. */
  function zeilenpreis(einzel, anzahl, rabatt) {
    return runde(runde(einzel * (1 - rabatt)) * anzahl);
  }

  function passend(bausteine, f) {
    return bausteine.filter(function (b) {
      return (!f.familie  || b.familie  === f.familie)
          && (!f.version  || b.version  === f.version)
          && (!f.edition  || b.edition  === f.edition)
          && (!f.art      || b.art      === f.art)
          && (!f.kanal    || b.kanal    === f.kanal)
          && (!f.zustand  || b.zustand  === f.zustand)
          && !b.sonderform;
    });
  }

  /* Alle vorkommenden Kanal-Zustand-Paare einer Auswahl. */
  function stapelarten(liste) {
    var gesehen = {}, raus = [];
    liste.forEach(function (b) {
      var k = b.kanal + "|" + b.zustand;
      if (!gesehen[k]) { gesehen[k] = 1; raus.push({ kanal: b.kanal, zustand: b.zustand }); }
    });
    return raus;
  }

  /* Regel je Produktfamilie. Kommt aus der Preisdatei, damit sie an einer
     Stelle steht. Fallback ist die Windows-Server-Regel. */
  function regelFuer(datei, familie) {
    var r = (datei.regel || {})[familie];
    return r || { mindestens: 16, grundlizenz: true };
  }

  /* --------------------------------------------------- Kernlizenzen */
  function kernstapel(bausteine, wunsch, art, rabatt, regel) {
    var teil = passend(bausteine, {
      familie: wunsch.familie, version: wunsch.version,
      edition: wunsch.edition, art: "kern",
      kanal: art.kanal, zustand: art.zustand
    });
    var bedarf = Math.max(regel.mindestens, wunsch.kerne || regel.mindestens);
    var bestes = null;

    /* SQL Server kennt keine Grundlizenz: dort sind alle Kernpakete
       additiv, und es gilt eine Mindestzahl von vier Kernen. Windows
       Server braucht genau eine Grundlizenz, dazu Add-Ons. */
    var grund = regel.grundlizenz
                  ? teil.filter(function (b) { return !b.zusatz; })
                  : [null];
    var zusatz = regel.grundlizenz
                  ? teil.filter(function (b) { return b.zusatz; })
                  : teil.slice();
    if (!grund.length || (!regel.grundlizenz && !zusatz.length)) return null;

    grund.forEach(function (g) {
      var rest = bedarf - (g ? g.menge : 0);
      if (rest < 0) rest = 0;
      /* Add-Ons gierig von gross nach klein, dazu je Groesse eine Runde
         mehr und eine weniger - bei vier Groessen ist das vollstaendig
         genug und bleibt im Browser sofort fertig. */
      var gr = zusatz.slice().sort(function (a, b) { return b.menge - a.menge; });
      function suche(i, offen, teile, summe) {
        if (offen <= 0) {
          if (bestes === null || summe < bestes.summe) {
            bestes = { summe: summe, teile: teile.slice(), grund: g };
          }
          return;
        }
        if (i >= gr.length) return;
        var b = gr[i];
        var hoechstens = Math.ceil(offen / b.menge);
        for (var n = hoechstens; n >= 0; n--) {
          if (n) teile.push({ baustein: b, anzahl: n });
          suche(i + 1, offen - n * b.menge, teile, summe + n * netto(b));
          if (n) teile.pop();
        }
      }
      suche(0, rest, [], g ? netto(g) : 0);
    });

    if (!bestes) return null;
    var zeilen = (bestes.grund ? [{ baustein: bestes.grund, anzahl: 1 }] : [])
                   .concat(bestes.teile);
    return bauzeilen(zeilen, rabatt, art);
  }

  /* --------------------------------------------------- Zugriffslizenzen */
  function calstapel(bausteine, wunsch, art, rabatt) {
    var teil = passend(bausteine, {
      familie: wunsch.familie, version: wunsch.version,
      art: wunsch.art, kanal: art.kanal, zustand: art.zustand
    });
    if (!teil.length) return null;
    var pakete = teil.slice().sort(function (a, b) { return b.menge - a.menge; });
    var bedarf = wunsch.anzahl || 0;
    if (bedarf <= 0) return null;
    var bestes = null;

    function suche(i, offen, teile, summe) {
      if (offen <= 0) {
        if (bestes === null || summe < bestes.summe) {
          bestes = { summe: summe, teile: teile.slice() };
        }
        return;
      }
      if (i >= pakete.length) return;
      var p = pakete[i];
      var hoechstens = Math.ceil(offen / p.menge);
      for (var n = hoechstens; n >= 0; n--) {
        if (n) teile.push({ baustein: p, anzahl: n });
        suche(i + 1, offen - n * p.menge, teile, summe + n * netto(p));
        if (n) teile.pop();
      }
    }
    suche(0, bedarf, [], 0);
    return bestes ? bauzeilen(bestes.teile, rabatt, art) : null;
  }

  function bauzeilen(zeilen, rabatt, art) {
    var summe = 0, liste = zeilen.map(function (z) {
      var p = zeilenpreis(netto(z.baustein), z.anzahl, rabatt);
      summe = runde(summe + p);
      return { sku: z.baustein.sku, name: z.baustein.name, anzahl: z.anzahl,
               einzel: runde(netto(z.baustein) * (1 - rabatt)),
               liste_einzel: netto(z.baustein), preis: p,
               menge: z.baustein.menge, zusatz: !!z.baustein.zusatz };
    });
    return { kanal: art.kanal, zustand: art.zustand, zeilen: liste, summe: summe };
  }

  /* --------------------------------------------------- oeffentlich */
  function rechne(datei, wunsch, einstellungen) {
    einstellungen = einstellungen || {};
    var rabatt = (einstellungen.rabatt === undefined)
                   ? (datei.rabatt_b2b || 0) : einstellungen.rabatt;
    var bausteine = datei.bausteine || [];
    var grundmenge = passend(bausteine, {
      familie: wunsch.familie, version: wunsch.version,
      edition: wunsch.edition, art: wunsch.art || "kern"
    });
    var arten = stapelarten(grundmenge);
    var istKern = !wunsch.art || wunsch.art === "kern";
    var regel = regelFuer(datei, wunsch.familie);

    var alle = [];
    arten.forEach(function (a) {
      var s = istKern ? kernstapel(bausteine, wunsch, a, rabatt, regel)
                      : calstapel(bausteine, wunsch, a, rabatt);
      if (s) alle.push(s);
    });
    if (!alle.length) return null;
    alle.sort(function (x, y) { return x.summe - y.summe; });

    var empfehlung = alle[0];
    var vergleich = alle.filter(function (s) {
      return s.kanal === "CSP" && s !== empfehlung;
    })[0] || null;

    return {
      empfehlung: empfehlung,
      vergleich: vergleich,
      vorteil: vergleich ? runde(vergleich.summe - empfehlung.summe) : 0,
      alle: alle
    };
  }

  global.SofLizenz = { rechne: rechne, runde: runde, zeilenpreis: zeilenpreis };
})(typeof module !== "undefined" ? module.exports : window);
