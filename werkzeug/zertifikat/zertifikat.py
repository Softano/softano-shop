"""Lizenzzertifikat und Herkunftsnachweis im Softano-CI, je eine A4-Seite, DE/EN/EL.
Aufruf: python3 zertifikat.py <ausgabe>, danach node ../ci/render.js <ausgabe>
Grundregel: Der Herkunftsnachweis trennt, was Softano selbst weiss, von dem, was der Vorlieferant
schriftlich bestaetigt hat. Die Zeile zur Loeschung erscheint nur mit vorliegendem Beleg (loeschung=Datum)."""
import sys, os, json, io
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ci'))
import ci, segno
from ci import F, e
CSS = ci.BASIS_CSS + """
.ci-inhalt{padding-top:7mm} .ein{margin:0 0 5mm;color:%(text)s;font-size:9.6pt}
.zwei{display:flex;gap:6mm;margin-bottom:5mm} .zwei>div{flex:1}
.lab{font-size:7.4pt;font-weight:600;letter-spacing:.11em;color:%(tuerkis_d)s;text-transform:uppercase;margin:0 0 2mm}
.kd{background:%(hell)s;border-left:3px solid %(tuerkis)s;border-radius:0 8px 8px 0;padding:4mm 5mm}
.kd b{color:%(blau)s;font-size:11pt}
table{width:100%%;border-collapse:collapse} td{padding:1.75mm 0;border-bottom:1px solid %(linie)s;vertical-align:top}
td:first-child{width:38%%;color:%(text)s} td:last-child{font-weight:600} tr:last-child td{border-bottom:0}
.key{border:1.5px solid %(tuerkis)s;border-radius:10px;padding:5mm 6mm;margin:0 0 5mm;text-align:center;background:%(hell)s}
.key .k{font-family:'Liberation Mono','DejaVu Sans Mono',monospace;font-size:19pt;font-weight:700;letter-spacing:.03em;color:%(blau)s;margin:1mm 0 2mm;white-space:nowrap}
.key p{margin:0;font-size:8.6pt;color:%(text)s;text-align:center}
.pr{display:flex;gap:6mm;align-items:center;border-top:1px solid %(linie)s;padding-top:4.5mm;margin-top:5mm}
.pr svg{width:27mm;height:27mm;flex:none} .pr p{margin:0 0 1.5mm;color:%(text)s;font-size:8.8pt} .pr .n{font-weight:700;color:%(blau)s;font-size:10.5pt}
h2{font-size:12pt;color:%(blau)s;margin:0 0 2.2mm}
.bl{margin:0 0 5mm} ul{list-style:none;margin:0;padding:0} li{position:relative;padding:0 0 1.9mm 7mm}
li:before{content:"";position:absolute;left:0;top:.7mm;width:3.6mm;height:3.6mm;border-radius:50%%;background:%(tuerkis)s}
li:after{content:"";position:absolute;left:1.25mm;top:1.35mm;width:.9mm;height:1.7mm;border:solid #fff;border-width:0 .45mm .45mm 0;transform:rotate(42deg)}
.audit{background:%(hell)s;border-left:3px solid %(tuerkis)s;border-radius:0 8px 8px 0;padding:4mm 5mm} .audit p{margin:0;color:%(text)s}
.fu{margin-top:4.5mm;font-size:7.8pt;color:%(text)s} .fu p{margin:0 0 1mm}
.mu{position:fixed;top:128mm;left:0;width:210mm;text-align:center;font-size:88pt;font-weight:700;color:%(blau)s;opacity:.05;transform:rotate(-28deg);letter-spacing:.1em}
""" % F

