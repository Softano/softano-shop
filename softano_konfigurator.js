/* Softano - Anfrage-Konfigurator fuer Hardware
 *
 * Klappt auf der Produktseite unter dem Knopf "Anfrage senden" auf und
 * sammelt die Angaben, aus denen ein praezises Angebot entsteht.
 *
 * Der Unterschied zum Wettbewerb steckt in Schritt 3: die Software hat im
 * Gegensatz zur Hardware einen bekannten Preis, also wird sie sofort
 * gerechnet und gezeigt - guenstigste gueltige Lizenzierung, gebraucht wo
 * es sie gibt, mit dem CSP-Preis als Vergleich daneben.
 *
 * Diese Datei macht nur Oberflaeche und Ablauf. Gerechnet wird in
 * softano_lizenzrechner.js, die Daten kommen aus zwei erzeugten Dateien.
 * Faellt eine davon aus, bleibt der Knopf der alte Verweis - der Kunde
 * verliert nie die Moeglichkeit anzufragen.
 */
(function () {
  "use strict";

  var BASIS = "https://cdn.jsdelivr.net/gh/Softano/softano-shop@c4ff0fc/lizenzen/";
  var SPRACHEN = ["de", "en", "el"];

  var W = {
    de: {
      titel: "Konfiguration für Ihre Anfrage",
      unter: "Alle technischen Angaben sind freiwillig. Je mehr Sie ausfüllen, desto genauer wird das Angebot.",
      s1: "Einsatz", s2: "Hardware", s3: "Software", s4: "Ihre Angaben",
      einsatz: "Wofür soll der Server eingesetzt werden?",
      einsaetze: ["Virtualisierung", "Datenbank", "Datei- und Anwendungsserver",
                  "Datensicherung", "Terminalserver", "Sonstiges"],
      vms: "Wie viele virtuelle Maschinen?", nutzer: "Wie viele Nutzer?",
      anzahl: "Anzahl Server", wann: "Bis wann einsatzbereit?",
      wannwerte: ["so schnell wie möglich", "in 2–4 Wochen", "in 1–3 Monaten", "noch offen"],
      schnell: "Schnell anfragen", schnellhin: "unter einer Minute",
      genau: "Genau konfigurieren", genauhin: "etwa fünf Minuten",
      prozessoren: "Prozessoren", kerne: "Kerne je Prozessor",
      speicher: "Arbeitsspeicher", laufwerke: "Laufwerke",
      lage: { rear: "hinten", mid: "Mitte" }, zusatz: "zusätzlich zu",
      anbindung: { "hot-plug": "hot-plug", verkabelt: "verkabelt" },
      controller: "RAID oder HBA", netzteile: "Netzteile", gpu: "Grafikbeschleuniger",
      netzwerk: "Netzwerkkarten",
      netzwerkwerte: ["keine zusätzliche", "2× 1 GbE", "4× 1 GbE", "2× 10 GbE RJ45",
                      "2× 10 GbE SFP+", "4× 10 GbE SFP+", "2× 25 GbE SFP28",
                      "2× 100 GbE QSFP28", "Fibre Channel 16/32 Gbit"],
      boot: "Boot-Modul",
      bootwerte: ["keines", "BOSS oder M.2 mit einer SSD", "BOSS oder M.2 gespiegelt (zwei SSD)",
                  "SD-Karten-Modul"],
      schienen: "Schienen",
      schienenwerte: ["ohne Schienen", "Gleitschienen", "Gleitschienen mit Kabelführungsarm",
                      "Festschienen"],
      gehaeuse: "Erweiterungsgehäuse",
      gehaeusewerte: ["keines", "ein Erweiterungsgehäuse", "zwei Erweiterungsgehäuse",
                      "Anbindung an vorhandenes Speichersystem"],
      zustand: "Zustand",
      zustandwerte: ["Refurbished, Klasse A", "Refurbished, Klasse A+", "neu"],
      os: "Betriebssystem-Lizenz gewünscht",
      oswerte: ["keine Lizenz gewünscht", "Windows Server 2025", "Windows Server 2022",
                "Windows Server 2019", "VMware vSphere", "Proxmox VE", "Linux"],
      service: "Garantieabwicklung",
      serviceFest: "Teiletausch — das Ersatzteil wird Ihnen zugesandt",
      serviceHersteller: "nach den Garantiebedingungen des Herstellers",
      herstellerGarantie: "Herstellergarantie",
      sofort: "Lizenzen liefern wir digital, Hardware per Spedition. Sie können die Einrichtung vorbereiten, während der Server noch unterwegs ist.",
      gar_titel: "Lizenz-Passgarantie",
      gar_punkte: ["Einsatzzweck", "Nutzer oder virtuelle Maschinen", "Kernzahl des Servers"],
      gar_offen: "Sobald diese Angaben vorliegen, garantieren wir, dass die angebotene Lizenzierung zu den von Ihnen angegebenen Eckdaten passt \u2014 Kernzahl, Zugriffslizenzen und Mindestlizenzierung.",
      gar_erfuellt: "Wir garantieren, dass die angebotene Lizenzierung zu den von Ihnen angegebenen Eckdaten passt \u2014 Kernzahl, Zugriffslizenzen und Mindestlizenzierung.",
      land: "Lieferland",
      landwerte: ["Deutschland", "Griechenland", "Österreich", "Schweiz",
                  "anderes EU-Land", "außerhalb der EU"],
      garantie: "Garantielaufzeit", garantiewerte: ["1 Jahr", "2 Jahre", "3 Jahre", "4 Jahre", "5 Jahre"],
      frei: "Weitere Wünsche",
      lizenzfrage: "Lizenzen mit anbieten?", ja: "Ja", nein: "Nein",
      wserver: "Windows Server", sql: "SQL Server",
      edition: "Edition", version: "Version", keine: "keine",
      cals: "Zugriffslizenzen (CAL)", rds: "Terminalserver-Lizenzen (RDS-CAL)",
      calart: "Zugriffslizenzen gelten",
      proNutzer: "je Nutzer", proGeraet: "je Gerät",
      zwischensumme: "Software zusammen, inkl. MwSt.",
      vergleich: "dieselbe Lizenzierung neu als CSP", vorteil: "Ihr Vorteil",
      ersparnis: "Ersparnis gegenüber denselben Lizenzen neu als CSP",
      rabattnote: "Preise wie im Shop, inkl. 24 % MwSt. — Abzug im Bestellvorgang mit gültiger USt-IdNr. (EU-Ausland)",
      stand: "Preise vom", bestaetigt: "im Angebot verbindlich bestätigt",
      gebraucht: "Pre-Owned, auditkonform", neu: "neu",
      anrede: "Anrede", anrede_herr: "Herr", anrede_frau: "Frau",
      anrede_ohne: "ohne Angabe",
      firma: "Firma", ustid: "USt-IdNr.", name: "Ansprechpartner",
      mail: "E-Mail", telefon: "Telefon", adresse: "Liefer- und Rechnungsadresse",
      pflicht: "Bitte ausfüllen",
      absenden: "Anfrage absenden", zurueck: "Zurück", weiter: "Weiter",
      sendet: "Anfrage wird gesendet …",
      eingegangen: "Ihre Anfrage ist bei uns eingegangen.",
      ihreNummer: "Anfragenummer {nr}",
      bestaetigungAn: "Eine Bestätigung ist an {mail} unterwegs. Ihr Angebot erhalten Sie in der Regel innerhalb eines Werktages.",
      notfall: "Die Übertragung hat nicht geklappt. Ihre Anfrage liegt in der Zwischenablage und ein E-Mail-Fenster geht auf — bitte senden Sie die Nachricht ab, dann geht nichts verloren.",
      hinweisRam: "Für {vm} virtuelle Maschinen genügen erfahrungsgemäß {gb} GB Arbeitsspeicher. Mehr schadet nicht — kostet aber bei Lizenz und Gerät.",
      hinweisKerne: "Microsoft lizenziert nach Kernen. Weniger Kerne senken die Lizenzkosten oft stärker als den Gerätepreis.",
      zusammenfassung: "Ihre Anfrage", hardware: "Hardware",
      aufanfrage: "Preis auf Anfrage — Angebot binnen eines Werktages"
    },
    en: {
      titel: "Configuration for your enquiry",
      unter: "All technical details are optional. The more you provide, the more precise the quotation.",
      s1: "Use", s2: "Hardware", s3: "Software", s4: "Your details",
      einsatz: "What will the server be used for?",
      einsaetze: ["Virtualisation", "Database", "File and application server",
                  "Backup", "Terminal server", "Other"],
      vms: "How many virtual machines?", nutzer: "How many users?",
      anzahl: "Number of servers", wann: "Needed by when?",
      wannwerte: ["as soon as possible", "in 2–4 weeks", "in 1–3 months", "not yet decided"],
      schnell: "Quick enquiry", schnellhin: "under a minute",
      genau: "Configure in detail", genauhin: "about five minutes",
      prozessoren: "Processors", kerne: "Cores per processor",
      speicher: "Memory", laufwerke: "Drives",
      lage: { rear: "rear", mid: "mid-chassis" }, zusatz: "in addition to",
      anbindung: { "hot-plug": "hot-plug", verkabelt: "cabled" },
      controller: "RAID or HBA", netzteile: "Power supplies", gpu: "Accelerators",
      netzwerk: "Network adapters",
      netzwerkwerte: ["none additional", "2× 1 GbE", "4× 1 GbE", "2× 10 GbE RJ45",
                      "2× 10 GbE SFP+", "4× 10 GbE SFP+", "2× 25 GbE SFP28",
                      "2× 100 GbE QSFP28", "Fibre Channel 16/32 Gbit"],
      boot: "Boot module",
      bootwerte: ["none", "BOSS or M.2 with one SSD", "BOSS or M.2 mirrored (two SSDs)",
                  "SD card module"],
      schienen: "Rails",
      schienenwerte: ["no rails", "sliding rails", "sliding rails with cable management arm",
                      "static rails"],
      gehaeuse: "Expansion enclosure",
      gehaeusewerte: ["none", "one expansion enclosure", "two expansion enclosures",
                      "connection to existing storage"],
      zustand: "Condition",
      zustandwerte: ["Refurbished, class A", "Refurbished, class A+", "new"],
      os: "Operating system licence required",
      oswerte: ["no licence required", "Windows Server 2025", "Windows Server 2022",
                "Windows Server 2019", "VMware vSphere", "Proxmox VE", "Linux"],
      service: "Warranty handling",
      serviceFest: "Parts replacement — the spare part is shipped to you",
      serviceHersteller: "according to the manufacturer\u2019s warranty terms",
      herstellerGarantie: "Manufacturer\u2019s warranty",
      sofort: "Licences are delivered digitally, hardware by freight. You can prepare the setup while the server is still on its way.",
      gar_titel: "Licence fit guarantee",
      gar_punkte: ["Intended use", "Users or virtual machines", "Server core count"],
      gar_offen: "Once these details are in, we guarantee that the licensing we quote matches the details you provide \u2014 core count, client access licences and minimum licensing.",
      gar_erfuellt: "We guarantee that the licensing we quote matches the details you provided \u2014 core count, client access licences and minimum licensing.",
      land: "Delivery country",
      landwerte: ["Germany", "Greece", "Austria", "Switzerland",
                  "other EU country", "outside the EU"],
      garantie: "Warranty term", garantiewerte: ["1 year", "2 years", "3 years", "4 years", "5 years"],
      frei: "Anything else",
      lizenzfrage: "Include licenses?", ja: "Yes", nein: "No",
      wserver: "Windows Server", sql: "SQL Server",
      edition: "Edition", version: "Version", keine: "none",
      cals: "Access licenses (CAL)", rds: "Terminal server licenses (RDS CAL)",
      calart: "Access licenses apply",
      proNutzer: "per user", proGeraet: "per device",
      zwischensumme: "Software total, incl. VAT",
      vergleich: "same licensing new as CSP", vorteil: "Your advantage",
      ersparnis: "Saving compared with the same licences bought new as CSP",
      rabattnote: "Same prices as in the shop, incl. 24 % VAT — deducted at checkout with a valid EU VAT ID",
      stand: "Prices as of", bestaetigt: "confirmed bindingly in the quotation",
      gebraucht: "pre-owned, audit-compliant", neu: "new",
      anrede: "Title", anrede_herr: "Mr", anrede_frau: "Ms",
      anrede_ohne: "not specified",
      firma: "Company", ustid: "VAT ID", name: "Contact person",
      mail: "Email", telefon: "Phone", adresse: "Delivery and invoice address",
      pflicht: "Please fill in",
      absenden: "Send enquiry", zurueck: "Back", weiter: "Next",
      sendet: "Sending enquiry …",
      eingegangen: "We have received your enquiry.",
      ihreNummer: "Enquiry number {nr}",
      bestaetigungAn: "A confirmation is on its way to {mail}. You will normally receive your quotation within one business day.",
      notfall: "The transmission did not work. Your enquiry is in the clipboard and an email window will open — please send the message so that nothing is lost.",
      hinweisRam: "For {vm} virtual machines, {gb} GB of memory is usually enough. More does no harm — but it costs on both the license and the machine.",
      hinweisKerne: "Microsoft licenses per core. Fewer cores often cut the license cost more than the hardware price.",
      zusammenfassung: "Your enquiry", hardware: "Hardware",
      aufanfrage: "Price on request — quotation within one business day"
    },
    el: {
      titel: "Διαμόρφωση για το αίτημά σας",
      unter: "Όλα τα τεχνικά στοιχεία είναι προαιρετικά. Όσο περισσότερα συμπληρώσετε, τόσο ακριβέστερη η προσφορά.",
      s1: "Χρήση", s2: "Υλικό", s3: "Λογισμικό", s4: "Τα στοιχεία σας",
      einsatz: "Για ποιον σκοπό θα χρησιμοποιηθεί ο διακομιστής;",
      einsaetze: ["Εικονικοποίηση", "Βάση δεδομένων", "Διακομιστής αρχείων και εφαρμογών",
                  "Αντίγραφα ασφαλείας", "Terminal server", "Άλλο"],
      vms: "Πόσες εικονικές μηχανές;", nutzer: "Πόσοι χρήστες;",
      anzahl: "Αριθμός διακομιστών", wann: "Πότε πρέπει να είναι έτοιμος;",
      wannwerte: ["το συντομότερο δυνατό", "σε 2–4 εβδομάδες", "σε 1–3 μήνες", "δεν έχει οριστεί"],
      schnell: "Γρήγορο αίτημα", schnellhin: "κάτω από ένα λεπτό",
      genau: "Αναλυτική διαμόρφωση", genauhin: "περίπου πέντε λεπτά",
      prozessoren: "Επεξεργαστές", kerne: "Πυρήνες ανά επεξεργαστή",
      speicher: "Μνήμη", laufwerke: "Δίσκοι",
      lage: { rear: "πίσω", mid: "μέσο" }, zusatz: "επιπλέον σε",
      anbindung: { "hot-plug": "hot-plug", verkabelt: "καλωδιωμένο" },
      controller: "RAID ή HBA", netzteile: "Τροφοδοτικά", gpu: "Επιταχυντές",
      netzwerk: "Κάρτες δικτύου",
      netzwerkwerte: ["καμία επιπλέον", "2× 1 GbE", "4× 1 GbE", "2× 10 GbE RJ45",
                      "2× 10 GbE SFP+", "4× 10 GbE SFP+", "2× 25 GbE SFP28",
                      "2× 100 GbE QSFP28", "Fibre Channel 16/32 Gbit"],
      boot: "Μονάδα εκκίνησης",
      bootwerte: ["καμία", "BOSS ή M.2 με έναν SSD", "BOSS ή M.2 σε mirror (δύο SSD)",
                  "μονάδα κάρτας SD"],
      schienen: "Ράγες",
      schienenwerte: ["χωρίς ράγες", "συρόμενες ράγες",
                      "συρόμενες ράγες με βραχίονα καλωδίων", "σταθερές ράγες"],
      gehaeuse: "Περίβλημα επέκτασης",
      gehaeusewerte: ["κανένα", "ένα περίβλημα επέκτασης", "δύο περιβλήματα επέκτασης",
                      "σύνδεση σε υπάρχον σύστημα αποθήκευσης"],
      zustand: "Κατάσταση",
      zustandwerte: ["Refurbished, κατηγορία A", "Refurbished, κατηγορία A+", "καινούριο"],
      os: "Άδεια λειτουργικού συστήματος",
      oswerte: ["δεν χρειάζεται άδεια", "Windows Server 2025", "Windows Server 2022",
                "Windows Server 2019", "VMware vSphere", "Proxmox VE", "Linux"],
      service: "Διαχείριση εγγύησης",
      serviceFest: "Αντικατάσταση εξαρτήματος — το ανταλλακτικό αποστέλλεται σε εσάς",
      serviceHersteller: "σύμφωνα με τους όρους εγγύησης του κατασκευαστή",
      herstellerGarantie: "Εγγύηση κατασκευαστή",
      sofort: "Οι άδειες παραδίδονται ψηφιακά, το υλικό με μεταφορική. Μπορείτε να προετοιμάσετε την εγκατάσταση όσο ο διακομιστής είναι ακόμη καθ' οδόν.",
      gar_titel: "Εγγύηση σωστής αδειοδότησης",
      gar_punkte: ["Σκοπός χρήσης", "Χρήστες ή εικονικές μηχανές", "Αριθμός πυρήνων του διακομιστή"],
      gar_offen: "Μόλις συμπληρωθούν αυτά τα στοιχεία, εγγυόμαστε ότι η αδειοδότηση που προσφέρουμε ταιριάζει στα στοιχεία που δηλώνετε \u2014 αριθμός πυρήνων, άδειες πρόσβασης και ελάχιστη αδειοδότηση.",
      gar_erfuellt: "Εγγυόμαστε ότι η αδειοδότηση που προσφέρουμε ταιριάζει στα στοιχεία που δηλώσατε \u2014 αριθμός πυρήνων, άδειες πρόσβασης και ελάχιστη αδειοδότηση.",
      land: "Χώρα παράδοσης",
      landwerte: ["Γερμανία", "Ελλάδα", "Αυστρία", "Ελβετία",
                  "άλλη χώρα της ΕΕ", "εκτός ΕΕ"],
      garantie: "Διάρκεια εγγύησης", garantiewerte: ["1 έτος", "2 έτη", "3 έτη", "4 έτη", "5 έτη"],
      frei: "Πρόσθετες επιθυμίες",
      lizenzfrage: "Να συμπεριληφθούν άδειες χρήσης;", ja: "Ναι", nein: "Όχι",
      wserver: "Windows Server", sql: "SQL Server",
      edition: "Έκδοση", version: "Έτος", keine: "καμία",
      cals: "Άδειες πρόσβασης (CAL)", rds: "Άδειες Terminal Server (RDS CAL)",
      calart: "Οι άδειες πρόσβασης ισχύουν",
      proNutzer: "ανά χρήστη", proGeraet: "ανά συσκευή",
      zwischensumme: "Λογισμικό συνολικά, με ΦΠΑ",
      vergleich: "η ίδια αδειοδότηση νέα ως CSP", vorteil: "Το όφελός σας",
      ersparnis: "Εξοικονόμηση σε σχέση με τις ίδιες άδειες νέες ως CSP",
      rabattnote: "Ίδιες τιμές με το κατάστημα, με ΦΠΑ 24 % — αφαίρεση κατά την παραγγελία με έγκυρο VAT ID (κράτη ΕΕ)",
      stand: "Τιμές της", bestaetigt: "επιβεβαιώνεται δεσμευτικά στην προσφορά",
      gebraucht: "μεταχειρισμένη, συμβατή με έλεγχο", neu: "νέα",
      anrede: "Προσφώνηση", anrede_herr: "Κύριος", anrede_frau: "Κυρία",
      anrede_ohne: "χωρίς ένδειξη",
      firma: "Επωνυμία", ustid: "ΑΦΜ / VAT", name: "Υπεύθυνος επικοινωνίας",
      mail: "E-Mail", telefon: "Τηλέφωνο", adresse: "Διεύθυνση παράδοσης και τιμολόγησης",
      pflicht: "Παρακαλούμε συμπληρώστε",
      absenden: "Αποστολή αιτήματος", zurueck: "Πίσω", weiter: "Επόμενο",
      sendet: "Αποστολή αιτήματος …",
      eingegangen: "Λάβαμε το αίτημά σας.",
      ihreNummer: "Αριθμός αιτήματος {nr}",
      bestaetigungAn: "Μια επιβεβαίωση στέλνεται στο {mail}. Θα λάβετε την προσφορά σας κατά κανόνα εντός μίας εργάσιμης ημέρας.",
      notfall: "Η αποστολή δεν λειτούργησε. Το αίτημά σας βρίσκεται στο πρόχειρο και θα ανοίξει ένα παράθυρο email — στείλτε το μήνυμα, ώστε να μη χαθεί τίποτα.",
      hinweisRam: "Για {vm} εικονικές μηχανές αρκούν συνήθως {gb} GB μνήμης. Περισσότερα δεν βλάπτουν — κοστίζουν όμως και στην άδεια χρήσης και στη συσκευή.",
      hinweisKerne: "Η Microsoft αδειοδοτεί ανά πυρήνα. Λιγότεροι πυρήνες μειώνουν συχνά το κόστος άδειας χρήσης περισσότερο από την τιμή της συσκευής.",
      zusammenfassung: "Το αίτημά σας", hardware: "Υλικό",
      aufanfrage: "Τιμή κατόπιν αιτήματος — προσφορά εντός μίας εργάσιμης ημέρας"
    }
  };

  function lang() {
    var p = location.pathname;
    if (/^\/de(\/|$)/.test(p)) return "de";
    if (/^\/el(\/|$)/.test(p)) return "el";
    return "en";
  }
  function w() { return W[lang()] || W.en; }

  /* Die interne Mail ist immer deutsch, die Werte kommen aber in der Sprache,
     die der Kunde im Shop gewaehlt hat ("3 έτη" statt "3 Jahre"). Die
     Wertelisten stehen in allen drei Sprachen in derselben Reihenfolge - darum
     laesst sich ueber die Position uebersetzen. Findet sich ein Wert nicht,
     bleibt er unveraendert stehen: lieber der fremdsprachige Originalwert als
     ein falscher deutscher. */
  /* Fuer Angaben, die nicht gewaehlt, sondern gesetzt werden - die haben
     keine Werteliste, ueber die sich uebersetzen liesse. */
  function festIn(name, ziel) {
    return (W[ziel] || W.de)[name] || "";
  }

  /* Zustand "neu" erkennen, gleich in welcher Sprache er gewaehlt wurde. */
  function istNeu(s, w) {
    var l = (w && w.zustandwerte) || [];
    return !!s.zustand && s.zustand === l[2];
  }

  function inSprache(liste, wert, ziel) {
    if (!wert) return wert;
    var hier = (W[lang()] || {})[liste], dort = (W[ziel] || {})[liste];
    if (!hier || !dort) return wert;
    var i = hier.indexOf(wert);
    return (i >= 0 && dort[i] !== undefined) ? dort[i] : wert;
  }

  /* Der Einsatzzweck ist eine Mehrfachauswahl und kommt als eine Zeile an. */
  function einsatzIn(werte, ziel) {
    return (werte || []).map(function (v) { return inSprache("einsaetze", v, ziel); });
  }

  function artikelnummer() {
    var e = document.querySelector(".product-details__product-sku");
    if (!e) return null;
    var m = (e.textContent || "").match(/(\d{4,6})/);
    return m ? m[1] : null;
  }

  function geld(n) {
    var s = (Math.round(n * 100) / 100).toFixed(2);
    var t = s.split(".");
    t[0] = t[0].replace(/\B(?=(\d{3})+(?!\d))/g, lang() === "en" ? "," : ".");
    return t.join(lang() === "en" ? "." : ",") + " €";
  }

  var MONAT_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  /* Ein Datum als 2026-11-29 liest sich wie eine Dateinummer. Deutsch und
     Griechisch schreiben 29.11.2026, englisch 29 Nov 2026 - dort waere die
     Punktschreibweise zweideutig. */
  function datum(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
    if (!m) return iso || "";
    if (lang() === "en") return +m[3] + " " + MONAT_EN[+m[2] - 1] + " " + m[1];
    return m[3] + "." + m[2] + "." + m[1];
  }

  window.SofKonfig = { lang: lang, w: w, geld: geld, datum: datum,
    inSprache: inSprache, einsatzIn: einsatzIn, festIn: festIn, istNeu: istNeu,
                       artikelnummer: artikelnummer,
                       BASIS: BASIS, SPRACHEN: SPRACHEN };
})();

