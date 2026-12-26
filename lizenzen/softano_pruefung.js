/* Softano - Seite "Zertifikat pruefen" (softano.eu/verify)
 *
 * Hierher fuehrt der QR-Code auf jedem Lizenz- und Loeschungszertifikat.
 * Die Seite fragt den Pruefdienst (pruefung.softano.eu) nach der Nummer und
 * zeigt Produkt, Menge, Datum und Status. Sie zeigt nie Kunde, Key oder
 * Herkunft - der Dienst gibt das gar nicht heraus.
 *
 * Einbau: <div id="sof-pruefung"></div>, dazu softano_basis.js und diese Datei.
 * Drei Sprachen im Modul, Gestaltung aus softano_basis.js (.sx). 26.12.2026.
 */
(function () {
  "use strict";
  var ZIEL = "sof-pruefung", DIENST = window.SOF_PRUEFDIENST || "https://pruefung.softano.eu/n/";
  var NUMMER = /^(SOF|LOE)-[A-HJ-NP-Z2-9]{4}-[A-HJ-NP-Z2-9]{4}$/;

  function lang() { var p = location.pathname; return /^\/de(\/|$)/.test(p) ? "de" : /^\/el(\/|$)/.test(p) ? "el" : "en"; }
  function sicher(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }

  var TEL = "M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z";
  var T = {
    de: {
      klein: "Service", gross: "Zertifikat prüfen", unter: "Prüfen Sie hier, ob ein Zertifikat von Softano echt und gültig ist. Die Nummer steht oben auf dem Zertifikat und neben dem QR-Code.",
      label: "Zertifikatsnummer", knopf: "Prüfen", laeuft: "Wird geprüft …",
      gueltig: ["Das Zertifikat ist gültig", "Softano hat dieses Dokument ausgestellt."],
      ersetzt: ["Dieses Zertifikat wurde ersetzt", "Es gibt ein neueres Zertifikat. Bitte verwenden Sie das Dokument aus unserer letzten E-Mail."],
      zurueck: ["Dieses Zertifikat ist nicht mehr gültig", "Die Lizenz wurde zurückgenommen."],
      unbekannt: ["Diese Nummer kennen wir nicht", "Bitte vergleichen Sie Ihre Eingabe mit dem Zertifikat. Ist die Nummer richtig, melden Sie sich bitte bei uns. Wir gehen dem nach."],
      format: "Bitte geben Sie die ganze Nummer ein, in der Form SOF-XXXX-XXXX oder LOE-XXXX-XXXX.",
      bremse: "Das waren viele Anfragen in kurzer Zeit. Bitte versuchen Sie es in einer Minute noch einmal.",
      stoerung: "Die Prüfung ist gerade nicht erreichbar. Bitte versuchen Sie es später noch einmal oder melden Sie sich bei uns.",
      f: { nr: "Nummer", dok: "Dokument", produkt: "Produkt", zustand: "Zustand", menge: "Menge", am: "Ausgestellt am", bis: "Laufzeit bis" },
      dok: { zert: "Lizenzzertifikat", bereit: "Bereitstellungsbestätigung", loesch: "Löschungszertifikat" }, zustand: { neu: "Neu", po: "Pre-Owned" }, lic: ["Lizenz", "Lizenzen"], von: " von ",
      vergleich: "Bitte vergleichen Sie diese Angaben mit Ihrem Zertifikat. Stimmt etwas nicht überein, melden Sie sich bitte bei uns.",
      muster: "Dies ist ein Muster, keine echte Lizenz.",
      schutz: ["Ihre Daten bleiben geschützt", "Diese Seite zeigt weder Ihren Namen noch Ihren Product Key."],
      hilfe: "Fragen zu Ihrem Zertifikat?", tel: ["0800 588 55 22", "+498005885522", "Mo–Fr 9:00–17:00 Uhr, kostenfrei aus dem deutschen Festnetz"]
    },
    en: {
      klein: "Service", gross: "Verify a certificate", unter: "Check here whether a Softano certificate is genuine and valid. The number is at the top of the certificate and next to the QR code.",
      label: "Certificate number", knopf: "Verify", laeuft: "Checking …",
      gueltig: ["The certificate is valid", "This document was issued by Softano."],
      ersetzt: ["This certificate has been replaced", "A newer certificate exists. Please use the document from our most recent email."],
      zurueck: ["This certificate is no longer valid", "The licence has been returned."],
      unbekannt: ["We do not recognise this number", "Please compare your entry with the certificate. If the number is correct, please contact us and we will look into it."],
      format: "Please enter the full number in the form SOF-XXXX-XXXX or LOE-XXXX-XXXX.",
      bremse: "Too many requests in a short time. Please try again in a minute.",
      stoerung: "Verification is currently unavailable. Please try again later or contact us.",
      f: { nr: "Number", dok: "Document", produkt: "Product", zustand: "Condition", menge: "Quantity", am: "Issued on", bis: "Valid until" },
      dok: { zert: "Licence certificate", bereit: "Provisioning confirmation", loesch: "Deletion certificate" }, zustand: { neu: "New", po: "Pre-owned" }, lic: ["licence", "licences"], von: " of ",
      vergleich: "Please compare these details with your certificate. If anything differs, please contact us.",
      muster: "This is a sample, not a real licence.",
      schutz: ["Your data stays protected", "This page shows neither your name nor your product key."],
      hilfe: "Questions about your certificate?", tel: ["+30 2311 768203", "+302311768203", "Mon–Fri 10:00–18:00"]
    },
    el: {
      klein: "Εξυπηρέτηση", gross: "Έλεγχος πιστοποιητικού", unter: "Ελέγξτε αν ένα πιστοποιητικό της Softano είναι γνήσιο και έγκυρο. Θα βρείτε τον αριθμό στο επάνω μέρος του πιστοποιητικού και δίπλα στον κωδικό QR.",
      label: "Αριθμός πιστοποιητικού", knopf: "Έλεγχος", laeuft: "Γίνεται έλεγχος …",
      gueltig: ["Το πιστοποιητικό είναι έγκυρο", "Το έγγραφο έχει εκδοθεί από τη Softano."],
      ersetzt: ["Το πιστοποιητικό έχει αντικατασταθεί", "Υπάρχει νεότερο πιστοποιητικό. Παρακαλούμε χρησιμοποιήστε το έγγραφο που λάβατε με το τελευταίο μας e-mail."],
      zurueck: ["Το πιστοποιητικό δεν ισχύει πλέον", "Η άδεια χρήσης έχει επιστραφεί."],
      unbekannt: ["Ο αριθμός δεν βρέθηκε", "Παρακαλούμε συγκρίνετε τον αριθμό που πληκτρολογήσατε με αυτόν στο πιστοποιητικό σας. Αν είναι σωστός, επικοινωνήστε μαζί μας για να το διερευνήσουμε."],
      format: "Παρακαλούμε πληκτρολογήστε ολόκληρο τον αριθμό, στη μορφή SOF-XXXX-XXXX ή LOE-XXXX-XXXX.",
      bremse: "Έγιναν πολλές αναζητήσεις σε σύντομο χρόνο. Παρακαλούμε δοκιμάστε ξανά σε ένα λεπτό.",
      stoerung: "Ο έλεγχος δεν είναι διαθέσιμος αυτή τη στιγμή. Παρακαλούμε δοκιμάστε ξανά αργότερα ή επικοινωνήστε μαζί μας.",
      f: { nr: "Αριθμός", dok: "Έγγραφο", produkt: "Προϊόν", zustand: "Κατάσταση", menge: "Ποσότητα", am: "Ημερομηνία έκδοσης", bis: "Ισχύει έως" },
      dok: { zert: "Πιστοποιητικό άδειας χρήσης", bereit: "Βεβαίωση διάθεσης άδειας χρήσης", loesch: "Πιστοποιητικό διαγραφής" }, zustand: { neu: "Νέα", po: "Pre-Owned" }, lic: ["άδεια χρήσης", "άδειες χρήσης"], von: " από ",
      vergleich: "Συγκρίνετε τα παραπάνω στοιχεία με το πιστοποιητικό σας. Αν διαπιστώσετε διαφορές, επικοινωνήστε μαζί μας.",
      muster: "Αυτό είναι δείγμα και όχι πραγματική άδεια χρήσης.",
      schutz: ["Τα στοιχεία σας προστατεύονται", "Στη σελίδα αυτή δεν εμφανίζονται ούτε το όνομά σας ούτε το κλειδί προϊόντος λογισμικού (Product Key)."],
      hilfe: "Έχετε ερωτήσεις για το πιστοποιητικό σας;", tel: ["+30 2311 768203", "+302311768203", "Δευ–Παρ 10:00–18:00"]
    }
  };

  var STIL = [
    ".sx .pr-feld{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr) minmax(0,1fr);gap:0 18px;grid-template-areas:'form schutz hilfe' 'aus aus aus';}",
    ".sx .pr-feld>*,.sx .pr-feld>.sx-karte{margin:0;}.sx .pr-form{grid-area:form;display:flex;flex-direction:column;justify-content:center;}.sx .pr-aus{grid-area:aus;min-width:0;}.sx .pr-schutz{grid-area:schutz;}.sx .pr-hilfe{grid-area:hilfe;}",
    ".sx .pr-form{box-shadow:var(--schatten-hoch);padding:22px 24px 24px;}",
    ".sx .pr-form label{display:block;font-weight:600;margin-bottom:7px;}",
    ".sx .pr-zeile{display:flex;gap:10px;}",
    ".sx .pr-zeile input[type=text]{flex:1 1 auto;font-size:18px;font-weight:600;letter-spacing:.04em;padding:12px 14px;min-height:50px;}",
    ".sx .pr-zeile .sx-knopf{min-width:140px;min-height:50px;background:var(--tuerkis-dunkel);}",
    ".sx .pr-zeile .sx-knopf:hover{background:#0B5F55;}",
    ".sx .pr-meld{margin:10px 0 0;color:#A8261C;font-size:14px;}.sx .pr-meld:empty{display:none;}",
    ".sx .pr-erg{margin-top:18px;border:1px solid var(--linie);border-radius:var(--radius);overflow:hidden;background:#fff;box-shadow:var(--schatten);}",
    ".sx .pr-band{display:flex;gap:18px;align-items:center;padding:22px 26px;color:#fff;background:linear-gradient(118deg,#0D6F66 0%,#125F6E 38%,#1A3F7E 72%,#1E3A8A 100%);}",
    ".sx .pr-band svg{flex:0 0 auto;width:52px;height:52px;}",
    ".sx .pr-band h2{margin:0;font-size:23px;line-height:1.25;font-weight:700;color:#fff;}",
    ".sx .pr-band p{margin:4px 0 0;font-size:15px;color:#E3F1F3;max-width:62ch;}",
    ".sx .pr-erg--ersetzt .pr-band,.sx .pr-erg--zurueck .pr-band{background:#6B4E00;}.sx .pr-erg--unbekannt .pr-band{background:var(--blau-tief);}",
    ".sx .pr-liste{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 34px;margin:0;padding:8px 26px 14px;}",
    ".sx .pr-liste>div{padding:13px 0;border-bottom:1px solid var(--linie);}",
    ".sx .pr-liste dt{margin:0;color:var(--grau);font-size:13px;}.sx .pr-liste dd{margin:2px 0 0;font-weight:600;font-size:16px;overflow-wrap:anywhere;}",
    ".sx .pr-unten{padding:0 26px 22px;}.sx .pr-unten p{margin:0;font-size:14px;color:var(--grau);}",
    ".sx .pr-muster{display:inline-block;margin:16px 26px 0;padding:6px 14px;border-radius:999px;background:#FFF6DC;color:#6B4E00;font-size:14px;font-weight:600;}",
    ".sx .pr-schutz h3,.sx .pr-hilfe h3{margin:0 0 5px;font-size:16px;font-weight:600;color:var(--blau);}.sx .pr-schutz p,.sx .pr-hilfe p{margin:0;font-size:14px;color:var(--grau);}.sx .pr-hilfe a.sx-verweis{color:var(--blau)!important;opacity:1;text-decoration:underline;}",
    ".sx a.pr-tel{display:inline-flex;align-items:center;gap:8px;font-size:19px;font-weight:700;color:var(--blau);text-decoration:none;margin:2px 0 3px;}.sx a.pr-tel svg{width:19px;height:19px;fill:var(--tuerkis-dunkel);}",
    "@media (max-width:1100px){.sx .pr-feld{grid-template-columns:1fr 1fr;grid-template-areas:'form form' 'aus aus' 'schutz hilfe';}.sx .pr-feld>.pr-schutz.sx-karte,.sx .pr-feld>.pr-hilfe.sx-karte{margin-top:18px;}.sx .pr-liste{grid-template-columns:1fr 1fr;}}",
    "@media (max-width:640px){.sx .pr-feld{display:block;}.sx .pr-form{padding:18px 16px;}.sx .pr-zeile{flex-direction:column;}.sx .pr-zeile .sx-knopf{width:100%;}.sx .pr-feld>.pr-hilfe.sx-karte{margin-top:14px;}",
    ".sx .pr-band{padding:18px 16px;gap:14px;align-items:flex-start;}.sx .pr-band svg{width:40px;height:40px;}.sx .pr-band h2{font-size:20px;}.sx .pr-liste{grid-template-columns:1fr;padding:4px 16px 12px;}.sx .pr-liste>div{padding:10px 0;}.sx .pr-unten{padding:0 16px 18px;}.sx .pr-muster{margin:14px 16px 0;}}"
  ].join("\n");

  var BILD = {
    gueltig: '<circle cx="26" cy="26" r="24" fill="#fff"/><circle cx="26" cy="26" r="21" fill="none" stroke="#23B8A6" stroke-width="2"/><path d="M16 26.8l7 7L36.5 19.5" fill="none" stroke="#0F7D70" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>',
    ersetzt: '<circle cx="26" cy="26" r="24" fill="#fff"/><path d="M26 14v15" stroke="#6B4E00" stroke-width="4.6" stroke-linecap="round"/><circle cx="26" cy="37" r="2.8" fill="#6B4E00"/>',
    unbekannt: '<circle cx="26" cy="26" r="24" fill="#fff"/><path d="M19.5 20.5a6.5 6.5 0 1 1 9.6 5.7c-2 1.1-3.1 2.2-3.1 4.3" fill="none" stroke="#1E2B3D" stroke-width="4.2" stroke-linecap="round"/><circle cx="26" cy="38" r="2.7" fill="#1E2B3D"/>'
  };
  BILD.zurueck = BILD.ersetzt;

  /* macht aus "sof k7mq4xrd" oder einer ganzen Adresse die Nummer */
  function ordnen(v) {
    v = String(v || ""); var m = /[?&]n=([^&#]+)/.exec(v); if (m) v = decodeURIComponent(m[1]);
    v = v.toUpperCase().replace(/[^A-Z0-9]/g, ""); m = /^(SOF|LOE)(.{4})(.{4})$/.exec(v); return m ? m[1] + "-" + m[2] + "-" + m[3] : "";
  }
  function datum(s, l) { var p = s.split("-"); return l === "en" ? new Date(+p[0], p[1] - 1, +p[2]).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }) : l === "de" ? p[2] + "." + p[1] + "." + p[0] : p[2] + "/" + p[1] + "/" + p[0]; }

  function ergebnis(r, t, l) {
    var k = t[r.status] ? r.status : "unbekannt", z = [["nr", r.nr]];
    if (k !== "unbekannt") {
      z.push(["dok", t.dok[r.dok]], ["produkt", r.produkt[l]], ["zustand", t.zustand[r.zustand]], ["menge", r.menge + " " + t.lic[r.menge === 1 ? 0 : 1] + (r.teil ? " (" + r.teil[0] + t.von + r.teil[1] + ")" : "")], ["am", datum(r.am, l)]); if (r.bis) z.push(["bis", datum(r.bis, l)]);
    }
    return '<section class="pr-erg pr-erg--' + k + '"><div class="pr-band"><svg viewBox="0 0 52 52" aria-hidden="true">' + BILD[k] + "</svg><div><h2>" + sicher(t[k][0]) + "</h2><p>" + sicher(t[k][1]) + "</p></div></div>" +
      (r.muster ? '<span class="pr-muster">' + sicher(t.muster) + "</span>" : "") +
      '<dl class="pr-liste">' + z.map(function (x) { return "<div><dt>" + sicher(t.f[x[0]]) + "</dt><dd>" + sicher(x[1]) + "</dd></div>"; }).join("") + "</dl>" +
      (k === "gueltig" ? '<div class="pr-unten"><p>' + sicher(t.vergleich) + "</p></div>" : "") + "</section>";
  }

  function bauen(ziel) {
    var l = lang(), t = T[l], B = window.SofBasis, lfd = 0;
    var kopf = B && B.seitenkopf ? B.seitenkopf({ klein: t.klein, gross: t.gross, unter: t.unter }) : '<h1 class="sx-titel">' + sicher(t.gross) + '</h1><p class="sx-unter" style="margin-bottom:22px">' + sicher(t.unter) + "</p>";
    ziel.className = "sx"; ziel.setAttribute("lang", l);
    ziel.innerHTML = '<div class="sx-breite pr">' + kopf + '<div class="pr-feld"><form class="sx-karte pr-form" novalidate><label for="pr-nr">' + sicher(t.label) + '</label><div class="pr-zeile"><input type="text" id="pr-nr" placeholder="SOF-XXXX-XXXX" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="200"><button class="sx-knopf" type="submit">' + sicher(t.knopf) + '</button></div><p class="pr-meld" role="alert"></p></form><div class="pr-aus" aria-live="polite"></div>' +
      '<section class="sx-karte pr-schutz"><h3>' + sicher(t.schutz[0]) + "</h3><p>" + sicher(t.schutz[1]) + '</p></section><section class="sx-karte pr-hilfe"><h3>' + sicher(t.hilfe) + '</h3><a class="pr-tel" href="tel:' + t.tel[1] + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + TEL + '"/></svg>' + sicher(t.tel[0]) + "</a><p>" + sicher(t.tel[2]) + '</p><p><a class="sx-verweis" href="mailto:support@softano.eu">support@softano.eu</a></p></section></div></div>';
    var form = ziel.querySelector("form"), feld = form.querySelector("input"), knopf = form.querySelector("button"), meld = form.querySelector(".pr-meld"), aus = ziel.querySelector(".pr-aus");
    function pruefen() {
      var nr = ordnen(feld.value), n = ++lfd; meld.textContent = ""; aus.innerHTML = "";
      if (!nr || !NUMMER.test(nr)) { if (nr) feld.value = nr; meld.textContent = t.format; return; }
      feld.value = nr; knopf.disabled = true; knopf.textContent = t.laeuft;
      fetch(DIENST + nr, { credentials: "omit", cache: "no-store" }).then(function (r) { return r.json(); }).then(function (r) { if (n !== lfd) return; if (r.fehler) meld.textContent = t[r.fehler] && typeof t[r.fehler] === "string" ? t[r.fehler] : t.stoerung; else aus.innerHTML = ergebnis(r, t, l); }).catch(function () { if (n === lfd) meld.textContent = t.stoerung; }).then(function () { if (n === lfd) { knopf.disabled = false; knopf.textContent = t.knopf; } });
    }
    form.addEventListener("submit", function (e) { e.preventDefault(); pruefen(); });
    var m = /[?&]n=([^&#]+)/.exec(location.search); if (m) { feld.value = decodeURIComponent(m[1]).slice(0, 60); pruefen(); }
  }

  function start() {
    var ziel = document.getElementById(ZIEL); if (!ziel || ziel.getAttribute("data-sof-fertig")) return;
    ziel.setAttribute("data-sof-fertig", "1"); if (window.SofBasis && window.SofBasis.stilSetzen) window.SofBasis.stilSetzen(document); if (window.SofBasis && window.SofBasis.breiteSetzen) window.SofBasis.breiteSetzen(document);
    if (!document.getElementById("sof-pr-stil")) { var s = document.createElement("style"); s.id = "sof-pr-stil"; s.textContent = STIL; document.head.appendChild(s); }
    bauen(ziel);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
  new MutationObserver(start).observe(document.documentElement, { childList: true, subtree: true });
})();
