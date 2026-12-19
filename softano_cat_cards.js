/* =====================================================================
   SOFTANO.EU — KATEGORIE-KACHELN v10 (13.09.2026)
   ---------------------------------------------------------------------
   Einbindung: Website -> Design -> JavaScript-Code, EINE Zeile:
     <script src="https://cdn.jsdelivr.net/gh/Softano/softano-shop@HASH/
                  softano_cat_cards.js" defer></script>
   Das Feld ist zeichenbegrenzt, deshalb liegt der Code hier und nicht dort.

   WAS ES TUT
   Ecwid rendert in der Kachel nur Bild, Ribbon, Name, SKU, Preis und
   Knopf. Der Name traegt die gesamte Technik als Fliesstext ueber sechs
   Zeilen ("... 16-Core OEM 64Bit Mehrsprachig Dauerlizenz") — lesbar,
   aber nicht erfassbar.

   Dieses Skript ersetzt die ANZEIGE des Namens durch die Struktur der
   Produktseite: Produktlinie klein und tuerkis, Variante gross, darunter
   Edition, Lizenzumfang und Lizenzform als Chips.

   Der Produktname im Katalog wird NICHT angetastet. Er bleibt fuer
   Suche, Rechnungen, Lizenzzertifikate und Suchmaschinen vollstaendig
   erhalten — er wird nur optisch ersetzt und bleibt als title-Attribut
   und fuer Vorlesegeraete lesbar.

   WOHER DIE WERTE KOMMEN
   Aus einer EINZIGEN Abfrage pro Seite an die Ecwid-Schnittstelle, mit
   dem oeffentlichen Token der Custom App und lang= aus dem Pfad. Die
   Werte kommen dadurch bereits uebersetzt zurueck; keine eigene
   Uebersetzungstabelle noetig.

   BEKANNTE EIGENHEIT: "Licence channel" und das Altmerkmal "Lizenzform"
   liefern denselben Wert. Doppelte Chips werden deshalb aussortiert,
   sonst stuende dort "CSP · CSP".
   ===================================================================== */
