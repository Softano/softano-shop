/* =====================================================================
   SOFTANO.EU — BERATUNGSKASTEN, FAKTEN-LEISTE & ANSPRECHPARTNER v11 (05.12.2026)
   ---------------------------------------------------------------------
   Einbindung: Website -> Design -> JavaScript-Code, eine Zeile mit
   <script src="...softano_trust.js" defer></script>

   ZWEI BAUSTEINE auf Kategorieseiten:
   1. Beratungskasten rechts neben der Kategoriebeschreibung. Dort ist
      im Seitenaufbau eine Luecke; die Beschreibung nutzt nur die linke
      Haelfte der Breite.
   2. Fakten-Leiste ueber den Produkten: drei Zusagen, die sonst nur auf
      der Startseite stehen.

   KEIN DOM-UMBAU AUSSERHALB DIESER BEIDEN STELLEN. Der Kasten wird als
   zweites Kind in .grid__description gehaengt (die hat genau ein Kind),
   die Leiste vor .grid__products gesetzt. Beides ist idempotent.

   MITARBEITERBILDER — so werden sie spaeter ergaenzt:
   Unten steht die Liste TEAM. Solange sie leer ist, zeigt der Kasten
   vier gezeichnete Silhouetten. Sobald die Verantwortlichen feststehen:
     1. Portraits ins Repo unter  team/<name>.jpg  legen
        (quadratisch, mind. 400x400, Gesicht mittig — die Bilder werden
        als Kreis beschnitten)
     2. Hier eintragen:  TEAM = [
          { name: "Anna",     datei: "anna.jpg" },
          { name: "Dimitris", datei: "dimitris.jpg" }, ...  ]
   Fehlt eine Datei, erscheint automatisch wieder die Silhouette — die
   Seite bricht also nie, auch wenn ein Bild fehlt oder umbenannt wird.
   ===================================================================== */
