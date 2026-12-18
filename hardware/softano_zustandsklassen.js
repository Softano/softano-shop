/* Softano - Seite "Zustandsklassen"
 *
 * Wofuer das gut ist
 * ------------------
 * Die Vertrauensleiste, die Produktkacheln, die elf Kategorietexte und
 * alle 83 Produktseiten nennen "Zustandsklasse A". Der Anwalt verlangt
 * dazu eine eigene, nachpruefbare Seite, aus jedem Hardware-Produkt
 * verlinkt.
 *
 * Die Texte sind WORTGLEICH mit § 17 der AGB. Das ist kein Zufall und
 * keine Bequemlichkeit: Am 12.12.2026 standen in den AGB andere Klassen
 * als im Shop, und die AGB versprachen mehr, als wir liefern. Wer hier
 * etwas aendert, aendert es auch in den AGB - sonst faellt der Shop in
 * genau denselben Widerspruch zurueck.
 *
 * Gebaut wie der Lizenzrechner: eigenes HTML, drei Sprachen im Modul,
 * nichts im Uebersetzungseditor. Gestaltung kommt aus softano_basis.js
 * (.sx), damit die Seite aussieht wie die uebrigen Werkzeugseiten.
 */
(function () {
  "use strict";

  var ZIEL = "sof-zustandsklassen";

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }

  /* Verweis auf die AGB in der jeweiligen Sprache. Die Rechtstexte sind
     Shop-Seiten, nicht Website-Seiten - daher /products/pages/terms. */
  function agbAdresse() {
    var l = lang();
    return (l === "en" ? "" : "/" + l) + "/products/pages/terms";
  }

  var T = {
    de: {
      klein: "Hardware",
      gross: "Zustandsklassen für Hardware",
      unter: "Was Zustandsklasse A bei Softano bedeutet — und was Klasse A+ zusätzlich leistet. Die Einteilung gilt verbindlich nach § 17 unserer AGB.",
      aAuge: "Standard",
      aTitel: "Klasse A — sehr gut",
      aText: "Feine Kratzer und leichte Rackspuren zulässig. Keine Dellen, kein Rost, keine Fremdbeschriftung, alle Blenden vorhanden. Voll funktionsfähig.",
      aJa: ["feine Kratzer", "leichte Rackspuren"],
      aNein: ["Dellen", "Rost", "Fremdbeschriftung", "fehlende Blenden"],
      jaTitel: "Zulässig",
      neinTitel: "Nicht zulässig",
      pAuge: "Auf Wunsch",
      pTitel: "Klasse A+ — wie neu",
      pText: "Aus 50 cm Betrachtungsabstand keine sichtbaren Gebrauchsspuren. Voll funktionsfähig.",
      pHinweis: "Klasse A+ wird verbindlich im Angebot bestätigt. Ohne diese Bestätigung liefern wir Klasse A.",
      technikTitel: "Die Klasse beschreibt nur das Äußere",
      technikText: "Die Zustandsklasse beschreibt ausschließlich den äußeren Zustand. In technischer Hinsicht sind beide Klassen gleichwertig: Beide durchlaufen dasselbe Prüf- und Aufbereitungsverfahren und werden voll funktionsfähig geliefert.",
      ablaufTitel: "Wie jedes Gerät zu seiner Klasse kommt",
      ablauf: [
        ["Geprüft", "Fachgerechte Prüfung aller Funktionen."],
        ["Aufbereitet", "Reinigung und, wo erforderlich, Instandsetzung."],
        ["Geliefert", "Voll funktionsfähig, mit Rechnung und Herstellerunterlagen, Garantie bis zu 5 Jahre."]
      ],
      nurHwTitel: "Gilt nur für Hardware",
      nurHwText: "Diese Zustandsklassen beschreiben refurbished Server und Speichersysteme. Softwarelizenzen führen wir als Neu oder Pre-Owned — das ist eine andere Einteilung.",
      agbTitel: "Verbindliche Fassung",
      agbText: "Maßgeblich ist § 17 unserer Allgemeinen Geschäftsbedingungen. Diese Seite gibt ihn in gleicher Bedeutung wieder.",
      agbLink: "§ 17 der AGB lesen"
    },
    en: {
      klein: "Hardware",
      gross: "Condition grades for hardware",
      unter: "What condition grade A means at Softano — and what grade A+ adds. The classification applies as set out in § 17 of our Terms.",
      aAuge: "Standard",
      aTitel: "Grade A — very good",
      aText: "Fine scratches and light rack marks permissible. No dents, no corrosion, no third-party markings, all bezels present. Fully functional.",
      aJa: ["fine scratches", "light rack marks"],
      aNein: ["dents", "corrosion", "third-party markings", "missing bezels"],
      jaTitel: "Permissible",
      neinTitel: "Not permissible",
      pAuge: "On request",
      pTitel: "Grade A+ — as new",
      pText: "No signs of use visible from a viewing distance of 50 cm. Fully functional.",
      pHinweis: "Grade A+ is confirmed as binding in the quotation. Without that confirmation we supply grade A.",
      technikTitel: "The grade describes the exterior only",
      technikText: "The condition grade describes the exterior condition only. In technical terms both grades are equivalent: both undergo the same testing and reconditioning process and are supplied in full working order.",
      ablaufTitel: "How each unit reaches its grade",
      ablauf: [
        ["Tested", "Professional testing of all functions."],
        ["Reconditioned", "Cleaning and, where necessary, repair."],
        ["Delivered", "In full working order, with invoice and manufacturer documentation, warranty up to 5 years."]
      ],
      nurHwTitel: "Applies to hardware only",
      nurHwText: "These condition grades describe refurbished servers and storage systems. Software licenses are supplied as new or pre-owned — that is a different classification.",
      agbTitel: "Binding version",
      agbText: "§ 17 of our Terms & Conditions governs. This page restates it with the same meaning.",
      agbLink: "Read § 17 of the Terms"
    },
    el: {
      klein: "Εξοπλισμός",
      gross: "Κατηγορίες κατάστασης εξοπλισμού",
      unter: "Τι σημαίνει η κατηγορία κατάστασης A στη Softano — και τι προσφέρει επιπλέον η κατηγορία A+. Η κατάταξη ισχύει δεσμευτικά σύμφωνα με το § 17 των Όρων μας.",
      aAuge: "Προεπιλογή",
      aTitel: "Κατηγορία A — πολύ καλή",
      aText: "Επιτρέπονται λεπτές γρατζουνιές και ελαφρά ίχνη από ικρίωμα. Χωρίς βαθουλώματα, χωρίς σκουριά, χωρίς ξένες σημάνσεις, με όλες τις προσόψεις. Πλήρως λειτουργικό.",
      aJa: ["λεπτές γρατζουνιές", "ελαφρά ίχνη από ικρίωμα"],
      aNein: ["βαθουλώματα", "σκουριά", "ξένες σημάνσεις", "ελλιπείς προσόψεις"],
      jaTitel: "Επιτρέπονται",
      neinTitel: "Δεν επιτρέπονται",
      pAuge: "Κατόπιν αιτήματος",
      pTitel: "Κατηγορία A+ — σαν καινούργιο",
      pText: "Από απόσταση παρατήρησης 50 cm δεν διακρίνονται ίχνη χρήσης. Πλήρως λειτουργικό.",
      pHinweis: "Η κατηγορία A+ επιβεβαιώνεται δεσμευτικά στην προσφορά. Χωρίς αυτή την επιβεβαίωση παραδίδεται η κατηγορία A.",
      technikTitel: "Η κατηγορία αφορά μόνο την εξωτερική κατάσταση",
      technikText: "Η κατηγορία κατάστασης περιγράφει αποκλειστικά την εξωτερική κατάσταση. Από τεχνικής άποψης οι δύο κατηγορίες είναι ισοδύναμες: και οι δύο υποβάλλονται στην ίδια διαδικασία ελέγχου και ανακατασκευής και παραδίδονται πλήρως λειτουργικές.",
      ablaufTitel: "Πώς κάθε μηχάνημα κατατάσσεται",
      ablauf: [
        ["Έλεγχος", "Επαγγελματικός έλεγχος όλων των λειτουργιών."],
        ["Ανακατασκευή", "Καθαρισμός και, όπου απαιτείται, επισκευή."],
        ["Παράδοση", "Πλήρως λειτουργικό, με τιμολόγιο και τεκμηρίωση κατασκευαστή, εγγύηση έως 5 έτη."]
      ],
      nurHwTitel: "Ισχύει μόνο για τον εξοπλισμό",
      nurHwText: "Οι κατηγορίες κατάστασης αφορούν ανακατασκευασμένους διακομιστές και συστήματα αποθήκευσης. Οι άδειες λογισμικού διατίθενται ως νέες ή Pre-Owned — πρόκειται για διαφορετική κατάταξη.",
      agbTitel: "Δεσμευτική διατύπωση",
      agbText: "Ισχύει το § 17 των Όρων και Προϋποθέσεων. Η παρούσα σελίδα το αποδίδει με το ίδιο περιεχόμενο.",
      agbLink: "Ανάγνωση του § 17 των Όρων"
    }
  };

  function sicher(t) {
    return String(t == null ? "" : t)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* Eigene Stile: nur was die Basis nicht schon hat. Alles unter .sx,
     damit nichts in den uebrigen Shop ausblutet. */
  var STIL = [
    "#" + ZIEL + "{max-width:1100px;margin:0 auto;padding:22px 16px 40px;}",
    "#" + ZIEL + " .zk-paar{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px;}",
    /* .sx-karte+.sx-karte (Basis) gab der rechten Karte 14 px Abstand nach
       oben - sie sass tiefer als die linke. Behoben 18.12.2026. */
    "#" + ZIEL + " .zk-paar>.sx-karte{margin-top:0;}",
    "#" + ZIEL + " .zk-liste{list-style:none;margin:10px 0 0;padding:0;}",
    "#" + ZIEL + " .zk-liste li{position:relative;padding-left:20px;margin:4px 0;font-size:14px;}",
    "#" + ZIEL + " .zk-liste li::before{position:absolute;left:0;top:0;font-weight:700;}",
    "#" + ZIEL + " .zk-ja li::before{content:'\\2713';color:var(--tuerkis-dunkel);}",
    "#" + ZIEL + " .zk-nein li::before{content:'\\2715';color:var(--grau-hell);}",
    "#" + ZIEL + " .zk-spalten{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:12px;}",
    "#" + ZIEL + " .zk-mini{font-size:11px;font-weight:700;letter-spacing:.08em;",
    "  text-transform:uppercase;color:var(--grau);margin:0 0 2px;}",
    "#" + ZIEL + " .zk-hinweis{margin-top:12px;padding:12px 14px;border-radius:var(--radius-klein);",
    "  background:var(--tuerkis-hell);font-size:14px;line-height:1.55;}",
    "#" + ZIEL + " .zk-ablauf{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:12px;}",
    "#" + ZIEL + " .zk-schritt{display:flex;gap:10px;align-items:flex-start;}",
    "#" + ZIEL + " .zk-nr{flex:0 0 26px;height:26px;border-radius:50%;background:var(--tuerkis);",
    "  color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;}",
    "#" + ZIEL + " .zk-schritt h4{margin:2px 0 2px;font-size:14px;font-weight:600;}",
    "#" + ZIEL + " .zk-schritt p{margin:0;font-size:13.5px;color:var(--grau);line-height:1.5;}",
    "#" + ZIEL + " .zk-agb{margin-top:16px;}",
    "#" + ZIEL + " .zk-agb a{display:inline-block;margin-top:8px;font-weight:600;",
    "  color:var(--tuerkis-dunkel);text-decoration:none;border-bottom:1px solid currentColor;}",
    "@media(max-width:760px){",
    "  #" + ZIEL + " .zk-paar,#" + ZIEL + " .zk-spalten,#" + ZIEL + " .zk-ablauf{grid-template-columns:1fr;}",
    "}"
  ].join("\n");

  function stilSetzen() {
    if (document.getElementById("sof-zk-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-zk-stil";
    s.textContent = STIL;
    document.head.appendChild(s);
  }

  function liste(klasse, eintraege) {
    return '<ul class="zk-liste ' + klasse + '">' +
      eintraege.map(function (e) { return "<li>" + sicher(e) + "</li>"; }).join("") +
      "</ul>";
  }

  function bauen(ziel) {
    var t = T[lang()] || T.en;

    var kopf = (window.SofBasis && window.SofBasis.seitenkopf)
      ? window.SofBasis.seitenkopf({ klein: t.klein, gross: t.gross, unter: t.unter })
      : '<h1 class="sx-titel">' + sicher(t.gross) + "</h1>";

    var karten =
      '<div class="zk-paar">' +
        '<section class="sx-karte">' +
          '<span class="sx-auge">' + sicher(t.aAuge) + "</span>" +
          '<h2 class="sx-titel" style="font-size:20px;">' + sicher(t.aTitel) + "</h2>" +
          '<p class="sx-unter">' + sicher(t.aText) + "</p>" +
          '<div class="zk-spalten">' +
            "<div><p class=\"zk-mini\">" + sicher(t.jaTitel) + "</p>" + liste("zk-ja", t.aJa) + "</div>" +
            "<div><p class=\"zk-mini\">" + sicher(t.neinTitel) + "</p>" + liste("zk-nein", t.aNein) + "</div>" +
          "</div>" +
        "</section>" +
        '<section class="sx-karte">' +
          '<span class="sx-auge">' + sicher(t.pAuge) + "</span>" +
          '<h2 class="sx-titel" style="font-size:20px;">' + sicher(t.pTitel) + "</h2>" +
          '<p class="sx-unter">' + sicher(t.pText) + "</p>" +
          '<div class="zk-hinweis">' + sicher(t.pHinweis) + "</div>" +
        "</section>" +
      "</div>";

    var technik =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3 style=\"margin:0 0 6px;font-size:16px;font-weight:600;\">" + sicher(t.technikTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.technikText) + "</p>" +
      "</section>";

    var ablauf =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3 style=\"margin:0 0 4px;font-size:16px;font-weight:600;\">" + sicher(t.ablaufTitel) + "</h3>" +
        '<div class="zk-ablauf">' +
          t.ablauf.map(function (s, i) {
            return '<div class="zk-schritt"><div class="zk-nr">' + (i + 1) + "</div>" +
                   "<div><h4>" + sicher(s[0]) + "</h4><p>" + sicher(s[1]) + "</p></div></div>";
          }).join("") +
        "</div>" +
      "</section>";

    var nurHw =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3 style=\"margin:0 0 6px;font-size:16px;font-weight:600;\">" + sicher(t.nurHwTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.nurHwText) + "</p>" +
      "</section>";

    var agb =
      '<section class="sx-karte zk-agb">' +
        "<h3 style=\"margin:0 0 6px;font-size:16px;font-weight:600;\">" + sicher(t.agbTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.agbText) + "</p>" +
        '<a href="' + agbAdresse() + '">' + sicher(t.agbLink) + "</a>" +
      "</section>";

    ziel.className = "sx";
    ziel.setAttribute("lang", lang());
    ziel.innerHTML = kopf + karten + technik + ablauf + nurHw + agb;
  }

  function start() {
    var ziel = document.getElementById(ZIEL);
    if (!ziel || ziel.getAttribute("data-sof-fertig")) return;
    if (window.SofBasis && window.SofBasis.stilSetzen) window.SofBasis.stilSetzen(document);
    stilSetzen();
    bauen(ziel);
    ziel.setAttribute("data-sof-fertig", "1");
  }

  /* Der Shop zeichnet Seiten stueckweise nach. Deshalb ein Dauerbeobachter
     wie in softano_megamenu.js, nicht ein einmaliger Griff. */
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
  new MutationObserver(start).observe(document.documentElement, { childList: true, subtree: true });
})();
