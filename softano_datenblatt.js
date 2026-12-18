/* Softano - Datenblatt-Verweis auf Hardware-Produktseiten
 *
 * Haengt unter den Anfrage-Knopf einen Verweis auf das PDF-Datenblatt in
 * der Sprache der Seite. Eigene Datei statt Erweiterung von
 * softano_anfrage.js: das Anfrage-Skript ist geprueft und laeuft, und ein
 * fehlendes Datenblatt darf den Anfrage-Knopf nicht mitreissen.
 *
 * Die Blaetter liegen in einem eigenen Repo (78 MB), damit das Shop-Repo
 * mit 1,5 MB schlank bleibt.
 *
 * Die Zuordnung Artikelnummer -> Modell steht hier fest statt aus dem DOM
 * gelesen zu werden: der Merkmalsblock wird von Ecwid spaet nachgereicht
 * (am 29.11.2026 gemessen: bis zu 22 Sekunden), ein daraus gelesener Wert
 * waere unzuverlaessig.
 */
(function () {
  "use strict";

  var QUELLE = "https://cdn.jsdelivr.net/gh/Softano/softano-datenblaetter@44d2207/";

  var W = {
    de: "Technisches Datenblatt (PDF)",
    en: "Technical datasheet (PDF)",
    el: "\u03a4\u03b5\u03c7\u03bd\u03b9\u03ba\u03cc \u03c6\u03cd\u03bb\u03bb\u03bf \u03b4\u03b5\u03b4\u03bf\u03bc\u03ad\u03bd\u03c9\u03bd (PDF)"
  };

  var MODELL = {
    "50101":"R320",
    "50102":"R420",
    "50103":"R520",
    "50104":"R620",
    "50105":"R720",
    "50106":"R720xd",
    "50107":"R330",
    "50108":"R430",
    "50109":"R530",
    "50110":"R630",
    "50111":"R730",
    "50112":"R730xd",
    "50113":"R340",
    "50114":"R440",
    "50115":"R540",
    "50116":"R640",
    "50117":"R740",
    "50118":"R740xd",
    "50119":"R250",
    "50120":"R350",
    "50121":"R450",
    "50122":"R550",
    "50123":"R650",
    "50124":"R650xs",
    "50125":"R750",
    "50126":"R750xs",
    "50127":"R7515",
    "50128":"R7525",
    "50201":"T320",
    "50202":"T420",
    "50203":"T620",
    "50204":"T130",
    "50205":"T330",
    "50206":"T430",
    "50207":"T630",
    "50208":"T140",
    "50209":"T340",
    "50210":"T440",
    "50211":"T640",
    "50212":"T150",
    "50213":"T350",
    "50214":"T550",
    "50301":"PowerVault_MD1200",
    "50302":"PowerVault_MD1220",
    "50303":"PowerVault_MD1400",
    "50304":"PowerVault_MD1420",
    "50305":"PowerVault_MD3200",
    "50306":"PowerVault_MD3400",
    "50307":"PowerVault_ME4012",
    "50308":"PowerVault_ME4024",
    "50309":"PowerVault_ME4084",
    "50310":"PowerVault_ME5012",
    "50311":"PowerVault_ME5024",
    "50312":"PowerVault_ME5084",
    "51101":"DL360p_Gen8",
    "51102":"DL380p_Gen8",
    "51103":"DL360_Gen9",
    "51104":"DL380_Gen9",
    "51105":"DL80_Gen9",
    "51106":"DL360_Gen10",
    "51107":"DL380_Gen10",
    "51108":"DL180_Gen10",
    "51109":"DL360_Gen10_Plus",
    "51110":"DL380_Gen10_Plus",
    "51111":"DL345_Gen10_Plus",
    "51112":"DL365_Gen10_Plus",
    "51113":"DL325_Gen10_Plus_v2",
    "51114":"DL385_Gen10_Plus",
    "51115":"DL560_Gen10",
    "51201":"ML350p_Gen8",
    "51202":"ML350_Gen9",
    "51203":"ML350_Gen10",
    "51204":"ML30_Gen10",
    "51205":"MicroServer_Gen10_Plus",
    "51301":"MSA_2040",
    "51302":"MSA_2050",
    "51303":"MSA_2052",
    "51304":"MSA_2060",
    "51305":"MSA_2062",
    "51306":"MSA_1060",
    "51307":"D3600",
    "51308":"D3700",
    "51309":"D6020"
  };

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }

  function artikelnummer() {
    var e = document.querySelector(".product-details__product-sku");
    if (!e) return null;
    var m = (e.textContent || "").match(/(\d{4,6})/);
    return m ? m[1] : null;
  }

  function stil() {
    if (document.getElementById("sof-db-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-db-stil";
    s.textContent =
      ".sof-db{margin:10px 0 18px;}" +
      ".sof-db a{display:inline-flex!important;align-items:center;gap:7px;" +
        "font-size:14px!important;font-weight:600!important;color:#23B8A6!important;" +
        "text-decoration:none!important;border-bottom:1px solid transparent;}" +
      ".sof-db a:hover{border-bottom-color:#23B8A6;}" +
      ".sof-db svg{flex:0 0 auto;}";
    document.head.appendChild(s);
  }

  function einbauen(geduld) {
    /* Solange der Commit der Datenblatt-Ablage nicht eingesetzt ist, zeigen
       alle Verweise ins Leere. Dann lieber gar keinen Verweis als einen
       kaputten: ein toter Knopf auf einer Produktseite kostet Vertrauen. */
    if (QUELLE.indexOf("@COMMIT/") !== -1) return false;

    var nr = artikelnummer();
    if (!nr || !/^5\d{4}$/.test(nr)) return false;
    var modell = MODELL[nr];
    if (!modell) return false;                       // kein Blatt, kein Verweis
    if (document.querySelector(".sof-db")) return true;

    /* Seit 18.12.: Der Verweis gehoert in den Unterlagen-Kasten neben dem
       Ansprechpartner, nicht mehr unter den Anfrage-Knopf -- dort klebte er
       ohne Abstand daran. Den Platz legt softano_trust.js an; der laeuft
       nicht immer vorher, deshalb wartet anstossen() unten darauf.
       Gibt es den Platz nicht (andere Seitenart), bleibt es beim alten Ort. */
    var platz = document.querySelector(".sof-d-dbplatz");
    /* ⚠ Ohne den Platz NICHT am alten Ort einhaengen und Erfolg melden --
       dann versucht es der Taktgeber nie wieder, und der Verweis bleibt
       unter dem Anfrage-Knopf kleben. Genau das ist am 18.12. im Test
       passiert. Nur der letzte Versuch (geduld === false) darf ausweichen. */
    if (!platz && geduld) return false;
    var anker = platz || document.querySelector(".sof-anf");
    if (!anker) return false;                        // noch nichts da

    stil();
    var kasten = document.createElement("div");
    kasten.className = "sof-db";
    var a = document.createElement("a");
    a.href = QUELLE + "Softano_" + modell + "_" + lang() + ".pdf";
    a.target = "_blank";
    a.rel = "noopener";
    a.innerHTML =
      '<svg width="15" height="17" viewBox="0 0 15 17" fill="none" ' +
      'stroke="#23B8A6" stroke-width="1.4" aria-hidden="true">' +
      '<path d="M9 1H3a1.5 1.5 0 0 0-1.5 1.5v12A1.5 1.5 0 0 0 3 16h9a1.5 1.5 0 0 0 1.5-1.5V5.5z"/>' +
      '<path d="M9 1v4.5h4.5"/></svg>';
    a.appendChild(document.createTextNode(W[lang()] || W.en));
    kasten.appendChild(a);
    if (platz) {
      kasten.className = "sof-db sof-db--doku";
      platz.appendChild(kasten);
    } else {
      anker.parentNode.insertBefore(kasten, anker.nextSibling);
    }
    return true;
  }

  function anstossen() {
    /* Der Unterlagen-Kasten entsteht erst, wenn Ecwid die Produktseite
       aufgebaut hat. Ein einmaliger Versuch verpasst ihn -- am 29.11.
       wurden bis zu 22 Sekunden gemessen. Solange wird geduldig auf den
       Platz gewartet; erst danach weicht der Verweis auf seinen alten
       Ort unter dem Anfrage-Knopf aus, damit er nicht ganz fehlt. */
    if (einbauen(true)) return;
    var bis = Date.now() + 30000;
    var takt = setInterval(function () {
      if (einbauen(true)) { clearInterval(takt); return; }
      if (Date.now() > bis) { clearInterval(takt); einbauen(false); }
    }, 500);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", anstossen);
  } else { anstossen(); }

  var beobachter = new MutationObserver(anstossen);
  beobachter.observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener("hashchange", anstossen);
})();
