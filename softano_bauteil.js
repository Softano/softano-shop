/* Softano — Anfrage fuer Bauteile (59xxx) und Switches (55xxx, seit 19.12.2026)
 * ------------------------------------------------------------------
 * Seit 19.12.2026, zuerst fuer die Grafikkarten. Ein Bauteil hat nichts
 * zu konfigurieren: Der Knopf "Angebot anfordern" (gesetzt von
 * softano_anfrage.js) klappt direkt darunter ein kurzes Formular auf --
 * Stueckzahl, Zielserver, Anmerkung und die Kontaktdaten.
 *
 * Die Anfrage geht an DIESELBE Annahme wie die Serveranfragen (Apps
 * Script, Tabelle "Softano Anfragen"), im selben Paketformat. Die
 * Serverfelder bleiben leer. So landet jede Anfrage an einer Stelle,
 * mit fortlaufender Nummer AN-26-xxxx.
 *
 * Faellt die Annahme aus, springt wie beim Konfigurator der Weg per
 * E-Mail ein -- sichtbar fuer den Kunden, damit nichts still verlorengeht.
 * Empfaenger des Notwegs vor dem Livegang auf die Softano-Adresse stellen.
 *
 * Der Konfigurator laesst 59xxx seit demselben Tag aus.
 */