A = {'de': '[Straße, PLZ Ort] · Griechenland', 'en': '[Street, postcode, city] · Greece', 'el': '[Διεύθυνση, Τ.Κ. πόλη]'}
T = {
'de': dict(z='Pre-Owned · Volumenlizenz', chip='%s', st='Ausgestellt am 25.12.2026', nr='Zertifikat', nn='Nachweis',
  zt='Lizenzzertifikat', zein='Mit diesem Zertifikat bestätigen wir Ihnen die gelieferte Lizenz. Bitte bewahren Sie es zusammen mit der Rechnung und dem Herkunftsnachweis auf.',
  kd='Lizenznehmer', be='Bestellung', land='Deutschland',
  tab=[('Produkt', 'Microsoft Windows Server 2022'), ('Edition', 'Standard, 16 Kerne'), ('Lizenzart', 'Volumenlizenz, dauerhaft'), ('Zustand', 'Pre-Owned'),
       ('Menge', '1 Lizenz'), ('Artikelnummer', '33100'), ('Sprachen', 'mehrsprachig'), ('Aktivierung', 'online mit Product Key')],
  kl='Ihr Product Key', kh='Bitte geben Sie den Key nicht weiter. Diese PDF-Datei ist verschlüsselt, das Passwort haben Sie per SMS erhalten.',
  pl='Echtheit prüfen', pt='Scannen Sie den Code oder öffnen Sie <b>softano.eu/verify</b> und geben Sie die Nummer ein. Die Seite zeigt Produkt, Datum und Status, aber weder Ihren Namen noch Ihren Key.',
  ins='Installation', inst='Die Schritte und den Link zur Installationsdatei finden Sie in der Installationsanleitung zu Ihrer Bestellung. Bei Fragen erreichen Sie uns auf Deutsch oder Englisch.',
  fu='Aussteller: [Softano Enterprise Solutions IKE] · %s · USt-IdNr. [EL…]. Elektronisch erstellt und ohne Unterschrift gültig. Dieses Dokument stammt von Softano, nicht von Microsoft. Microsoft und Windows Server sind Marken der Microsoft-Unternehmensgruppe.',
  nt='Herkunftsnachweis', nein='Dieser Nachweis gehört zum Zertifikat %s. Er dokumentiert, woher Ihre Pre-Owned-Lizenz stammt und welche Bestätigungen uns dazu vorliegen.',
  ntab=[('Produkt', 'Microsoft Windows Server 2022 Standard, 16 Kerne'), ('Menge', '1 Lizenz'), ('Product Key', 'endet auf …-MUSTR'), ('Unsere Chargennummer', 'CH-2026-0147'), ('Übertragen am', '25.12.2026')],
  h1='Das bestätigt Softano', l1=['Wir haben diese Lizenz gegen Rechnung erworben. Der Einkaufsbeleg liegt uns unter der Chargennummer vor.',
      'Wir haben den Product Key nur an Sie ausgegeben und verkaufen ihn kein zweites Mal.', 'Wir nutzen die Lizenz nicht selbst.'],
  h2='Das hat uns unser Vorlieferant schriftlich bestätigt', l2=['Die Lizenz ist eine Pre-Owned-Lizenz.', 'Die Lieferkette kann offengelegt werden, wenn der Hersteller das bei einem Audit verlangt.'],
  lo='Der Vorbesitzer hat seine Kopien der Software unbrauchbar gemacht und nutzt die Lizenz nicht mehr. Bestätigung vom %s.',
  ah='Falls Microsoft Sie prüft', at='Schreiben Sie uns an support@softano.eu und nennen Sie die Nummer dieses Nachweises. Wir fordern die Unterlagen zur Lieferkette an und unterstützen Sie bei der Antwort.'),
'en': dict(z='Pre-owned · volume licence', chip='%s', st='Issued on 25 December 2026', nr='Certificate', nn='Record',
  zt='Licence certificate', zein='This certificate confirms the licence we have supplied to you. Please keep it together with your invoice and the record of origin.',
  kd='Licensee', be='Order', land='Germany',
  tab=[('Product', 'Microsoft Windows Server 2022'), ('Edition', 'Standard, 16 cores'), ('Licence type', 'Volume licence, perpetual'), ('Condition', 'Pre-owned'),
       ('Quantity', '1 licence'), ('Item number', '33100'), ('Languages', 'multilingual'), ('Activation', 'online with product key')],
  kl='Your product key', kh='Please do not share this key. This PDF file is encrypted; you received the password by text message.',
  pl='Check authenticity', pt='Scan the code or open <b>softano.eu/verify</b> and enter the number. The page shows the product, date and status, but neither your name nor your key.',
  ins='Installation', inst='You will find the steps and the link to the installation file in the installation guide for your order. If you have any questions, we are happy to help in English or Greek.',
  fu='Issued by: [Softano Enterprise Solutions IKE] · %s · VAT ID [EL…]. Created electronically and valid without a signature. This document is issued by Softano, not by Microsoft. Microsoft and Windows Server are trademarks of the Microsoft group of companies.',
  nt='Record of origin', nein='This record belongs to certificate %s. It documents where your pre-owned licence comes from and which confirmations we hold on file.',
  ntab=[('Product', 'Microsoft Windows Server 2022 Standard, 16 cores'), ('Quantity', '1 licence'), ('Product key', 'ending in …-MUSTR'), ('Our batch number', 'CH-2026-0147'), ('Transferred on', '25 December 2026')],
  h1='What Softano confirms', l1=['We purchased this licence against an invoice. We hold the purchase record on file under the batch number.',
      'We have issued the product key to you only and will not sell it a second time.', 'We do not use the licence ourselves.'],
  h2='What our supplier has confirmed to us in writing', l2=['The licence is a pre-owned licence.', 'The supply chain can be disclosed if the manufacturer requires it in an audit.'],
  lo='The previous owner has rendered their copies of the software unusable and no longer uses the licence. Confirmation dated %s.',
  ah='If Microsoft audits you', at='Write to support@softano.eu and quote the number of this record. We will request the supply chain documents and support you with your reply.'),
'el': dict(z='Pre-Owned · Άδεια χρήσης Volume', chip='%s', st='Ημερομηνία έκδοσης: 25.12.2026', nr='Πιστοποιητικό', nn='Βεβαίωση',
  zt='Πιστοποιητικό άδειας χρήσης', zein='Με το παρόν βεβαιώνουμε την άδεια χρήσης που σας παραδώσαμε. Παρακαλούμε να το φυλάξετε μαζί με το τιμολόγιο και τη βεβαίωση προέλευσης.',
  kd='Κάτοχος άδειας χρήσης', be='Παραγγελία', land='Γερμανία',
  tab=[('Προϊόν', 'Microsoft Windows Server 2022'), ('Έκδοση', 'Standard, 16 πυρήνες'), ('Τύπος άδειας χρήσης', 'Volume, αόριστης διάρκειας'), ('Κατάσταση', 'Pre-Owned'),
       ('Ποσότητα', '1 άδεια χρήσης'), ('Κωδικός προϊόντος', '33100'), ('Γλώσσες', 'πολύγλωσσο'), ('Ενεργοποίηση', 'online, με το κλειδί προϊόντος')],
  kl='Κλειδί προϊόντος λογισμικού (Product Key)', kh='Μην κοινοποιείτε το κλειδί σε τρίτους. Το αρχείο PDF είναι κρυπτογραφημένο και ο κωδικός πρόσβασης σας έχει σταλεί με SMS.',
  pl='Έλεγχος γνησιότητας', pt='Σαρώστε τον κωδικό QR ή μεταβείτε στη σελίδα <b>softano.eu/verify</b> και πληκτρολογήστε τον αριθμό. Θα δείτε το προϊόν, την ημερομηνία και την ισχύ του εγγράφου. Το όνομα και το κλειδί σας δεν εμφανίζονται.',
  ins='Εγκατάσταση', inst='Τα βήματα και τον σύνδεσμο για το αρχείο εγκατάστασης θα τα βρείτε στον οδηγό εγκατάστασης της παραγγελίας σας. Για απορίες είμαστε στη διάθεσή σας.',
  fu='Εκδότης: [Softano Enterprise Solutions IKE] · %s · ΑΦΜ [EL…]. Εκδίδεται ηλεκτρονικά και ισχύει χωρίς υπογραφή. Το έγγραφο εκδίδεται από τη Softano και όχι από τη Microsoft. Οι ονομασίες Microsoft και Windows Server είναι εμπορικά σήματα του ομίλου Microsoft.',
  nt='Βεβαίωση προέλευσης', nein='Η βεβαίωση συνοδεύει το πιστοποιητικό %s. Αναφέρει την προέλευση της άδειας χρήσης Pre-Owned και τις σχετικές επιβεβαιώσεις που τηρούμε στο αρχείο μας.',
  ntab=[('Προϊόν', 'Microsoft Windows Server 2022 Standard, 16 πυρήνες'), ('Ποσότητα', '1 άδεια χρήσης'), ('Κλειδί προϊόντος', 'τελευταίοι χαρακτήρες: MUSTR'), ('Αριθμός παρτίδας Softano', 'CH-2026-0147'), ('Ημερομηνία μεταβίβασης', '25.12.2026')],
  h1='Τι βεβαιώνει η Softano', l1=['Αγοράσαμε τη συγκεκριμένη άδεια χρήσης με τιμολόγιο. Το παραστατικό αγοράς τηρείται στο αρχείο μας με τον παραπάνω αριθμό παρτίδας.',
      'Το κλειδί προϊόντος έχει δοθεί αποκλειστικά σε εσάς και δεν θα πωληθεί ξανά.', 'Η Softano δεν χρησιμοποιεί η ίδια την άδεια χρήσης.'],
  h2='Τι μας έχει βεβαιώσει εγγράφως ο προμηθευτής μας', l2=['Πρόκειται για άδεια χρήσης Pre-Owned.', 'Τα στοιχεία της αλυσίδας προμήθειας μπορούν να γνωστοποιηθούν, εφόσον τα ζητήσει ο κατασκευαστής σε έλεγχο.'],
  lo='Ο προηγούμενος κάτοχος έχει αχρηστεύσει τα αντίγραφα του λογισμικού που διέθετε και δεν χρησιμοποιεί πλέον την άδεια χρήσης. Ημερομηνία βεβαίωσης: %s.',
  ah='Σε περίπτωση ελέγχου από τη Microsoft', at='Στείλτε μας e-mail στο support@softano.eu και αναφέρετε τον αριθμό της βεβαίωσης. Θα ζητήσουμε τα έγγραφα της αλυσίδας προμήθειας και θα σας βοηθήσουμε να απαντήσετε.'),
}
ZN, NN = 'SOF-7K4M-Q2XD', 'HN-7K4M-Q2XD'
LEER = '<td>%s</td><td>%s</td>'

