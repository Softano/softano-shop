/* Softano Lizenz-Zentrale: baut Lizenzzertifikat, Bereitstellungsbestaetigung und
   Loeschungszertifikat als PDF im Softano-CI, je Kundensprache, auf Wunsch mit AES-256.
   Laeuft unveraendert im Browser, in Node und bei Cloudflare.
   Regel (Stergios, 25.12.2026): Die Herkunft einer Pre-Owned-Lizenz ist intern.
   Hier kommt sie deshalb gar nicht als Eingabe vor. */
(function (wurzel, fabrik) {
  if (typeof module === 'object' && module.exports) module.exports = fabrik(); else wurzel.SofDok = fabrik();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  var MM = 72 / 25.4, B = 210, H = 297, R = 15, FUSS = 273.5;
  var F = { blau: '1E3A8A', tuerkis: '23B8A6', tief: '0F7D70', text: '5B6F6B', dunkel: '243734', hell: 'F2FBFA', linie: 'DCE8E6', leise: '8A9A97', weiss: 'FFFFFF', mint: '9FE8DE' };
  /* Firmendaten: die einzige Stelle dafuer. Eckige Klammern = Platzhalter bis zur Gruendung.
     Pflicht auf jedem Schriftstueck einer IKE (Gesetz 4072/2012, Art. 47): Name, Kapital, Garantieeinlagen, GEMI-Nummer, Sitz und Adresse, Website, ggf. Liquidation. */
  var FIRMA = { name: 'Softano Enterprise Solutions IKE',
    adresse: { de: ['Steliou Kazantzidi 47', '57001 Thermi, Griechenland'], en: ['Steliou Kazantzidi 47', '57001 Thermi, Greece'], el: ['Στέλιου Καζαντζίδη 47', '57001 Θέρμη'] },
    leitung: '[Name]', gemi: '[Nummer]', ust: '[EL…]', amt: '[Ort]', kapital: '[Betrag] €', garantie: '[Betrag] €', mail: 'support@softano.eu', web: 'softano.eu' };
  var FIRMAT = { de: { leitung: 'Geschäftsführer', gemi: 'GEMI-Nr.', ust: 'USt-IdNr.', amt: 'Finanzamt', kapital: 'Stammkapital', garantie: 'Garantieeinlagen' },
    en: { leitung: 'Managing director', gemi: 'GEMI no.', ust: 'VAT ID', amt: 'Tax office', kapital: 'Share capital', garantie: 'Guarantee contributions', 'ph': { '[Name]': '[name]', '[Nummer]': '[number]', '[Ort]': '[city]', '[Betrag] €': '€[amount]' } },
    el: { leitung: 'Διαχειριστής', gemi: 'Αρ. ΓΕΜΗ', ust: 'ΑΦΜ', amt: 'ΔΟΥ', kapital: 'Κεφάλαιο', garantie: 'Εγγυητικές εισφορές', 'ph': { '[Name]': '[όνομα]', '[Nummer]': '[αριθμός]', '[Ort]': '[πόλη]', '[Betrag] €': '[ποσό] €' } } };
  var KONTAKT = { de: ['0800 588 55 22', 'Mo–Fr 9:00–17:00 Uhr', 'kostenfrei aus dem deutschen Festnetz'],
    en: ['+30 2311 768203', 'Mon–Fri 10:00–18:00'], el: ['+30 2311 768203', 'Δευ–Παρ 10:00–18:00'] };
  var TEL = 'M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z';
  var SCHLOSS = 'M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z';
  /* Softano-Zeichen (S und Server) als Vektor, aus dem Logo vermessen: 88 x 78 Einheiten */
  var SOFTANO = { s: 'M0 0H88V25.2H78.7V9.6H9.7V34.1H88V78H0V52.5H9.7V68.3H78.7V43.8H0Z', led: 'M17 17H46.8V25.2H17ZM55 17H71V25.2H55ZM17 52.6H46.8V60.8H17ZM63 52.6H71V60.8H63Z' };
  var HAKEN = 'M6.2 12.6 L10.2 16.6 L17.8 8.6';

  var T = {
    de: {
      zt: 'Lizenzzertifikat', bt: 'Bereitstellungsbestätigung', lt: 'Löschungszertifikat', best: 'Bestellung', am: 'Ausgestellt am ',
      zein: 'Mit diesem Zertifikat bestätigen wir Ihnen die gelieferte Lizenz. Bitte bewahren Sie es zusammen mit der Rechnung auf.',
      zeinPo: 'Mit diesem Zertifikat bestätigen wir Ihnen die gelieferte Lizenz. Bitte bewahren Sie es zusammen mit der Rechnung und dem Löschungszertifikat auf.',
      bein: 'Mit diesem Schreiben bestätigen wir Ihnen, dass Ihre Lizenz bereitgestellt ist. Bitte bewahren Sie es zusammen mit der Rechnung auf.',
      lein: 'Dieses Zertifikat gehört zum Lizenzzertifikat {nr}. Es bestätigt, dass der Vorbesitzer die Software nicht mehr nutzt und das Nutzungsrecht auf Sie übergegangen ist.',
      kd: 'Lizenznehmer', li: 'Lizenz', p: 'Produkt', v: 'Ausführung', a: 'Lizenzart', c: 'Zustand', u: 'Umfang', m: 'Menge', lz: 'Laufzeit', nr: 'Artikelnummer', ak: 'Aktivierung', key: 'Product Key', ue: 'Übertragen am',
      lic: ['Lizenz', 'Lizenzen'], neu: 'Neu', po: 'Pre-Owned',
      art: { Volume: 'Volumenlizenz, dauerhaft', OEM: 'OEM-Lizenz, dauerhaft', Retail: 'Retail-Lizenz, dauerhaft', CSP: 'CSP-Lizenz, dauerhaft', Abo: 'Abonnement', Dauer: 'Dauerlizenz' },
      akt: { online: 'online mit Product Key', setup: 'Product Key im Setup', rds: 'über den RDS-Lizenzserver', ohne: 'nicht erforderlich', datei: 'mit der Aktivierungsdatei', csp: 'Microsoft 365 Admin Center', key: 'mit Lizenzschlüssel', portal: 'Herstellerportal' },
      umf: { Cores: ['Kern', 'Kerne'], Users: ['Benutzer', 'Benutzer'], Devices: ['Gerät', 'Geräte'] },
      k1: 'Ihr Product Key', kn: 'Ihre Product Keys', kl: 'Ihr Lizenzschlüssel', kln: 'Ihre Lizenzschlüssel', kh: 'Bitte geben Sie den Key nicht weiter. Diese PDF-Datei ist verschlüsselt, das Passwort haben Sie per SMS erhalten.', knh: 'Bitte geben Sie die Keys nicht weiter. Diese PDF-Datei ist verschlüsselt, das Passwort haben Sie per SMS erhalten.',
      kviele: 'Dieser Key gilt für alle {n} Lizenzen.',
      oh: 'Kein Product Key nötig', oht: 'Diese Lizenz wird nicht installiert und nicht aktiviert. Als Nachweis genügen dieses Zertifikat und die Rechnung. Tragen Sie die Zuordnung bitte in die Kurzanleitung ein.', ohtPo: 'Diese Lizenz wird nicht installiert und nicht aktiviert. Als Nachweis genügen dieses Zertifikat, das Löschungszertifikat und die Rechnung. Tragen Sie die Zuordnung bitte in die Kurzanleitung ein.',
      da: 'Ihre Aktivierungsdatei', dat: 'Die Datei **{f}** haben Sie mit derselben E-Mail erhalten. Bitte geben Sie sie nicht weiter.',
      cs: 'So finden Sie Ihre Lizenz', cst: 'Melden Sie sich als Administrator im Microsoft 365 Admin Center an und öffnen Sie **Abrechnung › Ihre Produkte**. Dort stehen Ihre Lizenz und, falls vorhanden, der Product Key.',
      ht: 'So finden Sie Ihre Lizenz', htt: 'Melden Sie sich mit Ihrem Kundenkonto im Portal des Herstellers an. Ihre Lizenz ist dort hinterlegt. Bei der Anmeldung helfen wir Ihnen gern.',
      ins: 'Installation', inst: 'Die einzelnen Schritte finden Sie in der Anleitung zu Ihrer Bestellung. Bei Fragen erreichen Sie uns auf Deutsch oder Englisch.',
      l1: 'Löschung beim Vorbesitzer', l1a: ['Der Vorbesitzer hat seine Kopien der Software vernichtet und nutzt die Lizenz nicht mehr.', 'Die schriftliche Vernichtungserklärung liegt uns vor.'], l1o: ['Der Vorbesitzer hat die Nutzung dieser Lizenz vollständig beendet.', 'Die schriftliche Erklärung dazu liegt uns vor.'],
      l2: 'Übertragung des Nutzungsrechts', l2a: ['Die schriftliche Erklärung zur Übertragung des Nutzungsrechts liegt uns vor.', 'Das dauerhafte Nutzungsrecht geht mit der Lieferung auf den oben genannten Lizenznehmer über.', 'Das hier bestätigte Nutzungsrecht haben wir nur an Sie übertragen und nutzen es nicht selbst.'],
      au: 'Falls der Hersteller Sie prüft', aut: 'Schreiben Sie uns an support@softano.eu und nennen Sie die Nummer dieses Zertifikats. Die Unterlagen sind bei uns archiviert, und wir unterstützen Sie bei der Antwort.',
      pl: 'Echtheit prüfen', pt: 'Scannen Sie den Code oder öffnen Sie **softano.eu/verify** und geben Sie die Nummer ein. Die Seite zeigt Produkt, Datum und Status, aber weder Ihren Namen noch Ihren Key.',
      fu: 'Elektronisch erstellt und ohne Unterschrift gültig. Dieses Dokument stammt von Softano, nicht vom Hersteller. Produktnamen sind Marken der jeweiligen Inhaber.', s: 'Seite', teil: '{i} von {n}', ers: 'Ersetzt', bisher: 'bisheriger Key', neuK: 'neuer Key', anl: 'Anlage: Product Keys', anlt: 'Die Keys {a} bis {b} von {n} zu diesem Zertifikat.', siehe: 'Alle {n} Keys stehen in der Anlage auf den folgenden Seiten.', endet: 'endet auf …-', mehr: ' Keys, siehe Lizenzzertifikat', bis: '{a} bis {b}', tz: function (d) { return z2(d.getDate()) + '.' + z2(d.getMonth() + 1) + '.' + d.getFullYear(); }
    },
    en: {
      zt: 'Licence certificate', bt: 'Provisioning confirmation', lt: 'Deletion certificate', best: 'Order', am: 'Issued on ',
      zein: 'This certificate confirms the licence we have supplied to you. Please keep it together with your invoice.',
      zeinPo: 'This certificate confirms the licence we have supplied to you. Please keep it together with your invoice and the deletion certificate.',
      bein: 'This document confirms that your licence has been provisioned. Please keep it together with your invoice.',
      lein: 'This certificate belongs to licence certificate {nr}. It confirms that the previous owner no longer uses the software and that the right of use has passed to you.',
      kd: 'Licensee', li: 'Licence', p: 'Product', v: 'Edition', a: 'Licence type', c: 'Condition', u: 'Scope', m: 'Quantity', lz: 'Term', nr: 'Item number', ak: 'Activation', key: 'Product key', ue: 'Transferred on',
      lic: ['licence', 'licences'], neu: 'New', po: 'Pre-owned',
      art: { Volume: 'Volume licence, perpetual', OEM: 'OEM licence, perpetual', Retail: 'Retail licence, perpetual', CSP: 'CSP licence, perpetual', Abo: 'Subscription', Dauer: 'Perpetual licence' },
      akt: { online: 'online with product key', setup: 'product key in Setup', rds: 'via the RDS licensing server', ohne: 'not required', datei: 'with the activation file', csp: 'Microsoft 365 admin center', key: 'with licence key', portal: 'manufacturer portal' },
      umf: { Cores: ['core', 'cores'], Users: ['user', 'users'], Devices: ['device', 'devices'] },
      k1: 'Your product key', kn: 'Your product keys', kl: 'Your licence key', kln: 'Your licence keys', kh: 'Please do not share this key. This PDF file is encrypted; you received the password by text message.', knh: 'Please do not share these keys. This PDF file is encrypted; you received the password by text message.',
      kviele: 'This key is valid for all {n} licences.',
      oh: 'No product key required', oht: 'This licence is neither installed nor activated. This certificate and the invoice serve as your proof of licence. Please record the assignment in the quick guide.', ohtPo: 'This licence is neither installed nor activated. This certificate, the deletion certificate and the invoice serve as your proof of licence. Please record the assignment in the quick guide.',
      da: 'Your activation file', dat: 'You received the file **{f}** with the same email. Please do not share it.',
      cs: 'Where to find your licence', cst: 'Sign in to the Microsoft 365 admin center as an administrator and open **Billing › Your products**. You will find your licence there and, where applicable, the product key.',
      ht: 'Where to find your licence', htt: 'Sign in to the manufacturer’s portal with your customer account. Your licence is stored there. We are happy to help you with the sign-in.',
      ins: 'Installation', inst: 'You will find the individual steps in the guide for your order. If you have any questions, we are happy to help in English or Greek.',
      l1: 'Deletion by the previous owner', l1a: ['The previous owner has destroyed their copies of the software and no longer uses the licence.', 'We hold the written declaration of destruction.'], l1o: ['The previous owner has completely ceased using this licence.', 'We hold the written declaration confirming this.'],
      l2: 'Transfer of the right of use', l2a: ['We hold the written declaration on the transfer of the right of use.', 'The perpetual right of use passes to the licensee named above upon delivery.', 'We have transferred the right of use confirmed here to you only and do not use it ourselves.'],
      au: 'If the manufacturer audits you', aut: 'Write to support@softano.eu and quote the number of this certificate. The documents are archived with us, and we will support you with your reply.',
      pl: 'Check authenticity', pt: 'Scan the code or open **softano.eu/verify** and enter the number. The page shows the product, date and status, but neither your name nor your key.',
      fu: 'Created electronically and valid without a signature. This document is issued by Softano, not by the manufacturer. Product names are trademarks of their respective owners.', s: 'Page', teil: '{i} of {n}', ers: 'Replaces', bisher: 'existing key', neuK: 'new key', anl: 'Annex: product keys', anlt: 'Keys {a} to {b} of {n} for this certificate.', siehe: 'All {n} keys are listed in the annex on the following pages.', endet: 'ending in …-', mehr: ' keys, see licence certificate', bis: '{a} to {b}', tz: function (d) { return d.getDate() + ' ' + 'January February March April May June July August September October November December'.split(' ')[d.getMonth()] + ' ' + d.getFullYear(); }
    },
    el: {
      zt: 'Πιστοποιητικό άδειας χρήσης', bt: 'Βεβαίωση διάθεσης άδειας χρήσης', lt: 'Πιστοποιητικό διαγραφής', best: 'Παραγγελία', am: 'Ημερομηνία έκδοσης: ',
      zein: 'Με το παρόν βεβαιώνουμε την άδεια χρήσης που σας παραδώσαμε. Παρακαλούμε να το φυλάξετε μαζί με το τιμολόγιο.',
      zeinPo: 'Με το παρόν βεβαιώνουμε την άδεια χρήσης που σας παραδώσαμε. Παρακαλούμε να το φυλάξετε μαζί με το τιμολόγιο και το πιστοποιητικό διαγραφής.',
      bein: 'Με το παρόν βεβαιώνουμε ότι η άδεια χρήσης σας είναι διαθέσιμη. Παρακαλούμε να το φυλάξετε μαζί με το τιμολόγιο.',
      lein: 'Το έγγραφο συνοδεύει το πιστοποιητικό άδειας χρήσης {nr}. Βεβαιώνει ότι ο προηγούμενος κάτοχος δεν χρησιμοποιεί πλέον το λογισμικό και ότι το δικαίωμα χρήσης έχει μεταβιβαστεί σε εσάς.',
      kd: 'Κάτοχος άδειας χρήσης', li: 'Άδεια χρήσης', p: 'Προϊόν', v: 'Έκδοση', a: 'Τύπος άδειας χρήσης', c: 'Κατάσταση', u: 'Κάλυψη', m: 'Ποσότητα', lz: 'Διάρκεια', nr: 'Κωδικός προϊόντος', ak: 'Ενεργοποίηση', key: 'Κλειδί προϊόντος', ue: 'Ημ. μεταβίβασης',
      lic: ['άδεια χρήσης', 'άδειες χρήσης'], neu: 'Νέα', po: 'Pre-Owned',
      art: { Volume: 'Volume, αόριστης διάρκειας', OEM: 'OEM, αόριστης διάρκειας', Retail: 'Retail, αόριστης διάρκειας', CSP: 'CSP, αόριστης διάρκειας', Abo: 'Συνδρομή', Dauer: 'Αόριστης διάρκειας' },
      akt: { online: 'online, με το κλειδί προϊόντος', setup: 'κατά την εγκατάσταση', rds: 'στον διακομιστή αδειών RDS', ohne: 'δεν απαιτείται', datei: 'με το αρχείο ενεργοποίησης', csp: 'Microsoft 365 Admin Center', key: 'με το κλειδί άδειας χρήσης', portal: 'πύλη του κατασκευαστή' },
      umf: { Cores: ['πυρήνας', 'πυρήνες'], Users: ['χρήστης', 'χρήστες'], Devices: ['συσκευή', 'συσκευές'] },
      k1: 'Κλειδί προϊόντος λογισμικού (Product Key)', kn: 'Κλειδιά προϊόντος λογισμικού (Product Keys)', kl: 'Κλειδί άδειας χρήσης', kln: 'Κλειδιά άδειας χρήσης', kh: 'Μην κοινοποιείτε το κλειδί σε τρίτους. Το αρχείο PDF είναι κρυπτογραφημένο. Ο κωδικός πρόσβασης σας έχει σταλεί με SMS.', knh: 'Μην κοινοποιείτε τα κλειδιά σε τρίτους. Το αρχείο PDF είναι κρυπτογραφημένο. Ο κωδικός πρόσβασης σας έχει σταλεί με SMS.',
      kviele: 'Το κλειδί ισχύει και για τις {n} άδειες χρήσης.',
      oh: 'Δεν απαιτείται κλειδί προϊόντος', oht: 'Η συγκεκριμένη άδεια χρήσης δεν χρειάζεται εγκατάσταση ούτε ενεργοποίηση. Ως αποδεικτικά ισχύουν το παρόν πιστοποιητικό και το τιμολόγιο. Παρακαλούμε να καταγράψετε την εκχώρηση στον σύντομο οδηγό.', ohtPo: 'Η συγκεκριμένη άδεια χρήσης δεν χρειάζεται εγκατάσταση ούτε ενεργοποίηση. Ως αποδεικτικά ισχύουν το παρόν πιστοποιητικό, το πιστοποιητικό διαγραφής και το τιμολόγιο. Παρακαλούμε να καταγράψετε την εκχώρηση στον σύντομο οδηγό.',
      da: 'Αρχείο ενεργοποίησης', dat: 'Το αρχείο **{f}** σας έχει σταλεί με το ίδιο e-mail. Μην το κοινοποιείτε σε τρίτους.',
      cs: 'Πού θα βρείτε την άδεια χρήσης', cst: 'Συνδεθείτε ως διαχειριστής στο Microsoft 365 Admin Center και μεταβείτε στην ενότητα **Χρέωση › Τα προϊόντα σας**. Εκεί θα βρείτε την άδεια χρήσης και, εφόσον υπάρχει, το κλειδί προϊόντος.',
      ht: 'Πού θα βρείτε την άδεια χρήσης', htt: 'Συνδεθείτε με τον λογαριασμό σας στην πύλη του κατασκευαστή. Η άδεια χρήσης είναι ήδη καταχωρισμένη εκεί. Αν χρειαστείτε βοήθεια με τη σύνδεση, είμαστε στη διάθεσή σας.',
      ins: 'Εγκατάσταση', inst: 'Τα βήματα περιγράφονται αναλυτικά στον οδηγό της παραγγελίας σας. Για απορίες είμαστε στη διάθεσή σας.',
      l1: 'Διαγραφή από τον προηγούμενο κάτοχο', l1a: ['Ο προηγούμενος κάτοχος έχει καταστρέψει τα αντίγραφα του λογισμικού που διέθετε και δεν χρησιμοποιεί πλέον την άδεια χρήσης.', 'Η έγγραφη δήλωση καταστροφής τηρείται στο αρχείο μας.'], l1o: ['Ο προηγούμενος κάτοχος έχει παύσει οριστικά να χρησιμοποιεί την άδεια χρήσης.', 'Η σχετική έγγραφη δήλωση τηρείται στο αρχείο μας.'],
      l2: 'Μεταβίβαση του δικαιώματος χρήσης', l2a: ['Η έγγραφη δήλωση μεταβίβασης του δικαιώματος χρήσης τηρείται στο αρχείο μας.', 'Με την παράδοση, το δικαίωμα χρήσης αόριστης διάρκειας μεταβιβάζεται στον κάτοχο που αναγράφεται παραπάνω.', 'Το δικαίωμα χρήσης που βεβαιώνεται εδώ έχει μεταβιβαστεί αποκλειστικά σε εσάς και δεν χρησιμοποιείται από τη Softano.'],
      au: 'Σε περίπτωση ελέγχου από τον κατασκευαστή', aut: 'Στείλτε μας e-mail στο support@softano.eu και αναφέρετε τον αριθμό του πιστοποιητικού. Τα έγγραφα τηρούνται στο αρχείο μας και θα σας βοηθήσουμε να απαντήσετε.',
      pl: 'Έλεγχος γνησιότητας', pt: 'Σαρώστε τον κωδικό QR ή μεταβείτε στη σελίδα **softano.eu/verify** και πληκτρολογήστε τον αριθμό. Θα δείτε το προϊόν, την ημερομηνία και την ισχύ του εγγράφου. Το όνομα και το κλειδί σας δεν εμφανίζονται.',
      fu: 'Εκδίδεται ηλεκτρονικά και ισχύει χωρίς υπογραφή. Το έγγραφο εκδίδεται από τη Softano και όχι από τον κατασκευαστή. Οι ονομασίες προϊόντων είναι εμπορικά σήματα των δικαιούχων τους.', s: 'Σελίδα', teil: '{i} από {n}', ers: 'Αντικαθιστά', bisher: 'υπάρχον κλειδί', neuK: 'νέο κλειδί', anl: 'Παράρτημα: κλειδιά προϊόντος', anlt: 'Κλειδιά {a} έως {b} από {n} για το παρόν πιστοποιητικό.', siehe: 'Και τα {n} κλειδιά αναγράφονται στο παράρτημα, στις επόμενες σελίδες.', endet: 'τελευταίοι χαρακτήρες: ', mehr: ' κλειδιά, βλ. πιστοποιητικό άδειας', bis: '{a} έως {b}', tz: function (d) { return z2(d.getDate()) + '.' + z2(d.getMonth() + 1) + '.' + d.getFullYear(); }
    }
  };
  function z2(n) { return ('0' + n).slice(-2); }
  function fuell(s, o) { return s.replace(/\{(\w+)\}/g, function (g, k) { return k in o ? o[k] : g; }); }
  function gross(s) { return s.normalize('NFD').replace(/([α-ωΑ-Ω])\u0301/g, '$1').normalize('NFC').toUpperCase(); }

  /* w = Werkzeuge: PDFLib, fontkit, qrcode, trenne(sprache, text) und
     dateien {regular, semibold, bold, logoHell, logoDunkel, kopf} als Uint8Array */
  async function start(w) {
    var L = w.PDFLib, pdf = await L.PDFDocument.create(); pdf.registerFontkit(w.fontkit);
    var o = { L: L, pdf: pdf, w: w };
    o.f = { r: await pdf.embedFont(w.dateien.regular, { subset: true }), s: await pdf.embedFont(w.dateien.semibold, { subset: true }), b: await pdf.embedFont(w.dateien.bold, { subset: true }), m: await pdf.embedFont(L.StandardFonts.CourierBold) };
    o.hell = await pdf.embedPng(w.dateien.logoHell); o.dunkel = await pdf.embedPng(w.dateien.logoDunkel); o.kopf = await pdf.embedJpg(w.dateien.kopf);
    return o;
  }
  function farbe(L, h) { return L.rgb(parseInt(h.slice(0, 2), 16) / 255, parseInt(h.slice(2, 4), 16) / 255, parseInt(h.slice(4), 16) / 255); }

  function Blatt(o, sprache) { this.o = o; this.l = sprache; this.s = o.pdf.addPage([B * MM, H * MM]); this.y = 0; }
  Blatt.prototype = {
    c: function (h) { return farbe(this.o.L, h); },
    txt: function (t, x, y, g, f, c, op) { this.s.drawText(t, { x: x * MM, y: (H - y) * MM, size: g, font: this.o.f[f], color: this.c(c), opacity: op === undefined ? 1 : op }); },
    br: function (t, g, f) { return this.o.f[f].widthOfTextAtSize(t, g) / MM; },
    gesperrt: function (t, x, y, g, c, ab) { t = gross(t); for (var i = 0; i < t.length; i++) { this.txt(t[i], x, y, g, 's', c); x += this.br(t[i], g, 's') + ab; } return x; },
    kasten: function (x, y, b, h, c, rand, rr) {
      var k = { color: this.c(c) }; if (rand) { k.borderColor = this.c(rand); k.borderWidth = 1.1; } if (rr) {
        var q = function (n) { return (n * MM).toFixed(2); }, p = 'M' + q(rr) + ' 0H' + q(b - rr) + 'Q' + q(b) + ' 0 ' + q(b) + ' ' + q(rr) + 'V' + q(h - rr) + 'Q' + q(b) + ' ' + q(h) + ' ' + q(b - rr) + ' ' + q(h) + 'H' + q(rr) + 'Q0 ' + q(h) + ' 0 ' + q(h - rr) + 'V' + q(rr) + 'Q0 0 ' + q(rr) + ' 0Z';
        k.x = x * MM; k.y = (H - y) * MM; this.s.drawSvgPath(p, k);
      } else { k.x = x * MM; k.y = (H - y - h) * MM; k.width = b * MM; k.height = h * MM; this.s.drawRectangle(k); }
    },
    zeichen: function (pfad, x, y, mm, c) { this.s.drawSvgPath(pfad, { x: x * MM, y: (H - y) * MM, scale: mm * MM / 24, color: this.c(c) }); },
    linie: function (x1, x2, y, c, d) { this.s.drawLine({ start: { x: x1 * MM, y: (H - y) * MM }, end: { x: x2 * MM, y: (H - y) * MM }, thickness: d, color: this.c(c) }); },
    /* Absatz im Blocksatz mit Silbentrennung; **fett** erlaubt. nur=true misst nur. */
    absatz: function (t, x, y, b, g, c, opt) {
      opt = opt || {}; var ich = this, zh = (opt.zh || 1.5) * g / MM, fett = false, w = [];
      t.split(/(\*\*)/).forEach(function (st) { if (st === '**') { fett = !fett; return; } st.split(/(\s+)/).forEach(function (x) { if (!x) return; if (/^\s+$/.test(x)) w.push(null); else if (w.length && w[w.length - 1]) w[w.length - 1].push([x, fett]); else w.push([[x, fett]]); }); });
      w = w.filter(Boolean);
      var bw = function (tl) { return tl.reduce(function (s, q) { return s + ich.br(q[0], g, q[1] ? 's' : opt.f || 'r'); }, 0); }, lz = this.br(' ', g, 'r'), zeilen = [], z = [], zb = 0;
      while (w.length) {
        var n = w[0], nb = bw(n);
        if (zb + (z.length ? lz : 0) + nb <= b) { z.push(n); zb += (z.length > 1 ? lz : 0) + nb; w.shift(); continue; }
        var geteilt = false;
        if (w.length > 1 && n.length === 1 && !opt.links && !/[@\/\d]/.test(n[0][0])) {
          var si = this.o.w.trenne(this.l, n[0][0]).split('\u00AD');
          for (var k = si.length - 1; k > 0; k--) {
            var a = si.slice(0, k).join(''), r = si.slice(k).join('');
            if (a.replace(/[^\p{L}]/gu, '').length < 3 || r.replace(/[^\p{L}]/gu, '').length < 3) continue;
            var tl = [[/-$/.test(a) ? a : a + '-', n[0][1]]];
            if (zb + (z.length ? lz : 0) + bw(tl) <= b) { z.push(tl); w[0] = [[r, n[0][1]]]; geteilt = true; break; }
          }
        }
        if (!geteilt && !z.length) { z.push(n); w.shift(); }
        zeilen.push(z); z = []; zb = 0;
      }
      if (z.length) zeilen.push(z);
      if (!opt.nur) zeilen.forEach(function (ze, i) {
        var letzte = i === zeilen.length - 1, su = ze.reduce(function (s, q) { return s + bw(q); }, 0), ab = letzte || opt.links || opt.mitte || ze.length < 2 ? lz : (b - su) / (ze.length - 1), px = x;
        if (opt.mitte) px = x + (b - su - lz * (ze.length - 1)) / 2;
        ze.forEach(function (q) { q.forEach(function (tl) { ich.txt(tl[0], px, y + i * zh + g * 1.12 / MM, g, tl[1] ? 's' : opt.f || 'r', c); px += ich.br(tl[0], g, tl[1] ? 's' : opt.f || 'r'); }); px += ab; });
      });
      return zeilen.length * zh;
    },
    /* Drei Gestaltungen: A Linie mit Nummernschild, B Urkunde (mittig), C feine Linien, D Ring mit Softano-Zeichen (gewaehlt am 25.12.), E nur Schrift */
    kopf: function (art, titel, nr, bestell, datum, stil, produkt) {
      var t = T[this.l], h = stil === 'B' ? 47 : /[CDE]/.test(stil) ? 43 : 39, hl = this.o.hell, a = t.best + ' ' + bestell, d = t.am + datum;
      this.s.drawImage(this.o.kopf, { x: 0, y: (H - h) * MM, width: B * MM, height: h * MM });
      this.s.drawImage(hl, { x: R * MM, y: (H - 7.5 - 8.4) * MM, height: 8.4 * MM, width: 8.4 * MM * hl.width / hl.height });
      this.txt(a, B - R - this.br(a, 11, 's'), 11.2, 11, 's', F.weiss); this.txt(d, B - R - this.br(d, 8, 'r'), 16, 8, 'r', F.weiss, .8);
      this.y = h + 7; this.frei = 0; var x, bb, g;
      if (stil === 'B') {
        g = 25; while (this.br(titel, g, 'b') > 150) g -= .5;
        bb = gross(art).split('').reduce(function (s, q) { return s + this.br(q, 7.6, 's') + .42; }.bind(this), 0); x = B / 2 - bb / 2;
        this.gesperrt(art, x, 24.4, 7.6, F.mint, .42); this.linie(x - 25, x - 5, 23.5, F.tuerkis, .9); this.linie(x + bb + 4.6, x + bb + 24.6, 23.5, F.tuerkis, .9);
        this.txt(titel, B / 2 - this.br(titel, g, 'b') / 2, 35, g, 'b', F.weiss); this.txt(nr, B / 2 - this.br(nr, 9.5, 's') / 2, 41.4, 9.5, 's', F.weiss, .85);
        this.linie(0, B, h, F.tuerkis, 2);
      } else if (stil === 'C' || stil === 'D' || stil === 'E') {
        g = stil === 'E' ? 27 : 24; while (this.br(titel, g, 'b') > 142) g -= .5;
        if (stil === 'C') this.guilloche(h);
        this.gesperrt(stil === 'E' ? art : art + ' · ' + nr, R, 23.6, 7.6, F.mint, .32); this.txt(titel, R, stil === 'E' ? 33.4 : 33, g, 'b', F.weiss); if (produkt) this.txt(produkt, R, 39, 10.5, 'r', F.weiss, .9);
        this.linie(0, B, h, F.tuerkis, stil === 'D' ? 1.2 : 2);
        if (stil === 'D') { this.ring(B - R - 9.5, h); this.frei = 26; }
        if (stil === 'E') this.txt(nr, B - R - this.br(nr, 11, 's'), 39, 11, 's', F.weiss);
      } else {
        this.gesperrt(art, R, 24, 7.6, F.mint, .32); this.txt(titel, R, 32.4, 21, 'b', F.weiss); x = R + this.br(titel, 21, 'b') + 4; bb = this.br(nr, 8, 's') + 7;
        this.s.drawSvgPath('M8 0H' + (bb * MM - 8).toFixed(1) + 'a8 8 0 0 1 0 16H8a8 8 0 0 1 0-16Z', { x: x * MM, y: (H - 27.2) * MM, borderColor: this.c(F.weiss), borderWidth: .8, borderOpacity: .6, color: this.c(F.weiss), opacity: .1 });
        this.txt(nr, x + 3.5, 31, 8, 's', F.weiss);
      }
    },
    /* Feine, fliessende Linien wie auf Wertpapieren; nach links ausgeblendet, bleiben im Kopfband */
    guilloche: function (h) {
      var x0 = 104, n = 34, st = 9, yc = h / 2 + .6;
      for (var k = 0; k < n; k++) for (var t = 0; t < st; t++) {
        var p = '', a = x0 + (B - x0) * t / st, b = x0 + (B - x0) * (t + 1) / st, x, u, y;
        for (var q = 0; q <= 10; q++) { x = a + (b - a) * q / 10; u = (x - x0) / (B - x0); y = yc + (3.5 + k * .47) * Math.sin(u * 5.1 + 2.5 + k * .034) + (k - n / 2) * .1 * Math.cos(u * 3.1); p += (q ? 'L' : 'M') + (x * MM).toFixed(2) + ' ' + (y * MM).toFixed(2); }
        this.s.drawSvgPath(p, { x: 0, y: H * MM, borderColor: this.c(F.mint), borderWidth: .38, borderOpacity: .04 + .3 * Math.pow((t + .5) / st, 1.3) });
      }
    },
    ring: function (x, y) {
      var c = { x: x * MM, y: (H - y) * MM }; this.s.drawCircle(Object.assign({ size: 9.5 * MM, color: this.c(F.weiss) }, c));
      this.s.drawCircle(Object.assign({ size: 8.6 * MM, borderColor: this.c(F.tuerkis), borderWidth: .9 }, c)); var g = 9.6 / 88, o = { x: (x - 4.8) * MM, y: (H - y + 39 * g) * MM, scale: g * MM }; this.s.drawSvgPath(SOFTANO.s, Object.assign({ color: this.c(F.tuerkis) }, o)); this.s.drawSvgPath(SOFTANO.led, Object.assign({ color: this.c(F.blau) }, o));
    },
    fuss: function (i, n) {
      var ich = this, y = FUSS, k = KONTAKT[this.l], t = T[this.l], w = FIRMAT[this.l], d = this.o.dunkel, zh = 3.15, x = [47, 101, 149], g = 6.8;
      this.linie(R, B - R, y, F.tuerkis, 1); this.s.drawImage(d, { x: R * MM, y: (H - y - 8.1) * MM, height: 5 * MM, width: 5 * MM * d.width / d.height });
      this.txt(t.s + ' ' + i + ' / ' + n, R, y + 5.2 + 3 * zh, g, 'r', F.leise);
      var zeile = function (sp, nr, text, schnitt, farbe, dx) { ich.txt(text, x[sp] + (dx || 0), y + 5.2 + nr * zh, g, schnitt || 'r', farbe || F.text); }, paar = function (sp, nr, f) { var a = w[f] + ': ', v = FIRMA[f]; v = w.ph && w.ph[v] || v; zeile(sp, nr, a); if (sp === 0 && ich.br(a, g, 'r') + ich.br(v, g, 's') > 52) zeile(sp, nr + 1, v, 's', F.dunkel); else zeile(sp, nr, v, 's', F.dunkel, ich.br(a, g, 'r')); }; // zwei Namen: eigene Zeile
      zeile(0, 0, FIRMA.name, 'b', F.blau); FIRMA.adresse[this.l].forEach(function (a, q) { zeile(0, q + 1, a); }); paar(0, 3, 'leitung');
      ['gemi', 'ust', 'amt', 'kapital', 'garantie'].forEach(function (f, q) { paar(1, q, f); });
      this.zeichen(TEL, x[2], y + 2.9, 2.7, F.tief); zeile(2, 0, k[0], 'b', F.blau, 3.4); zeile(2, 1, k[1]); if (k[2]) zeile(2, 2, k[2]);
      zeile(2, k[2] ? 3 : 2, FIRMA.mail, 's', F.tief); zeile(2, k[2] ? 4 : 3, FIRMA.web, 's', F.tief);
    },
    etikett: function (t, x, y) { this.gesperrt(t, x, y + 2.4, 7.4, F.tief, .28); return 5; },
    kunde: function (k, y) {
      var t = T[this.l], x = R, b = 74, z = [k.ansprech, k.strasse, [k.plz, k.ort].filter(Boolean).join(' '), k.land].filter(Boolean), y0 = y; y += this.etikett(t.kd, x, y);
      var fn = this.absatz(k.firma || k.ansprech, x + 5, 0, b - 9, 11, F.blau, { f: 'b', links: 1, nur: 1, zh: 1.35 }); if (!k.firma) z.shift();
      var h = 8 + fn + z.length * 4.9; this.kasten(x, y, b, h, F.hell); this.kasten(x, y, .9, h, F.tuerkis);
      var py = y + 3.6 + this.absatz(k.firma || k.ansprech, x + 5, y + 3.6, b - 9, 11, F.blau, { f: 'b', links: 1, zh: 1.35 });
      var ich = this; z.forEach(function (q) { ich.txt(q, x + 5, py + 3.9, 9.4, 'r', F.dunkel); py += 4.9; });
      y += h + 4.5; return y - y0;
    },
    tabelle: function (zeilen, x, y, b, sp) {
      var ich = this, y0 = y; y += this.etikett(T[this.l].li, x, y) - .8;
      zeilen.forEach(function (z, i) {
        var h = Math.max(ich.absatz(z[1], x + sp, 0, b - sp, 9.4, F.dunkel, { f: 's', links: 1, nur: 1 }), ich.absatz(z[0], x, 0, sp - 2, 9.4, F.text, { links: 1, nur: 1 }));
        ich.absatz(z[0], x, y + 1.5, sp - 2, 9.4, F.text, { links: 1 }); ich.absatz(z[1], x + sp, y + 1.5, b - sp, 9.4, F.dunkel, { f: 's', links: 1 });
        y += h + 3.1; if (i < zeilen.length - 1) ich.linie(x, x + b, y, F.linie, .7);
      });
      return y - y0 + 1.5;
    },
    liste: function (titel, punkte, y) {
      var ich = this, y0 = y; this.txt(titel, R, y + 4, 12, 'b', F.blau); y += 7.4;
      punkte.forEach(function (p) {
        ich.s.drawCircle({ x: (R + 1.8) * MM, y: (H - y - 2.5) * MM, size: 1.75 * MM, color: ich.c(F.tuerkis) });
        ich.s.drawSvgPath(HAKEN, { x: (R - .15) * MM, y: (H - y - .5) * MM, scale: 3.9 * MM / 24, borderColor: ich.c(F.weiss), borderWidth: 2.6 });
        y += ich.absatz(p, R + 6.5, y, B - 2 * R - 6.5, 9.6, F.dunkel) + 1.7;
      });
      return y - y0 + 2.5;
    },
    kasten2: function (titel, text, y) {
      var b = B - 2 * R, h = 12.5 + this.absatz(text, 0, 0, b - 10.5, 9.4, F.text, { nur: 1 }); this.kasten(R, y, b, h, F.hell); this.kasten(R, y, .9, h, F.tuerkis);
      this.txt(titel, R + 5.5, y + 7.2, 12, 'b', F.blau); this.absatz(text, R + 5.5, y + 9.4, b - 10.5, 9.4, F.text); return h + 5.5;
    },
    pruef: function (nr, y) {
      var t = T[this.l], q = this.o.w.qrcode(0, 'M'), i, j; q.addData('https://softano.eu/verify?n=' + nr); q.make(); var n = q.getModuleCount(), g = 26 / n, p = '';
      this.linie(R, B - R, y, F.linie, .7); y += 4.8;
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) if (q.isDark(i, j)) p += 'M' + (j * g * MM).toFixed(3) + ' ' + (i * g * MM).toFixed(3) + 'h' + (g * MM + .02).toFixed(3) + 'v' + (g * MM + .02).toFixed(3) + 'h-' + (g * MM + .02).toFixed(3) + 'z';
      this.s.drawSvgPath(p, { x: R * MM, y: (H - y) * MM, color: this.c(F.blau) });
      var x = R + 32; this.etikett(t.pl, x, y + 1.2); this.txt(nr, x, y + 9.8, 10.5, 'b', F.blau); this.absatz(t.pt, x, y + 12, B - R - x, 8.8, F.text); return 26 + 4.8 + 4;
    },
    aussteller: function (y) { return this.absatz(T[this.l].fu, R, y, B - 2 * R, 7.6, F.text, { zh: 1.45 }); },
    muster: function () { this.s.drawText('PROBE', { x: 38 * MM, y: 88 * MM, size: 118, font: this.o.f.b, color: this.c(F.blau), opacity: .045, rotate: this.o.L.degrees(28) }); }
  };

  function umfang(l, u) { var m = /^(\d+)\s*(Core|User|Device)s?$/i.exec(u || ''); if (!m) return u || ''; var w = T[l].umf[m[2][0].toUpperCase() + m[2].slice(1).toLowerCase() + 's']; return m[1] + ' ' + w[+m[1] === 1 ? 0 : 1]; }
  function menge(l, n) { return n + ' ' + T[l].lic[n === 1 ? 0 : 1]; }
  function datum(l, d) { return T[l].tz(d); }
  function schluss(k) { return k.replace(/[^\p{L}\d]/gu, '').slice(-5); }

  async function fertig(o, blaetter, d, titel) {
    blaetter.forEach(function (b, i) { b.fuss(i + 1, blaetter.length); if (d.probe) b.muster(); });
    o.pdf.setTitle(titel); o.pdf.setAuthor('Softano.eu'); o.pdf.setCreator('Softano.eu'); o.pdf.setProducer('Softano.eu'); o.pdf.setLanguage(d.sprache);
    if (d.passwort) o.pdf.encrypt({ userPassword: d.passwort, ownerPassword: d.passwort + '-' + Math.random().toString(36).slice(2), permissions: { printing: 'highResolution', copying: true, modifying: false } });
    return o.pdf.save({ useObjectStreams: !d.passwort });
  }

  /* d: sprache, bestellnr, bestelldatum, datum, nummer, kunde, probe, passwort,
        artikel {sku, produkt, ausf, kanal, zustand, umfang, akt, fall}, menge, keys[], datei, von, bis */
  async function zertifikat(d, w) {
    try { return await zertifikatBau(d, w); } catch (f) { if (!/zu lang/.test(f.message) || (d.keys || []).length < 6) throw f; return zertifikatBau(d, w, true); } // viele Keys: Anlage statt gedraengter Seite
  }
  /* d.teile = [{nr, nrl}, …]: je Lizenz ein eigenes Zertifikat, alle in einer Datei mit einem Passwort */
  /* d.gruppen = [{k, m, neu}]: mehrere Keys, jeder fuer m Lizenzen. neu true/false nach einem Key-Ersatz, sonst ohne Zusatz. d.keys = dieselben Keys. */
  function gruppenText(l, g) { return menge(l, g.m) + (g.neu === undefined ? '' : ' · ' + (g.neu ? T[l].neuK : T[l].bisher)); }
  function einzeln(d, i) {
    if (d.teile && d.gruppen) { var je = []; d.gruppen.forEach(function (g) { for (var q = 0; q < g.m; q++) je.push(g.k); }); return Object.assign({}, einzeln(Object.assign({}, d, { gruppen: null, keys: [je[i]] }), i), { keys: [je[i]] }); }
    return !d.teile ? d : Object.assign({}, d, { nummer: d.teile[i].nr, nummerL: d.teile[i].nrl, menge: 1, teil: [i + 1, d.teile.length], keys: (d.keys || []).length === d.teile.length ? [d.keys[i]] : d.keys });
  }
  function mengeTeil(l, d) { return menge(l, d.menge) + (d.teil ? ' (' + fuell(T[l].teil, { i: d.teil[0], n: d.teil[1] }) + ')' : ''); }
  async function zertifikatBau(d, w, anlage) {
    var o = await start(w), alle = [], e; for (var i = 0; i < (d.teile || [0]).length; i++) { e = zertSeite(o, einzeln(d, i), anlage); alle = alle.concat(e.blaetter); }
    return fertig(o, alle, d, e.titel + ' ' + d.nummer);
  }
  function zertSeite(o, d, anlage) {
    var l = d.sprache, t = T[l], a = d.artikel, po = a.zustand === 'po', bereit = a.fall === 'E' || a.fall === 'G', titel = bereit ? t.bt : t.zt;
    var b = new Blatt(o, l), blaetter = [b], art = [po ? t.po : t.neu, t.art[a.kanal].split(',')[0]].join(' · ');
    b.kopf(art, titel, d.nummer, d.bestellnr, datum(l, d.datum), d.stil, a.produkt); var y = b.y;
    y += b.absatz(bereit ? t.bein : po ? t.zeinPo : t.zein, R, y, B - 2 * R - b.frei, 9.6, F.text) + 5;
    var z = [[t.p, a.produkt]]; if (a.ausf) z.push([t.v, a.ausf]); z.push([t.a, t.art[a.kanal]], [t.c, po ? t.po : t.neu]);
    if (a.umfang) z.push([t.u, umfang(l, a.umfang)]); z.push([t.m, mengeTeil(l, d)]);
    if (d.von && d.bis) z.push([t.lz, fuell(t.bis, { a: datum(l, d.von), b: datum(l, d.bis) })]);
    z.push([t.nr, a.sku], [t.ak, t.akt[a.akt]]); if (d.ersetzt) z.push([t.ers, d.ersetzt]);
    var hl = b.kunde(d.kunde, y); b.etikett(t.best, R, y + hl); b.txt(d.bestellnr, R, y + hl + 8.6, 9.6, 'b', F.dunkel); b.txt(' · ' + datum(l, d.bestelldatum), R + b.br(d.bestellnr, 9.6, 'b'), y + hl + 8.6, 9.6, 'r', F.dunkel);
    y += Math.max(hl + 11, b.tabelle(z, 95, y, B - R - 95, 36)) + 4;
    var keys = d.keys || [], n = keys.length, br = B - 2 * R, gp = d.gruppen;
    if (n) {
      var lang = Math.max.apply(0, keys.map(function (k) { return k.length; })), spalten = n > 5 && !gp ? 2 : 1, auf = !!anlage || n > (gp ? 8 : 20) || (n > 5 && lang > 34) , gr = n === 1 ? 19 : n <= 5 ? 13 : 10.5;
      while (gr > 6.5 && b.br('M'.repeat(lang), gr, 'm') > (br - (gp ? 70 : 10)) / spalten) gr -= .5; if (gp && n > 5) gr = Math.min(gr, 11);
      var zh = n === 1 ? 11 : gp ? (n > 5 ? 7.2 : 9) : gr * 1.55 / MM, zl = auf ? 1 : Math.ceil(n / spalten), hh = b.absatz(n > 1 ? t.knh : t.kh, 0, 0, br - 12, 8.4, F.text, { nur: 1 }), h = 9 + zl * zh + 3.6 + hh + (n === 1 && d.menge > 1 ? 4.5 : 0);
      b.kasten(R, y, br, h, F.hell, F.tuerkis, 3); var kt = a.akt === 'key' ? (n > 1 ? t.kln : t.kl) : (n > 1 ? t.kn : t.k1), kb = gross(kt).split('').reduce(function (s, q) { return s + b.br(q, 7.4, 's') + .28; }, 0);
      b.zeichen(SCHLOSS, B / 2 - kb / 2 - 3.6, y + 3.6, 3, F.tief); b.gesperrt(kt, B / 2 - kb / 2, y + 6.4, 7.4, F.tief, .28);
      if (auf) b.absatz(fuell(t.siehe, { n: n }), R + 6, y + 9, br - 12, 10, F.blau, { mitte: 1, f: 's' });
      else if (gp) gp.forEach(function (g, i) { var yy = y + 9 + i * zh, tx = gruppenText(l, g); if (i) b.linie(R + 8, B - R - 8, yy, F.linie, .7); b.txt(tx, R + 8, yy + zh / 2 + 1.2, 9.4, 's', F.dunkel); b.txt(g.k, B - R - 8 - b.br(g.k, gr, 'm'), yy + zh / 2 + gr * .11, gr, 'm', F.blau); });
      else keys.forEach(function (k, i) { var sb = br / spalten, sx = R + sb * (i % spalten) + (sb - b.br(k, gr, 'm')) / 2, sy = y + 9 + Math.floor(i / spalten) * zh + (n === 1 ? 6.6 : gr * 1.1 / MM); b.txt(k, sx, sy, gr, 'm', F.blau); });
      var hy = y + 9 + zl * zh; if (n === 1 && d.menge > 1) { b.absatz(fuell(t.kviele, { n: d.menge }), R + 6, hy, br - 12, 9, F.dunkel, { mitte: 1, f: 's' }); hy += 4.5; }
      b.absatz(n > 1 ? t.knh : t.kh, R + 6, hy + .6, br - 12, 8.4, F.text, { mitte: 1 }); y += h + 5.5;
      if (auf) { var je = lang > 34 || gp ? 40 : 86, sp = lang > 34 || gp ? 1 : 2; for (var s0 = 0; s0 < n; s0 += je) { var p = new Blatt(o, l), e = Math.min(n, s0 + je); p.kopf(titel, t.anl, d.nummer, d.bestellnr, datum(l, d.datum), 'A'); p.absatz(fuell(t.anlt, { a: s0 + 1, b: e, n: n }), R, p.y, br, 9.6, F.text); for (var i = s0; i < e; i++) { var q = i - s0, rei = Math.ceil(je / sp), px = R + Math.floor(q / rei) * br / 2, py = p.y + 12 + (q % rei) * 4.85; p.txt(gp ? gruppenText(l, gp[i]) : String(i + 1), px, py, 7.5, 'r', gp ? F.text : F.leise); var kg = 10, ein = gp ? 62 : 8; while (kg > 6 && p.br(keys[i], kg, 'm') > br / sp - ein - 4) kg -= .5; p.txt(keys[i], px + ein, py, kg, 'm', F.blau); } blaetter.push(p); } }
    } else if (d.datei) y += b.kasten2(t.da, fuell(t.dat, { f: d.datei }), y);
    else if (a.fall === 'E') y += b.kasten2(t.cs, t.cst, y);
    else if (a.fall === 'G') y += b.kasten2(t.ht, t.htt, y);
    else y += b.kasten2(t.oh, po ? t.ohtPo : t.oht, y);
    if (n || d.datei) { y += b.etikett(t.ins, R, y); y += b.absatz(t.inst, R, y, br, 9.4, F.text) + 5; } else y += 1;
    y += b.pruef(d.nummer, y); y += b.aussteller(y); if (y > FUSS - 1.5) throw new Error('Zertifikat zu lang: ' + y.toFixed(1));
    return { blaetter: blaetter, titel: titel };
  }

  /* zusaetzlich d.nummerL = Nummer des Loeschungszertifikats. Es traegt nie den vollen Key. */
  async function loeschung(d, w) {
    if (d.artikel.zustand !== 'po') throw new Error('Löschungszertifikat nur für Pre-Owned');
    var o = await start(w), alle = []; for (var i = 0; i < (d.teile || [0]).length; i++) alle.push(loeschSeite(o, einzeln(d, i)));
    return fertig(o, alle, Object.assign({}, d, { passwort: '' }), T[d.sprache].lt + ' ' + d.nummerL);
  }
  function loeschSeite(o, d) {
    var l = d.sprache, t = T[l], a = d.artikel, b = new Blatt(o, l), keys = d.keys || [], ohne = !keys.length && !d.datei;
    b.kopf([t.po, t.art[a.kanal].split(',')[0]].join(' · '), t.lt, d.nummerL, d.bestellnr, datum(l, d.datum), d.stil, a.produkt); var y = b.y;
    y += b.absatz(fuell(t.lein, { nr: d.nummer }), R, y, B - 2 * R - b.frei, 9.6, F.text) + 5;
    var z = [[t.p, a.produkt + (a.ausf ? ', ' + a.ausf : '')], [t.m, mengeTeil(l, d)]];
    if (keys.length) z.push([t.key, keys.length <= 3 ? t.endet + (d.gruppen ? d.gruppen.map(function (g) { return schluss(g.k) + ' (' + g.m + '×)'; }) : keys.map(schluss)).join(', ') : keys.length + t.mehr]);
    z.push([t.nr, a.sku], [t.ue, datum(l, d.datum)]);
    var hl = b.kunde(d.kunde, y); y += Math.max(hl, b.tabelle(z, 95, y, B - R - 95, 36)) + 4;
    y += b.liste(t.l1, ohne ? t.l1o : t.l1a, y); y += b.liste(t.l2, t.l2a, y) + 1; y += b.kasten2(t.au, t.aut, y);
    y += b.pruef(d.nummerL, y); y += b.aussteller(y); if (y > FUSS - 1.5) throw new Error('Löschungszertifikat zu lang: ' + y.toFixed(1));
    return b;
  }

  function zufall(n, zeichen) { var a = new Uint32Array(n), s = ''; (globalThis.crypto).getRandomValues(a); for (var i = 0; i < n; i++) s += zeichen[a[i] % zeichen.length]; return s; }
  function neueNummer() { var z = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', s = zufall(4, z) + '-' + zufall(4, z); return { z: 'SOF-' + s, l: 'LOE-' + zufall(4, z) + '-' + zufall(4, z) }; }
  function neuesPasswort() { return zufall(10, 'abcdefghjkmnpqrstuvwxyz23456789'); }
  return { zertifikat: zertifikat, loeschung: loeschung, neueNummer: neueNummer, neuesPasswort: neuesPasswort, texte: T, schluss: schluss, datum: datum };
});