/* ------------------------------------------------------------------ Logik
 * Hinweisregeln (Punkt 12) und Zusammenbau der Anfrage. Bewusst getrennt
 * von der Oberflaeche, damit beides einzeln pruefbar bleibt.
 */
(function () {
  "use strict";
  var K = window.SofKonfig;
  var STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 3072];

  /* Faustregel: je virtueller Maschine rund 16 GB, dazu 16 GB fuer den
     Wirt. Aufgerundet auf die naechste uebliche Stufe. Das ist eine
     Erfahrungsregel, keine Herstellerangabe - sie steht deshalb auch als
     Erfahrungswert im Text und nie als Zusage. */
  function speicherempfehlung(vms) {
    if (!vms || vms < 1) return null;
    var roh = vms * 16 + 16;
    for (var i = 0; i < STUFEN.length; i++) {
      if (STUFEN[i] >= roh) {
        return { von: STUFEN[i], bis: STUFEN[Math.min(i + 1, STUFEN.length - 1)] };
      }
    }
    return null;
  }

  /* Ein Hinweis erscheint nur, wenn die Wahl DEUTLICH ueber dem Bedarf
     liegt - beim Doppelten der oberen Empfehlung. Knapp darueber ist kein
     Fehler, und eine Zeile, die zu oft erscheint, liest niemand mehr. */
  function hinweise(stand) {
    var t = K.w(), raus = [];
    var e = speicherempfehlung(stand.vms);
    if (e && stand.speicher_gb && stand.speicher_gb > e.bis * 2) {
      raus.push(t.hinweisRam
        .replace("{vm}", stand.vms)
        .replace("{gb}", e.von + "–" + e.bis));
    }
    if (stand.kerne && stand.kerne >= 16 && stand.vms && stand.vms <= 4) {
      raus.push(t.hinweisKerne);
    }
    return raus;
  }

  /* Gesamtkernzahl des Servers - das ist die Zahl, nach der Microsoft
     lizenziert. Sockel mal Kerne je Sockel. */
  function gesamtkerne(stand) {
    var s = stand.prozessoren || 1;
    return (stand.kerne || 0) * s;
  }

  function softwarerechnung(preise, stand, rechner) {
    if (!stand.lizenzen || !preise || !rechner) return null;
    var teile = [], summe = 0, vergleich = 0;
    function dazu(r, titel) {
      if (!r) return;
      teile.push({ titel: titel, stapel: r.empfehlung,
                   vergleich: r.vergleich, vorteil: r.vorteil });
      summe = Math.round((summe + r.empfehlung.summe) * 100) / 100;
      vergleich = Math.round((vergleich +
        (r.vergleich ? r.vergleich.summe : r.empfehlung.summe)) * 100) / 100;
    }
    var kerne = gesamtkerne(stand);
    if (stand.ws_edition && kerne) {
      dazu(rechner.rechne(preise, { familie: "Windows Server", version: stand.ws_version,
            edition: stand.ws_edition, kerne: kerne }),
           "Windows Server " + stand.ws_version + " " + stand.ws_edition);
    }
    if (stand.sql_edition && kerne) {
      dazu(rechner.rechne(preise, { familie: "SQL Server", version: stand.sql_version,
            edition: stand.sql_edition, kerne: kerne }),
           "SQL Server " + stand.sql_version + " " + stand.sql_edition);
    }
    if (stand.cal_anzahl > 0) {
      dazu(rechner.rechne(preise, { familie: "Windows Server CAL", version: stand.ws_version,
            art: stand.cal_art || "cal_nutzer", anzahl: stand.cal_anzahl }),
           K.w().cals + " × " + stand.cal_anzahl);
    }
    if (stand.rds_anzahl > 0) {
      dazu(rechner.rechne(preise, { familie: "Windows Server RDS CAL", version: stand.ws_version,
            art: stand.cal_art || "cal_nutzer", anzahl: stand.rds_anzahl }),
           K.w().rds + " × " + stand.rds_anzahl);
    }
    if (!teile.length) return null;
    return { teile: teile, summe: summe, vergleich: vergleich,
             vorteil: Math.round((vergleich - summe) * 100) / 100 };
  }

  K.speicherempfehlung = speicherempfehlung;
  K.hinweise = hinweise;
  K.gesamtkerne = gesamtkerne;
  K.softwarerechnung = softwarerechnung;
})();

