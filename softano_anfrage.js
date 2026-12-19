/* Softano — Anfrage statt Warenkorb bei Hardware
 * ------------------------------------------------------------------
 * Hardware wird nicht ueber den Warenkorb verkauft. Der Kunde stellt
 * eine Anfrage, wir holen Angebote bei unseren Lieferanten und legen
 * ihm drei Varianten vor. Dieses Skript setzt das auf der Produkt-
 * seite um: Preis raus, Kaufen-Knopf raus, Anfrage-Knopf rein.
 *
 * Dasselbe gilt fuer die Kartenansichten (Kategorieseiten, Such-
 * ergebnisse, Empfehlungsreihen). Dort stand sonst der Platzhalter-
 * preis und ein Kaufen-Knopf, der von der Karte aus direkt in den
 * Warenkorb legt - ohne dass der Kunde die Produktseite je sieht.
 *
 * FORMULIERUNG: Der Kunde fragt bei UNS an und bestellt bei uns.
 * Wo wir unsererseits einkaufen, gehoert nicht auf die Seite.
 * Frueher stand hier "Wir holen Ihnen Angebote ein" - geaendert am
 * 29.11.2026 auf Weisung von Stergios. Die Zeitangabe bleibt.
 *
 * ERKANNT WIRD HARDWARE AN DER ARTIKELNUMMER. Der Bereich 5xxxx ist
 * fuer Hardware reserviert (Software: 30xxx CSP, 31xxx OEM, 33xxx
 * Pre-Owned, 302xx/303xx CALs). Keine Kategorieabfrage noetig, die
 * Nummer steht ohnehin auf jeder Produktseite.
 */