(function () {
  "use strict";

  var ANNAHME = "https://script.google.com/macros/s/" +
    "AKfycbz04XlGZKvAYIuHXOg59rfjREXLJt7zkDPJ4Ax36kAK0wH0nre4zgBRsBtwNggto-9T/exec";
  var SCHLUESSEL = "SOFTANO-ANFRAGE-2026";
  var EMPFAENGER = "info@kounasoft.gr";

  var T = {
    de: { titel: "Angebot anfordern",
          unter: "Sie erhalten Ihr Angebot binnen eines Werktages – unverbindlich und ohne Kosten.",
          anzahl: "Stückzahl", ziel: "Für welchen Server?", zielHilfe: "z. B. Dell PowerEdge R750 – wir prüfen, ob die Karte passt",
          frei: "Anmerkung", firma: "Firma", name: "Ansprechpartner", mail: "E-Mail",
          telefon: "Telefon", ustid: "USt-IdNr.", pflicht: "Bitte ausfüllen",
          strasse: "Straße und Hausnummer", plz: "PLZ", ort: "Ort", land: "Land", adresse: "Adresse",
          senden: "Anfrage absenden", sendet: "Anfrage wird gesendet …",
          danke: "Vielen Dank! Ihre Anfrage ist eingegangen.",
          nummer: "Ihre Anfragenummer", bestaetigung: "Eine Bestätigung ist unterwegs an",
          notfall: "Die Anfrage konnte nicht automatisch übermittelt werden. Bitte senden Sie die E-Mail ab, die sich gerade geöffnet hat.",
          text: "Anfrage Bauteil" },
    en: { titel: "Request a quotation",
          unter: "You will receive your quotation within one business day – free and without obligation.",
          anzahl: "Quantity", ziel: "For which server?", zielHilfe: "e.g. Dell PowerEdge R750 – we check that the card fits",
          frei: "Notes", firma: "Company", name: "Contact person", mail: "Email",
          telefon: "Phone", ustid: "VAT ID", pflicht: "Please fill in",
          strasse: "Street and number", plz: "Postcode", ort: "City", land: "Country", adresse: "Address",
          senden: "Send enquiry", sendet: "Sending enquiry …",
          danke: "Thank you! Your enquiry has been received.",
          nummer: "Your enquiry number", bestaetigung: "A confirmation is on its way to",
          notfall: "The enquiry could not be sent automatically. Please send the email that has just opened.",
          text: "Component enquiry" },
    el: { titel: "Ζητήστε προσφορά",
          unter: "Λαμβάνετε την προσφορά σας εντός μίας εργάσιμης ημέρας – χωρίς χρέωση και χωρίς δέσμευση.",
          anzahl: "Ποσότητα", ziel: "Για ποιον διακομιστή;", zielHilfe: "π.χ. Dell PowerEdge R750 – ελέγχουμε αν η κάρτα ταιριάζει",
          frei: "Σημειώσεις", firma: "Εταιρεία", name: "Υπεύθυνος επικοινωνίας", mail: "E-mail",
          telefon: "Τηλέφωνο", ustid: "ΑΦΜ / VAT ID", pflicht: "Συμπληρώστε",
          strasse: "Οδός και αριθμός", plz: "Τ.Κ.", ort: "Πόλη", land: "Χώρα", adresse: "Διεύθυνση",
          senden: "Αποστολή αιτήματος", sendet: "Αποστολή αιτήματος …",
          danke: "Ευχαριστούμε! Το αίτημά σας ελήφθη.",
          nummer: "Ο αριθμός του αιτήματός σας", bestaetigung: "Μια επιβεβαίωση έχει σταλεί στο",
          notfall: "Το αίτημα δεν μπόρεσε να σταλεί αυτόματα. Στείλτε το e-mail που μόλις άνοιξε.",
          text: "Αίτημα εξαρτήματος" }
  };

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }
  function t() { return T[lang()] || T.en; }
  function artikelnummer() {
    var e = document.querySelector(".product-details__product-sku");
    var m = e && (e.textContent || "").match(/(\d{4,6})/);
    return m ? m[1] : null;
  }
  function istBauteil() { var n = artikelnummer(); return !!n && /^5[59]\d{3}$/.test(n); }
  /* Switches (55xxx) werden nicht in einen Server eingebaut: kein Feld
     "Fuer welchen Server?" (Vorgabe Stergios, 19.12.2026). */
  function istSwitch() { var n = artikelnummer(); return !!n && /^55\d{3}$/.test(n); }
  var TEXT_SW = { de: "Anfrage Switch", en: "Switch enquiry", el: "Αίτημα switch" };
  function anfrageart() { return istSwitch() ? (TEXT_SW[lang()] || TEXT_SW.en) : t().text; }
  /* Hersteller = erstes Wort des Namens (NVIDIA, Cisco, Juniper, ...). */
  function hersteller() { return (modellname().split(/\s+/)[0] || ""); }
  function modellname() {
    var h = document.querySelector("h1");
    return h ? h.textContent.split("–")[0].trim() : "";
  }

  /* Eingaben ueberleben einen Neuaufbau der Seite durch Ecwid. */
  var stand = { anzahl: "", ziel: "", frei: "", firma: "", ansprech: "", mail: "",
                telefon: "", ustid: "", strasse: "", plz: "", ort: "", land: "" };
  var gesendet = null;

  function stil() {
    if (document.getElementById("sof-bt-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-bt-stil";
    s.textContent =
      ".sof-bt{margin:14px 0 18px;padding:16px 16px 14px;border:1.5px solid #23B8A6;" +
        "border-radius:12px;background:#fff;box-shadow:0 2px 10px rgba(35,184,166,.12);" +
        "font-family:Roboto,Arial,sans-serif;}" +
      ".sof-bt[hidden]{display:none!important;}" +
      ".sof-bt__titel{font-size:16px!important;font-weight:700!important;color:#0F2933!important;margin:0 0 4px!important;}" +
      ".sof-bt__unter{font-size:13px!important;line-height:1.5!important;color:#5f6368!important;margin:0 0 12px!important;}" +
      ".sof-bt__feld{display:block;margin:0 0 10px;}" +
      ".sof-bt__feld span{display:block;font-size:12.5px!important;font-weight:600!important;color:#0F2933!important;margin:0 0 4px!important;}" +
      ".sof-bt__feld input,.sof-bt__feld textarea{width:100%!important;box-sizing:border-box!important;" +
        "border:1px solid #cfd8dc!important;border-radius:8px!important;padding:8px 10px!important;" +
        "font:14px/1.4 Roboto,Arial,sans-serif!important;color:#0F2933!important;background:#fff!important;}" +
      ".sof-bt__feld input:focus,.sof-bt__feld textarea:focus{outline:2px solid #23B8A6!important;outline-offset:0!important;border-color:#23B8A6!important;}" +
      ".sof-bt__feld small{display:block;font-size:12px!important;color:#7b8794!important;margin-top:3px!important;}" +
      ".sof-bt__zwei{display:grid;grid-template-columns:1fr 1fr;gap:0 10px;}" +
      ".sof-bt__drei{display:grid;grid-template-columns:1fr 2fr 2fr;gap:0 10px;}" +
      "@media (max-width:480px){.sof-bt__zwei,.sof-bt__drei{grid-template-columns:1fr;}}" +
      ".sof-bt__topf{position:absolute!important;left:-9999px!important;width:1px!important;height:1px!important;overflow:hidden!important;}" +
      ".sof-bt__fehler{min-height:0;font-size:13px!important;color:#b3261e!important;margin:2px 0 8px!important;}" +
      /* !important wie bei sof-anf: Ecwids ".ec-size .ec-store *" setzt den
         Hintergrund aller Elemente zurueck -- live am 19.12. war der Knopf
         dadurch weiss auf durchsichtig, im Testaufbau ohne Ecwid-CSS nicht. */
      ".sof-bt__knopf{display:block!important;width:100%!important;border:0!important;border-radius:10px!important;" +
        "padding:12px 16px!important;cursor:pointer!important;background:#23B8A6!important;color:#fff!important;" +
        "font:600 15px/1.2 Roboto,Arial,sans-serif!important;text-align:center!important;}" +
      ".sof-bt__knopf:hover{background:#1ea493!important;}" +
      ".sof-bt__knopf[disabled]{opacity:.7!important;cursor:default!important;}" +
      ".sof-bt__danke{font-size:15px!important;line-height:1.6!important;color:#0F2933!important;}" +
      ".sof-bt__danke b{color:#018076;}";
    document.head.appendChild(s);
  }

  function el(tag, klasse, text) {
    var e = document.createElement(tag);
    if (klasse) e.className = klasse;
    if (text != null) e.textContent = text;
    return e;
  }
  function feld(beschriftung, schluessel, art, pflicht, hilfe) {
    var l = el("label", "sof-bt__feld");
    l.appendChild(el("span", null, beschriftung + (pflicht ? " *" : "")));
    var i = art === "textarea" ? el("textarea") : el("input");
    if (art === "textarea") i.rows = 2; else i.type = art || "text";
    /* Stueckzahl leer mit Platzhalter 1: vorbelegt haengte Tippen an die 1
       an ("1" + "4" = 14) -- im Test vom 19.12. so passiert. Leer gilt 1. */
    if (art === "number") { i.min = "1"; i.step = "1"; i.inputMode = "numeric"; i.placeholder = "1"; }
    if (art === "email") i.autocomplete = "email";
    i.value = stand[schluessel] || "";
    i.setAttribute("data-feld", schluessel);
    i.addEventListener("input", function () { stand[schluessel] = i.value; });
    l.appendChild(i);
    if (hilfe) l.appendChild(el("small", null, hilfe));
    return l;
  }

  function formular() {
    var w = t();
    var f = el("div", "sof-bt");
    f.hidden = true;
    if (gesendet) { danke(f, gesendet); return f; }
    f.appendChild(el("div", "sof-bt__titel", w.titel));
    f.appendChild(el("p", "sof-bt__unter", w.unter));
    f.appendChild(feld(w.anzahl, "anzahl", "number", true));
    if (!istSwitch()) f.appendChild(feld(w.ziel, "ziel", "text", false, w.zielHilfe));
    f.appendChild(feld(w.frei, "frei", "textarea", false));
    var zwei = el("div", "sof-bt__zwei");
    zwei.appendChild(feld(w.firma, "firma", "text", true));
    zwei.appendChild(feld(w.name, "ansprech", "text", true));
    zwei.appendChild(feld(w.mail, "mail", "email", true));
    zwei.appendChild(feld(w.telefon, "telefon", "tel", false));
    f.appendChild(zwei);
    /* Adresse (Stergios 19.12.): Strasse ueber die ganze Breite, darunter
       PLZ, Ort und Land in einer Zeile. Keine Pflichtfelder. */
    f.appendChild(feld(w.strasse, "strasse", "text", false));
    var drei = el("div", "sof-bt__drei");
    drei.appendChild(feld(w.plz, "plz", "text", false));
    drei.appendChild(feld(w.ort, "ort", "text", false));
    drei.appendChild(feld(w.land, "land", "text", false));
    f.appendChild(drei);
    f.appendChild(feld(w.ustid, "ustid", "text", false));
    var topf = el("input", "sof-bt__topf");
    topf.id = "sof-bt-topf"; topf.tabIndex = -1; topf.autocomplete = "off";
    topf.setAttribute("aria-hidden", "true");
    f.appendChild(topf);
    f.appendChild(el("div", "sof-bt__fehler"));
    var k = el("button", "sof-bt__knopf", w.senden);
    k.type = "button";
    k.addEventListener("click", function () { senden(f, k); });
    f.appendChild(k);
    return f;
  }

  function danke(f, nr) {
    var w = t();
    f.textContent = "";
    var d = el("div", "sof-bt__danke");
    d.appendChild(el("div", null, w.danke));
    var z = el("div", null, w.nummer + ": ");
    z.appendChild(el("b", null, nr));
    d.appendChild(z);
    if (stand.mail) d.appendChild(el("div", null, w.bestaetigung + " " + stand.mail));
    f.appendChild(d);
  }

  function anfragetext() {
    var w = t();
    var z = [anfrageart() + ": " + modellname() + " (" + (artikelnummer() || "") + ")",
            w.anzahl + ": " + (stand.anzahl || "1")];
    if (!istSwitch()) z.push(w.ziel + " " + (stand.ziel || "–"));
    return z.concat([
            w.frei + ": " + (stand.frei || "–"),
            "",
            w.firma + ": " + stand.firma,
            w.name + ": " + stand.ansprech,
            w.mail + ": " + stand.mail,
            w.telefon + ": " + (stand.telefon || "–"),
            w.adresse + ": " + (adresstext().replace(/\n/g, ", ") || "–"),
            w.ustid + ": " + (stand.ustid || "–")]).join("\n");
  }
  /* Adresse als ein Block, wie sie der Konfigurator im Feld "adresse" schickt */
  function adresstext() {
    var ort = [stand.plz.trim(), stand.ort.trim()].filter(Boolean).join(" ");
    return [stand.strasse.trim(), ort, stand.land.trim()].filter(Boolean).join("\n");
  }

  var laeuft = false;
  function senden(f, knopf) {
    if (laeuft) return;
    var w = t();
    var fehlt = [];
    var n = stand.anzahl === "" ? 1 : parseInt(stand.anzahl, 10);
    if (!(n >= 1)) fehlt.push(w.anzahl);
    if (!stand.firma.trim()) fehlt.push(w.firma);
    if (!stand.ansprech.trim()) fehlt.push(w.name);
    if (!stand.mail || stand.mail.indexOf("@") < 1) fehlt.push(w.mail);
    var fe = f.querySelector(".sof-bt__fehler");
    if (fehlt.length) { fe.textContent = w.pflicht + ": " + fehlt.join(", "); return; }
    fe.textContent = "";

    var leer = { einsatz: "", wann: "", netzwerk: "", boot: "", schienen: "", gehaeuse: "",
                 zustand: "", os: "", service: "", land: "", garantie: "", lizenzzeilen: "" };
    /* Der Zielserver steht im Freitext. Vorher fest "Zielserver:" - das stand
       dann auch in der griechischen und englischen Kundenmail (20.12.2026).
       Jetzt in der Sprache des Kunden; dazu eine deutsche und eine englische
       Fassung fuer die interne Mail und den Lieferanten. */
    var mitZiel = function (L) {
      return ((stand.ziel && !istSwitch() ? (T[L] || T.en).ziel + " " + stand.ziel + "\n" : "") +
              (stand.frei || "")).trim();
    };
    var frei = mitZiel(lang());
    var paket = {
      schluessel: SCHLUESSEL,
      falle: (document.getElementById("sof-bt-topf") || {}).value || "",
      sprache: lang(), text: anfragetext(),
      artikel: artikelnummer() || "", modell: modellname(),
      hersteller: hersteller(), modellvoll: modellname(),
      einsatz: "", vms: "", nutzer: "", anzahl: String(n), wann: "",
      prozessoren: "", kerne: "", speicher: "", laufwerke: "", controller: "",
      netzteile: "", gpu: istSwitch() ? "" : modellname(), netzwerk: "", boot: "", schienen: "",
      gehaeuse: "", zustand: "", os: "", garantie: "", service: "", land: "",
      frei: frei.trim(), lizenzen: "nein", lizenzsumme: "", lizenzzeilen: "",
      passgarantie: "", anrede: "",
      de: Object.assign({}, leer, { frei: mitZiel("de") }),
      en: Object.assign({}, leer, { frei: mitZiel("en") }),
      firma: stand.firma.trim(), ustid: stand.ustid.trim(), ansprech: stand.ansprech.trim(),
      mail: stand.mail.trim(), telefon: stand.telefon.trim(), adresse: adresstext()
    };

    laeuft = true;
    var vorher = knopf.textContent;
    knopf.textContent = w.sendet; knopf.disabled = true;
    var fertig = false;
    function daneben() {
      if (fertig) return;
      fertig = true; laeuft = false;
      knopf.textContent = vorher; knopf.disabled = false;
      fe.textContent = w.notfall;
      location.href = "mailto:" + EMPFAENGER +
        "?subject=" + encodeURIComponent(anfrageart() + " " + (artikelnummer() || "") + " " + modellname()) +
        "&body=" + encodeURIComponent(anfragetext());
    }
    var uhr = setTimeout(daneben, 20000);
    try {
      fetch(ANNAHME, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" },
                       body: JSON.stringify(paket) })
        .then(function (a) { return a.json(); })
        .then(function (a) {
          if (fertig) return;
          if (!a || !a.ok) { clearTimeout(uhr); daneben(); return; }
          fertig = true; clearTimeout(uhr); laeuft = false;
          gesendet = a.nummer || "–";
          danke(f, gesendet);
        })
        .catch(function () { clearTimeout(uhr); daneben(); });
    } catch (e) { clearTimeout(uhr); daneben(); }
  }

  /* Den Knopf uebernehmen und das Formular darunter einsetzen. Ecwid baut
     die Seite nach dem ersten Rendern neu auf -- deshalb wird bei jedem
     Anstoss neu geprueft, nicht einmal gemerkt (Falle aus dem Fahrplan). */
  function anstossen() {
    if (!istBauteil()) return;
    var kasten = document.querySelector(".sof-anf");
    var knopf = kasten && kasten.querySelector(".sof-anf__knopf");
    if (!knopf) return;
    stil();
    var f = kasten.parentNode.querySelector(".sof-bt");
    if (!f) {
      f = formular();
      kasten.parentNode.insertBefore(f, kasten.nextSibling);
    }
    /* Am Computer steht das Formular gleich offen da und fuellt die rechte
       Spalte; der Knopf "Angebot anfordern" entfaellt dort, die Ueberschrift
       des Formulars sagt dasselbe. Auf dem Handy bleibt es zu, sonst
       schoebe es Bild und Daten weit nach unten. Stergios, 19.12.2026. */
    if (window.matchMedia && window.matchMedia("(min-width: 1000px)").matches) {
      if (f.hidden) f.hidden = false;
      if (knopf.style.display !== "none") knopf.style.setProperty("display", "none", "important");
    }
    if (!knopf.getAttribute("data-sof-bt")) {
      knopf.setAttribute("data-sof-bt", "1");
      knopf.addEventListener("click", function (e) {
        e.preventDefault();
        var form = kasten.parentNode.querySelector(".sof-bt");
        if (!form) return;
        form.hidden = false;
        form.scrollIntoView({ behavior: "smooth", block: "nearest" });
        var erstes = form.querySelector("input,textarea");
        if (erstes) try { erstes.focus({ preventScroll: true }); } catch (x) {}
      });
    }
  }

  window.SofBauteil = { anstossen: anstossen, _stand: stand };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", anstossen);
  else anstossen();
  new MutationObserver(anstossen).observe(document.documentElement, { childList: true, subtree: true });
})();