/* ------------------------------------------------------------- Oberflaeche
 * Vier Schritte, Verzweigung nach Schritt 1, Live-Rechnung in Schritt 3.
 *
 * Das Absenden ist die vorlaeufige Fassung: die Anfrage wird vollstaendig
 * und strukturiert zusammengestellt und per E-Mail uebergeben, dazu ein
 * Knopf zum Kopieren. Die Automatik mit Kunden- und Angebotsnummern ist
 * Punkt 11 und ersetzt spaeter genau diese eine Funktion - alles davor
 * bleibt unveraendert.
 */
(function () {
  "use strict";
  var K = window.SofKonfig;
  /* Die Anfrage geht an die Annahme (Apps Script, eigene Tabelle). Schlaegt
     das fehl, springt der alte Weg per E-Mail ein -- sichtbar fuer den Kunden,
     damit nichts still verlorengeht. Empfaenger des Notwegs: vor dem Livegang
     auf die Softano-Adresse umstellen, sobald sie erreichbar ist. */
  var ANNAHME = "https://script.google.com/macros/s/" +
    "AKfycbz04XlGZKvAYIuHXOg59rfjREXLJt7zkDPJ4Ax36kAK0wH0nre4zgBRsBtwNggto-9T/exec";
  var SCHLUESSEL = "SOFTANO-ANFRAGE-2026";
  var EMPFAENGER = "info@kounasoft.gr";
  var daten = { modelle: null, preise: null };
  var stand = { einsatz: [], lizenzen: false, cal_art: "cal_nutzer",
                ws_version: "2025", sql_version: "2025" };
  var schritt = 1, genau = false, modell = null;

  /* Ecwids eigenes Stylesheet gewinnt sonst gegen unseres: die Karte
     verlor Grund, Rahmen und Innenabstaende, und der Konfigurator stand
     als nackter Text auf der Seite. Die anderen Softano-Skripte loesen
     das mit .ec-store-Vorsatz und !important - hier wird beides
     automatisch erzeugt, damit es nicht an jeder Zeile von Hand steht
     und keine vergessen wird. */
  function verstaerken(css) {
    return css.replace(/([^{}]+)\{([^}]*)\}/g, function (_, wahl, inhalt) {
      var dek = inhalt.split(";").map(function (d) {
        d = d.trim();
        if (!d) return "";
        return d.indexOf("!important") >= 0 ? d : d + " !important";
      }).filter(Boolean).join(";");
      var teile = wahl.split(",").map(function (s) { return s.trim(); })
                      .filter(Boolean);
      return teile.concat(teile.map(function (s) { return ".ec-store " + s; }))
                  .join(",") + "{" + dek + "}";
    });
  }

  var REGELN = [
    ".sof-kf{margin:18px 0 10px;border:1px solid #e2e8ee;border-radius:14px;",
    "  background:#fff;box-shadow:0 2px 10px rgba(35,184,166,.10);overflow:hidden;",
    "  flex:1 1 100%;width:100%;box-sizing:border-box;grid-column:1/-1;}",
    ".sof-kf__kopf{padding:16px 20px 12px;border-bottom:1px solid #eef2f5;}",
    ".sof-kf__titel{font-size:17px;font-weight:700;color:#0F2933;margin:0 0 4px;}",
    ".sof-kf__unter{font-size:13px;color:#5f6368;margin:0;}",
    ".sof-kf__weg{display:flex;gap:6px;padding:12px 20px 0;flex-wrap:wrap;}",
    ".sof-kf__weg span{font-size:11.5px;font-weight:700;letter-spacing:.05em;",
    "  text-transform:uppercase;color:#aab4bd;padding:3px 0;}",
    ".sof-kf__weg span.an{color:#23B8A6;}",
    ".sof-kf__weg i{color:#d5dde4;font-style:normal;}",
    ".sof-kf__leib{padding:14px 20px 18px;}",
    ".sof-kf__feld{margin:0 0 14px;}",
    /* Feste Angabe statt Auswahlfeld: sieht aus wie ein Feld, ist aber
       keines - damit niemand darauf klickt und eine Auswahl erwartet. */
    ".sof-kf__fest{padding:9px 11px;border:1px dashed #d7dee4;border-radius:8px;",
    "background:#F7FCFC;color:#243734;font-size:14px;}",
    ".sof-kf__feld>label{display:block;font-size:12.5px;font-weight:700;",
    "  color:#0F2933;margin-bottom:5px;}",
    ".sof-kf input[type=text],.sof-kf input[type=number],.sof-kf input[type=email],",
    ".sof-kf select,.sof-kf textarea{width:100%;box-sizing:border-box;padding:9px 11px;",
    "  border:1px solid #d5dde4;border-radius:8px;font-size:14px;color:#0F2933;",
    "  background:#fff;font-family:inherit;}",
    ".sof-kf textarea{min-height:68px;resize:vertical;}",
    ".sof-kf input:focus,.sof-kf select:focus,.sof-kf textarea:focus{outline:none;",
    "  border-color:#23B8A6;box-shadow:0 0 0 3px rgba(35,184,166,.14);}",
    ".sof-kf__chips{display:flex;flex-wrap:wrap;gap:7px;}",
    ".sof-kf__chip{display:inline-block;padding:7px 13px;border:1px solid #d5dde4;",
    "  border-radius:20px;font-size:13px;cursor:pointer;user-select:none;color:#1f2937;}",
    ".sof-kf__chip.an{border-color:#23B8A6;background:#e7f6f9;color:#0F2933;font-weight:600;}",
    ".sof-kf__zwei{display:flex;gap:12px;flex-wrap:wrap;}",
    ".sof-kf__zwei>*{flex:1 1 150px;min-width:0;}",
    ".sof-kf__wahl{display:flex;gap:10px;flex-wrap:wrap;margin-top:4px;}",
    ".sof-kf__wahl button{flex:1 1 180px;text-align:left;padding:13px 15px;",
    "  border:1px solid #d5dde4;border-radius:10px;background:#fff;cursor:pointer;",
    "  font-family:inherit;color:#0F2933;}",
    ".sof-kf__wahl button:hover{border-color:#23B8A6;}",
    ".sof-kf__wahl b{display:block;font-size:14px;}",
    ".sof-kf__wahl small{color:#5f6368;font-size:12px;}",
    ".sof-kf__tipp{margin:10px 0 0;padding:10px 13px;border-left:3px solid #23B8A6;",
    "  background:#f3fbfb;font-size:13px;line-height:1.45;color:#1f2937;border-radius:0 8px 8px 0;}",
    ".sof-kf__gar{margin:14px 0 0;padding:13px 15px;border:1px solid #23B8A6;",
    "  border-radius:10px;background:#e7f6f9;}",
    ".sof-kf__gar b{display:block;font-size:13px;color:#0F2933;margin-bottom:7px;}",
    ".sof-kf__gar ul{list-style:none;margin:0 0 7px;padding:0;}",
    ".sof-kf__gar li{font-size:13px;line-height:1.7;color:#5f6368;}",
    ".sof-kf__gar li b{display:inline;margin:0;font-weight:400;}",
    ".sof-kf__gar li.an{color:#0F2933;font-weight:600;}",
    ".sof-kf__gar i{font-style:normal;display:inline-block;width:17px;}",
    ".sof-kf__gar p{margin:0;font-size:12px;line-height:1.5;color:#1f2937;}",
    ".sof-kf__preis{margin-top:14px;padding:14px 16px;border:1px solid #e2e8ee;",
    "  border-radius:10px;background:#fbfdfd;}",
    ".sof-kf__zeile{display:flex;justify-content:space-between;gap:12px;",
    "  font-size:13px;padding:2px 0;color:#1f2937;}",
    ".sof-kf__zeile.titel{font-weight:700;color:#0F2933;margin-top:8px;}",
    ".sof-kf__zeile.summe{font-weight:700;color:#0F2933;font-size:15px;",
    "  border-top:1px solid #e2e8ee;margin-top:8px;padding-top:8px;}",
    ".sof-kf__zeile.verg{color:#5f6368;}",
    ".sof-kf__zeile.vorteil{color:#23B8A6;font-weight:700;}",
    ".sof-kf__note{font-size:11.5px;color:#7b8794;margin-top:8px;line-height:1.45;}",
    ".sof-kf__fuss{display:flex;gap:10px;justify-content:space-between;",
    "  align-items:center;padding:14px 20px;border-top:1px solid #eef2f5;background:#fafcfc;}",
    ".sof-kf__knopf{display:inline-block;padding:11px 22px;border-radius:9px;border:0;",
    "  background:#23B8A6;color:#fff;font-size:14.5px;font-weight:700;cursor:pointer;",
    "  font-family:inherit;}",
    ".sof-kf__knopf:hover{background:#1fa493;}",
    ".sof-kf__knopf.leise{background:#fff;color:#5f6368;border:1px solid #d5dde4;}",
    ".sof-kf__knopf.leise:hover{background:#f3f6f8;color:#0F2933;}",
    ".sof-kf__fehler{color:#b3261e;font-size:12.5px;margin-top:4px;}",
    ".sof-kf__danke{padding:30px 24px;text-align:center;}",
    ".sof-kf__danke-titel{font-size:19px;font-weight:700;color:#1E3A8A;margin-bottom:10px;}",
    ".sof-kf__danke-nr{display:inline-block;padding:7px 16px;border-radius:999px;",
    "  background:#e8f7f5;color:#23B8A6;font-size:14px;font-weight:700;",
    "  letter-spacing:.3px;margin-bottom:14px;}",
    ".sof-kf__danke-text{font-size:14px;color:#5f6368;line-height:1.6;",
    "  max-width:440px;margin:0 auto;}"
  ].join("");

  var ENG = ".sof-kf__leib,.sof-kf__kopf,.sof-kf__fuss{padding-left:14px;padding-right:14px}";

  function stil() {
    if (document.getElementById("sof-kf-stil")) return;
    var s = document.createElement("style");
    s.id = "sof-kf-stil";
    s.textContent = verstaerken(REGELN) +
                    "@media (max-width:520px){" + verstaerken(ENG) + "}";
    document.head.appendChild(s);
  }

  /* ------------------------------------------------------- kleine Bausteine */
  function el(tag, klasse, text) {
    var e = document.createElement(tag);
    if (klasse) e.className = klasse;
    if (text !== undefined) e.textContent = text;
    return e;
  }
  function feld(beschriftung, inhalt) {
    var d = el("div", "sof-kf__feld");
    if (beschriftung) { var l = el("label", null, beschriftung); d.appendChild(l); }
    d.appendChild(inhalt);
    return d;
  }
  function auswahl(werte, gewaehlt, beiWahl, leerText) {
    var s = el("select");
    if (leerText !== undefined) {
      var o0 = el("option", null, leerText); o0.value = ""; s.appendChild(o0);
    }
    werte.forEach(function (v) {
      /* Ein Eintrag ist entweder ein schlichter Wert oder ein Paar aus
         Wert und Beschriftung - "2048" soll als "2.048 GB" dastehen. */
      var wert = (v && v.wert !== undefined) ? v.wert : v;
      var schrift = (v && v.text !== undefined) ? v.text : String(v);
      var o = el("option", null, schrift);
      o.value = String(wert);
      if (String(wert) === String(gewaehlt)) o.selected = true;
      s.appendChild(o);
    });
    s.addEventListener("change", function () { beiWahl(s.value); });
    return s;
  }
  function zahl(wert, beiWahl, min) {
    var i = document.createElement("input");
    i.type = "number"; i.min = String(min === undefined ? 0 : min);
    if (wert) i.value = String(wert);
    i.addEventListener("input", function () {
      beiWahl(i.value === "" ? null : parseInt(i.value, 10));
    });
    return i;
  }
  function text(wert, beiWahl, typ) {
    var i = document.createElement("input");
    i.type = typ || "text";
    if (wert) i.value = wert;
    i.addEventListener("input", function () { beiWahl(i.value); });
    return i;
  }
  function chips(werte, gewaehlte, beiWahl) {
    var d = el("div", "sof-kf__chips");
    werte.forEach(function (v) {
      var c = el("span", "sof-kf__chip" + (gewaehlte.indexOf(v) >= 0 ? " an" : ""), v);
      c.addEventListener("click", function () {
        var i = gewaehlte.indexOf(v);
        if (i >= 0) gewaehlte.splice(i, 1); else gewaehlte.push(v);
        c.className = "sof-kf__chip" + (gewaehlte.indexOf(v) >= 0 ? " an" : "");
        beiWahl(gewaehlte);
      });
      d.appendChild(c);
    });
    return d;
  }

  K.bau = { stil: stil, el: el, feld: feld, auswahl: auswahl, zahl: zahl,
            text: text, chips: chips };
  K.zustand = function () { return { stand: stand, schritt: schritt, genau: genau,
                                     modell: modell, daten: daten }; };
  K.EMPFAENGER = EMPFAENGER;
  K.ANNAHME = ANNAHME;
  K.SCHLUESSEL = SCHLUESSEL;
  K._setzen = function (o) {
    if (o.modell !== undefined) modell = o.modell;
    if (o.schritt !== undefined) schritt = o.schritt;
    if (o.genau !== undefined) genau = o.genau;
    if (o.daten) { daten.modelle = o.daten.modelle; daten.preise = o.daten.preise; }
  };
})();

