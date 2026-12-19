# -*- coding: utf-8 -*-
"""Switches (55xxx): Ersetzungen aus werkzeug/bauteile/gemein.py uebernehmen und
   die Bauteil-Zieltexte (Karte, 6 Monate, Zielserver, NVIDIA) auf Switches umstellen.
   Garantie 12 Monate, Ersatzgeraet per Versand (Entscheidung Stergios 19.12.2026)."""
import copy, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bauteile')
import gemein as GB

JUNIPER_ADR = 'Juniper Networks International B.V. · Boeingavenue 240 · 1119 PZ Schiphol-Rijk · Niederlande · +31 20 712 5700'
ADR = {
 'juniper': JUNIPER_ADR,
 'cisco': 'Cisco Systems International B.V. · Haarlerbergpark, Haarlerbergweg 13-19 · 1101 CH Amsterdam · Niederlande · +31 20 357 1000',
 'dell': 'Dell GmbH · Main Airport Center · Unterschweinstiege 10 · 60549 Frankfurt am Main · Deutschland',
 'aruba': GB.HPE_ADR,
 'arista': "Arista Networks Limited · 70 Sir John Rogerson's Quay · Dublin 2, D02 R296 · Irland · +353 61 639288",
 'fortinet': 'Fortinet, Inc. · 909 Kifer Road · Sunnyvale, CA 94086 · USA',
 'ubiquiti': 'Ubiquiti Inc. · 685 Third Avenue · New York, NY 10017 · USA',
}
# Ohne veroeffentlichte EU-Adresse: Herstelleranschrift, Beschriftung 'Hersteller:' statt 'Herstelleradresse EU:'
AUSSER_EU = {'fortinet', 'ubiquiti'}
HERST_LABEL = {'de': ('Herstelleradresse EU:', 'Hersteller:'), 'en': ('EU manufacturer address:', 'Manufacturer:'),
               'el': ('Διεύθυνση κατασκευαστή ΕΕ:', 'Κατασκευαστής:')}