(function () {
  "use strict";

  /* ---- Mitarbeiter. Leer lassen, bis die Portraits im Repo liegen. ---
     Jeder Eintrag: { name: "Anna", datei: "anna.jpg", bereich: /muster/ }
     "bereich" ist optional und wird gegen die Brotkrumenleiste geprueft
     — damit laesst sich spaeter je Kategorie ein anderer Ansprechpartner
     zeigen. Ohne "bereich" ist der Eintrag fuer alle Kategorien
     zustaendig. Beispiel:
       { name: "Anna", datei: "anna.jpg", bereich: /hardware|infrastruktur/i }
     Die Liste speist BEIDE Bausteine: die Kreise im Beratungskasten und
     den Ansprechpartner auf der Produktseite. */
  var TEAM = [];                     /* siehe Kopfkommentar */
  var TEAM_SLOTS = 4;                /* so viele Kreise erscheinen */
  var BILD_BASIS =
    "https://cdn.jsdelivr.net/gh/Softano/softano-shop@main/team/";

  /* ---- Kontaktweg je Sprache. Bewusst allgemein, keine Durchwahlen. --
     Deutsch: kostenfreie deutsche Nummer. Englisch und Griechisch: die
     griechische Nummer, weil die 0800 nur aus Deutschland erreichbar
     ist — ein Auslaender liefe dort ins Leere. */
  var TEL = {
    de: { nummer: "0800 588 55 22",  link: "tel:+498005885522",
          hint: "[kostenfrei aus dem deutschen Festnetz]",
          zeit: "Mo - Fr 9:00 - 17:00 Uhr" },
    en: { nummer: "+30 2311 768203", link: "tel:+302311768203",
          hint: "",   /* +30: nur Oeffnungszeiten, kein Kostenhinweis (Stergios 20.12.) */
          zeit: "Mon - Fri 10 a.m. - 6 p.m." },
    el: { nummer: "+30 2311 768203",     link: "tel:+302311768203",
          hint: "",
          zeit: "Δευ–Παρ 10:00 - 18:00" }
  };

  /* Zielseite des Knopfes, je Sprache */
  var B2B = { de: "/de/b2b", en: "/b2b", el: "/el/b2b" };

  /* ---- Texte. Die Fakten haengen am Sortiment, nicht am Shop:
     Software, Hardware und Komplettsysteme verlangen andere Zusagen.
     Erkannt wird das an der obersten Kategorie in der Brotkrumenleiste.
     Die Hardware-Zusagen sind bewusst vorsichtig formuliert — solange
     die Lieferanten nicht feststehen, versprechen wir weder Lagerware
     noch Lieferfristen. ------------------------------------------------ */
  var T = {
    de: {
      auge: "Beratung",
      titel: "Unsere Expertise – Ihr Vorteil",
      text: "Sprechen Sie direkt mit unserem Software- und Hardware-Team – kostenlos und unverbindlich.",
      knopf: "Beratung anfragen"
    },
    en: {
      auge: "Consulting",
      titel: "Our expertise – your advantage",
      text: "Talk directly to our software and hardware team – free of charge and without obligation.",
      knopf: "Request advice"
    },
    el: {
      auge: "Συμβουλευτική",
      titel: "Η τεχνογνωσία μας – το πλεονέκτημά σας",
      text: "Μιλήστε απευθείας με την ομάδα μας για software και hardware – δωρεάν και χωρίς δέσμευση.",
      knopf: "Ζητήστε συμβουλή"
    }
  };

  /* Ansprechpartner auf der Produktseite. Bewusst ohne Durchwahl und
     ohne Nachnamen — Gesicht und Vorname schaffen Vertrauen, den Rest
     klaert das Gespraech. */
  /* ---- Unterlagen-Kasten neben dem Ansprechpartner (18.12.2026) -------
     Der Knopf "Beratung anfragen" ist weg: Er fuehrte auf dieselbe
     Anfragestrecke wie "Anfrage senden" oben rechts -- zwei Knoepfe, ein
     Ziel, und keiner davon war der Konfigurator. Stattdessen steht rechts
     ein Kasten mit dem, was der Kunde vor der Anfrage nachlesen will.
     Nebenbei fuellt er die 560 px, die rechts leer standen.
     ⚠ Die AGB liegen unter /<lang>/products/pages/terms, NICHT unter
     /<lang>/pages/terms -- Ecwid legt alle Shop-Seiten unter products/ ab.
     Die kurze Form landet still auf der Startseite; am 18.12. passiert.
     Das Datenblatt traegt softano_datenblatt.js nach -- es weiss, ob es
     fuer dieses Modell eines gibt (36 von 119 haben keines). */
  var DOKU = {
    de: { auge: "Unterlagen und Hilfe",
          klassen: "Zustandsklassen erkl\u00e4rt",   klassen_zu: "/de/condition-grades",
          garantie: "Garantiebedingungen",          garantie_zu: "/de/products/pages/terms",
          technik: "Technische Daten beim Hersteller",
          mail: "support@softano.eu" },
    en: { auge: "Documents and help",
          klassen: "Condition grades explained",    klassen_zu: "/condition-grades",
          garantie: "Warranty terms",               garantie_zu: "/products/pages/terms",
          technik: "Specifications from the manufacturer",
          mail: "support@softano.eu" },
    el: { auge: "\u0388\u03b3\u03b3\u03c1\u03b1\u03c6\u03b1 \u03ba\u03b1\u03b9 \u03b2\u03bf\u03ae\u03b8\u03b5\u03b9\u03b1",
          klassen: "\u039f\u03b9 \u03ba\u03b1\u03c4\u03b7\u03b3\u03bf\u03c1\u03af\u03b5\u03c2 \u03ba\u03b1\u03c4\u03ac\u03c3\u03c4\u03b1\u03c3\u03b7\u03c2", klassen_zu: "/el/condition-grades",
          garantie: "\u038c\u03c1\u03bf\u03b9 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7\u03c2",            garantie_zu: "/el/products/pages/terms",
          technik: "\u03a4\u03b5\u03c7\u03bd\u03b9\u03ba\u03ac \u03c3\u03c4\u03bf\u03b9\u03c7\u03b5\u03af\u03b1 \u03b1\u03c0\u03cc \u03c4\u03bf\u03bd \u03ba\u03b1\u03c4\u03b1\u03c3\u03ba\u03b5\u03c5\u03b1\u03c3\u03c4\u03ae",
          mail: "support@softano.eu" }
  };

  /* ---- Unterlagen-Kasten bei Software (18.12.2026) --------------------
     Zustandsklassen und Garantie gibt es bei Lizenzen nicht. Stattdessen:
     die Lizenzbedingungen des Herstellers, unsere AGB und die Mail.
     Der Hersteller wird an der Brotkrumenleiste erkannt; alles, was
     keiner der anderen ist, ist Microsoft. Alle Adressen am 18.12.2026
     abgerufen und geprueft. Eigene Sprachfassungen nur, wo der Hersteller
     sie wirklich hat (Acronis deutsch); sonst die englische Seite.
     HPE: die allgemeine HPE-Softwarelizenzseite -- Aruba Central wird
     dort nicht eigens genannt, eine eigene Seite dafuer gibt es nicht. */
  var DOKU_SW = {
    de: { lizenz: "Lizenz- und Lieferbedingungen", lizenz_zu: "/de/products/pages/terms",
          herst: "{h}-Lizenzbedingungen" },
    en: { lizenz: "License and delivery terms",    lizenz_zu: "/products/pages/terms",
          herst: "{h} license terms" },
    el: { lizenz: "\u038c\u03c1\u03bf\u03b9 \u03b1\u03b4\u03b5\u03b9\u03ce\u03bd \u03ba\u03b1\u03b9 \u03c0\u03b1\u03c1\u03ac\u03b4\u03bf\u03c3\u03b7\u03c2", lizenz_zu: "/el/products/pages/terms",
          herst: "\u038c\u03c1\u03bf\u03b9 \u03b1\u03b4\u03b5\u03b9\u03bf\u03b4\u03cc\u03c4\u03b7\u03c3\u03b7\u03c2 {h}" }
  };
  var HERSTELLER = [
    { re: /proxmox[\s\S]*backup\s*server/i, name: "Proxmox",
      zu: "https://www.proxmox.com/en/downloads/proxmox-backup-server/agreements" },
    { re: /proxmox[\s\S]*mail\s*gateway/i,  name: "Proxmox",
      zu: "https://www.proxmox.com/en/downloads/proxmox-mail-gateway/agreements" },
    { re: /proxmox/i,                        name: "Proxmox",
      zu: "https://www.proxmox.com/en/downloads/proxmox-virtual-environment/agreements" },
    { re: /acronis/i, name: "Acronis",
      zu: "https://www.acronis.com/en/support/eula/",
      zu_de: "https://www.acronis.com/de/support/eula/" },
    { re: /veeam/i,   name: "Veeam",
      zu: "https://www.veeam.com/legal/eula.html" },
    { re: /vmware|broadcom/i, name: "VMware",
      zu: "https://www.broadcom.com/company/legal/licensing" },
    { re: /aruba/i,   name: "HPE",
      zu: "https://www.hpe.com/us/en/software/licensing.html" }
  ];
  var MICROSOFT = { name: "Microsoft",
      zu: "https://www.microsoft.com/licensing/terms/" };

  /* Hardware erkennt der Kasten am Hinweiskasten in der Beschreibung --
     den haben alle 119 Hardware-Artikel und kein Softwareartikel. Die
     Brotkrumenleiste allein reicht nicht: Steht sie beim ersten Aufbau
     noch nicht, haette eine Hardwareseite den Software-Kasten bekommen. */
  function istHardwareSeite() {
    if (document.querySelector(".product-details__description .sof-hinweis")) return true;
    var art = sortiment();
    return art === "hardware" || art === "system";
  }

  /* Bauteile (Artikelnummer 59xxx, seit 19.12.2026) haben keine
     Zustandsklassen. An deren Stelle steht im Kasten die Herstellerseite der
     Karte -- dieselbe Adresse, die der Fussteil der Beschreibung unter
     "Herstellerseite anzeigen" nennt. So bleibt sie nur an einer Stelle
     gepflegt. Gibt es keine, bleibt die Zeile weg. */
  var HERSTSEITE = /Herstellerseite anzeigen|View manufacturer page|\u03a0\u03c1\u03bf\u03b2\u03bf\u03bb\u03ae \u03c3\u03b5\u03bb\u03af\u03b4\u03b1\u03c2 \u03ba\u03b1\u03c4\u03b1\u03c3\u03ba\u03b5\u03c5\u03b1\u03c3\u03c4\u03ae/;
  function istBauteil() {
    var e = document.querySelector(".product-details__product-sku");
    return /\b5[59]\d{3}\b/.test(e ? e.textContent : "");   /* 55xxx Switches seit 19.12.2026 */
  }
  function herstellerseite() {
    var a = document.querySelectorAll(".product-details__description a[href^='http']");
    for (var i = 0; i < a.length; i++) if (HERSTSEITE.test(a[i].textContent)) return a[i].href;
    return null;
  }

  function hersteller() {
    var b = document.querySelector(".ec-breadcrumbs");
    var txt = b ? b.textContent : "";
    for (var i = 0; i < HERSTELLER.length; i++) {
      if (HERSTELLER[i].re.test(txt)) return HERSTELLER[i];
    }
    return MICROSOFT;
  }

  /* Sprachen des Ansprechpartners (Stergios 19.12.2026): deutsche
     Mitarbeiter Deutsch und Englisch, griechische Griechisch und Englisch.
     Auf DE stehen die deutschen, auf EN und EL die griechischen Kollegen. */
  var BERATER = {
    de: { auge: "Ihr Ansprechpartner",
          zeile: "Beratung auf Deutsch und Englisch",
          knopf: "Beratung anfragen" },
    en: { auge: "Your contact",
          zeile: "Advice in English and Greek",
          knopf: "Request advice" },
    el: { auge: "Ο σύμβουλός σας",
          zeile: "Συμβουλευτική στα ελληνικά και αγγλικά",
          knopf: "Ζητήστε συμβουλή" }
  };

  var FAKTEN = {
    software: {
      de: [["Kostenlose Lizenzberatung", "Ausführlich und herstellerunabhängig"],
           ["Digitale Lieferung",        "Lizenzschlüssel und Zertifikat per E-Mail"],
           ["Geprüfte Lizenzen",         "Rechtssicher und auditkonform"]],
      en: [["Free licensing advice", "Thorough and vendor-independent"],
           ["Digital delivery",      "License key and certificate by e-mail"],
           ["Verified licenses",     "Legally sound and audit-compliant"]],
      el: [["Δωρεάν συμβουλές αδειοδότησης", "Αναλυτικά και ανεξάρτητα"],
           ["Ψηφιακή παράδοση",              "Κλειδί και πιστοποιητικό με e-mail"],
           ["Ελεγμένες άδειες",              "Νομικά ασφαλείς και ελεγχόμενες"]]
    },
    /* Zugriffslizenzen von Windows Server und SQL Server. Sie werden
       NICHT mit einem Schluessel geliefert - eine CAL ist ein reines
       Nutzungsrecht, nachgewiesen durch die Rechnung. Der Wortlaut ist
       derselbe wie auf den Produktseiten, damit Kategorie und Produkt
       dasselbe sagen. Griechisch: "αποδεικτικό" ist der Nachweis als
       Dokument. "Απόδειξη" waere die Quittung - von Stergios am
       05.12.2026 beanstandet und shopweit auf 99 Artikeln geaendert. Die RDS-CAL hat einen Schluessel und bleibt beim
       Software-Satz. */
    cal: {
      de: [["Kostenlose Lizenzberatung", "Ausführlich und herstellerunabhängig"],
           ["Digitale Lieferung",        "Rechnung und Lizenznachweis per E-Mail"],
           ["Geprüfte Lizenzen",         "Rechtssicher und auditkonform"]],
      en: [["Free licensing advice", "Thorough and vendor-independent"],
           ["Digital delivery",      "Invoice and proof of license by e-mail"],
           ["Verified licenses",     "Legally sound and audit-compliant"]],
      el: [["Δωρεάν συμβουλές αδειοδότησης", "Αναλυτικά και ανεξάρτητα"],
           ["Ψηφιακή παράδοση",              "Τιμολόγιο και αποδεικτικό άδειας χρήσης με e-mail"],
           ["Ελεγμένες άδειες",              "Νομικά ασφαλείς και ελεγχόμενες"]]
    },
    hardware: {
      de: [["Kostenlose Konfigurationsberatung", "Passend zu Ihrer Infrastruktur"],
           ["Geprüfte Hardware",                 "Refurbished, Klasse A"],
           ["Lieferung mit Nachweis",            "Rechnung und Herstellerunterlagen"]],
      en: [["Free configuration advice", "Matched to your infrastructure"],
           ["Verified hardware",         "Refurbished, class A"],
           ["Documented delivery",       "Invoice and manufacturer papers"]],
      el: [["Δωρεάν συμβουλές διαμόρφωσης", "Προσαρμοσμένες στην υποδομή σας"],
           ["Ελεγμένος εξοπλισμός",         "Refurbished, κατηγορία A"],
           ["Παράδοση με τεκμηρίωση",       "Τιμολόγιο και έγγραφα κατασκευαστή"]]
    },
    bauteil: {
      de: [["Kostenlose Beratung",     "Passend zu Ihrer Infrastruktur"],
           ["Neu oder refurbished",    "Zustand bei jedem Artikel angegeben"],
           ["Lieferung mit Nachweis",  "Rechnung und Herstellerunterlagen"]],
      en: [["Free advice",             "Matched to your infrastructure"],
           ["New or refurbished",      "Condition stated for every item"],
           ["Documented delivery",     "Invoice and manufacturer papers"]],
      el: [["Δωρεάν συμβουλές",        "Προσαρμοσμένες στην υποδομή σας"],
           ["Καινούριο ή refurbished", "Η κατάσταση αναφέρεται σε κάθε προϊόν"],
           ["Παράδοση με τεκμηρίωση",  "Τιμολόγιο και έγγραφα κατασκευαστή"]]
    },
    system: {
      de: [["Kostenlose Projektberatung", "Hardware und Lizenzen aus einer Hand"],
           ["Abgestimmt konfiguriert",    "Passend zum geplanten Einsatzzweck"],
           ["Rechtssichere Lizenzierung", "Auditkonform dokumentiert"]],
      en: [["Free project advice",     "Hardware and licenses from one source"],
           ["Configured to purpose",   "Matched to the intended workload"],
           ["Compliant licensing",     "Documented and audit-ready"]],
      el: [["Δωρεάν συμβουλές έργου",   "Εξοπλισμός και άδειες από μία πηγή"],
           ["Στοχευμένη διαμόρφωση",    "Προσαρμοσμένη στη χρήση"],
           ["Συμβατή αδειοδότηση",      "Τεκμηριωμένη και έτοιμη για έλεγχο"]]
    }
  };

  /* Welches Sortiment? Die oberste Kategorie steht in der
     Brotkrumenleiste. Erkannt wird an Wortstaemmen, damit es in allen
     drei Sprachen ohne eigene Liste funktioniert. */
  var HARDWARE = /(hardware|infrastruktur|infrastructure|εξοπλισμ|υποδομ)/i;
  /* "συστήματα" allein traf auch "Λειτουργικά Συστήματα & Άδειες
     Server" - die groesste Kategorie des Shops. Dadurch zeigten alle
     griechischen Lizenzseiten die Komplettlösungs-Zusagen, also
     "Εξοπλισμός και άδειες από μία πηγή" auf einer Seite ohne Hardware.
     Am 05.12.2026 live gesehen und hier enger gefasst: die
     Komplettloesungen heissen auf Griechisch "Server Συστήματα". */
  var SYSTEM   = /(komplett|complete|solution|ολοκληρωμ|server\s+συστήματα)/i;
  /* Zugriffslizenzen: an "CAL" erkennbar, in allen drei Sprachen gleich
     geschrieben. RDS wird ausgenommen, weil die RDS-CAL einen Schluessel
     hat. Nachgezaehlt am 05.12.2026: 92 Artikel in acht CAL-Kategorien
     ohne Schluessel, 80 RDS-Artikel mit. */
  var CAL      = /\bCAL\b/;
  var RDS      = /(\bRDS\b|remote\s*desktop|remotedesktop|απομακρυσμ)/i;

  function sortiment() {
    var b = document.querySelector(".ec-breadcrumbs");
    var txt = b ? b.textContent : "";
    if (SYSTEM.test(txt))   return "system";
    if (HARDWARE.test(txt)) return "hardware";
    if (CAL.test(txt) && !RDS.test(txt)) return "cal";
    return "software";
  }

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }
  function t() {
    /* Seit 19.12.2026 auch alle Server-Kategorien (Stergios: ja) --
       "Lizenzexperte" passte dort nicht. Komplettloesungen bleiben beim
       allgemeinen Text, sie verbinden Hardware und Lizenzen. */
    if (istBauteilKategorie() || sortiment() === "hardware") return T_BT[lang()] || T_BT.en;
    return T[lang()] || T.en;
  }

  /* ---- Kategorien Komponenten, Grafikkarten und Switches (19.12.2026) --
     Bauteile und Switches haben keine Zustandsklasse, und ein Teil ist
     neu. Der Hardware-Satz ("Refurbished, Zustandsklasse A") und der
     Beratungskasten mit dem "Lizenzexperten" passten dort nicht --
     Stergios' Freigabe vom 19.12. Erkannt an der Adresse (Slug), damit es
     in allen drei Sprachen gleich greift. */
  function istBauteilKategorie() {
    return /\/products\/(switches|server-components|gpus-and-accelerators)\/?$/.test(location.pathname);
  }
  var T_BT = {
    de: { auge: "Beratung", titel: "Unsere Expertise – Ihr Vorteil",
          text: "Sprechen Sie direkt mit unserem Software- und Hardware-Team – kostenlos und unverbindlich.",
          knopf: "Beratung anfragen" },
    en: { auge: "Consulting", titel: "Our expertise – your advantage",
          text: "Talk directly to our software and hardware team – free of charge and without obligation.",
          knopf: "Request advice" },
    el: { auge: "Συμβουλευτική", titel: "Η τεχνογνωσία μας – το πλεονέκτημά σας",
          text: "Μιλήστε απευθείας με την ομάδα μας για software και hardware – δωρεάν και χωρίς δέσμευση.",
          knopf: "Ζητήστε συμβουλή" }
  };

  function isBlockedPage() {
    var p = location.pathname;
    return /(^|\/)(cart|checkout)(\/|$)/.test(p) || /\/pages\//.test(p);
  }

  function esc(x) {
    return (x == null ? "" : String(x))
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /* Gezeichnete Silhouette — braucht keine Datei und faellt nie aus. */
  function silhouette() {
    return '<svg viewBox="0 0 48 48" aria-hidden="true">' +
           '<circle cx="24" cy="18" r="8"/>' +
           '<path d="M8 44c0-8.8 7.2-14 16-14s16 5.2 16 14z"/></svg>';
  }

  /* Kreise im Beratungskasten der Kategorieseiten (19.12.2026): solange die
     alte Liste TEAM leer ist, die beiden Ansprechpartner der Sprache aus
     ANSPRECH -- auf Hardware-Kategorien der Hardware-Kollege zuerst. Ohne
     Foto steht die Silhouette, der Name erscheint beim Darueberfahren. */
  function kreisListe() {
    if (TEAM.length) return TEAM;
    var a = ANSPRECH[lang()] || ANSPRECH.en;
    return sortiment() === "hardware" || istBauteilKategorie() ? [a.hw, a.sw] : [a.sw, a.hw];
  }
  function avatare() {
    var liste = kreisListe();
    var out = "", n = TEAM.length ? Math.max(TEAM.length, TEAM_SLOTS) : liste.length;
    for (var i = 0; i < n; i++) {
      var m = liste[i];
      if (m && m.datei) {
        /* Faellt die Datei aus, ersetzt onerror sie durch die
           Silhouette — die Seite bleibt also heil. */
        out += '<span class="sof-t-av" title="' + esc(m.name || "") + '">' +
               '<img src="' + BILD_BASIS + esc(m.datei) + '" alt="' +
               esc(m.name || "") + '" loading="lazy" ' +
               'onerror="this.parentNode.innerHTML=\'' +
               silhouette().replace(/'/g, "&#39;") + '\'">' +
               "</span>";
      } else {
        out += '<span class="sof-t-av sof-t-av--leer"' +
               (m && m.name ? ' title="' + esc(m.name) + '"' : "") + ">" + silhouette() + "</span>";
      }
    }
    /* Namen neben den Kreisen, solange die Fotos fehlen -- sonst waeren es
       zwei anonyme Silhouetten. */
    if (!TEAM.length) {
      out += '<span style="margin-left:18px;font-size:12px;line-height:1.35;color:#1E3A8A;font-weight:600;">' +
             liste.map(function (m) { return esc(m.name); }).join("<br>") + "</span>";
    }
    return out;
  }

  /* ---- 1. Beratungskasten -------------------------------------------- */
  function kasten() {
    var d = document.querySelector(".grid__description");
    if (!d || d.querySelector(".sof-t-box")) return;
    if (!d.querySelector(".grid__description-inner")) return;

    var x = t(), tel = TEL[lang()] || TEL.en;
    var box = document.createElement("aside");
    box.className = "sof-t-box";
    box.innerHTML =
      '<div class="sof-t-auge">' + esc(x.auge) + "</div>" +
      '<div class="sof-t-titel">' + esc(x.titel) + "</div>" +
      '<p class="sof-t-text">' + esc(x.text) + "</p>" +
      '<div class="sof-t-avs">' + avatare() + "</div>" +
      '<a class="sof-t-knopf" href="' + (B2B[lang()] || B2B.en) + '">' +
        esc(x.knopf) + '<span class="sof-t-pfeil">→</span></a>' +
      '<div class="sof-t-tel"><a href="' + tel.link + '">' +
        esc(tel.nummer) + "</a>" + (tel.hint ? "<span>" + esc(tel.hint) + "</span>" : "") + "</div>";
    d.appendChild(box);
    d.classList.add("sof-t-on");
  }

  /* ---- 2. Fakten-Leiste ---------------------------------------------- */
  var ICONS = {
    beratung: '<path d="M12 3a9 9 0 0 0-9 9v4a3 3 0 0 0 3 3h1v-8H5v-1a7 7 0 0 1 14 0v1h-2v8h1a3 3 0 0 0 3-3v-4a9 9 0 0 0-9-9z"/>',
    lieferung: '<path d="M13 2 3 14h7l-1 8 10-12h-7z"/>',
    geprueft: '<path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m9 12 2 2 4-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
  };

  function fakt(icon, titel, sub) {
    return '<div class="sof-f-item">' +
             '<span class="sof-f-ic"><svg viewBox="0 0 24 24">' + icon +
             "</svg></span>" +
             '<span class="sof-f-tx"><b>' + esc(titel) + "</b>" +
             "<i>" + esc(sub) + "</i></span></div>";
  }

  /* Die Leiste haengt unter dem Beschreibungstext, NICHT ueber den
     Produkten. Zwei Gruende: Auf den Ueberkategorieseiten
     (/products/office-productivity und die drei anderen) gibt es gar
     keine Produktliste, sondern nur Unterkategorien — dort fehlte sie
     sonst ganz. Und links unter dem Text stand eine leere Flaeche,
     weil der Beratungskasten rechts hoeher ist als der Text. Die
     Leiste fuellt sie. */
  function leiste() {
    /* Auf Produktseiten gar nicht: Dort hat der Kunde Lieferzeit,
       Ansprechpartner und Datenblatt bereits gesehen — die Leiste
       wiederholte sie nur. Sie landete dort, weil der Block "Das könnte
       Ihnen auch gefallen" dieselbe Klasse .grid__products benutzt wie
       die Kategorieliste. */
    if (document.querySelector(".product-details")) return;

    var ziel = document.querySelector(".grid__description-inner");
    if (!ziel) {                       /* Kategorie ohne Beschreibung */
      var g = document.querySelector(".grid__products");
      if (!g || !g.parentNode) return;
      if (g.parentNode.querySelector(".sof-f-bar")) return;
      ziel = null;
    } else if (ziel.querySelector(".sof-f-bar")) return;

    var satz = (FAKTEN[istBauteilKategorie() ? "bauteil" : sortiment()] || FAKTEN.software);
    var f = satz[lang()] || satz.en;
    var reihe = [ICONS.beratung, ICONS.lieferung, ICONS.geprueft];
    var bar = document.createElement("div");
    bar.className = "sof-f-bar";
    bar.innerHTML = f.map(function (e, i) {
      return fakt(reihe[i], e[0], e[1]);
    }).join("");

    if (ziel) {
      ziel.appendChild(bar);
    } else {
      var g2 = document.querySelector(".grid__products");
      if (g2 && g2.parentNode) g2.parentNode.insertBefore(bar, g2);
    }
  }

  /* ---- 3. Ansprechpartner auf der Produktseite ----------------------- */
  /* Zeigt einen Mitarbeiter unter dem Kaufbereich. Sind mehrere fuer die
     Kategorie zustaendig, wechseln sie im Takt — daher der Wechselbanner.
     Solange keine Portraits hinterlegt sind, erscheint ein Eintrag mit
     Silhouette; der Baustein ist damit von Anfang an sichtbar und muss
     spaeter nicht neu platziert werden. */
  var wechsel = null;

  /* ---- Ansprechpartner auf der Produktseite (19.12.2026, von Stergios
     freigegeben): je Sprache einer fuer Software und einer fuer Hardware
     (Server, Komponenten, Switches). Name und Funktion stehen schon; die
     Fotos folgen. Dann je Person die Datei unter team/ ins Repo legen und
     hier bei "datei" eintragen (z. B. "thomas-franke.jpg") -- bis dahin
     bleibt "datei" leer und die Silhouette steht. Bewusst nicht schon jetzt
     eingetragen: Jeder Seitenaufruf luede sonst eine Datei, die es noch
     nicht gibt. */
  var ANSPRECH = {
    de: { sw: { name: "Steffen Maier",    rolle: "Licensing Professional & Compliance Executive", datei: "" },
          hw: { name: "Thomas Franke",    rolle: "Server & Components Executive",                 datei: "" } },
    en: { sw: { name: "George Stefanou",  rolle: "Licensing Professional & Compliance Executive", datei: "" },
          hw: { name: "Andreas Moraitis", rolle: "Server & Components Executive",                 datei: "" } },
    el: { sw: { name: "\u0393\u03b5\u03ce\u03c1\u03b3\u03b9\u03bf\u03c2 \u03a3\u03c4\u03b5\u03c6\u03ac\u03bd\u03bf\u03c5",
                rolle: "\u03a3\u03cd\u03bc\u03b2\u03bf\u03c5\u03bb\u03bf\u03c2 \u0391\u03b4\u03b5\u03b9\u03bf\u03b4\u03bf\u03c4\u03ae\u03c3\u03b5\u03c9\u03bd & \u03a3\u03c5\u03bc\u03bc\u03cc\u03c1\u03c6\u03c9\u03c3\u03b7\u03c2", datei: "" },
          hw: { name: "\u0391\u03bd\u03b4\u03c1\u03ad\u03b1\u03c2 \u039c\u03c9\u03c1\u03b1\u0390\u03c4\u03b7\u03c2",
                rolle: "\u0395\u03b9\u03b4\u03b9\u03ba\u03cc\u03c2 Servers & \u0395\u03be\u03b1\u03c1\u03c4\u03b7\u03bc\u03ac\u03c4\u03c9\u03bd", datei: "" } }
  };

  function zustaendig() {
    if (!TEAM.length) {
      var a = ANSPRECH[lang()] || ANSPRECH.en;
      return [istHardwareSeite() ? a.hw : a.sw];
    }
    var b = document.querySelector(".ec-breadcrumbs");
    var txt = b ? b.textContent : "";
    var pass = TEAM.filter(function (m) {
      return !m.bereich || m.bereich.test(txt);
    });
    return pass.length ? pass : [null];   /* null = Silhouette */
  }

  function beraterKarte(m) {
    var x = BERATER[lang()] || BERATER.en;
    var tel = TEL[lang()] || TEL.en;
    var bild = (m && m.datei)
      ? '<img src="' + BILD_BASIS + esc(m.datei) + '" alt="' +
        esc(m.name || "") + '" loading="lazy" ' +
        'onerror="this.parentNode.innerHTML=\'' +
        silhouette().replace(/'/g, "&#39;") + '\'">'
      : silhouette();

    return '<div class="sof-b-foto">' + bild + "</div>" +
           '<div class="sof-b-tx">' +
             '<div class="sof-b-auge">' + esc(x.auge) + "</div>" +
             (m && m.name
                ? '<div class="sof-b-name">' + esc(m.name) + "</div>" : "") +
             (m && m.rolle
                ? '<div class="sof-b-rolle">' + esc(m.rolle) + "</div>" : "") +
             '<div class="sof-b-zeile">' + esc(x.zeile) + "</div>" +
             '<div class="sof-b-telbox">' +
               '<a class="sof-b-tel" href="' + tel.link + '">' +
                 '<svg class="sof-b-telic" viewBox="0 0 24 24" aria-hidden="true">' +
                 '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.58 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>' +
                 "</svg>" + esc(tel.nummer) + "</a>" +
               (tel.hint ? '<span class="sof-b-telhint">' + esc(tel.hint) + "</span>" : "") +
               /* Erreichbarkeit: Die Zeiten stehen sonst nur in der
                  Ankuendigungsleiste ganz oben und sind beim Scrollen
                  weg. Wer abends auf die Nummer schaut, ruft sonst
                  vergeblich an. */
               '<span class="sof-b-zeit">' + esc(tel.zeit) + "</span>" +
             "</div>" +
           "</div>";   /* kein Knopf mehr -- siehe Kommentar bei DOKU */
  }

  function dokuKarte() {
    var x = DOKU[lang()] || DOKU.en;
    function zeile(klasse, ziel, text, symbol) {
      return '<a class="sof-d-z ' + klasse + '" href="' + ziel + '">' +
             symbol + '<span>' + esc(text) + '</span></a>';
    }
    var blatt = '<svg viewBox="0 0 24 24" fill="none" stroke="#23B8A6" stroke-width="1.7" ' +
      'aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>' +
      '<path d="M14 2v6h6"/></svg>';
    var brief = '<svg viewBox="0 0 24 24" fill="none" stroke="#23B8A6" stroke-width="1.7" ' +
      'aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2"/>' +
      '<path d="m3 7 9 6 9-6"/></svg>';
    if (!istHardwareSeite()) {
      var s = DOKU_SW[lang()] || DOKU_SW.en;
      var h = hersteller();
      var hzu = (lang() === "de" && h.zu_de) ? h.zu_de : h.zu;
      return '<div class="sof-d-auge">' + esc(x.auge) + "</div>" +
             '<a class="sof-d-z" href="' + hzu + '" target="_blank" rel="noopener">' +
               blatt + '<span>' + esc(s.herst.replace("{h}", h.name)) + '</span></a>' +
             zeile("", s.lizenz_zu, s.lizenz, blatt) +
             zeile("sof-d-mail", "mailto:" + x.mail, x.mail, brief);
    }
    return '<div class="sof-d-auge">' + esc(x.auge) + "</div>" +
           /* Platz fuer das Datenblatt -- softano_datenblatt.js fuellt ihn,
              wenn es fuer dieses Modell eines gibt. Bleibt sonst leer. */
           '<div class="sof-d-dbplatz"></div>' +
           (istBauteil()
             ? (herstellerseite()
                 ? '<a class="sof-d-z" href="' + esc(herstellerseite()) + '" target="_blank" rel="noopener">' +
                     blatt + '<span>' + esc(x.technik) + '</span></a>'
                 : "")
             : zeile("", x.klassen_zu, x.klassen, blatt)) +
           zeile("", x.garantie_zu, x.garantie, blatt) +
           zeile("sof-d-mail", "mailto:" + x.mail, x.mail, brief);
  }

  function berater() {
    /* Unter dem Produktbild, ueber der Beschreibung — nicht in der
       Seitenspalte. Dort ist die Flaeche breit und bisher leer, und die
       Karte konkurriert nicht mit dem Kaufknopf, den sie nur ergaenzen
       soll. */
    var beschr = document.querySelector(".product-details__description");
    var ziel = beschr && beschr.parentNode ? beschr.parentNode : null;
    if (!ziel) return;
    if (ziel.querySelector(".sof-b-reihe")) return;
    /* Bei Software haengt der Herstellerlink an der Brotkrumenleiste:
       erst bauen, wenn sie steht (scan() laeuft danach erneut). */
    if (!istHardwareSeite() && !document.querySelector(".ec-breadcrumbs")) return;

    var leute = zustaendig();
    /* Funktion unter dem Namen -- das Shop-CSS kennt die Zeile noch nicht. */
    if (!document.getElementById("sof-b-rolle-stil")) {
      var st = document.createElement("style");
      st.id = "sof-b-rolle-stil";
      st.textContent = ".ec-store .sof-b-card .sof-b-rolle{grid-column:1 !important;justify-self:start !important;" +
        "margin:-2px 0 0 !important;font-size:12px !important;font-weight:500 !important;line-height:1.3 !important;color:#0f7d70 !important;}";
      (document.head || document.documentElement).appendChild(st);
    }
    var reihe = document.createElement("div");
    reihe.className = "sof-b-reihe";
    /* Abstand zum Titel darunter (18.12.2026): Die Beschreibung hat
       margin-top:-60px aus dem Shop-CSS und rutschte dadurch unter den
       Kasten -- der Titel klebte direkt an dessen Unterkante. Ecwids
       Ueberschrift "Produktbeschreibung" lag bisher verdeckt hinter dem
       Kasten; mit dem Abstand wuerde sie sichtbar. Sie bleibt aus --
       siehe ueberschriftAus(). */
    reihe.style.setProperty("margin-bottom", "92px", "important");
    var card = document.createElement("div");
    card.className = "sof-b-card";
    card.innerHTML = beraterKarte(leute[0]);
    var doku = document.createElement("div");
    doku.className = "sof-d-card";
    doku.innerHTML = dokuKarte();
    reihe.appendChild(card);
    reihe.appendChild(doku);
    ziel.insertBefore(reihe, beschr);
    ueberschriftAus();

    /* Wechsel nur, wenn es wirklich mehrere gibt. Ein einzelner
       Ansprechpartner, der sich selbst ersetzt, waere sinnlose Unruhe. */
    if (wechsel) { clearInterval(wechsel); wechsel = null; }
    if (leute.length > 1) {
      var i = 0;
      wechsel = setInterval(function () {
        if (!document.body.contains(card)) {
          clearInterval(wechsel); wechsel = null; return;
        }
        i = (i + 1) % leute.length;
        card.classList.add("sof-b-weg");
        setTimeout(function () {
          card.innerHTML = beraterKarte(leute[i]);
          card.classList.remove("sof-b-weg");
        }, 260);
      }, 7000);
    }
  }

  /* Ecwid baut die Beschreibung bei Seitenwechseln neu auf, deshalb bei
     jedem scan() erneut -- nur eine Stilangabe, kein Umbau. */
  function ueberschriftAus() {
    var h = document.querySelectorAll(
      ".product-details__description > .product-details__general-info > .product-details-module__title");
    for (var i = 0; i < h.length; i++) {
      if (h[i].style.getPropertyValue("display") !== "none") {
        h[i].style.setProperty("display", "none", "important");
      }
    }
  }

  function scan() {
    if (isBlockedPage()) return;
    if (document.querySelector(".sof-b-reihe")) ueberschriftAus();
    kasten();
    leiste();
    berater();
  }

  /* Ecwid zeichnet die Seite nach einem Wechsel stueckweise auf -
     beim Zurueckgehen besonders. Die alte Schleife hielt an, sobald
     EINES der beiden Elemente dastand; das zweite, das erst spaeter
     seinen Platz bekam, fehlte dann. Derselbe Baufehler wie in
     cat_cards, dort am 29.11.2026 nachgewiesen.
     scan() ist beliebig oft aufrufbar: leiste() und berater() pruefen
     beide selbst, ob ihr Element schon steht. */
  var beobachter = null;
  function beobachten() {
    if (beobachter || !window.MutationObserver || !document.body) return;
    var warten = null;
    beobachter = new MutationObserver(function () {
      if (warten) return;
      warten = setTimeout(function () { warten = null; scan(); }, 150);
    });
    beobachter.observe(document.body, { childList: true, subtree: true });
  }

  function burst() {
    if (isBlockedPage()) return;
    beobachten();
    var n = 0;
    (function step() {
      scan();
      if (++n >= 25) return;
      setTimeout(step, 200);
    })();
  }

  function register() {
    if (Ecwid.OnPageLoaded) Ecwid.OnPageLoaded.add(burst);
    if (Ecwid.OnPageSwitch) Ecwid.OnPageSwitch.add(burst);
    burst();
  }
  function boot() {
    if (window.Ecwid && Ecwid.OnAPILoaded) { Ecwid.OnAPILoaded.add(register); return; }
    var n = 0;
    (function wait() {
      if (window.Ecwid && Ecwid.OnAPILoaded) { Ecwid.OnAPILoaded.add(register); return; }
      if (n++ < 100) setTimeout(wait, 100);
    })();
  }

  if (document.body) boot();
  else document.addEventListener("DOMContentLoaded", boot);
})();