/* ------------------------------------------------------------- Die Schritte */
(function () {
  "use strict";
  var K = window.SofKonfig, B = K.bau;
  var wurzel = null;

  function z() { return K.zustand(); }
  function t() { return K.w(); }

  /* Die Passgarantie macht aus den Pflichtfragen einen Grund: Der Kunde
     sieht, wofuer gefragt wird, und was ihm noch fehlt. Neue Abfragen
     braucht es dafuer keine - alle drei Angaben stehen ohnehin im Formular. */
  function garantiekasten(s, w) {
    var erfuellt = [
      !!(s.einsatz && s.einsatz.length),
      !!(s.nutzer || s.vms),
      K.gesamtkerne(s) > 0
    ];
    var k = B.el("div", "sof-kf__gar");
    k.appendChild(B.el("b", null, w.gar_titel));
    var ul = document.createElement("ul");
    w.gar_punkte.forEach(function (punkt, i) {
      var li = B.el("li", erfuellt[i] ? "an" : null);
      li.appendChild(B.el("i", null, erfuellt[i] ? "\u2713" : "\u25cb"));
      li.appendChild(document.createTextNode(punkt));
      ul.appendChild(li);
    });
    k.appendChild(ul);
    var alle = erfuellt[0] && erfuellt[1] && erfuellt[2];
    k.appendChild(B.el("p", null, alle ? w.gar_erfuellt : w.gar_offen));
    return k;
  }

  /* ---------------------------------------------------------- Schritt 1 */
  function schritt1(leib) {
    var s = z().stand, w = t();
    /* Die Einsatzwahl entscheidet, ob nach virtuellen Maschinen oder nach
       Nutzern gefragt wird. Deshalb wird der Schritt neu gezeichnet - sonst
       landet die eingetippte Zahl im falschen Feld, und der Hinweis auf eine
       guenstigere Loesung bleibt aus. */
    leib.appendChild(B.feld(w.einsatz, B.chips(w.einsaetze, s.einsatz,
      function () { zeichnen(); })));
    /* Der Garantiekasten muss sich beim Tippen fuellen, nicht erst beim
       Neuzeichnen - sonst bleibt der Haken aus, obwohl die Zahl schon steht. */
    var garbereich = B.el("div");
    function garfrisch() {
      garbereich.textContent = "";
      garbereich.appendChild(garantiekasten(s, w));
    }
    var zwei = B.el("div", "sof-kf__zwei");
    var virt = s.einsatz.indexOf(w.einsaetze[0]) >= 0;
    zwei.appendChild(B.feld(virt ? w.vms : w.nutzer,
      B.zahl(virt ? s.vms : s.nutzer, function (v) {
        if (virt) s.vms = v; else s.nutzer = v;
        garfrisch();
      }, 1)));
    zwei.appendChild(B.feld(w.anzahl, B.zahl(s.anzahl || 1, function (v) { s.anzahl = v; }, 1)));
    leib.appendChild(zwei);
    leib.appendChild(B.feld(w.wann, B.auswahl(w.wannwerte, s.wann,
      function (v) { s.wann = v; }, "—")));

    leib.appendChild(garbereich);
    garfrisch();
    var wahl = B.el("div", "sof-kf__wahl");
    [[w.schnell, w.schnellhin, false], [w.genau, w.genauhin, true]].forEach(function (a) {
      var b = B.el("button");
      b.type = "button";
      b.appendChild(B.el("b", null, a[0]));
      b.appendChild(B.el("small", null, a[1]));
      b.addEventListener("click", function () {
        K._setzen({ genau: a[2], schritt: a[2] ? 2 : 3 });
        zeichnen();
      });
      wahl.appendChild(b);
    });
    leib.appendChild(wahl);
    return { ohneFuss: true };
  }

  /* ---------------------------------------------------------- Schritt 2 */
  function schritt2(leib) {
    var s = z().stand, w = t(), m = z().modell || {};
    /* Die Hinweise haengen in einem eigenen Bereich und werden bei jeder
       Aenderung erneuert. Den ganzen Schritt neu zu zeichnen waere einfacher,
       wuerde aber den Schreibfluss im Freitextfeld unterbrechen. */
    var tippbereich = B.el("div");
    var garbereich2 = B.el("div");
    function tippe() {
      tippbereich.textContent = "";
      K.hinweise(s).forEach(function (x) {
        tippbereich.appendChild(B.el("div", "sof-kf__tipp", x));
      });
      /* Die Kernzahl entsteht erst hier - der Garantiekasten gehoert
         deshalb in dieselbe Auffrischung wie die Hinweise. */
      garbereich2.textContent = "";
      garbereich2.appendChild(garantiekasten(s, w));
    }
    var zwei = B.el("div", "sof-kf__zwei");
    if (m.sockel > 1) {
      /* Viele 4- und 8-Sockel-Server laufen nur mit bestimmten Zahlen
         (z. B. 2 oder 4). Steht das beim Modell, gilt diese Liste (20.12.2026). */
      var proz = [];
      if (m.prozessoren_wahl && m.prozessoren_wahl.length) proz = m.prozessoren_wahl.slice();
      else for (var i = 1; i <= m.sockel; i++) proz.push(i);
      zwei.appendChild(B.feld(w.prozessoren, B.auswahl(proz, s.prozessoren,
        function (v) { s.prozessoren = parseInt(v, 10) || null; tippe(); })));
    }
    /* Wo die Herstellerangabe zur Kernzahl fehlt, steht ein freies Feld -
       geraten wird hier nichts. Die Lizenzrechnung braucht nur die Zahl. */
    zwei.appendChild(B.feld(w.kerne, (m.kerne && m.kerne.length)
      ? B.auswahl(m.kerne, s.kerne,
          function (v) { s.kerne = parseInt(v, 10) || null; tippe(); }, "—")
      : B.zahl(s.kerne, function (v) { s.kerne = v; tippe(); }, 1)));
    leib.appendChild(zwei);

    /* Die Stufen endeten unter dem, was das Modell kann - beim DL380 Gen10
       bei 2 TB statt 3 TB. Fehlt die Hoechststufe, wird sie ergaenzt. */
    var stufen = (m.speicher_gb || []).slice();
    if (stufen.length && m.speicher_max_gb && m.speicher_max_gb > stufen[stufen.length - 1]) {
      stufen.push(m.speicher_max_gb);
    }
    leib.appendChild(B.feld(w.speicher, stufen.length
      ? B.auswahl(stufen.map(function (g) {
            return { wert: g, text: (g >= 1024
              ? String(g / 1024).replace(".", K.lang() === "en" ? "." : ",") + " TB"
              : g + " GB") };
          }), s.speicher_gb,
          function (v) { s.speicher_gb = parseInt(v, 10) || null; tippe(); }, "—")
      : B.zahl(s.speicher_gb, function (v) { s.speicher_gb = v; tippe(); }, 1)));

    if (m.laufwerke && m.laufwerke.length) {
      /* Zoll mit dem Dezimalzeichen der Sprache: 2,5" statt 2.5" in DE und EL.
         Dazu die Zusaetze, die sonst gleich aussehende Eintraege unterscheiden:
         Anbindung (verkabelt/hot-plug), Einbau hinten, und ob der Kaefig nur
         zusaetzlich zu einer bestimmten Grundbestueckung zu haben ist. Die
         Grundbestueckung wird mitgenannt, sonst weiss der Kunde nicht wozu. */
      function grundetikett(g) {
        return g.anzahl + "× " + (g.zoll
                 ? String(g.zoll).replace(".", K.lang() === "en" ? "." : ",") + '"'
                 : "") +
               (g.typen && g.typen.length ? " " + g.typen.join("/") : "");
      }
      var lw = m.laufwerke.map(function (g) {
        var zusatz = [];
        if (g.anbindung && w.anbindung && w.anbindung[g.anbindung]) {
          zusatz.push(w.anbindung[g.anbindung]);
        }
        if (g.pos && w.lage && w.lage[g.pos]) zusatz.push(w.lage[g.pos]);
        if (g.zusammen_mit !== null && g.zusammen_mit !== undefined &&
            m.laufwerke[g.zusammen_mit]) {
          zusatz.push(w.zusatz + " " + grundetikett(m.laufwerke[g.zusammen_mit]));
        }
        return grundetikett(g) + (zusatz.length ? " (" + zusatz.join(", ") + ")" : "");
      });
      leib.appendChild(B.feld(w.laufwerke, B.auswahl(lw, s.laufwerke,
        function (v) { s.laufwerke = v; }, "—")));
    }
    if (m.controller && m.controller.length) {
      leib.appendChild(B.feld(w.controller, B.auswahl(m.controller, s.controller,
        function (v) { s.controller = v; }, "—")));
    }
    if (m.netzteile && m.netzteile.length) {
      leib.appendChild(B.feld(w.netzteile, B.auswahl(m.netzteile, s.netzteile,
        function (v) { s.netzteile = v; }, "—")));
    }
    /* Beschleuniger: war in allen drei Sprachen beschriftet, wurde aber nie
       gebaut. 18 der 83 Modelle haben Daten - nur dort wird das Feld gezeigt. */
    if (m.beschleuniger && m.beschleuniger.length) {
      leib.appendChild(B.feld(w.gpu, B.auswahl(m.beschleuniger, s.gpu,
        function (v) { s.gpu = v; }, "—")));
    }
    /* Die folgenden Felder sind bewusst NICHT modellgenau. Welche Karte genau
       in dieses Gehaeuse passt, entscheidet der Lieferant beim Angebot -
       erfasst wird der Bedarf, nicht die Teilenummer. */
    leib.appendChild(B.feld(w.netzwerk, B.auswahl(w.netzwerkwerte, s.netzwerk,
      function (v) { s.netzwerk = v; }, "—")));
    leib.appendChild(B.feld(w.boot, B.auswahl(w.bootwerte, s.boot,
      function (v) { s.boot = v; }, "—")));
    /* Schienen nur bei Rack-Geraeten - ein Tower braucht keine. */
    if (m.bauform && /rack/i.test(m.bauform)) {
      leib.appendChild(B.feld(w.schienen, B.auswahl(w.schienenwerte, s.schienen,
        function (v) { s.schienen = v; }, "—")));
    }
    leib.appendChild(B.feld(w.gehaeuse, B.auswahl(w.gehaeusewerte, s.gehaeuse,
      function (v) { s.gehaeuse = v; }, "—")));
    /* 19.12.2026 (Stergios): Neugeraete haben immer die Garantie des
       Herstellers - die Laufzeit 1-5 Jahre und der Teiletausch gelten nur
       fuer Refurbished. Beide Felder richten sich deshalb nach dem Zustand
       und werden beim Wechsel neu gezeichnet. */
    var serviceFeld = B.el("div"), garantieFeld = B.el("div");
    function garantieFelder() {
      var neu = K.istNeu(s, w);
      serviceFeld.innerHTML = ""; garantieFeld.innerHTML = "";
      s.service = neu ? w.serviceHersteller : w.serviceFest;
      serviceFeld.appendChild(B.feld(w.service, B.el("div", "sof-kf__fest", s.service)));
      if (neu) {
        s.garantie = w.herstellerGarantie;
        garantieFeld.appendChild(B.feld(w.garantie, B.el("div", "sof-kf__fest", w.herstellerGarantie)));
      } else {
        if (s.garantie === w.herstellerGarantie) s.garantie = "";
        garantieFeld.appendChild(B.feld(w.garantie, B.auswahl(w.garantiewerte, s.garantie,
          function (v) { s.garantie = v; }, "—")));
      }
    }
    leib.appendChild(B.feld(w.zustand, B.auswahl(w.zustandwerte, s.zustand,
      function (v) { s.zustand = v; garantieFelder(); }, "—")));
    leib.appendChild(B.feld(w.os, B.auswahl(w.oswerte, s.os,
      function (v) { s.os = v; }, "—")));
    /* Keine Auswahl mehr: Es gibt genau eine Garantieabwicklung, den
       Teiletausch ueber den Lieferanten. Bis 15.12. standen hier drei
       Stufen zur Wahl, darunter zweimal Vor-Ort-Service - eine Leistung,
       die Softano nicht anbietet und laut Vertrag (§6.4) selbst haetten
       tragen muessen. Der Wert wird fest gesetzt, damit er unveraendert
       in Bestaetigung und Angebot steht. */
    leib.appendChild(serviceFeld);
    leib.appendChild(B.feld(w.land, B.auswahl(w.landwerte, s.land,
      function (v) { s.land = v; }, "—")));
    leib.appendChild(garantieFeld);
    garantieFelder();
    var ta = document.createElement("textarea");
    if (s.frei) ta.value = s.frei;
    ta.addEventListener("input", function () { s.frei = ta.value; });
    leib.appendChild(B.feld(w.frei, ta));
    leib.appendChild(tippbereich);
    leib.appendChild(garbereich2);
    tippe();
  }

  /* ---------------------------------------------------------- Schritt 3 */
  function versionen(preise, familie) {
    var g = {}; (preise.bausteine || []).forEach(function (b) {
      if (b.familie === familie && b.version) g[b.version] = 1;
    });
    return Object.keys(g).sort().reverse();
  }
  function editionen(preise, familie) {
    var g = {}; (preise.bausteine || []).forEach(function (b) {
      if (b.familie === familie && b.edition && b.art === "kern") g[b.edition] = 1;
    });
    return Object.keys(g).sort();
  }

  function schritt3(leib) {
    var s = z().stand, w = t(), preise = z().daten.preise;
    var ja = B.el("div", "sof-kf__chips");
    [[w.ja, true], [w.nein, false]].forEach(function (a) {
      var c = B.el("span", "sof-kf__chip" + (s.lizenzen === a[1] ? " an" : ""), a[0]);
      c.addEventListener("click", function () {
        s.lizenzen = a[1];
        /* Beim Ja wird Windows Server Standard vorgewaehlt: damit steht
           sofort eine echte Zahl da, statt einer leeren Liste. Der Kunde
           kann sie auf "keine" stellen - aber er sieht zuerst, was es
           kostet, und das ist der Punkt. */
        if (a[1] && !s.ws_edition) s.ws_edition = "Standard";
        zeichnen();
      });
      ja.appendChild(c);
    });
    leib.appendChild(B.feld(w.lizenzfrage, ja));
    if (!s.lizenzen || !preise) return;

    var zwei = B.el("div", "sof-kf__zwei");
    zwei.appendChild(B.feld(w.wserver + " · " + w.edition,
      B.auswahl(editionen(preise, "Windows Server"), s.ws_edition,
        function (v) { s.ws_edition = v || null; zeichnen(); }, w.keine)));
    zwei.appendChild(B.feld(w.wserver + " · " + w.version,
      B.auswahl(versionen(preise, "Windows Server"), s.ws_version,
        function (v) { s.ws_version = v; zeichnen(); })));
    leib.appendChild(zwei);

    var zwei2 = B.el("div", "sof-kf__zwei");
    zwei2.appendChild(B.feld(w.sql + " · " + w.edition,
      B.auswahl(editionen(preise, "SQL Server"), s.sql_edition,
        function (v) { s.sql_edition = v || null; zeichnen(); }, w.keine)));
    zwei2.appendChild(B.feld(w.sql + " · " + w.version,
      B.auswahl(versionen(preise, "SQL Server"), s.sql_version,
        function (v) { s.sql_version = v; zeichnen(); })));
    leib.appendChild(zwei2);

    var art = B.el("div", "sof-kf__chips");
    [[w.proNutzer, "cal_nutzer"], [w.proGeraet, "cal_geraet"]].forEach(function (a) {
      var c = B.el("span", "sof-kf__chip" + (s.cal_art === a[1] ? " an" : ""), a[0]);
      c.addEventListener("click", function () { s.cal_art = a[1]; zeichnen(); });
      art.appendChild(c);
    });
    leib.appendChild(B.feld(w.calart, art));

    var zwei3 = B.el("div", "sof-kf__zwei");
    zwei3.appendChild(B.feld(w.cals, B.zahl(s.cal_anzahl, function (v) {
      s.cal_anzahl = v; zeichnen(); }, 0)));
    zwei3.appendChild(B.feld(w.rds, B.zahl(s.rds_anzahl, function (v) {
      s.rds_anzahl = v; zeichnen(); }, 0)));
    leib.appendChild(zwei3);

    var r = K.softwarerechnung(preise, s, window.SofLizenz);
    if (!r) {
      /* Ohne Kernzahl (Weg "Schnell anfragen") rechnet die Lizenzrechnung
         nicht. Der Lieferhinweis gilt trotzdem. */
      leib.appendChild(B.el("div", "sof-kf__tipp", w.sofort));
      return;
    }
    var kasten = B.el("div", "sof-kf__preis");
    r.teile.forEach(function (teil) {
      var kopf = B.el("div", "sof-kf__zeile titel");
      kopf.appendChild(B.el("span", null, teil.titel));
      kopf.appendChild(B.el("span", null,
        teil.stapel.zustand === "gebraucht" ? w.gebraucht : w.neu));
      kasten.appendChild(kopf);
      teil.stapel.zeilen.forEach(function (zl) {
        var r1 = B.el("div", "sof-kf__zeile");
        r1.appendChild(B.el("span", null, zl.anzahl + "× " + zl.name[K.lang()]
          .replace(/^Microsoft\s+/, "")));
        r1.appendChild(B.el("span", null, K.geld(zl.preis)));
        kasten.appendChild(r1);
      });
    });
    var su = B.el("div", "sof-kf__zeile summe");
    su.appendChild(B.el("span", null, w.zwischensumme));
    su.appendChild(B.el("span", null, K.geld(r.summe)));
    kasten.appendChild(su);
    if (r.vorteil > 0) {
      var vg = B.el("div", "sof-kf__zeile verg");
      vg.appendChild(B.el("span", null, w.vergleich));
      vg.appendChild(B.el("span", null, K.geld(r.vergleich)));
      kasten.appendChild(vg);
      var vt = B.el("div", "sof-kf__zeile vorteil");
      vt.appendChild(B.el("span", null, w.vorteil));
      vt.appendChild(B.el("span", null, K.geld(r.vorteil)));
      kasten.appendChild(vt);
    }
    kasten.appendChild(B.el("div", "sof-kf__note",
      w.rabattnote + " · " + w.stand + " " + K.datum(preise.stand) + " · " + w.bestaetigt));
    leib.appendChild(kasten);
    /* Der Vorteil des Buendelns, der beim Direktversand uebrig bleibt: die
       Lizenz ist digital und damit lange vor dem Geraet da. Steht hier, weil
       der Kunde genau an dieser Stelle ueber Lizenzen entscheidet. */
    leib.appendChild(B.el("div", "sof-kf__tipp", w.sofort));
  }

  /* ---------------------------------------------------------- Schritt 4 */
  function schritt4(leib) {
    var s = z().stand, w = t();
    var zwei = B.el("div", "sof-kf__zwei");
    zwei.appendChild(B.feld(w.firma + " *", B.text(s.firma, function (v) { s.firma = v; })));
    zwei.appendChild(B.feld(w.ustid, B.text(s.ustid, function (v) { s.ustid = v; })));
    leib.appendChild(zwei);
    var zwei2 = B.el("div", "sof-kf__zwei");
    /* Freiwillig. Ohne Angabe erkennt das Apps Script das Geschlecht an der
       Endung des griechischen Vornamens; gebraucht wird das Feld vor allem
       fuer nicht-griechische Namen und fuer die deutsche Anrede. Die Werte
       sind in jeder Sprache "herr"/"frau" - nur die Beschriftung wechselt. */
    zwei2.appendChild(B.feld(w.anrede, B.auswahl(
      [{ wert: "herr", text: w.anrede_herr }, { wert: "frau", text: w.anrede_frau }],
      s.anrede, function (v) { s.anrede = v; }, w.anrede_ohne)));
    zwei2.appendChild(B.feld(w.name + " *", B.text(s.ansprech, function (v) { s.ansprech = v; })));
    leib.appendChild(zwei2);
    var zwei3 = B.el("div", "sof-kf__zwei");
    zwei3.appendChild(B.feld(w.mail + " *", B.text(s.mail, function (v) { s.mail = v; }, "email")));
    zwei3.appendChild(B.feld(w.telefon, B.text(s.telefon, function (v) { s.telefon = v; })));
    leib.appendChild(zwei3);
    var ta = document.createElement("textarea");
    if (s.adresse) ta.value = s.adresse;
    ta.addEventListener("input", function () { s.adresse = ta.value; });
    leib.appendChild(B.feld(w.adresse, ta));
    var fehler = B.el("div", "sof-kf__fehler");
    fehler.id = "sof-kf-fehler";
    leib.appendChild(fehler);
    /* Honigtopf: fuer Menschen unsichtbar, Maschinen fuellen ihn aus. Wer hier
       etwas eintraegt, bekommt eine freundliche Antwort und keine Zeile. */
    var topf = document.createElement("input");
    topf.id = "sof-kf-topf";
    topf.type = "text";
    topf.tabIndex = -1;
    topf.setAttribute("autocomplete", "off");
    topf.setAttribute("aria-hidden", "true");
    topf.style.cssText = "position:absolute;left:-9999px;width:1px;height:1px;opacity:0;";
    leib.appendChild(topf);
  }

  K.schritte = { s1: schritt1, s2: schritt2, s3: schritt3, s4: schritt4 };
  K._wurzel = function (neu) { if (neu !== undefined) wurzel = neu; return wurzel; };
  K._zeichnen = function (f) { zeichnen = f; };
  var zeichnen = function () {};
})();

