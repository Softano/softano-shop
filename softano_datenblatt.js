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
    "50401":"DL360p_Gen8",
    "50402":"DL380p_Gen8",
    "50403":"DL360_Gen9",
    "50404":"DL380_Gen9",
    "50405":"DL80_Gen9",
    "50406":"DL360_Gen10",
    "50407":"DL380_Gen10",
    "50408":"DL180_Gen10",
    "50409":"DL360_Gen10_Plus",
    "50410":"DL380_Gen10_Plus",
    "50411":"DL345_Gen10_Plus",
    "50412":"DL365_Gen10_Plus",
    "50413":"DL325_Gen10_Plus_v2",
    "50414":"DL385_Gen10_Plus",
    "50415":"DL560_Gen10",
    "50501":"ML350p_Gen8",
    "50502":"ML350_Gen9",
    "50503":"ML350_Gen10",
    "50504":"ML30_Gen10",
    "50505":"MicroServer_Gen10_Plus",
    "50601":"MSA_2040",
    "50602":"MSA_2050",
    "50603":"MSA_2052",
    "50604":"MSA_2060",
    "50605":"MSA_2062",
    "50606":"MSA_1060",
    "50607":"D3600",
    "50608":"D3700",
    "50609":"D6020"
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

  function einbauen() {
    /* Solange der Commit der Datenblatt-Ablage nicht eingesetzt ist, zeigen
       alle Verweise ins Leere. Dann lieber gar keinen Verweis als einen
       kaputten: ein toter Knopf auf einer Produktseite kostet Vertrauen. */
    if (QUELLE.indexOf("@COMMIT/") !== -1) return false;

    var nr = artikelnummer();
    if (!nr || !/^5\d{4}$/.test(nr)) return false;
    var modell = MODELL[nr];
    if (!modell) return false;                       // kein Blatt, kein Verweis
    if (document.querySelector(".sof-db")) return true;

    var anker = document.querySelector(".sof-anf");
    if (!anker) return false;                        // Anfrage-Kasten noch nicht da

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
    anker.parentNode.insertBefore(kasten, anker.nextSibling);
    return true;
  }

  function anstossen() {
    einbauen();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", anstossen);
  } else { anstossen(); }

  var beobachter = new MutationObserver(anstossen);
  beobachter.observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener("hashchange", anstossen);
})();