(function () {
  "use strict";

  /* ⚠ kartenpreis und karte seit 16.12.2026: In der Kachel las sich
     "Preis auf Anfrage" neben "Details ansehen" wie ein Mangel. Dabei ist
     es der Vorteil -- der Kunde konfiguriert nach seinen Vorgaben und
     bekommt drei Angebote. Auf der PRODUKTSEITE bleibt "Preis auf Anfrage"
     stehen: dort steht der erklaerende Hinweis gleich darunter. */
  /* ⚠ Der Knopf heisst "Jetzt konfigurieren", nicht "Anfrage senden".
     Er SENDET nichts: Das Konfigurator-Skript uebernimmt ihn
     (data-sof-kf) und springt zum Konfigurator weiter unten -- am 18.12.
     gemessen: Scroll von 811 auf 3.940 px, keine Navigation. Wer "Anfrage
     senden" liest, erwartet das Absenden und landet im Formular; genau das
     hatte Stergios bemaengelt. Das href auf /de/b2b bleibt als Rueckfall,
     falls das Skript nicht laedt. */
  var T = {
    de: { preis: "Individueller Preis",
          kartenpreis: "Individueller Preis",
          hinweis: "Sie erhalten Ihr Angebot binnen eines Werktages.",
          vorteile: ["Konfiguration nach Ihren Vorgaben",
                     "Drei alternative Angebote zur Auswahl",
                     "Angebot binnen eines Werktages"],
          knopf: "Jetzt konfigurieren",
          karte: "Jetzt konfigurieren" },
    en: { preis: "Individual price",
          kartenpreis: "Individual price",
          hinweis: "You will receive your quotation within one business day.",
          vorteile: ["Configured to your specifications",
                     "Three alternative quotes to choose from",
                     "Quotation within one business day"],
          knopf: "Configure now",
          karte: "Configure now" },
    el: { preis: "Εξατομικευμένη τιμή",
          kartenpreis: "Εξατομικευμένη τιμή",
          hinweis: "Λαμβάνετε την προσφορά σας εντός μίας εργάσιμης ημέρας.",
          vorteile: ["Διαμόρφωση στα μέτρα σας",
                     "Τρεις εναλλακτικές προσφορές για επιλογή",
                     "Προσφορά εντός μίας εργάσιμης ημέρας"],
          knopf: "Διαμόρφωση τώρα",
          karte: "Διαμόρφωση τώρα" }
  };

  /* Bauteile (Nummernbereich 59xxx, seit 19.12.2026: zuerst die
     Grafikkarten) haben nichts zu konfigurieren. Der Knopf oeffnet dort das
     kurze Formular aus softano_bauteil.js; die Zeilen nennen, was fuer
     Bauteile gilt -- Zustand je Artikel und 6 Monate Garantie (Vorgabe
     Stergios, 19.12.). */
  var TB = {
    de: { preis: "Individueller Preis", kartenpreis: "Individueller Preis",
          vorteile: ["Neu oder refurbished, je Artikel gekennzeichnet",
                     "6 Monate Garantie",
                     "Angebot binnen eines Werktages"],
          knopf: "Angebot anfordern", karte: "Angebot anfordern" },
    en: { preis: "Individual price", kartenpreis: "Individual price",
          vorteile: ["New or refurbished, marked on each item",
                     "6-month warranty",
                     "Quotation within one business day"],
          knopf: "Request a quotation", karte: "Request a quotation" },
    el: { preis: "Εξατομικευμένη τιμή", kartenpreis: "Εξατομικευμένη τιμή",
          vorteile: ["Καινούριο ή refurbished, με σήμανση σε κάθε προϊόν",
                     "Εγγύηση 6 μηνών",
                     "Προσφορά εντός μίας εργάσιμης ημέρας"],
          knopf: "Ζητήστε προσφορά", karte: "Ζητήστε προσφορά" }
  };
  /* Seit 19.12.2026 auch Switches (55xxx): gleicher Anfrageweg, aber
     12 Monate Garantie statt 6 (Vorgabe Stergios). */
  function istBauteil(n) { return !!n && /^5[59]\d{3}$/.test(n); }
  var GAR12 = { de: "12 Monate Garantie", en: "12-month warranty", el: "Εγγύηση 12 μηνών" };
  function tb(n) {
    var l = lang(), b = TB[l] || TB.en;
    if (!/^55\d{3}$/.test(n || "")) return b;
    var k = {}; for (var x in b) k[x] = b[x];
    k.vorteile = b.vorteile.slice(); k.vorteile[1] = GAR12[l] || GAR12.en;
    return k;
  }

  /* Ziel des Anfrage-Knopfes je Sprache. Die Modellbezeichnung haengt
     als Parameter dran, damit das Formular sie vorbelegen kann. */
  var ZIEL = { de: "/de/b2b", en: "/b2b", el: "/el/b2b" };

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }
  function t() { return T[lang()] || T.en; }

  /* Artikelnummer der gezeigten Seite, oder null */
  function artikelnummer() {
    var e = document.querySelector(".product-details__product-sku");
    if (!e) return null;
    var m = (e.textContent || "").match(/(\d{4,6})/);
    return m ? m[1] : null;
  }
  function istHardware() {
    var n = artikelnummer();
    return !!n && /^5\d{4}$/.test(n);
  }

  function stil() {
    if (document.getElementById("sof-anf-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-anf-stil";
    s.textContent =
      ".sof-anf{margin:4px 0 18px;}" +
      /* Ecwids eigene Regeln fuer Preise und Verweise sind breiter
         gefasst und gewinnen sonst. Gemessen am 28.11.2026 auf der
         Produktseite: der Knopf kam als blauer Fliesstext 13px/400
         ohne Rahmen und ohne Innenabstand an, der Preis als 14px
         statt 22px. Die Klassennamen gibt es nur in diesem Skript. */
      ".sof-anf__preis{font-size:22px!important;font-weight:700!important;" +
        "color:#0F2933!important;line-height:1.3!important;}" +
      ".sof-anf__hinweis{margin-top:4px;font-size:14px!important;" +
        "line-height:1.6!important;color:#5f6368!important;}" +
      /* Vorteilsliste: Haekchen in der Hausfarbe, wie in den Kaesten der
         Kategorieseiten. Die Aufzaehlungspunkte von Ecwid muessen weg,
         sonst stehen zwei Zeichen vor jeder Zeile. */
      ".sof-anf__vorteile{list-style:none!important;margin:10px 0 0!important;" +
        "padding:0!important;}" +
      ".sof-anf__vorteile li{position:relative!important;margin:0 0 7px!important;" +
        "padding:0 0 0 25px!important;font-size:14px!important;" +
        "line-height:1.5!important;color:#334155!important;}" +
      ".sof-anf__vorteile li::before{content:\"\"!important;position:absolute!important;" +
        "left:0!important;top:3px!important;width:16px!important;height:16px!important;" +
        "border-radius:50%!important;background:#23B8A6!important;" +
        "background-image:url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' " +
        "viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' " +
        "stroke-linecap='round' stroke-linejoin='round'><path d='M5 13l4 4L19 7'/></svg>\")!important;" +
        "background-size:10px 10px!important;background-position:center!important;" +
        "background-repeat:no-repeat!important;}" +
      ".sof-anf__knopf{display:inline-block!important;margin-top:14px!important;" +
        "padding:13px 26px!important;background:#23B8A6!important;color:#fff!important;" +
        "font-size:15px!important;font-weight:700!important;border-radius:8px!important;" +
        "text-decoration:none!important;box-shadow:0 2px 10px rgba(35,184,166,.12)," +
        "0 8px 24px rgba(35,184,166,.08);transition:transform .12s,box-shadow .12s;}" +
      ".sof-anf__knopf:hover{transform:translateY(-1px);" +
        "box-shadow:0 4px 16px rgba(0,0,0,.09);color:#fff!important;}" +
      ".sof-anf__knopf:active{transform:translateY(0);}" +
      "@media (prefers-reduced-motion:reduce){.sof-anf__knopf{transition:none;}" +
        ".sof-anf__knopf:hover{transform:none;}}" +
      /* Kartenansicht: Preiszeile und eigener Knopf statt Kaufen */
      ".grid-product .grid-product__price-value.sof-karte__preis{font-size:15px;" +
        "font-weight:600;line-height:1.35;}" +
      ".sof-karte__reihe{margin-top:8px;text-align:center;}" +
      /* Ecwids eigene Verweis-Regeln sind breiter gefasst und gewinnen
         sonst gegen diese hier - gemessen am 28.11.2026 auf der
         Kategorieseite: Rahmen weg, Farbe blau, Schrift 13px/400.
         Deshalb hier ausdruecklich durchgesetzt. Der Klassenname
         kommt nur in diesem Skript vor, trifft also nichts anderes. */
      /* Volle Kartenbreite wie Ecwids eigener Kaufknopf. Als inline-block
         brach die Beschriftung auf schmalen Karten (Handy, 175px) ueber
         zwei Zeilen um. */
      ".sof-karte__knopf{display:block!important;padding:7px 10px!important;" +
        "text-align:center!important;" +
        "font-size:12px!important;font-weight:600!important;line-height:1.3!important;" +
        "color:#23B8A6!important;background:transparent!important;" +
        "border:1px solid #23B8A6!important;border-radius:8px!important;" +
        "text-decoration:none!important;transition:background .12s,color .12s;}" +
      ".sof-karte__knopf:hover{background:#23B8A6!important;color:#fff!important;}" +
      "@media (prefers-reduced-motion:reduce){.sof-karte__knopf{transition:none;}}";
    document.head.appendChild(s);
  }

  /* Ausblenden laeuft bei JEDEM Durchlauf, nicht nur beim ersten.
     Grund: die Zertifikatszeile setzt softano_ci_panel.js erst nach
     seiner eigenen Datenabfrage ein - also nach unserem ersten Umbau.
     Frueher stand dieser Block hinter der Waechterzeile "schon
     erledigt" und lief danach nie wieder; die Zeile blieb stehen.
     Gemessen am 29.11.2026. */
  function verstecken() {
    /* Kaufweg vollstaendig ausblenden: Knopf, Menge, Lagerzeile.
       Mit Vorrang, weil Ecwid die Lagerzeile selbst mit !important
       setzt - ein einfaches style.display="none" wurde dort
       uebergangen und "Auf Lager" blieb stehen, obwohl der Artikel
       nur auf Anfrage geht. Gemessen am 28.11.2026.
       Der frueher mitgefuehrte Selektor .product-details__product-
       stock-label gibt es in diesem Theme nicht; die Lagerzeile
       heisst .details-product-purchase__place. */
    /* Ecwids eigene Merkmalsliste ausblenden. Sie muss existieren -
       die Kachel und die Filter lesen die Merkmale ueber die
       Schnittstelle, und was auf "nicht anzeigen" steht, liefert
       Ecwid dort gar nicht aus (gemessen am 29.11.2026: von 15
       Merkmalen kamen nur 2 an). Sichtbar sein muessen sie also -
       auf der Seite stehen sie aber doppelt, weil unsere eigene
       Technik-Tabelle dieselben Angaben schoener zeigt. */
    [".details-product-purchase__add-to-bag",
     ".details-product-purchase__qty",
     ".details-product-purchase__place",
     ".product-details__product-attributes",
     /* "Inkl. Lizenz- und Loeschungszertifikat" in der Seitenleiste.
        Kommt aus softano_ci_panel.js, das ueber Ecwids App-Kanal
        (appJsUrls) geladen wird und NICHT im Javascript-Feld steht -
        von hier aus also nicht aenderbar. Ein Loeschzertifikat weist
        bei einer gebrauchten Lizenz nach, dass die Vorlizenz geloescht
        wurde; bei einem Server ergibt es keinen Sinn.
        Hinweis Stergios, 29.11.2026. */
     ".sof-cert"].forEach(function (s) {
      var liste = document.querySelectorAll(s);
      for (var i = 0; i < liste.length; i++) {
        liste[i].style.setProperty("display", "none", "important");
      }
    });
  }

  function umbauen() {
    if (!istHardware()) return false;
    verstecken();
    if (document.querySelector(".sof-anf")) return true;   // schon erledigt

    var preisReihe = document.querySelector(".product-details__product-price-row");
    var kaufen = document.querySelector(".details-product-purchase__add-to-bag");
    if (!preisReihe && !kaufen) return false;              // Seite noch nicht fertig

    stil();
    var w = istBauteil(artikelnummer()) ? tb(artikelnummer()) : t();
    var modell = (document.querySelector("h1") || {}).textContent || "";
    modell = modell.trim();

    var kasten = document.createElement("div");
    kasten.className = "sof-anf";
    var p = document.createElement("div");
    p.className = "sof-anf__preis"; p.textContent = w.preis;
    /* Statt eines Satzes drei Vorteilszeilen: Der Kunde soll sehen, dass
       "ohne Preis" hier ein Angebot ist und kein Mangel. */
    var h = document.createElement("ul");
    h.className = "sof-anf__vorteile";
    (w.vorteile || [w.hinweis]).forEach(function (zeile) {
      var li = document.createElement("li");
      li.textContent = zeile;
      h.appendChild(li);
    });
    var a = document.createElement("a");
    a.className = "sof-anf__knopf";
    a.textContent = w.knopf;
    a.href = (ZIEL[lang()] || ZIEL.en) +
             "?modell=" + encodeURIComponent(modell) +
             "&artikel=" + encodeURIComponent(artikelnummer() || "");
    kasten.appendChild(p); kasten.appendChild(h); kasten.appendChild(a);

    if (preisReihe) {
      preisReihe.style.setProperty("display", "none", "important");
      preisReihe.parentNode.insertBefore(kasten, preisReihe);
    }
    else { kaufen.parentNode.insertBefore(kasten, kaufen); }

    verstecken();
    return true;
  }

  /* ---------------- Kartenansichten ----------------
     Kategorieseiten, Suchergebnisse und Empfehlungsreihen zeigen je
     Produkt eine Karte mit Preis und Kaufen-Knopf. Bei Hardware muss
     beides weg - sonst legt der Kunde den Platzhalterpreis in den
     Warenkorb, ohne die Produktseite gesehen zu haben.
     Erkannt wird wie ueberall an der Artikelnummer 5xxxx. */
  function istHardwareKarte(k) {
    var skuE = k.querySelector(".grid-product__sku-inner, .grid-product__sku");
    var m = skuE && (skuE.textContent || "").match(/(\d{4,6})/);
    return !!(m && /^5\d{4}$/.test(m[1]));
  }

  /* "Inkl. Loeschzertifikat" auf der Kachel ausblenden. Die Zeile
     kommt aus softano_cat_cards.js und wird dort nachtraeglich
     angehaengt - also erst, nachdem diese Karte den Merker
     data-sof-anf schon traegt. Deshalb laeuft das Ausblenden VOR
     der Waechterzeile und bei jedem Durchlauf; der Dauerbeobachter
     ruft karten() ohnehin bei jeder Aenderung.
     Inhaltlich derselbe Grund wie auf der Produktseite: ein
     Loeschzertifikat weist die geloeschte Vorlizenz nach, bei einem
     Server gibt es keine. Hinweis Stergios, 29.11.2026. */
  function kartenzeileVerstecken(k) {
    var liste = k.querySelectorAll(".sof-c-cert");
    for (var i = 0; i < liste.length; i++) {
      liste[i].style.setProperty("display", "none", "important");
    }
  }

  function karte(k) {
    if (!istHardwareKarte(k)) return;                         // keine Hardware
    kartenzeileVerstecken(k);
    if (k.getAttribute("data-sof-anf")) return;               // schon erledigt

    k.setAttribute("data-sof-anf", "1");
    stil();
    var skuK = k.querySelector(".grid-product__sku-inner, .grid-product__sku");
    var nrK = skuK && ((skuK.textContent || "").match(/(\d{4,6})/) || [])[1];
    var w = istBauteil(nrK) ? tb(nrK) : t();

    /* Preis durch den Hinweis ersetzen - das Element bleibt stehen,
       damit das Raster der Karte nicht springt. */
    var preis = k.querySelector(".grid-product__price-value");
    if (preis) {
      preis.textContent = w.kartenpreis || w.preis;
      preis.className += " sof-karte__preis";
    }

    /* Kaufweg raus, eigener Knopf auf die Produktseite rein. Der
       Verweis wird vom Titel der Karte uebernommen, der traegt schon
       die richtige Sprachfassung. */
    var kaufen = k.querySelector(".grid-product__buy-now");
    if (kaufen) {
      kaufen.style.setProperty("display", "none", "important");
      var titel = k.querySelector("a.grid-product__title") ||
                  k.querySelector("a.grid-product__image");
      if (titel && titel.getAttribute("href")) {
        var reihe = document.createElement("div");
        reihe.className = "sof-karte__reihe";
        /* Die Karte ist ein Flex-Element und Ecwid gibt jedem Teil eine
           feste Reihenfolge (Bild 1, Titel 3, Nummer 5, Preis 7,
           Knopf 10). Ohne eigene Angabe landet unser Kasten auf 0 und
           damit ganz oben. Also die des Kaufknopfes uebernehmen. */
        var ordnung = getComputedStyle(kaufen).order;
        reihe.style.order = (ordnung && ordnung !== "0") ? ordnung : "10";
        var a = document.createElement("a");
        a.className = "sof-karte__knopf";
        a.textContent = w.karte;
        a.href = titel.getAttribute("href");
        reihe.appendChild(a);
        kaufen.parentNode.insertBefore(reihe, kaufen);
      }
    }
  }

  function karten() {
    var liste = document.querySelectorAll(".grid-product");
    for (var i = 0; i < liste.length; i++) karte(liste[i]);
  }

  /* Ecwid baut Karten nach, beim Blaettern, Filtern und Nachladen.
     Deshalb nicht nur einmal laufen, sondern auf Aenderungen hoeren.
     Der Merker data-sof-anf verhindert, dass eine Karte zweimal
     angefasst wird und der Beobachter sich selbst auslöst. */
  var beobachter = null;
  function beobachten() {
    if (beobachter || !window.MutationObserver || !document.body) return;
    var warten = null;
    beobachter = new MutationObserver(function () {
      if (warten) return;
      warten = setTimeout(function () {
        warten = null; karten(); umbauen();
      }, 120);
    });
    beobachter.observe(document.body, { childList: true, subtree: true });
  }

  /* Ecwid baut die Produktseite nach dem Seitenwechsel schrittweise auf.
     Deshalb mehrfach versuchen, bis der Umbau greift. */
  function schub() {
    var n = 0;
    karten();
    (function schritt() {
      karten();
      if (umbauen()) return;
      if (++n >= 30) return;
      setTimeout(schritt, 200);
    })();
  }

  function anmelden() {
    if (Ecwid.OnPageLoaded) Ecwid.OnPageLoaded.add(schub);
    if (Ecwid.OnPageSwitch) Ecwid.OnPageSwitch.add(schub);
    beobachten();
    schub();
  }
  function start() {
    if (window.Ecwid && Ecwid.OnAPILoaded) { Ecwid.OnAPILoaded.add(anmelden); return; }
    var n = 0;
    (function warten() {
      if (window.Ecwid && Ecwid.OnAPILoaded) { Ecwid.OnAPILoaded.add(anmelden); return; }
      if (n++ < 100) setTimeout(warten, 100);
    })();
  }
  if (document.body) start();
  else document.addEventListener("DOMContentLoaded", start);
})();