/* ------------------------------------------------------- Ablauf und Start */
(function () {
  "use strict";
  var K = window.SofKonfig, B = K.bau;

  function t() { return K.w(); }

  function anfragetext() {
    var s = K.zustand().stand, m = K.zustand().modell || {}, w = t();
    var z = [], lg = K.lang();
    z.push(w.zusammenfassung.toUpperCase());
    z.push("");
    z.push(w.hardware + ": " + (m.name ? m.name[lg] : "") + "  (" + (s.artikel || "") + ")");
    function p(k, v) { if (v !== undefined && v !== null && v !== "") z.push("   " + k + ": " + v); }
    p(w.einsatz, s.einsatz.join(", "));
    p(w.vms, s.vms); p(w.nutzer, s.nutzer);
    p(w.anzahl, s.anzahl); p(w.wann, s.wann);
    p(w.prozessoren, s.prozessoren); p(w.kerne, s.kerne);
    p(w.speicher, s.speicher_gb ? s.speicher_gb + " GB" : null);
    p(w.laufwerke, s.laufwerke); p(w.controller, s.controller);
    p(w.netzteile, s.netzteile); p(w.gpu, s.gpu);
    p(w.netzwerk, s.netzwerk); p(w.boot, s.boot);
    p(w.schienen, s.schienen); p(w.gehaeuse, s.gehaeuse);
    p(w.zustand, s.zustand); p(w.os, s.os);
    p(w.garantie, s.garantie); p(w.service, s.service); p(w.land, s.land);
    p(w.frei, s.frei);
    z.push("   " + w.aufanfrage);
    var r = s.lizenzen ? K.softwarerechnung(K.zustand().daten.preise, s, window.SofLizenz) : null;
    if (r) {
      z.push("");
      z.push(w.s3.toUpperCase());
      r.teile.forEach(function (teil) {
        z.push("   " + teil.titel + "  (" +
               (teil.stapel.zustand === "gebraucht" ? w.gebraucht : w.neu) + ")");
        teil.stapel.zeilen.forEach(function (zl) {
          z.push("      " + zl.anzahl + "× " + zl.sku + "  " +
                 zl.name[lg].replace(/^Microsoft\s+/, "") + "   " + K.geld(zl.preis));
        });
      });
      z.push("   " + w.zwischensumme + ": " + K.geld(r.summe));
      // Frueher standen hier zwei Beschriftungen aneinander ("Ihr Vorteil
      // dieselbe Lizenzierung neu als CSP") - das las sich, als waere CSP
      // der Vorteil. Gemeint ist die Ersparnis durch Pre-Owned.
      if (r.vorteil > 0) z.push("   " + w.ersparnis + ": " + K.geld(r.vorteil));
      z.push("   " + w.rabattnote);
    }
    z.push("");
    z.push(w.s4.toUpperCase());
    p(w.firma, s.firma); p(w.ustid, s.ustid);
    p(w.name, (s.anrede === "herr" ? w.anrede_herr + " " :
               s.anrede === "frau" ? w.anrede_frau + " " : "") + (s.ansprech || ""));
    p(w.mail, s.mail); p(w.telefon, s.telefon); p(w.adresse, s.adresse);
    return z.join("\n");
  }

  /* Notweg: der alte Stand. Nur noch, wenn die Annahme nicht erreichbar ist.
     Er wird dem Kunden ANGEZEIGT, damit er weiss, dass er selbst senden muss --
     frueher lief das still ins Leere, wenn kein Mailprogramm eingerichtet war. */
  function notweg(betreff, koerper) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(koerper);
      }
    } catch (e) { /* ohne Zwischenablage geht es auch */ }
    location.href = "mailto:" + K.EMPFAENGER +
      "?subject=" + encodeURIComponent(betreff) +
      "&body=" + encodeURIComponent(koerper.slice(0, 1600));
  }

  function danke(nummer) {
    var w = t(), s = K.zustand().stand;
    var wurzel = K._wurzel();
    if (!wurzel) return;
    wurzel.textContent = "";
    var kasten = B.el("div", "sof-kf__danke");
    kasten.appendChild(B.el("div", "sof-kf__danke-titel", w.eingegangen));
    if (nummer) kasten.appendChild(B.el("div", "sof-kf__danke-nr",
      w.ihreNummer.replace("{nr}", nummer)));
    kasten.appendChild(B.el("div", "sof-kf__danke-text",
      w.bestaetigungAn.replace("{mail}", s.mail || "")));
    wurzel.appendChild(kasten);
    try { wurzel.scrollIntoView({ block: "center" }); } catch (e) { }
  }

  var laeuft = false;

  /* Huelle: ein Fehler beim Absenden darf nie still verschwinden. Was auch
     schiefgeht -- der Kunde sieht den Hinweis und bekommt das Mailfenster. */
  function absenden() {
    try { absendenRoh(); }
    catch (e) {
      laeuft = false;
      var w2 = t(), f2 = document.getElementById("sof-kf-fehler");
      if (f2) f2.textContent = w2.notfall;
      try { notweg("Anfrage", anfragetext()); } catch (e2) { }
    }
  }

  function absendenRoh() {
    if (laeuft) return;                      /* kein Doppelklick */
    var s = K.zustand().stand, w = t();
    var fehlt = [];
    if (!s.firma) fehlt.push(w.firma);
    if (!s.ansprech) fehlt.push(w.name);
    if (!s.mail || s.mail.indexOf("@") < 1) fehlt.push(w.mail);
    var f = document.getElementById("sof-kf-fehler");
    if (fehlt.length) { if (f) f.textContent = w.pflicht + ": " + fehlt.join(", "); return; }
    if (f) f.textContent = "";

    var m = K.zustand().modell || {};
    var betreff = "Anfrage " + (s.artikel || "") + " " + (m.modell || "");
    var koerper = anfragetext();
    var topf = document.getElementById("sof-kf-topf");

    /* Einmal beschrieben, zweimal benutzt - sonst geraten die beiden
       Fassungen beim naechsten Feld auseinander. */
    var uebersetzt = function (ziel) {
      return {
        einsatz: K.einsatzIn(s.einsatz, ziel).join(", "),
        wann: K.inSprache("wannwerte", s.wann, ziel),
        netzwerk: K.inSprache("netzwerkwerte", s.netzwerk, ziel),
        boot: K.inSprache("bootwerte", s.boot, ziel),
        schienen: K.inSprache("schienenwerte", s.schienen, ziel),
        gehaeuse: K.inSprache("gehaeusewerte", s.gehaeuse, ziel),
        zustand: K.inSprache("zustandwerte", s.zustand, ziel),
        os: K.inSprache("oswerte", s.os, ziel),
        service: K.festIn(K.istNeu(s, t()) ? "serviceHersteller" : "serviceFest", ziel),
        land: K.inSprache("landwerte", s.land, ziel),
        garantie: K.istNeu(s, t()) ? K.festIn("herstellerGarantie", ziel)
                                : K.inSprache("garantiewerte", s.garantie, ziel)
      };
    };
    var paket = {
      schluessel: K.SCHLUESSEL,
      falle: topf ? topf.value : "",
      sprache: K.lang(),
      text: koerper,
      artikel: s.artikel || "",
      modell: m.modell || (m.name ? m.name[K.lang()] : ""),
      /* Der Lieferant kennt unsere Artikelnummer nicht; eindeutig ist fuer
         ihn nur die volle Modellbezeichnung. "R740xd" allein reicht nicht,
         "Dell R740xd" auch noch nicht - gebraucht wird die Produktlinie:
         "Dell PowerEdge R740xd". Die steht im englischen Namen vor dem
         Gedankenstrich; alle 119 Modelle sind so aufgebaut. Faellt der
         Name aus, bleibt Hersteller plus Modell als Rueckfall. */
      hersteller: m.hersteller || "",
      modellvoll: (m.name && m.name.en ? String(m.name.en).split("–")[0].trim() : "")
                  || ((m.hersteller || "") + " " + (m.modell || "")).trim(),
      einsatz: (s.einsatz || []).join(", "),
      vms: s.vms, nutzer: s.nutzer, anzahl: s.anzahl, wann: s.wann,
      prozessoren: s.prozessoren, kerne: s.kerne,
      speicher: s.speicher_gb ? s.speicher_gb + " GB" : "",
      laufwerke: s.laufwerke, controller: s.controller, netzteile: s.netzteile,
      gpu: s.gpu, netzwerk: s.netzwerk, boot: s.boot, schienen: s.schienen,
      gehaeuse: s.gehaeuse, zustand: s.zustand, os: s.os,
      garantie: s.garantie, service: s.service, land: s.land, frei: s.frei,
      lizenzen: s.lizenzen ? "ja" : "nein",
      lizenzsumme: "", lizenzzeilen: "", passgarantie: "",
      anrede: s.anrede || "",
      /* Nicht fuer den Kunden: Deutsch fuer die interne Mail, Englisch fuer
         den Lieferanten. Der Kunde bekommt weiterhin seine eigene Sprache.
         Felder ohne Werteliste (Laufwerke, Controller, Netzteile) sind
         technisch und brauchen keine Uebersetzung. */
      de: uebersetzt("de"),
      en: uebersetzt("en"),
      firma: s.firma, ustid: s.ustid, ansprech: s.ansprech,
      mail: s.mail, telefon: s.telefon, adresse: s.adresse
    };
    if (s.lizenzen) {
      try {
        var r = K.softwarerechnung(K.zustand().daten.preise, s, window.SofLizenz);
        if (r) {
          paket.lizenzsumme = K.geld(r.summe);
          // Artikelnummer, Titel, Anzahl, Preis - je Position eine Zeile.
          // Ohne Titel muesste jede Position im Shop nachgeschlagen werden.
          // Die Trennzeichen werden aus dem Titel entfernt, damit das
          // Zerlegen auf der Gegenseite nicht an einem Produktnamen scheitert.
          var sauber = function (t) {
            return String(t == null ? "" : t).replace(/[|·]/g, "-").replace(/\s+/g, " ").trim();
          };
          // Der Titel ist mehrsprachig: { de, en, el }. Ohne Sprachindex
          // ergibt String(name) die Zeichenfolge "[object Object]" - an den
          // drei anderen Stellen im Konfigurator steht darum name[K.lang()].
          var titel = function (n) {
            if (n && typeof n === "object") return n[K.lang()] || n.de || n.en || "";
            return n;
          };
          // Zweimal: in der Sprache des Kunden fuer seine Bestaetigung, und
          // auf Deutsch fuer die interne Mail - sonst stuende dort
          // "Πολύγλωσσο Μόνιμη Άδεια" statt "Mehrsprachig Dauerlizenz".
          var titelIn = function (n, ziel) {
            if (n && typeof n === "object") return n[ziel] || n.de || n.en || "";
            return n;
          };
          var zl = [], zlDe = [], zlEn = [];
          r.teile.forEach(function (teil) {
            teil.stapel.zeilen.forEach(function (z) {
              var rest = " · " + z.anzahl + "× · " + K.geld(z.preis);
              zl.push(sauber(z.sku) + " · " + sauber(titel(z.name)) + rest);
              zlDe.push(sauber(z.sku) + " · " + sauber(titelIn(z.name, "de")) + rest);
              zlEn.push(sauber(z.sku) + " · " + sauber(titelIn(z.name, "en")) + rest);
            });
          });
          paket.lizenzzeilen = zl.join(" | ");
          paket.de.lizenzzeilen = zlDe.join(" | ");
          paket.en.lizenzzeilen = zlEn.join(" | ");
        }
      } catch (e) { /* die Rechnung ist Beiwerk, die Anfrage geht trotzdem */ }
    }
    paket.passgarantie = (s.einsatz && s.einsatz.length && (s.nutzer || s.vms) && s.kerne)
      ? "erfüllt" : "nicht erfüllt";

    laeuft = true;
    var knopf = document.querySelector(".sof-kf__fuss .sof-kf__knopf:not(.leise)");
    var vorher = knopf ? knopf.textContent : "";
    if (knopf) { knopf.textContent = w.sendet; knopf.disabled = true; }

    /* text/plain vermeidet die Vorabfrage des Browsers; Apps Script antwortet
       ueber eine Weiterleitung, die die Antwort lesbar macht. */
    var fertig = false;
    function daneben() {
      if (fertig) return;
      fertig = true;
      laeuft = false;
      if (knopf) { knopf.textContent = vorher; knopf.disabled = false; }
      if (f) f.textContent = w.notfall;
      notweg(betreff, koerper);
    }
    var uhr = setTimeout(daneben, 20000);   /* haengt die Annahme, nicht ewig warten */

    try {
      fetch(K.ANNAHME, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(paket)
      }).then(function (a) { return a.json(); })
        .then(function (a) {
          if (fertig) return;
          if (!a || !a.ok) { daneben(); return; }
          fertig = true; clearTimeout(uhr); laeuft = false;
          danke(a.nummer);
        })
        .catch(function () { clearTimeout(uhr); daneben(); });
    } catch (e) { clearTimeout(uhr); daneben(); }
  }

  function zeichnen() {
    var wurzel = K._wurzel();
    if (!wurzel) return;
    var zu = K.zustand(), w = t();
    wurzel.textContent = "";

    var kopf = B.el("div", "sof-kf__kopf");
    kopf.appendChild(B.el("div", "sof-kf__titel", w.titel));
    kopf.appendChild(B.el("p", "sof-kf__unter", w.unter));
    wurzel.appendChild(kopf);

    var weg = B.el("div", "sof-kf__weg");
    var namen = [w.s1, w.s2, w.s3, w.s4];
    namen.forEach(function (n, i) {
      if (i === 1 && !zu.genau) return;
      if (i) weg.appendChild(B.el("i", null, "›"));
      weg.appendChild(B.el("span", (i + 1) === zu.schritt ? "an" : null, n));
    });
    wurzel.appendChild(weg);

    var leib = B.el("div", "sof-kf__leib");
    var r = ({ 1: K.schritte.s1, 2: K.schritte.s2,
               3: K.schritte.s3, 4: K.schritte.s4 }[zu.schritt])(leib);
    wurzel.appendChild(leib);

    if (!(r && r.ohneFuss)) {
      var fuss = B.el("div", "sof-kf__fuss");
      var zurueck = B.el("button", "sof-kf__knopf leise", w.zurueck);
      zurueck.type = "button";
      zurueck.addEventListener("click", function () {
        var neu = zu.schritt - 1;
        if (neu === 2 && !zu.genau) neu = 1;
        K._setzen({ schritt: Math.max(1, neu) }); zeichnen();
      });
      fuss.appendChild(zurueck);
      var vor = B.el("button", "sof-kf__knopf",
        zu.schritt === 4 ? w.absenden : w.weiter);
      vor.type = "button";
      vor.addEventListener("click", function () {
        if (zu.schritt === 4) { absenden(); return; }
        K._setzen({ schritt: zu.schritt + 1 }); zeichnen();
      });
      fuss.appendChild(vor);
      wurzel.appendChild(fuss);
    }
  }
  K._zeichnen(zeichnen);

  function hole(datei) {
    return fetch(K.BASIS + datei, { cache: "default" }).then(function (a) {
      if (!a.ok) throw new Error(datei);
      return a.json();
    });
  }

  var laeuft = false, bereit = false;
  /* scrollen=false beim selbsttaetigen Oeffnen beim Seitenaufbau: der
     Konfigurator soll dastehen, die Seite aber nicht wegrutschen. */
  function starten(knopf, scrollen) {
    if (bereit) { auf(scrollen); return; }
    if (laeuft) return;
    laeuft = true;
    Promise.all([hole("modellfelder.json"), hole("lizenzpreise.json")])
      .then(function (a) {
        var nr = K.artikelnummer();
        var m = a[0].modelle[nr];
        if (!m) throw new Error("Modell " + nr + " nicht in den Daten");
        K._setzen({ daten: { modelle: a[0], preise: a[1] }, modell: m, schritt: 1 });
        K.zustand().stand.artikel = nr;
        bereit = true; laeuft = false; auf(scrollen);
      })
      .catch(function () {
        /* Daten nicht erreichbar: der Knopf bleibt der alte Verweis, der
           Kunde kann weiterhin anfragen. Lieber der alte Weg als keiner. */
        laeuft = false;
        if (knopf && knopf.getAttribute("data-sof-href")) {
          location.href = knopf.getAttribute("data-sof-href");
        }
      });
  }

  /* Wohin der Konfigurator gehoert.
   *
   * Direkt unter den Anfrage-Knopf waere naheliegend - dort steht er aber in
   * der schmalen rechten Spalte neben dem Produktbild, und ein Formular mit
   * vier Schritten klemmt darin. Deshalb wird der naechste deutlich breitere
   * Vorfahre gesucht und der Konfigurator an dessen Ende gehaengt: unter
   * Bild und Kaufbereich, ueber die volle Breite.
   *
   * Gesucht wird nach GEMESSENER BREITE, nicht nach Klassennamen - Ecwid
   * kann sein Geruest jederzeit umbenennen, die Breitenverhaeltnisse bleiben.
   * Auf dem Telefon ist die Spalte ohnehin schon so breit wie die Seite;
   * dann greift die Suche nicht und es bleibt beim Platz unter dem Knopf.
   */
  function platz(anker) {
    var schmal = anker.getBoundingClientRect().width || 0;
    var e = anker.parentElement;
    for (var i = 0; i < 8 && e; i++) {
      var breit = e.getBoundingClientRect().width || 0;
      if (schmal > 0 && breit > schmal * 1.5) return e;
      e = e.parentElement;
    }
    return null;
  }

  /* Die Vertrauenskarte von softano_trust.js traegt in softano_shop.css
     ein margin-top von -88px: sie wird bewusst in den Produktblock
     hineingezogen. Das war auf das Layout OHNE Konfigurator abgestimmt -
     steht er davor, zieht sich die Karte ueber ihn. Also gehoert der
     Konfigurator hinter die Karte.
     Geprueft wird das bei jedem Beobachtertakt, denn die Karte kann auch
     nach dem Konfigurator eingehaengt werden; wer zuerst da ist, ist
     Zufall. */
  /* Der Shop zieht mehrere Bloecke mit negativen Abstaenden nach oben:
     die Vertrauenskarte um 88 px, die Produktbeschreibung um 60 px. Beide
     Werte sind auf das Layout ohne Konfigurator abgestimmt - steht er
     davor, legt sich der Nachbar ueber ihn.
     Statt diese Zahlen hier zu wiederholen (sie koennen sich aendern),
     wird gemessen, wie stark der naechste Block zieht, und genau so viel
     Platz gelassen. */
  function abstand() {
    var wurzel = K._wurzel();
    if (!wurzel) return;
    var naechst = wurzel.nextElementSibling;
    var zug = 0;
    if (naechst) {
      zug = parseFloat(window.getComputedStyle(naechst).marginTop) || 0;
    }
    // Vorrang: die Regeln tragen !important, Inline allein wuerde verlieren.
    wurzel.style.setProperty("margin-bottom", (zug < 0 ? (12 - zug) : 12) + "px", "important");
  }

  /* Wohin gehoert der Konfigurator?
   *
   * ⚠ Die Funktion heisst ankerWahl und NICHT anker: in auf() gibt es schon
   * eine Variable "anker" (der Anfrage-Knopf). Eine gleichnamige Funktion
   * wird dort von ihr ueberdeckt, der Aufruf wirft TypeError, das Skript
   * bricht ab -- und die Produktseite leitet nach vier Sekunden zur
   * Anfragestrecke weiter. Am 18.12. live passiert und zurueckgenommen.
   *
   * Frueher: direkt hinter die Vertrauenskarte, also VOR die Beschreibung --
   * damit er beim Knopf steht, der ihn geoeffnet hat.
   *
   * Seit dem 18.12. auf Hardwareseiten dahinter: Der Konfigurator fragt nach
   * CPU, Speicher und Platten, und was dabei moeglich ist, steht in der
   * Beschreibung. Erst lesen, dann konfigurieren. Weit weg vom Knopf ist er
   * trotzdem nicht -- beim Oeffnen scrollt auf() mit, und die Sprungleiste
   * oben fuehrt in einem Klick hin.
   *
   * Erkannt wird die Hardwareseite an der Sprungleiste: die setzt
   * softano_produktseite.js nur dort. Gibt es sie nicht (Softwareartikel,
   * Skript noch nicht geladen), bleibt es beim alten Anker.
   */
  function ankerWahl() {
    var besch = document.querySelector(".product-details__description");
    if (besch && besch.parentElement && document.querySelector(".sof-sprung")) {
      return besch;
    }
    var karte = document.querySelector(".sof-b-card");
    return (karte && karte.parentElement) ? karte : null;
  }

  function ordnen() {
    var wurzel = K._wurzel();
    if (!wurzel) return;
    var a = ankerWahl();
    if (!a) return;
    /* Schon an der richtigen Stelle? Dann nichts tun - ein unnoetiges
       Verschieben wuerde bei jedem Beobachtertakt das Formular neu
       aufbauen lassen und den Schreibfluss stoeren. */
    if (wurzel.previousElementSibling === a) { abstand(); return; }
    a.parentElement.insertBefore(wurzel, a.nextSibling);
    abstand();
  }

  function auf(scrollen) {
    B.stil();
    var wurzel = K._wurzel();
    if (!wurzel) {
      wurzel = B.el("div", "sof-kf");
      var anker = document.querySelector(".sof-anf");
      if (!anker) return;
      /* Denselben Anker nehmen wie ordnen(), sonst springt der Konfigurator
         beim ersten Beobachtertakt von der einen Stelle zur anderen. */
      var karte = ankerWahl();
      if (karte && karte.parentElement) {
        karte.parentElement.insertBefore(wurzel, karte.nextSibling);
        K._wurzel(wurzel);
        ordnen();
        abstand();
        zeichnen();
        if (scrollen !== false) {
          wurzel.scrollIntoView({ behavior: "smooth", block: "nearest" });
        }
        return;
      }
      var breiter = platz(anker);
      if (breiter) {
        /* Nicht ans Ende des breiten Containers - dort stuende der
           Konfigurator hinter der gesamten Produktbeschreibung, weit weg
           vom Knopf, der ihn geoeffnet hat. Stattdessen direkt hinter den
           Block, in dem der Knopf steckt: unter Bild und Kaufbereich,
           ueber die volle Breite, vor der Beschreibung. */
        var kind = anker;
        while (kind.parentElement && kind.parentElement !== breiter) {
          kind = kind.parentElement;
        }
        breiter.insertBefore(wurzel, kind.nextSibling);
      } else {
        anker.parentNode.insertBefore(wurzel, anker.nextSibling);
      }
      K._wurzel(wurzel);
    }
    ordnen();
    abstand();
    zeichnen();
    if (scrollen !== false) {
      wurzel.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }
  }

  function uebernehmen() {
    /* Solange der Commit der Datenablage nicht eingesetzt ist, bleibt der
       Knopf der alte Verweis. Ein Konfigurator, der seine Daten nicht laden
       kann, waere schlimmer als gar keiner. */
    if (K.BASIS.indexOf("@COMMIT/") !== -1) return false;

    var nr = K.artikelnummer();
    if (!nr || !/^5\d{4}$/.test(nr)) return false;
    /* 59xxx sind Bauteile (seit 19.12.2026): nichts zu konfigurieren, und
       ohne Eintrag in modellfelder.json braeche der Konfigurator mit
       "Modell nicht in den Daten" ab. Den Knopf uebernimmt dort
       softano_bauteil.js. */
    if (/^5[59]\d{3}$/.test(nr)) return false;   /* 55xxx Switches seit 19.12.2026 ebenso */
    var knopf = document.querySelector(".sof-anf__knopf");
    if (!knopf || knopf.getAttribute("data-sof-kf")) return !!knopf;
    knopf.setAttribute("data-sof-kf", "1");
    knopf.setAttribute("data-sof-href", knopf.getAttribute("href") || "");
    knopf.addEventListener("click", function (e) {
      e.preventDefault();
      starten(knopf, true);
    });
    return true;
  }

  /* Schritt 1 steht offen auf der Produktseite - der Besucher sieht sofort,
     dass er konfigurieren kann, statt es hinter einem Knopf zu vermuten.
     Nur einmal je Seitenaufbau, und ohne Sprung. Der Knopf bleibt: er
     springt dann zu dem, was schon offen steht. */
  var selbstGestartet = false;
  function anstossen() {
    var da = uebernehmen();
    ordnen();
    if (da && !selbstGestartet) {
      selbstGestartet = true;
      starten(document.querySelector(".sof-anf__knopf"), false);
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", anstossen);
  } else { anstossen(); }
  new MutationObserver(anstossen).observe(document.documentElement,
    { childList: true, subtree: true });
  window.addEventListener("hashchange", anstossen);
})();