U = {  # Zieltext Bauteil -> Zieltext Switch
 'de': {
  '6 Monate': '12 Monate',
  'Stückzahl und Zielserver nennen, unverbindlich anfragen': 'Stückzahl nennen, unverbindlich anfragen',
  '✓ 6 Monate Garantie': '✓ 12 Monate Garantie',
  '✓ Passung zum Server geprüft': '✓ Ausführung im Angebot bestätigt',
  'Diese Karte ist ': 'Dieser Switch ist ',
  'Auf Karten und andere Komponenten gewähren wir sechs Monate Garantie, im Preis enthalten. Im Garantiefall melden Sie sich bei uns: Wir prüfen den Fall und senden Ihnen eine Ersatzkarte zu.':
   'Auf Switches gewähren wir zwölf Monate Garantie, im Preis enthalten. Im Garantiefall melden Sie sich bei uns: Wir prüfen den Fall und senden Ihnen ein Ersatzgerät zu.',
  '6 Monate ab Lieferung, im Preis enthalten': '12 Monate ab Lieferung, im Preis enthalten',
  'Ersatzkarte per Versand': 'Ersatzgerät per Versand',
  'Karte': 'Gerät',
  'Passung': 'Ausführung',
  'vor dem Angebot für Ihren Server geprüft': 'Netzteile und Softwarelizenz wie im Angebot festgehalten',
  'Server, Karten und Lizenzen aus einer Hand — im selben Angebot': 'Server, Switches und Lizenzen aus einer Hand — im selben Angebot',
  GB.NV_ADR: '{hersteller_adr}',
  'Passt die Karte in Ihren Server, reicht der Luftstrom, genügt das Netzteil? Wir prüfen das anhand Ihres Servermodells vor dem Angebot — und sagen Ihnen auch, wenn eine andere Karte besser passt. Unverbindlich und ohne Kosten.':
   'Wie viele Ports, welche Uplinks, mit PoE oder ohne? Nennen Sie uns Ihren Bedarf — wir halten Ausführung, Netzteile und Softwarelizenz im Angebot fest und sagen Ihnen auch, wenn ein anderes Modell besser passt. Unverbindlich und ohne Kosten.',
  'Sechs Monate Garantie': 'Zwölf Monate Garantie',
  'Sechs Monate Garantie auf die Karte sind im Preis enthalten. Im Garantiefall melden Sie sich bei uns, auf Deutsch, Englisch oder Griechisch. Wir prüfen den Fall und schicken Ihnen eine Ersatzkarte.':
   'Zwölf Monate Garantie auf den Switch sind im Preis enthalten, Netzteile und Lüfter eingeschlossen. Im Garantiefall melden Sie sich bei uns, auf Deutsch, Englisch oder Griechisch. Wir prüfen den Fall und schicken Ihnen ein Ersatzgerät.',
  'Karte und Server zusammen': 'Switch und Server zusammen',
  'Sie planen einen neuen Server? Nennen Sie die Karte in Ihrer Serveranfrage — wir stimmen beides aufeinander ab und liefern es zusammen, auf einer Rechnung.':
   'Sie richten ein Rack neu ein? Nennen Sie den Switch in Ihrer Serveranfrage — wir stimmen Uplinks und Transceiver auf die Netzwerkkarten Ihrer Server ab und liefern alles zusammen, auf einer Rechnung. Ein Ansprechpartner, eine Lieferung.',
  'Passung geprüft': 'Ausführung bestätigt',
  'für Ihren Server': 'verbindlich im Angebot',
 },
 'en': {
  '6 months': '12 months',
  'State quantity and target server, enquire without obligation': 'State the quantity, enquire without obligation',
  '✓ 6 months warranty': '✓ 12 months warranty',
  '✓ Compatibility with your server checked': '✓ Version confirmed in the quotation',
  'This card is ': 'This switch is ',
  'Cards and other components come with a six-month warranty, included in the price. If you have a warranty claim, contact us: we examine the case and send you a replacement card.':
   'Switches come with a twelve-month warranty, included in the price. If you have a warranty claim, contact us: we examine the case and send you a replacement unit.',
  '6 months from delivery, included in the price': '12 months from delivery, included in the price',
  'replacement card shipped to you': 'replacement unit shipped to you',
  'Card': 'Device',
  'Compatibility': 'Version',
  'checked for your server before the quotation': 'power supplies and software license as stated in the quotation',
  'Servers, cards and licenses from one source — in the same quotation': 'Servers, switches and licenses from one source — in the same quotation',
  GB.NV_ADR: '{hersteller_adr}',
  'Does the card fit your server, is the airflow sufficient, is the power supply large enough? We check this against your server model before the quotation — and tell you if a different card would suit you better. Free and without obligation.':
   'How many ports, which uplinks, with or without PoE? Tell us what you need — we record version, power supplies and software license in the quotation and tell you if a different model would suit you better. Free and without obligation.',
  'Six-month warranty': 'Twelve-month warranty',
  'A six-month warranty on the card is included in the price. If you have a warranty claim, contact us in English, German or Greek. We examine the case and send you a replacement card.':
   'A twelve-month warranty on the switch, covering its power supplies and fans, is included in the price. If you have a warranty claim, contact us in English, German or Greek. We examine the case and send you a replacement unit.',
  'Card and server together': 'Switch and server together',
  'Planning a new server? Name the card in your server enquiry — we match the two and deliver them together, on a single invoice.':
   'Setting up a new rack? Name the switch in your server enquiry — we match uplinks and transceivers to the network cards in your servers and deliver everything together, on a single invoice. One contact, one delivery.',
  'Compatibility checked': 'Version confirmed',
  'for your server': 'bindingly in the quotation',
 },
 'el': {
  '6 μήνες': '12 μήνες',
  'Δηλώστε ποσότητα και διακομιστή, χωρίς δέσμευση': 'Δηλώστε την ποσότητα, χωρίς δέσμευση',
  '✓ Εγγύηση 6 μηνών': '✓ Εγγύηση 12 μηνών',
  '✓ Έλεγχος συμβατότητας με τον διακομιστή': '✓ Η έκδοση επιβεβαιώνεται στην προσφορά',
  'Αυτή η κάρτα είναι ': 'Αυτό το switch είναι ',
  'Για κάρτες και άλλα εξαρτήματα παρέχουμε εγγύηση έξι μηνών, που περιλαμβάνεται στην τιμή. Αν προκύψει θέμα εγγύησης, επικοινωνήστε μαζί μας: εξετάζουμε την περίπτωση και σας στέλνουμε κάρτα αντικατάστασης.':
   'Για τα switches παρέχουμε εγγύηση δώδεκα μηνών, που περιλαμβάνεται στην τιμή. Αν προκύψει θέμα εγγύησης, επικοινωνήστε μαζί μας: εξετάζουμε την περίπτωση και σας στέλνουμε συσκευή αντικατάστασης.',
  '6 μήνες από την παράδοση, περιλαμβάνεται στην τιμή': '12 μήνες από την παράδοση, περιλαμβάνεται στην τιμή',
  'αποστολή κάρτας αντικατάστασης': 'αποστολή συσκευής αντικατάστασης',
  'Κάρτα': 'Συσκευή',
  'Συμβατότητα': 'Έκδοση',
  'ελέγχεται για τον διακομιστή σας πριν από την προσφορά': 'τροφοδοτικά και άδεια λογισμικού όπως αναγράφονται στην προσφορά',
  'Διακομιστές, κάρτες και άδειες χρήσης από μία πηγή — στην ίδια προσφορά': 'Διακομιστές, switches και άδειες χρήσης από μία πηγή — στην ίδια προσφορά',
  GB.NV_ADR: '{hersteller_adr}',
  'Χωράει η κάρτα στον διακομιστή σας, επαρκεί η ροή αέρα, αρκεί το τροφοδοτικό; Το ελέγχουμε με βάση το μοντέλο του διακομιστή σας πριν από την προσφορά — και σας λέμε επίσης αν σας ταιριάζει καλύτερα άλλη κάρτα. Χωρίς χρέωση και χωρίς δέσμευση.':
   'Πόσες θύρες, ποια uplinks, με PoE ή χωρίς; Πείτε μας τι χρειάζεστε — καταγράφουμε στην προσφορά την έκδοση, τα τροφοδοτικά και την άδεια λογισμικού και σας λέμε επίσης αν σας ταιριάζει καλύτερα άλλο μοντέλο. Χωρίς χρέωση και χωρίς δέσμευση.',
  'Εγγύηση έξι μηνών': 'Εγγύηση δώδεκα μηνών',
  'Η εγγύηση έξι μηνών για την κάρτα περιλαμβάνεται στην τιμή. Αν προκύψει θέμα εγγύησης, επικοινωνήστε μαζί μας στα ελληνικά, στα αγγλικά ή στα γερμανικά. Εξετάζουμε την περίπτωση και σας στέλνουμε κάρτα αντικατάστασης.':
   'Η εγγύηση δώδεκα μηνών για το switch, με τροφοδοτικά και ανεμιστήρες, περιλαμβάνεται στην τιμή. Για θέμα εγγύησης επικοινωνήστε μαζί μας στα ελληνικά, αγγλικά ή γερμανικά. Εξετάζουμε την περίπτωση και στέλνουμε συσκευή αντικατάστασης.',
  'Κάρτα και διακομιστής μαζί': 'Switch και διακομιστής μαζί',
  'Σχεδιάζετε νέο διακομιστή; Αναφέρετε την κάρτα στο αίτημα για τον διακομιστή — τα συντονίζουμε μεταξύ τους και τα παραδίδουμε μαζί, σε ένα τιμολόγιο.':
   'Στήνετε νέο rack; Αναφέρετε το switch στο αίτημα για τον διακομιστή — προσαρμόζουμε uplinks και transceivers στις κάρτες δικτύου των διακομιστών σας και τα παραδίδουμε όλα μαζί, σε ένα τιμολόγιο. Ένας υπεύθυνος επικοινωνίας, μία παράδοση.',
  'Έλεγχος συμβατότητας': 'Επιβεβαίωση έκδοσης',
  'για τον διακομιστή σας': 'δεσμευτικά στην προσφορά',
 },
}

