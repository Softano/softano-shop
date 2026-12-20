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

  /* Je Sprache ein eigener Zweig (blaetter-de/-en/-el) des Repos
     softano-datenblaetter: jsDelivr liefert nur Pakete bis 50 MB, alle drei
     Sprachen zusammen sind 112 MB. Am 20.12.2026 gemessen: mit einem
     gemeinsamen Stand lieferte jsDelivr nicht zwischengespeicherte Blaetter
     mit 403 aus. */
  var QUELLE = {
    de: "https://cdn.jsdelivr.net/gh/Softano/softano-datenblaetter@96c80ff/",
    en: "https://cdn.jsdelivr.net/gh/Softano/softano-datenblaetter@da60ddf/",
    el: "https://cdn.jsdelivr.net/gh/Softano/softano-datenblaetter@9763745/"
  };

  var W = {
    de: "Technisches Datenblatt (PDF)",
    en: "Technical datasheet (PDF)",
    el: "\u03a4\u03b5\u03c7\u03bd\u03b9\u03ba\u03cc datasheet (PDF)"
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
    "50129":"R760",
    "50130":"R660",
    "50131":"R750xa",
    "50132":"R6515",
    "50133":"R260",
    "50134":"R770",
    "50135":"R940",
    "50136":"R840",
    "50137":"R360",
    "50138":"R660xs",
    "50139":"R6615",
    "50140":"R6625",
    "50141":"R760xa",
    "50142":"R760xd2",
    "50143":"R760xs",
    "50144":"R7615",
    "50145":"R7625",
    "50146":"R860",
    "50147":"R960",
    "50148":"R470",
    "50149":"R670",
    "50150":"R7725",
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
    "50215":"T360",
    "50216":"T160",
    "50217":"T560",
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
    "51116":"DL360_Gen11",
    "51117":"DL580_Gen10",
    "51118":"DL385_Gen10",
    "51119":"Apollo_4200_Gen10",
    "51120":"Alletra_4120",
    "51121":"DL20_Gen11",
    "51122":"DL320_Gen11",
    "51123":"DL325_Gen11",
    "51124":"DL345_Gen11",
    "51125":"DL365_Gen11",
    "51126":"DL380_Gen11",
    "51127":"DL385_Gen11",
    "51128":"DL320_Gen12",
    "51129":"DL360_Gen12",
    "51130":"DL380_Gen12",
    "51201":"ML350p_Gen8",
    "51202":"ML350_Gen9",
    "51203":"ML350_Gen10",
    "51204":"ML30_Gen10",
    "51205":"MicroServer_Gen10_Plus",
    "51206":"ML350_Gen11",
    "51207":"ML110_Gen11",
    "51208":"ML30_Gen11",
    "51209":"ML350_Gen12",
    "51301":"MSA_2040",
    "51302":"MSA_2050",
    "51303":"MSA_2052",
    "51304":"MSA_2060",
    "51305":"MSA_2062",
    "51306":"MSA_1060",
    "51307":"D3600",
    "51308":"D3700",
    "51309":"D6020",
    "52101":"SR630",
    "52102":"SR650",
    "52103":"x3550_M5",
    "52104":"x3650_M5",
    "52105":"SR650_V3",
    "52106":"SR645",
    "52107":"SR645_V3",
    "52108":"SR950",
    "52109":"x3850_X6",
    "52110":"SR630_V4",
    "52111":"SR650_V4",
    "52112":"SR650a_V4",
    "52113":"SR850_V4",
    "52114":"SR860_V4",
    "52115":"SR450_V4",
    "52116":"SR755_V5",
    "52117":"SR680a_V4",
    "52118":"SR630_V3",
    "52119":"SR635_V3",
    "52120":"SR655_V3",
    "52121":"SR665_V3",
    "52122":"SR675_V3",
    "52123":"SR850_V3",
    "52124":"SR860_V3",
    "52125":"SR950_V3",
    "52126":"SR250_V3",
    "52127":"SR680a_V3",
    "52128":"SR685a_V3",
    "52129":"SR780a_V3",
    "52130":"SR630_V2",
    "52131":"SR650_V2",
    "52132":"SR670_V2",
    "52133":"SR850_V2",
    "52134":"SR860_V2",
    "52135":"SR250_V2",
    "52136":"SR530",
    "52137":"SR550",
    "52138":"SR570",
    "52139":"SR590",
    "52140":"SR850",
    "52141":"SR860",
    "52142":"SR635",
    "52143":"SR655",
    "52144":"SR665",
    "52145":"SR670",
    "52146":"SR250",
    "52201":"ST550",
    "52202":"ST650_V3",
    "52203":"ST250_V3",
    "52204":"ST50_V3",
    "52205":"ST45_V3",
    "52206":"ST650_V2",
    "52207":"ST250_V2",
    "52208":"ST50_V2",
    "52209":"ST250",
    "52210":"ST50",
    "53101":"RX1330_M4",
    "53102":"RX1330_M5",
    "53103":"RX2530_M4",
    "53104":"RX2530_M5",
    "53105":"RX2540_M4",
    "53106":"RX2540_M5",
    "53107":"RX2560_M2",
    "53108":"RX4770_M4",
    "53109":"RX4770_M5",
    "53110":"RX2530_M8",
    "53111":"RX2540_M8",
    "53112":"RX4770_M8",
    "53113":"RX2530_M7",
    "53114":"RX2540_M7",
    "53115":"RX4770_M7",
    "53116":"GX2560_M7",
    "53117":"RX1330_M6",
    "53118":"RX2530_M6",
    "53119":"RX2540_M6",
    "53120":"RX4770_M6",
    "53121":"RX2450_M2",
    "53122":"RX2450_M1",
    "53123":"GX2570_M6",
    "53124":"RX2520_M5",
    "53125":"RX2520_M4",
    "53126":"RX1440_M2",
    "53127":"RX8770_M7",
    "53128":"GX2550_M8s",
    "53129":"GX2580_M8s",
    "53201":"TX1330_M4",
    "53202":"TX1330_M5",
    "53203":"TX2550_M4",
    "53204":"TX2550_M5",
    "53205":"TX2550_M7",
    "53206":"TX1330_M6",
    "53207":"TX1320_M6",
    "53208":"TX1320_M5",
    "53209":"TX1320_M4",
    "53210":"TX1310_M5",
    "53211":"TX2560_M2"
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
    if (QUELLE[lang()].indexOf("@COMMIT/") !== -1) return false;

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
    a.href = QUELLE[lang()] + "Softano_" + modell + "_" + lang() + ".pdf";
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
