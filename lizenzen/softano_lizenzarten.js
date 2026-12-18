/* Softano - Seite "Neue und Pre-Owned-Lizenzen"
 *
 * Wofuer das gut ist
 * ------------------
 * Bei den Microsoft-Produkten stehen neue und gebrauchte (Pre-Owned)
 * Lizenzen nebeneinander. Diese Seite erklaert den Unterschied und
 * warum der Weiterverkauf rechtmaessig ist. Verlinkt aus dem Footer
 * ("Nuetzliche Links"), neben den Zustandsklassen fuer Hardware.
 *
 * Die Aussagen entsprechen § 20 der AGB (Pre-Owned), § 5 (Lieferung)
 * und § 6 (Hersteller-Lizenzbedingungen) in gleicher Bedeutung. Wer hier
 * etwas aendert, prueft es gegen die AGB - sonst verspricht die Seite
 * etwas anderes als der Vertrag. Am 12.12.2026 ist genau das bei den
 * Zustandsklassen passiert.
 *
 * Gebaut wie softano_zustandsklassen.js: eigenes HTML, drei Sprachen im
 * Modul, Gestaltung aus softano_basis.js (.sx). Angelegt 18.12.2026.
 */
(function () {
  "use strict";

  var ZIEL = "sof-lizenzarten";

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }

  function vorsatz() { var l = lang(); return l === "en" ? "" : "/" + l; }
  function agbAdresse() { return vorsatz() + "/products/pages/terms"; }
  function verifyAdresse() { return vorsatz() + "/verify"; }
  var MS_BEDINGUNGEN = "https://www.microsoft.com/licensing/terms/";

  var T = {
    de: {
      klein: "Software",
      gross: "Neue und Pre-Owned-Lizenzen",
      unter: "Was eine neue und eine gebrauchte (Pre-Owned) Softwarelizenz bei Softano unterscheidet — und was beide gemeinsam haben. Verbindlich gilt § 20 unserer AGB.",
      nAuge: "Neu",
      nTitel: "Neue Lizenz",
      nText: "Eine Lizenz aus dem Erstvertrieb, bezogen über autorisierte Vertriebskanäle des Herstellers.",
      nListeTitel: "Lizenzformen im Shop",
      nListe: ["Retail", "OEM / System Builder", "Volumen", "CSP"],
      pAuge: "Pre-Owned",
      pTitel: "Gebrauchte Lizenz",
      pText: "Eine bereits einmal verkaufte Lizenz, insbesondere Volumenlizenzen, aus geprüften Quellen des Sekundärmarkts.",
      pListeTitel: "Bei jeder Pre-Owned-Lizenz sichergestellt",
      pListe: [
        "erstmals mit Zustimmung des Rechteinhabers in der EU bzw. im EWR in den Verkehr gebracht",
        "Kopien des Vorbesitzers unbrauchbar gemacht bzw. Nutzung eingestellt und deaktiviert",
        "keine unzulässige Aufspaltung einer einheitlichen Lizenz"
      ],
      pHinweis: "Im Fall einer Lizenzprüfung (Audit) durch den Hersteller belegt die mitgelieferte Dokumentation die rechtmäßige Herkunft der Lizenz.",
      gleichTitel: "Funktional identisch",
      gleichText: "Eine Pre-Owned-Lizenz ist funktional mit einer neuen Lizenz identisch. Sie berechtigt zur Nutzung der Software nach den Lizenzbedingungen des Herstellers — zu einem regelmäßig deutlich niedrigeren Preis. Echtheit und Aktivierbarkeit gewährleisten wir bei beiden gleichermaßen.",
      rechtTitel: "Warum der Weiterverkauf rechtmäßig ist",
      rechtText: "Grundlage ist der unionsrechtliche Erschöpfungsgrundsatz: Wurde eine Programmkopie mit Zustimmung des Rechteinhabers erstmals in der EU oder im EWR verkauft, erschöpft sich mit diesem Erstverkauf das Verbreitungsrecht an dieser Kopie. Unter den oben genannten Voraussetzungen darf sie weitergegeben werden.",
      rechtQuelle: "Gerichtshof der Europäischen Union, Urteil vom 3. Juli 2012, Rechtssache C-128/11 (UsedSoft/Oracle); Richtlinie 2009/24/EG",
      ablaufTitel: "Was Sie mit jeder Lizenz erhalten",
      ablauf: [
        ["Lizenz per E-Mail", "Je nach Lizenzmodell Lizenzschlüssel, Aktivierungs-Token oder Zugangsdaten."],
        ["Lizenzzertifikat", "Ein PDF mit den Lizenzdaten, jederzeit auf unserer Verify-Seite prüfbar."],
        ["Nachweiskette bei Pre-Owned", "Löschbestätigung des Vorbesitzers sowie Lizenz- und Erwerbsnachweise, lückenlos dokumentiert."]
      ],
      herstTitel: "Es gelten die Lizenzbedingungen des Herstellers",
      herstText: "Sie erwerben ein Nutzungsrecht nach den Lizenzbedingungen des jeweiligen Herstellers. Aktivierung, zulässige Installationen und Übertragbarkeit richten sich nach diesen Bedingungen — bei neuen wie bei Pre-Owned-Lizenzen.",
      herstLink: "Microsoft-Lizenzbedingungen",
      verifyLink: "Lizenzzertifikat prüfen",
      agbTitel: "Verbindliche Fassung",
      agbText: "Maßgeblich ist § 20 unserer Allgemeinen Geschäftsbedingungen. Diese Seite gibt ihn in gleicher Bedeutung wieder.",
      agbLink: "§ 20 der AGB lesen"
    },
    en: {
      klein: "Software",
      gross: "New and pre-owned licenses",
      unter: "What distinguishes a new from a pre-owned software license at Softano — and what both have in common. § 20 of our Terms applies as the binding version.",
      nAuge: "New",
      nTitel: "New license",
      nText: "A license from first distribution, sourced through the manufacturer's authorized distribution channels.",
      nListeTitel: "License types in our store",
      nListe: ["Retail", "OEM / System Builder", "Volume", "CSP"],
      pAuge: "Pre-owned",
      pTitel: "Pre-owned license",
      pText: "A license that has already been sold once, in particular volume licenses, sourced from verified secondary-market sources.",
      pListeTitel: "Ensured for every pre-owned license",
      pListe: [
        "first placed on the market in the EU/EEA with the rightholder's consent",
        "previous owner's copies rendered unusable, or use ceased and deactivated",
        "no impermissible splitting of a single license"
      ],
      pHinweis: "In the event of a license audit by the manufacturer, the documentation supplied evidences the lawful origin of the license.",
      gleichTitel: "Functionally identical",
      gleichText: "A pre-owned license is functionally identical to a new license. It entitles you to use the software under the manufacturer's license terms — at a regularly significantly lower price. We warrant genuineness and activatability equally for both.",
      rechtTitel: "Why resale is lawful",
      rechtText: "The basis is the EU-law principle of exhaustion: once a copy of a program has been sold for the first time in the EU or the EEA with the rightholder's consent, the distribution right in that copy is exhausted by that first sale. Subject to the conditions above, it may be passed on.",
      rechtQuelle: "Court of Justice of the European Union, judgment of 3 July 2012, Case C-128/11 (UsedSoft v Oracle); Directive 2009/24/EC",
      ablaufTitel: "What you receive with every license",
      ablauf: [
        ["License by e-mail", "Depending on the licensing model: license key, activation token or access credentials."],
        ["License certificate", "A PDF with the license details, verifiable at any time on our Verify page."],
        ["Documentation chain for pre-owned", "Deletion certificate from the previous owner plus license and acquisition records, fully documented."]
      ],
      herstTitel: "The manufacturer's license terms apply",
      herstText: "You acquire a right of use under the license terms of the respective manufacturer. Activation, permitted installations and transferability are governed by those terms — for new and pre-owned licenses alike.",
      herstLink: "Microsoft license terms",
      verifyLink: "Verify a license certificate",
      agbTitel: "Binding version",
      agbText: "§ 20 of our Terms & Conditions governs. This page restates it with the same meaning.",
      agbLink: "Read § 20 of the Terms"
    },
    el: {
      klein: "Λογισμικό",
      gross: "Νέες άδειες και άδειες Pre-Owned",
      unter: "Τι διακρίνει μια νέα από μια μεταχειρισμένη (Pre-Owned) άδεια λογισμικού στη Softano — και τι έχουν κοινό. Δεσμευτικά ισχύει το § 20 των Όρων μας.",
      nAuge: "Νέα",
      nTitel: "Νέα άδεια",
      nText: "Άδεια από την πρώτη διάθεση, που προμηθευόμαστε μέσω εξουσιοδοτημένων καναλιών διανομής του κατασκευαστή.",
      nListeTitel: "Τύποι αδειών στο κατάστημα",
      nListe: ["Retail", "OEM / System Builder", "Volume (άδειες όγκου)", "CSP"],
      pAuge: "Pre-Owned",
      pTitel: "Μεταχειρισμένη άδεια",
      pText: "Άδεια που έχει ήδη πωληθεί μία φορά, ιδίως άδειες όγκου, από ελεγμένες πηγές της δευτερογενούς αγοράς.",
      pListeTitel: "Διασφαλίζεται για κάθε άδεια Pre-Owned",
      pListe: [
        "διατέθηκε αρχικά στην αγορά της ΕΕ/του ΕΟΧ με τη συγκατάθεση του δικαιούχου",
        "τα αντίγραφα του προηγούμενου κατόχου κατέστησαν μη χρησιμοποιήσιμα ή η χρήση έπαυσε και απενεργοποιήθηκε",
        "καμία ανεπίτρεπτη κατάτμηση ενιαίας άδειας"
      ],
      pHinweis: "Σε περίπτωση ελέγχου αδειοδότησης (audit) από τον κατασκευαστή, η συνοδευτική τεκμηρίωση αποδεικνύει τη νόμιμη προέλευση της άδειας.",
      gleichTitel: "Λειτουργικά πανομοιότυπη",
      gleichText: "Μια άδεια Pre-Owned είναι λειτουργικά πανομοιότυπη με μια νέα άδεια. Παρέχει το δικαίωμα χρήσης του λογισμικού σύμφωνα με τους όρους αδειοδότησης του κατασκευαστή — σε κατά κανόνα σημαντικά χαμηλότερη τιμή. Τη γνησιότητα και τη δυνατότητα ενεργοποίησης τις εγγυόμαστε εξίσου και για τις δύο.",
      rechtTitel: "Γιατί η μεταπώληση είναι νόμιμη",
      rechtText: "Βάση είναι η ενωσιακή αρχή της ανάλωσης: όταν ένα αντίγραφο προγράμματος πωλείται για πρώτη φορά στην ΕΕ ή στον ΕΟΧ με τη συγκατάθεση του δικαιούχου, το δικαίωμα διανομής του αντιγράφου αυτού αναλώνεται με την πρώτη πώληση. Υπό τις παραπάνω προϋποθέσεις μπορεί να μεταβιβαστεί.",
      rechtQuelle: "Δικαστήριο της Ευρωπαϊκής Ένωσης, απόφαση της 3ης Ιουλίου 2012, υπόθεση C-128/11 (UsedSoft κατά Oracle)· Οδηγία 2009/24/ΕΚ",
      ablaufTitel: "Τι λαμβάνετε με κάθε άδεια",
      ablauf: [
        ["Άδεια με email", "Ανάλογα με το μοντέλο αδειοδότησης: κλειδί άδειας, διακριτικό ενεργοποίησης ή στοιχεία πρόσβασης."],
        ["Πιστοποιητικό άδειας", "PDF με τα στοιχεία της άδειας, επαληθεύσιμο ανά πάσα στιγμή στη Σελίδα Επαλήθευσης."],
        ["Αλυσίδα τεκμηρίωσης για Pre-Owned", "Βεβαίωση διαγραφής του προηγούμενου κατόχου και αποδεικτικά άδειας και κτήσης, πλήρως τεκμηριωμένα."]
      ],
      herstTitel: "Ισχύουν οι όροι αδειοδότησης του κατασκευαστή",
      herstText: "Αποκτάτε δικαίωμα χρήσης σύμφωνα με τους όρους αδειοδότησης του εκάστοτε κατασκευαστή. Η ενεργοποίηση, οι επιτρεπόμενες εγκαταστάσεις και η δυνατότητα μεταβίβασης διέπονται από τους όρους αυτούς — τόσο για νέες όσο και για άδειες Pre-Owned.",
      herstLink: "Όροι αδειοδότησης Microsoft",
      verifyLink: "Επαλήθευση πιστοποιητικού άδειας",
      agbTitel: "Δεσμευτική διατύπωση",
      agbText: "Ισχύει το § 20 των Όρων και Προϋποθέσεων. Η παρούσα σελίδα το αποδίδει με το ίδιο περιεχόμενο.",
      agbLink: "Ανάγνωση του § 20 των Όρων"
    }
  };

  function sicher(t) {
    return String(t == null ? "" : t)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* Eigene Stile: dieselben Bausteine wie bei den Zustandsklassen, mit
     eigenem Praefix la-, damit sich beide Seiten nie gegenseitig
     ueberschreiben (Lehre vom 01.08.: .sq auf Software- und
     Hardware-Sektion). */
  var STIL = [
    "#" + ZIEL + "{max-width:1100px;margin:0 auto;padding:22px 16px 40px;}",
    "#" + ZIEL + " .la-paar{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px;}",
    /* .sx-karte+.sx-karte (Basis) gibt jeder zweiten Karte 14 px Abstand
       nach oben - im Raster nebeneinander rutscht die rechte dadurch tiefer. */
    "#" + ZIEL + " .la-paar>.sx-karte{margin-top:0;}",
    "#" + ZIEL + " .la-liste{list-style:none;margin:6px 0 0;padding:0;}",
    "#" + ZIEL + " .la-liste li{position:relative;padding-left:20px;margin:4px 0;font-size:14px;line-height:1.5;}",
    "#" + ZIEL + " .la-liste li::before{content:'\\2713';position:absolute;left:0;top:0;font-weight:700;color:var(--tuerkis-dunkel);}",
    "#" + ZIEL + " .la-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;}",
    "#" + ZIEL + " .la-chip{display:inline-block;padding:4px 10px;border:1px solid var(--linie);",
    "  border-radius:999px;font-size:13px;font-weight:600;color:var(--blau-tief);background:var(--flaeche);}",
    "#" + ZIEL + " .la-mini{font-size:11px;font-weight:700;letter-spacing:.08em;",
    "  text-transform:uppercase;color:var(--grau);margin:14px 0 2px;}",
    "#" + ZIEL + " .la-hinweis{margin-top:12px;padding:12px 14px;border-radius:var(--radius-klein);",
    "  background:var(--tuerkis-hell);font-size:14px;line-height:1.55;}",
    "#" + ZIEL + " .la-quelle{margin:10px 0 0;font-size:12.5px;line-height:1.5;color:var(--grau-hell);}",
    "#" + ZIEL + " .la-ablauf{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:12px;}",
    "#" + ZIEL + " .la-schritt{display:flex;gap:10px;align-items:flex-start;}",
    "#" + ZIEL + " .la-nr{flex:0 0 26px;height:26px;border-radius:50%;background:var(--tuerkis);",
    "  color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;}",
    "#" + ZIEL + " .la-schritt h4{margin:2px 0 2px;font-size:14px;font-weight:600;}",
    "#" + ZIEL + " .la-schritt p{margin:0;font-size:13.5px;color:var(--grau);line-height:1.5;}",
    "#" + ZIEL + " .la-links{display:flex;flex-wrap:wrap;gap:8px 22px;}",
    "#" + ZIEL + " .la-links a,#" + ZIEL + " .la-agb a{display:inline-block;margin-top:8px;font-weight:600;",
    "  color:var(--tuerkis-dunkel);text-decoration:none;border-bottom:1px solid currentColor;}",
    "#" + ZIEL + " .la-agb{margin-top:16px;}",
    "#" + ZIEL + " h3{margin:0 0 6px;font-size:16px;font-weight:600;}",
    "@media(max-width:760px){",
    "  #" + ZIEL + " .la-paar,#" + ZIEL + " .la-ablauf{grid-template-columns:1fr;}",
    "}"
  ].join("\n");

  function stilSetzen() {
    if (document.getElementById("sof-la-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-la-stil";
    s.textContent = STIL;
    document.head.appendChild(s);
  }

  function bauen(ziel) {
    var t = T[lang()] || T.en;

    var kopf = (window.SofBasis && window.SofBasis.seitenkopf)
      ? window.SofBasis.seitenkopf({ klein: t.klein, gross: t.gross, unter: t.unter })
      : '<h1 class="sx-titel">' + sicher(t.gross) + "</h1>";

    var karten =
      '<div class="la-paar">' +
        '<section class="sx-karte">' +
          '<span class="sx-auge">' + sicher(t.nAuge) + "</span>" +
          '<h2 class="sx-titel" style="font-size:20px;">' + sicher(t.nTitel) + "</h2>" +
          '<p class="sx-unter">' + sicher(t.nText) + "</p>" +
          '<p class="la-mini">' + sicher(t.nListeTitel) + "</p>" +
          '<div class="la-chips">' +
            t.nListe.map(function (e) { return '<span class="la-chip">' + sicher(e) + "</span>"; }).join("") +
          "</div>" +
        "</section>" +
        '<section class="sx-karte">' +
          '<span class="sx-auge">' + sicher(t.pAuge) + "</span>" +
          '<h2 class="sx-titel" style="font-size:20px;">' + sicher(t.pTitel) + "</h2>" +
          '<p class="sx-unter">' + sicher(t.pText) + "</p>" +
          '<p class="la-mini">' + sicher(t.pListeTitel) + "</p>" +
          '<ul class="la-liste">' +
            t.pListe.map(function (e) { return "<li>" + sicher(e) + "</li>"; }).join("") +
          "</ul>" +
          '<div class="la-hinweis">' + sicher(t.pHinweis) + "</div>" +
        "</section>" +
      "</div>";

    var gleich =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3>" + sicher(t.gleichTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.gleichText) + "</p>" +
      "</section>";

    var recht =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3>" + sicher(t.rechtTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.rechtText) + "</p>" +
        '<p class="la-quelle">' + sicher(t.rechtQuelle) + "</p>" +
      "</section>";

    var ablauf =
      '<section class="sx-karte" style="margin-top:14px;">' +
        '<h3 style="margin-bottom:4px;">' + sicher(t.ablaufTitel) + "</h3>" +
        '<div class="la-ablauf">' +
          t.ablauf.map(function (s, i) {
            return '<div class="la-schritt"><div class="la-nr">' + (i + 1) + "</div>" +
                   "<div><h4>" + sicher(s[0]) + "</h4><p>" + sicher(s[1]) + "</p></div></div>";
          }).join("") +
        "</div>" +
      "</section>";

    var herst =
      '<section class="sx-karte" style="margin-top:14px;">' +
        "<h3>" + sicher(t.herstTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.herstText) + "</p>" +
        '<div class="la-links">' +
          '<a href="' + MS_BEDINGUNGEN + '" target="_blank" rel="noopener">' + sicher(t.herstLink) + "</a>" +
          '<a href="' + verifyAdresse() + '">' + sicher(t.verifyLink) + "</a>" +
        "</div>" +
      "</section>";

    var agb =
      '<section class="sx-karte la-agb">' +
        "<h3>" + sicher(t.agbTitel) + "</h3>" +
        '<p class="sx-unter">' + sicher(t.agbText) + "</p>" +
        '<a href="' + agbAdresse() + '">' + sicher(t.agbLink) + "</a>" +
      "</section>";

    ziel.className = "sx";
    ziel.setAttribute("lang", lang());
    ziel.innerHTML = kopf + karten + gleich + recht + ablauf + herst + agb;
  }

  function start() {
    var ziel = document.getElementById(ZIEL);
    if (!ziel || ziel.getAttribute("data-sof-fertig")) return;
    if (window.SofBasis && window.SofBasis.stilSetzen) window.SofBasis.stilSetzen(document);
    stilSetzen();
    bauen(ziel);
    ziel.setAttribute("data-sof-fertig", "1");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
  new MutationObserver(start).observe(document.documentElement, { childList: true, subtree: true });
})();