def qr(nr):
    b = io.BytesIO(); segno.make('https://softano.eu/verify?n=' + nr, error='m').save(b, kind='svg', border=0, dark=F['blau'], xmldecl=False, svgns=True, omitsize=True)
    return b.getvalue().decode()

def tab(z): return '<table>' + ''.join('<tr>' + LEER % (e(a), e(b)) + '</tr>' for a, b in z) + '</table>'
def liste(z): return '<ul>' + ''.join('<li>%s</li>' % e(x) for x in z) + '</ul>'
def kunde(t): return '<div><div class="lab">%s</div><div class="kd"><b>Weber Maschinenbau GmbH</b><br>Thomas Weber<br>Musterstraße 1<br>70173 Stuttgart<br>%s</div><div style="height:4mm"></div><div class="lab">%s</div><b>MUSTER1</b> · 24.12.2026</div>' % (t['kd'], t['land'], t['be'])
def pruef(t, nr): return '<div class="pr">%s<div><div class="lab" style="margin-bottom:1mm">%s</div><p class="n">%s</p><p>%s</p></div></div>' % (qr(nr), t['pl'], nr, t['pt'])

def seite(l, titel, nr, innen):
    t = T[l]
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>%s %s</title><style>%s%s</style></head><body><div class="mu">MUSTER</div>%s<div class="ci-inhalt">%s<div class="fu"><p>%s</p></div></div></body></html>'
            % (l, titel, nr, ci.schriften(), CSS, ci.band(l, t['z'], titel, nr, t['be'] + ' MUSTER1', t['st']), innen, e(t['fu'] % A[l])))