T = copy.deepcopy(GB.T)
benutzt = {s: set() for s in U}
for s in T:
    for k, v in T[s].items():
        if k == 4 or v == 'UEBERBLICK':
            continue
        listen = [v[0], v[1]] if k == 5 else [v]
        for lst in listen:
            for i, (a, b) in enumerate(lst):
                if b in U[s]:
                    lst[i] = (a, U[s][b]); benutzt[s].add(b)
for s in U:
    fehlt = set(U[s]) - benutzt[s]
    if fehlt:
        raise SystemExit('nicht verwendet (%s): %r' % (s, fehlt))

ZUSTAND = copy.deepcopy(GB.ZUSTAND)
ZUSTAND['el'] = {'neu': ('Καινούριο', 'καινούριο', ' και αχρησιμοποίητο.', 'καινούριο'),
                 'ref': ('Refurbished', 'refurbished', ': ελεγμένο, τεχνικά αποκατεστημένο και καθαρισμένο, με έλεγχο λειτουργίας. Ίχνη χρήσης είναι πιθανά — στη λειτουργία δεν γίνονται συμβιβασμοί.', 'refurbished, ελεγμένο')}

VERBOTEN = GB.VERBOTEN + ['NVIDIA', 'Karte', 'the card', 'replacement card', 'Cards', 'την κάρτα', 'κάρτα αντικατάστασης', 'Κάρτα', '6 Monate', '6 months', '6 μήνες',
                          'Zielserver', 'target server', 'Grafik', 'graphics', 'γραφικών', 'Servermodell', 'server model']