(function () {
  "use strict";

  var STORE = "123703327";
  var APP   = "custom-app-123703327-2";

  /* Nur Kategorie- und Suchseiten. Warenkorb und Kasse nie anfassen. */
  function isBlockedPage() {
    var p = location.pathname;
    return /(^|\/)(cart|checkout)(\/|$)/.test(p) || /\/pages\//.test(p);
  }

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }

  /* Anzeigenamen der Merkmale je Sprache. Reihenfolge = Chip-Reihenfolge.
     Mehrere Schreibweisen je Eintrag, weil die Anzeigenamen im Backend
     schon einmal abwichen (siehe Panel v16, griechische Fassung). */
  /* Rangfolge der Merkmals-Chips: Lizenzform, Edition, Lizenzumfang.
     Zusammen mit dem Angebotsart-Chip zeigt die Kachel HOECHSTENS ZWEI
     Chips (MAX_CHIPS) — was nicht mehr hineinpasst, entfaellt. Drei
     lange Werte passen in einer viertelbreiten Kachel nie nebeneinander;
     statt einer Sonderregel je Sortiment entscheidet der Rang. */
  /* Ab 29.11.2026 stehen hinter den Software-Merkmalen die der
     Hardware: Gehaeusetyp und Generation. Eine gemeinsame Liste
     genuegt, weil kein Produkt beide Welten traegt - ein Server hat
     keine Lizenzform, eine Lizenz keinen Gehaeusetyp. Der Rang
     entscheidet, es braucht keine Fallunterscheidung nach Sortiment.
     Die beiden sind dieselben zwei Angaben, die auch der Wettbewerb
     (Serverhero) auf seine Kacheln schreibt. */
  /* Ab 16.12.2026 stehen hinter der Generation die Laufwerksschaechte.
     Grund: Die 21 Storage-Geraete (Disk Arrays und Expansion Enclosures)
     tragen keine Generation -- die gibt es bei ihnen nicht --, und ihre
     Kachel zeigte darum nur einen Chip. Die Schaechte sind bei Storage
     ohnehin die Angabe, nach der gekauft wird. Eine Fallunterscheidung
     nach Sortiment braucht es nicht: Bei den 98 Servern greifen schon
     Gehaeusetyp und Generation, sodass MAX_CHIPS die Schaechte dort von
     selbst verdraengt. Faellt bei einem Server die Generation einmal
     aus, ruecken sie nach -- besser als eine leere Stelle. */
  var KEYS = {
    de: [["Lizenzform", "Licence channel", "License channel"], ["Edition"], ["Lizenzumfang"],
         ["Gehäusetyp"], ["Generation"], ["Laufwerksschächte"]],
    en: [["Licence channel", "License channel"], ["Edition"],
         ["Licence quantity", "License quantity"],
         ["Form factor"], ["Generation"], ["Drive bays"]],
    el: [["Κανάλι αδειοδότησης", "Lizenzform"], ["Edition", "Έκδοση προϊόντος"],
         ["Εύρος αδειοδότησης", "Ποσότητα άδειας"],
         ["Τύπος πλαισίου"], ["Γενιά"], ["Θέσεις δίσκων"]]
  };
  var MAX_CHIPS = 2;
  var LINE    = { de: "Produktlinie", en: "Product line", el: "Σειρά" };
  var VARIANT = { de: "Variante",     en: "Variant",      el: "Παραλλαγή" };

  /* Lieferart: entscheidet, ob der Sofortlieferung-Hinweis erscheint.
     Bewusst am Merkmal festgemacht und nicht an der Kategorie — sobald
     Hardware dazukommt, faellt der Hinweis dort automatisch weg. */
  var DELIV     = { de: "Lieferart", en: "Delivery", el: "Τρόπος παράδοσης" };

  /* Merkmal "Lieferzeit" (angelegt 11.09.). Es ersetzt den frueheren
     festen Text "Digitale Lieferung": Der stimmte nur bei Software und
     waere bei Hardware schlicht falsch gewesen. */
  var LZEIT = { de: "Lieferzeit", en: "Delivery time", el: "Χρόνος παράδοσης" };

  /* Angebotsart als eigener Chip. Bei den Abonnements unterscheiden sich
     Neuanschaffung und Verlaengerung sonst nur im Produktnamen — in der
     Kachel steht der aber gekuerzt, sodass acht Produkte gleich
     aussehen. */
  var ANGEBOT = { de: "Angebotsart", en: "Offer type", el: "Τύπος προσφοράς" };
  var IST_VERL = /^(Laufzeitverl|Renewal|Ανανέωση)/i;

  /* Fuer die Kachel wird der Wert gekuerzt — die vollen Saetze sind
     dort zu lang. Abgeschnitten wird an zwei Stellen: am Trennpunkt
     (dahinter steht der optionale Datentraeger) und vor der
     Bestellzeit-Bedingung. Die vollstaendige Angabe bleibt auf der
     Produktseite und in den AGB. */
  /* Ohne \b beim griechischen Ausdruck: Die Wortgrenze in JavaScript
     kennt nur lateinische Buchstaben, bei "για παραγγελίες" greift sie
     nicht und die Bestellzeit bliebe in der Kachel stehen. */
  var KAPPEN = /\s*(·|\bbei Bestellung\b|\bfor orders\b|για παραγγελίες)/;
  function kurz(v) {
    return String(v).split(KAPPEN)[0].replace(/[\s,;·-]+$/, "").trim();
  }

  /* Orange statt gruen, wenn die Lieferzeit erst auf Anfrage feststeht.
     Geprueft wird die GEKUERZTE Fassung — sonst wuerde "Datenträger auf
     Wunsch" im Wert 3 faelschlich als Anfrage gelesen. */
  var ANFRAGE = /(auf Anfrage|on request|κατόπιν αιτήματος)/i;

  /* "ab" vor dem Preis, wenn ein Produkt Varianten hat. Der Grundpreis
     ist dann der guenstigste Einstieg — ohne den Zusatz liest ihn der
     Kunde als Festpreis und erlebt beim Umschalten eine Ueberraschung.
     Serverhero macht es genauso ("ab 370,00 €"). */
  var AB = { de: "ab", en: "from", el: "από" };
  var ELECTRO   = /^(elektronisch|electronic|ηλεκτρονικά)/i;
  var DELIV_TXT = {
    de: "Digitale Lieferung",
    en: "Digital delivery",
    el: "Ψηφιακή παράδοση"
  };

  /* Zustand: steuert den Zertifikatshinweis. Gleiche Logik wie im Panel
     auf der Produktseite, damit Kategorie und Produkt dasselbe sagen. */
  var COND      = { de: "Zustand", en: "Condition", el: "Κατάσταση" };
  var PRE_OWNED = /^(pre-?owned|refurbished)/i;

  /* ---- Zwillingserkennung (26.11.2026) ----------------------------------
     Zwilling heisst: gleiche Produktlinie und gleiche Variante wie das
     Produkt, dessen Seite gerade offen ist. Die Werte kommen aus derselben
     Abfrage und derselben Sprache wie die der Kacheln, deshalb genuegt ein
     Vergleich nach Kleinschreibung und zusammengezogenen Leerzeichen. */
  function norm(s) {
    return String(s || "").replace(/\s*·\s*/g, " ")
                          .replace(/\s+/g, " ").trim().toLowerCase();
  }
  var eigen = null;                 /* { id, linie, variante } */

  /* Die Produkt-ID der offenen Seite. Ecwid.currentPage gibt es auf
     dieser Storefront-Fassung nicht - am Shop geprueft, es ist dort
     null. Die Angabe kommt deshalb aus derselben Rueckmeldung, aus der
     auch der Seitentyp stammt (siehe burst), und Ecwid.currentPage
     bleibt nur als Rueckfall stehen. */
  function eigenProduktId() {
    if (!istProduktseite()) return "";
    var p = window.Ecwid && Ecwid.currentPage;
    var id = (p && p.productId) || seitenProduktId || "";
    return id ? String(id) : "";
  }
  var CERT_TXT  = {
    de: "Inkl. Löschzertifikat",
    en: "Incl. deletion certificate",
    el: "Με πιστοποιητικό διαγραφής"
  };

  /* ---- Anfrage-Kacheln (16.12.2026) -------------------------------------
     Hardware laeuft ueber den Konfigurator. "Preis auf Anfrage" und ein
     oranger Lieferhinweis lasen sich wie ein Mangel -- dabei ist es der
     Vorteil: der Kunde konfiguriert nach seinen Vorgaben und bekommt drei
     Angebote. Darum sagt die Kachel das jetzt auch so. */
  var DREI_TXT   = {
    de: "3 Angebote zur Auswahl",
    en: "3 quotes to choose from",
    el: "3 προσφορές προς επιλογή"
  };
  /* Bauteile (Artikelnummer 59xxx, seit 19.12.2026) bekommen EIN Angebot,
     keine drei Konfigurationen -- die Zeile oben waere dort falsch. */
  var EIN_TXT    = {
    de: "Angebot in 1 Werktag",
    en: "Quote in 1 business day",
    el: "Προσφορά σε 1 εργάσιμη"
  };

  function esc(x) {
    return (x == null ? "" : String(x))
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /* Steht der Wert schon im Titel? Dann waere der Chip eine reine
     Wiederholung und faellt weg.

     Zahl UND Einheit muessen zusammen passen. Die Zahl allein reicht
     nicht: "5 Users" gegen "User-CAL 5-Pack" waere sonst eine
     Uebereinstimmung, weil die 5 im Titel vorkommt — der Chip fiele
     faelschlich weg. Geprueft wird deshalb Zahl + Wortstamm der
     Einheit: "16 Cores" trifft "Standard 16-Core" (16-cor),
     "5 Users" trifft "5-Pack" NICHT. */
  function inTitle(value, titleLower) {
    var probe = value.toLowerCase().replace(/\s+/g, " ").trim();
    if (!probe) return false;
    if (titleLower.indexOf(probe) !== -1) return true;      // wortgleich

    var m = probe.match(/^(\d+)\s*(\S+)/);                  // "16 cores"
    if (!m) return false;
    var zahl = m[1], stamm = m[2].slice(0, 3);
    if (stamm.length < 3) return false;
    var re = new RegExp(zahl + "[\\s·\\-]*" + stamm);
    return re.test(titleLower);
  }

  /* Wert eines Merkmals holen, erste passende Schreibweise gewinnt */
  function val(attrs, names) {
    for (var i = 0; i < names.length; i++) {
      for (var j = 0; j < attrs.length; j++) {
        if (attrs[j].name === names[i] && attrs[j].value) return attrs[j].value;
      }
    }
    return null;
  }


  /* ---- Verwandte Produkte sortieren (23.09.2026) ------------------------
     Ecwid speichert die verwandten Produkte aufsteigend nach Artikel-
     nummer und verwirft die Reihenfolge aus der Importdatei — geprueft an
     vier Produkten. Die gewuenschte Reihenfolge wird deshalb hier gesetzt:
     die gebrauchte Fassung zuerst, danach nach Preis aufsteigend.
     Nur auf Produktseiten; in Kategorien bleibt die Sortierung des Shops.

     Korrektur 26.11.2026: "gebraucht zuerst, dann Preis" stellte das
     billigste gebrauchte Produkt nach vorn, nicht das passende. Auf der
     Seite von Office 2024 Professional Plus CSP stand damit Office 2024
     Standard gebraucht (229,95) vor Office 2024 Professional Plus
     gebraucht (249,95) - der eigentliche Preisvergleich rutschte auf
     Platz zwei. Jetzt entscheidet zuerst, ob Produktlinie und Variante
     mit dem geoeffneten Produkt uebereinstimmen.

     Korrektur 19.11.2026: Die Pruefung lief frueher ueber die Adresse
     (/products/...). In diesem Shop liegen Kategorien und Produkte aber
     unter derselben Adresse - /products/windows-11 ist eine Kategorie,
     /products/windows-server-2025-standard-16-core ein Produkt. Dadurch
     wurden auch Kategorien umsortiert und die im Shop eingestellte
     Reihenfolge im Browser wieder ueberschrieben. Jetzt entscheidet der
     Seitentyp, den Ecwid selbst meldet. */
  function sortRelated() {
    if (!istProduktseite()) return;
    var wraps = document.querySelectorAll(".grid-product__wrap[data-sof-po]");
    if (wraps.length < 2) return;
    var gruppen = [];
    for (var i = 0; i < wraps.length; i++) {
      var kachel = wraps[i].closest(".grid-product");
      if (!kachel || !kachel.parentNode) continue;
      var p = kachel.parentNode;
      if (gruppen.indexOf(p) === -1) gruppen.push(p);
    }
    for (var g = 0; g < gruppen.length; g++) {
      var eltern = gruppen[g];
      var kinder = [];
      for (var k = 0; k < eltern.children.length; k++) {
        var c = eltern.children[k];
        if (c.querySelector && c.querySelector(".grid-product__wrap[data-sof-po]")) kinder.push(c);
      }
      if (kinder.length < 2) continue;
      /* Rangfolge (26.11.2026)
         0  der gebrauchte Zwilling: gleiche Produktlinie, gleiche
            Variante, Zustand gebraucht
         1  alle uebrigen gebrauchten
         2  alle neuen
         Innerhalb eines Rangs nach Preis aufsteigend.

         Rang 0 hebt den Zwilling nur INNERHALB des gebrauchten Blocks
         nach vorn. Seiten ohne gebrauchten Zwilling behalten deshalb
         genau die Reihenfolge von vorher. Das teurere Gegenstueck wird
         absichtlich NICHT vorgezogen: auf der Seite einer gebrauchten
         Volumenlizenz fuer 88 Euro stand sonst als erste Empfehlung der
         CSP-Artikel fuer 12.800 Euro. Der Vergleich soll von der teuren
         Seite zur guenstigen wirken, nicht umgekehrt.

         Ohne Angaben zum eigenen Produkt - etwa wenn die Abfrage
         fehlschlaegt - bleibt es bei "gebraucht zuerst, dann Preis". */
      var e = (eigen && eigen.id === eigenProduktId() &&
               eigen.linie && eigen.variante) ? eigen : null;
      var schluessel = function (el) {
        var w = el.querySelector(".grid-product__wrap[data-sof-po]");
        var po = w.getAttribute("data-sof-po") === "1";
        var zwilling = !!e && po &&
                       w.getAttribute("data-sof-linie") === e.linie &&
                       w.getAttribute("data-sof-variante") === e.variante;
        return [zwilling ? 0 : (po ? 1 : 2),
                parseFloat(w.getAttribute("data-sof-preis")) || 0];
      };
      var sortiert = kinder.slice().sort(function (a, b) {
        var x = schluessel(a), y = schluessel(b);
        return (x[0] - y[0]) || (x[1] - y[1]);
      });
      var gleich = true;
      for (var n = 0; n < kinder.length; n++) if (kinder[n] !== sortiert[n]) { gleich = false; break; }
      if (gleich) continue;                       /* idempotent */
      for (var m = 0; m < sortiert.length; m++) eltern.appendChild(sortiert[m]);
    }
  }

  /* Nur die Kacheln, die noch nicht abgearbeitet sind. Der Merker
     data-sof-done wird gesetzt, sobald der Shop zu einer Kachel
     geantwortet hat - gleich ob daraus ein Kopf wurde oder nicht. So
     wird keine Kachel zweimal abgefragt und keine vergessen. */
  function offeneIds() {
    var out = [], seen = {};
    var w = document.querySelectorAll(
      '.grid-product__wrap[data-product-id]:not([data-sof-done])');
    for (var i = 0; i < w.length; i++) {
      var id = w[i].getAttribute("data-product-id");
      if (id && !seen[id]) { seen[id] = 1; out.push(id); }
    }
    return out;
  }

  /* Kachel umbauen. Idempotent: zweimal aufgerufen passiert nichts. */
  function paint(id, data) {
    var wrap = document.querySelector(
      '.grid-product__wrap[data-product-id="' + id + '"]');
    if (!wrap) return;
    /* Fuer die Sortierung der verwandten Produkte hinterlegt (23.09.2026) */
    wrap.setAttribute("data-sof-po", data.preOwned ? "1" : "0");
    wrap.setAttribute("data-sof-preis", String(data.preis || 0));
    /* Fuer die Zwillingserkennung in sortRelated (26.11.2026) */
    wrap.setAttribute("data-sof-linie", norm(data.line));
    wrap.setAttribute("data-sof-variante", norm(data.variant));
    var title = wrap.querySelector(".grid-product__title-inner");
    if (!title || title.querySelector(".sof-c-head")) return;

    var full = (title.textContent || "").trim();
    var L = data.line, V = data.variant;
    if (!L && !V) return;                       // ohne Kopf kein Umbau

    if (V) V = V.replace(/\s*·\s*/g, " ").trim();

    /* Der Angebotsart-Chip steht immer vorn, vor den Merkmals-Chips. */
    var vorn = "";
    if (data.angebot) {
      vorn = '<span class="sof-c-ang ' +
             (IST_VERL.test(data.angebot) ? "verl" : "neu") + '">' +
             esc(data.angebot) + "</span>";
    }

    var rest = data.chips.slice(0, MAX_CHIPS - (vorn ? 1 : 0));
    var chips = vorn + rest
      .map(function (c) {
        /* Die Lizenzform bekommt eine eigene Klasse: sie ist das
           Unterscheidungsmerkmal zwischen sonst gleichen Produkten und
           wird in der Kachel hervorgehoben. ALLE Auspraegungen gleich —
           eine einzelne hervorzuheben waere Lenkung, nicht Information. */
        var cls = c.channel ? ' class="sof-c-ch"' : "";
        return "<span" + cls + ">" + esc(c.value) + "</span>";
      })
      .join("");

    /* Der vollstaendige Name bleibt als title-Attribut erhalten, damit er
       beim Darueberfahren und fuer Vorlesegeraete verfuegbar bleibt. */
    title.setAttribute("title", full);
    title.innerHTML =
      '<span class="sof-c-head">' +
        (L ? '<span class="sof-c-line">' + esc(L) + "</span>" : "") +
        (V ? '<span class="sof-c-var">'  + esc(V) + "</span>" : "") +
        (chips ? '<span class="sof-c-chips">' + chips + "</span>" : "") +
      "</span>" +
      '<span class="sof-c-full">' + esc(full) + "</span>";
    wrap.classList.add("sof-card-on");
    /* Banderole: Ecwid begrenzt sie auf 80 % der Bildbreite (122 px), so
       brach "Neu od. Refurbished" in zwei Zeilen um und das Bild rutschte
       tiefer als bei den Nachbarn. Volle Bildbreite reicht (Stergios 19.12.). */
    var lab = wrap.querySelector(".grid-product__label");
    if (lab) lab.style.setProperty("max-width", "100%", "important");
    /* "NEU od. REFURBISHED": die Banderole steht im Katalog schon in der
       gewuenschten Schreibweise -- das kleine Bindewort darf nicht durch die
       Grossschreibung der Kacheln wieder zu "OD." werden (Stergios 19.12.). */
    var lt = wrap.querySelector(".grid-product__label .label__text");
    if (lt && /\s(od\.|or|\u03ae)\s/.test(lt.textContent)) {
      lt.style.setProperty("text-transform", "none", "important");
    }

    /* Ersparnis in Prozent, direkt am Preis. Die Zahl kommt aus dem
       Katalog (Streichpreis gegen Verkaufspreis) und wird nicht
       geschaetzt. Dadurch hebt sich die guenstigste Variante von selbst
       hervor, ohne dass eine Lizenzform bevorzugt eingefaerbt wird. */
    if (data.save) {
      var pr = wrap.querySelector(".grid-product__price");
      if (pr && !pr.querySelector(".sof-c-save")) {
        var b = document.createElement("span");
        b.className = "sof-c-save";
        b.textContent = "−" + data.save + " %";
        pr.insertBefore(b, pr.firstChild);
      }
    }

    /* Preis-Vorsatz bei Produkten mit Varianten */
    if (data.varianten) {
      var pv = wrap.querySelector(".grid-product__price-value, .grid-product__price-amount");
      if (pv && !pv.querySelector(".sof-c-ab")) {
        var ab = document.createElement("span");
        ab.className = "sof-c-ab";
        ab.textContent = (AB[lang()] || AB.en) + " ";
        pv.insertBefore(ab, pv.firstChild);
      }
    }

    /* Lieferzeit. Steht das Merkmal am Produkt, gewinnt es; sonst
       faellt die Kachel auf den alten Text zurueck, solange die
       Lieferzeit noch nicht ueberall gepflegt ist. */
    var lz = data.lieferzeit ? kurz(data.lieferzeit) : null;
    var txt = lz || (data.electro ? (DELIV_TXT[lang()] || DELIV_TXT.en) : null);
    if (txt) {
      var inner = wrap.querySelector(".grid-product__wrap-inner");
      if (inner && !inner.querySelector(".sof-c-del")) {
        var d = document.createElement("div");
        d.className = "sof-c-del" + (ANFRAGE.test(txt) ? " sof-c-del--anfrage" : "");
        d.setAttribute("title", data.lieferzeit || txt);   /* voller Wert */
        d.innerHTML = '<span class="sof-c-dot"></span>' + esc(txt);
        inner.appendChild(d);
      }
    }

    /* Anfrage-Kachel: Preistext, Knopftext und die Angebotszeile. Nur wo
       die Lieferzeile den Anfrage-Zustand traegt -- Software bleibt wie sie
       ist. Die Texte werden bei jedem Durchlauf neu gesetzt, weil Ecwid die
       Kachel beim Filtern und Blaettern neu zeichnet. */
    var istAnfrage = !!wrap.querySelector(".sof-c-del--anfrage");
    if (istAnfrage) {
      var inner3 = wrap.querySelector(".grid-product__wrap-inner");
      if (inner3 && !inner3.querySelector(".sof-c-drei")) {
        var dr = document.createElement("div");
        dr.className = "sof-c-drei";
        var skuEl = wrap.querySelector(".grid-product__sku");
        var bauteil = /\b5[59]\d{3}\b/.test(skuEl ? skuEl.textContent : "");
        var ZT = bauteil ? EIN_TXT : DREI_TXT;
        dr.innerHTML = '<span class="sof-c-ddot"></span>' +
                       esc(ZT[lang()] || ZT.en);
        /* Wie die Lieferzeit-Zeile darueber: linksbuendig, Punkt oben.
           Zentriert sah es beim Umbruch (Griechisch) schief aus
           (Stergios 19.12.). */
        dr.style.setProperty("text-align", "left", "important");
        dr.style.setProperty("align-items", "flex-start", "important");
        var dd = dr.querySelector(".sof-c-ddot");
        if (dd) dd.style.setProperty("margin-top", "4px", "important");
        var cz = inner3.querySelector(".sof-c-cert");
        if (cz) cz.parentNode.insertBefore(dr, cz.nextSibling);
        else inner3.appendChild(dr);
      }
    }

    /* Loeschzertifikat: nur bei Pre-Owned. Der Kunde soll schon in der
       Uebersicht sehen, dass die guenstige Variante belegt uebertragen
       wird — nicht erst auf der Produktseite. */
    /* Die Zeile wird IMMER angelegt und bei Neuware nur unsichtbar
       geschaltet. Sonst waere die Pre-Owned-Karte eine Zeile hoeher, und
       weil der untere Block am Kartenrand verankert ist, saesse dort
       alles darueber — auch die Artikelnummer — auf anderer Hoehe. */
    var inner2 = wrap.querySelector(".grid-product__wrap-inner");
    if (inner2 && !inner2.querySelector(".sof-c-cert")) {
      var c2 = document.createElement("div");
      c2.className = "sof-c-cert" + (data.preOwned ? "" : " sof-c-cert--leer");
      c2.innerHTML = '<span class="sof-c-cdot"></span>' +
                     esc(CERT_TXT[lang()] || CERT_TXT.en);
      if (!data.preOwned) c2.setAttribute("aria-hidden", "true");
      inner2.appendChild(c2);
    }
  }

  /* Eine Abfrage fuer die ganze Seite */
  var running = false;
  var nachholen = false;
  function load() {
    if (isBlockedPage()) return;
    /* Laeuft schon eine Abfrage, wird dieser Aufruf nicht verworfen,
       sondern nachgeholt. Vorher ging er ersatzlos verloren. */
    if (running) { nachholen = true; return; }
    var ids = offeneIds();
    if (!ids.length) return;

    var token;
    try { token = Ecwid.getAppPublicToken(APP); } catch (e) { return; }
    if (!token) return;

    running = true;
    var lg = lang();
    /* Das Produkt der offenen Seite wird mitabgefragt, damit die
       Sortierung weiss, welche Linie und Variante der Zwilling haben
       muss. Es hat keine Kachel, paint() laeuft dafuer ins Leere. */
    var eigenId = eigenProduktId();
    var abfrage = ids.slice();
    if (eigenId && abfrage.indexOf(eigenId) === -1) abfrage.push(eigenId);

    var url = "https://app.ecwid.com/api/v3/" + STORE + "/products?productId=" +
              abfrage.join(",") + "&lang=" + lg + "&limit=100&token=" + token;

    fetch(url)
      .then(function (r) { return r.json(); })
      .then(function (d) {
        var items = d && d.items ? d.items : [];
        for (var i = 0; i < items.length; i++) {
          var p = items[i], a = p.attributes || [];
          var chips = [], seen = {};
          var set = KEYS[lg] || KEYS.en;
          var vr = (val(a, [VARIANT[lg], VARIANT.en]) || "").toLowerCase();
          for (var k = 0; k < set.length; k++) {
            var v = val(a, set[k]);
            if (!v || seen[v]) continue;   /* License channel == Lizenzform */
            seen[v] = 1;

            /* Chips, deren Wert bereits im Titel steht, weglassen. Bei
               Windows Server steht "Standard" und "16 Cores" wortgleich
               in der Variante darueber — die Wiederholung draengt den
               einzigen unterscheidenden Wert in eine zweite Zeile.
               Bei den Zugriffslizenzen ("User-CAL") traegt der
               Lizenzumfang dagegen echte Information und bleibt.
               Die Lizenzform ist IMMER dabei: sie ist das Merkmal, das
               sonst gleiche Produkte im Preis trennt. */
            var isChannel = (k === 0);
            if (!isChannel && inTitle(v, vr)) continue;
            chips.push({ value: v, channel: isChannel });
          }
          /* Streichpreis gegen tatsaechlichen Preis */
          var save = 0;
          var cmp = p.compareToPrice, now = p.defaultDisplayedPrice;
          if (cmp && now && cmp > now) {
            save = Math.round((1 - now / cmp) * 100);
            if (save < 1) save = 0;
          }
          var dl = val(a, [DELIV[lg], DELIV.en]);
          var cd = val(a, [COND[lg], COND.en]);

          paint(String(p.id), {
            line:    val(a, [LINE[lg],    LINE.en]),
            variant: val(a, [VARIANT[lg], VARIANT.en]),
            chips:   chips,
            save:    save,
            electro:  dl ? ELECTRO.test(dl.trim()) : false,
            lieferzeit: val(a, [LZEIT[lg], LZEIT.en]),
            angebot:    val(a, [ANGEBOT[lg], ANGEBOT.en]),
            varianten: !!(p.combinations && p.combinations.length),
            preis:    p.defaultDisplayedPrice || 0,
            preOwned: cd ? PRE_OWNED.test(cd.trim()) : false
          });

          if (eigenId && String(p.id) === eigenId) {
            eigen = { id: eigenId,
                      linie:    norm(val(a, [LINE[lg],    LINE.en])),
                      variante: norm(val(a, [VARIANT[lg], VARIANT.en])) };
          }
        }
        /* Jede abgefragte Kachel gilt jetzt als abgearbeitet, auch
           wenn der Shop zu ihr nichts geliefert hat. Ohne das fragte
           der Beobachter sie endlos erneut ab. */
        for (var q = 0; q < abfrage.length; q++) {
          var wq = document.querySelector(
            '.grid-product__wrap[data-product-id="' + abfrage[q] + '"]');
          if (wq) wq.setAttribute("data-sof-done", "1");
        }
        sortRelated();
      })
      .catch(function () { /* still: Kacheln bleiben wie von Ecwid geliefert */ })
      .then(function () {
        running = false;
        if (nachholen) { nachholen = false; load(); }
      });
  }

  /* Nach einem Seitenwechsel laedt Ecwid die Kacheln nach - beim
     Zurueckgehen stueckweise. Ein einmaliger Griff erwischt deshalb
     nur den ersten Schwung.
     GEMESSEN am 29.11.2026 auf /de/products/microsoft-office-2024:
     beim ersten Laden 6 von 6 Kacheln umgebaut, nach dem Zurueckgehen
     nur 4 von 6 - 20004 und 21002 blieben in Ecwids Standardform.
     Ursache: die alte Warteschleife hielt an, sobald die erste Kachel
     dastand, und load() fragte nur die damals vorhandenen ab.
     Darum jetzt ein Dauerbeobachter, wie ihn megamenu und anfrage
     schon haben. */
  var beobachter = null;
  function beobachten() {
    if (beobachter || !window.MutationObserver || !document.body) return;
    var warten = null;
    beobachter = new MutationObserver(function () {
      if (warten) return;
      warten = setTimeout(function () { warten = null; load(); }, 150);
    });
    beobachter.observe(document.body, { childList: true, subtree: true });
  }

  /* Seitentyp von Ecwid merken. Beim ersten Aufruf ohne Seitenobjekt
     greifen wir auf Ecwid.currentPage zurueck. */
  var seitenTyp = "";
  var seitenProduktId = "";
  function istProduktseite() {
    var t = (window.Ecwid && Ecwid.currentPage && Ecwid.currentPage.type) ||
            seitenTyp || "";
    return t === "PRODUCT";
  }

  /* ------------------------------------------------------------------
     Bildunterschriften der Kategoriekacheln (19.11.2026)

     Durch das CSS (v5.78, Abschnitt t) stehen die Kacheln in einer Zeile
     und teilen sich die Breite. Bei sechs oder sieben Kacheln bleiben je
     rund 125 bis 135 px, und lange Namen wie "Office Einzelanwendungen"
     passen bei 13 px nicht mehr hinein - sie wurden mit "..." abgeschnitten.

     Hier wird je Reihe die groesste Schriftgroesse gesucht, bei der auch
     der laengste Name noch vollstaendig in eine Zeile passt, und ALLE
     Titel der Reihe darauf gesetzt. Die Reihe bleibt dadurch einheitlich,
     nichts wird abgeschnitten, und die Kategorienamen bleiben unberuehrt.
     Auf Seiten mit kurzen Namen bleibt es bei 13 px.
     ------------------------------------------------------------------ */
  var TITEL_MAX = 13, TITEL_MIN = 10;

  function setzen(el, px) {
    el.style.setProperty("font-size", px + "px", "important");
  }

  /* Rueckfallebene: Reicht selbst TITEL_MIN nicht, wird NICHT weiter
     verkleinert - das griechische "Windows Server - Adeies Prosvasis (CAL)"
     braeuchte 6 px und wuerde die ganze Reihe unlesbar machen. Stattdessen
     duerfen die Titel dieser Reihe zweizeilig werden, und alle bekommen
     dieselbe Hoehe, damit die Reihe trotzdem ruhig bleibt. */
  function umbruchErlauben(titel, px) {
    for (var i = 0; i < titel.length; i++) {
      titel[i].style.setProperty("white-space", "normal", "important");
      titel[i].style.setProperty("min-height", Math.round(px * 1.4 * 2) + "px", "important");
    }
  }

  function umbruchZuruecknehmen(titel) {
    for (var i = 0; i < titel.length; i++) {
      titel[i].style.removeProperty("white-space");
      titel[i].style.removeProperty("min-height");
    }
  }

  function titelEinpassen() {
    var reihen = document.querySelectorAll(".grid__categories");
    for (var r = 0; r < reihen.length; r++) {
      var titel = reihen[r].querySelectorAll(".grid-category__title-inner");
      if (!titel.length) continue;
      var px = TITEL_MAX, i, j, passt = false;
      umbruchZuruecknehmen(titel);
      for (; px >= TITEL_MIN; px--) {
        passt = true;
        /* "important" ist noetig: im CSS steht font-size mit !important,
           ein einfacher Inline-Wert wuerde davon ueberstimmt. */
        for (i = 0; i < titel.length; i++) setzen(titel[i], px);
        for (i = 0; i < titel.length; i++) {
          /* 1 px Spielraum gegen Rundungen im Browser */
          if (titel[i].scrollWidth > titel[i].clientWidth + 1) { passt = false; break; }
        }
        if (passt) break;
      }
      if (!passt) px = TITEL_MIN;
      for (j = 0; j < titel.length; j++) setzen(titel[j], px);
      if (!passt) umbruchErlauben(titel, px);
    }
  }

  var titelTimer = null;
  function titelSpaeter() {
    clearTimeout(titelTimer);
    titelTimer = setTimeout(titelEinpassen, 120);
  }
  window.addEventListener("resize", titelSpaeter);

  function burst(page) {
    if (page && page.type) {
      seitenTyp = page.type;
      /* Fuer die Zwillingserkennung in sortRelated. Auf einer Seite, die
         kein Produkt ist, wird die Angabe geleert, damit kein alter Wert
         stehenbleibt. */
      seitenProduktId = (page.type === "PRODUCT" && page.productId)
                        ? String(page.productId) : "";
    }
    /* Die Kachelreihe gibt es auf jeder Seite mit Unterkategorien, also
       auch dort, wo der Rest dieses Skripts nicht laeuft. Deshalb vor
       der Abbruchpruefung, und mehrfach, weil Ecwid nachlaedt. */
    titelSpaeter();
    setTimeout(titelEinpassen, 900);
    setTimeout(titelEinpassen, 2200);
    if (isBlockedPage()) return;
    beobachten();
    var tries = 0;
    (function step() {
      load();                    /* laeuft nur, wenn offene Kacheln da sind */
      if (++tries < 25) setTimeout(step, 200);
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