def zertifikat(l):
    t = T[l]
    return seite(l, t['zt'], ZN, '<p class="ein">%s</p><div class="zwei">%s<div style="flex:1.35"><div class="lab">%s</div>%s</div></div><div class="key"><div class="lab">%s%s</div><div class="k">XXXXX-XXXXX-XXXXX-XXXXX-MUSTR</div><p>%s</p></div><div class="lab">%s</div><p style="margin:0;color:%s">%s</p>%s'
                 % (e(t['zein']), kunde(t), {'de': 'Lizenz', 'en': 'Licence', 'el': 'Άδεια χρήσης'}[l], tab(t['tab']), ci.schloss(), e(t['kl']), e(t['kh']), t['ins'], F['text'], e(t['inst']), pruef(t, ZN)))

def nachweis(l, loeschung=None):
    t = T[l]; l2 = t['l2'] + ([t['lo'] % loeschung] if loeschung else [])
    return seite(l, t['nt'], NN, '<p class="ein">%s</p><div class="zwei">%s<div style="flex:1.35"><div class="lab">%s</div>%s</div></div><div class="bl"><h2>%s</h2>%s</div><div class="bl"><h2>%s</h2>%s</div><div class="audit"><h2>%s</h2><p>%s</p></div>%s'
                 % (e(t['nein'] % ZN), kunde(t), {'de': 'Lizenz', 'en': 'Licence', 'el': 'Άδεια χρήσης'}[l], tab(t['ntab']), t['h1'], liste(t['l1']), t['h2'], liste(l2), t['ah'], e(t['at']), pruef(t, NN)))

if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); L = []
    def ab(name, l, h):
        open(os.path.join(aus, name + '.html'), 'w').write(h); L.append(dict(name=name, fuss=ci.fuss(l)))
    for l, k in (('de', 'Deutsch'), ('en', 'Englisch'), ('el', 'Griechisch')):
        ab('Lizenzzertifikat_' + k, l, zertifikat(l)); ab('Herkunftsnachweis_' + k, l, nachweis(l))
    ab('Herkunftsnachweis_mit_Loeschung_Deutsch', 'de', nachweis('de', '03.11.2026'))
    json.dump(L, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
