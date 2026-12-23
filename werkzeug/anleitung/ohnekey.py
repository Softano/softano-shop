"""Kurzanleitungen fuer Lizenzen ohne Product Key: CALs (Windows Server, SQL Server) und Zusatzkerne — 23.12.2026.
Regeln: Microsoft Licensing Guidance Windows Server 2025 (Kerne 8/16, CAL-Version), Product Terms (90 Tage),
Microsoft 365 Admin Center (CSP: Abrechnung > Ihre Produkte). Aufruf: ohnekey.py <ausgabe> [gruppe ...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anleitung import C, e, CSS, STAND_W, STAND_LTSC, T as TA
G = {}
def _g(k, v): G[k] = v
for _p, _v, _art, _u, _d in (
        ('Windows_Server', '2025', 'CSP', '3029', '3030'), ('Windows_Server', '2025', 'Volume', '3329', '3330'),
        ('Windows_Server', '2022', 'OEM', '3131', '3132'), ('Windows_Server', '2022', 'Volume', '3331', '3332'),
        ('Windows_Server', '2019', 'OEM', '3133', '3134'), ('Windows_Server', '2019', 'Volume', '3333', '3334')):
    _g((_p, _v, 'User-CAL', _art), [_u + n for n in '012']); _g((_p, _v, 'Device-CAL', _art), [_d + n for n in '012'])
for _v, _art, _u, _d in (('2025', 'CSP', '30410', '30420'), ('2025', 'Volume', '33410', '33420'), ('2022', 'OEM', '31430', '31440'),
                         ('2022', 'Volume', '33430', '33440'), ('2019', 'Volume', '33450', '33460')):
    _g(('SQL_Server', _v, 'User-CAL', _art), [_u]); _g(('SQL_Server', _v, 'Device-CAL', _art), [_d])
_g(('Windows_Server', '2025', 'Standard', 'CSP'), ['30010', '30014']); _g(('Windows_Server', '2025', 'Datacenter', 'CSP'), ['30040', '30044'])
for _v, _n in (('2025', '0'), ('2022', '1'), ('2019', None)):
    for _art, _b in (('OEM', '31'), ('Volume', '33')):
        _s, _d = (_b + _n + '1', _b + _n + '4') if _n else (_b + '16', _b + '19')
        _g(('Windows_Server', _v, 'Standard', _art), [_s + x for x in '024']); _g(('Windows_Server', _v, 'Datacenter', _art), [_d + x for x in '024'])

R = {
'de': dict(titel='Kurzanleitung', chip='%s · ohne Product Key', zk='Zusatzkerne',
  ein='Diese Lizenz funktioniert ohne Installation und ohne Product Key. So ordnen Sie sie richtig zu und sind bei einer Lizenzprüfung vorbereitet.',
  box={'OEM': 'Ihr Lizenznachweis ist die Rechnung. Bitte bewahren Sie sie zusammen mit diesem Blatt auf.',
       'Volume': 'Ihr Lizenznachweis besteht aus der Rechnung, dem Lizenzzertifikat und dem Löschungszertifikat des Vorbesitzers. '
                 'Bitte bewahren Sie alles zusammen mit diesem Blatt auf.',
       'CSP': 'Ihre Lizenz ist in Ihrem Microsoft-Organisationskonto (Tenant) hinterlegt. Sie finden sie im Microsoft 365 Admin Center unter '
              'Abrechnung › Ihre Produkte. Bewahren Sie bitte zusätzlich die Rechnung zusammen mit diesem Blatt auf.'},
  t1='So ordnen Sie die CALs zu', t1k='So ordnen Sie die Zusatzkerne zu', t2='Ihre Zuordnungsliste zum Ausfüllen',
  user=['Ordnen Sie jede User-CAL <b>genau einer Person</b> zu. Diese Person darf von allen ihren Geräten auf Ihre Server zugreifen.',
        'Sie brauchen für jede Person, die auf den Server zugreift, eine eigene CAL. Bei Schichtarbeit an gemeinsamen Geräten ist die Device-CAL oft günstiger.'],
  device=['Ordnen Sie jede Device-CAL <b>genau einem Gerät</b> zu. Alle Personen, die an diesem Gerät arbeiten, sind damit abgedeckt.',
          'Sie brauchen für jedes Gerät, das auf den Server zugreift, eine eigene CAL.'],
  ver={'2025': 'Die CAL gilt für <b>{p} 2025 und ältere Versionen</b>.', '2022': 'Die CAL gilt für <b>{p} 2022 und ältere Versionen</b>, nicht für {p} 2025.',
       '2019': 'Die CAL gilt für <b>{p} 2019 und ältere Versionen</b>, nicht für neuere Versionen.'},
  neu='Eine neue Zuordnung ist frühestens <b>90 Tage</b> nach der letzten erlaubt. Früher geht es, wenn die Person die Firma verlässt oder das Gerät dauerhaft ausfällt.',
  extra={'Windows_Server': 'Für die Arbeit über Remotedesktop ist zusätzlich eine <b>RDS-CAL</b> nötig.',
         'SQL_Server': 'Die SQL-CAL ersetzt nicht die <b>Windows Server CAL</b>. Läuft SQL Server auf Windows Server, brauchen Sie beide.'},
  kern=['Zählen Sie <b>alle physischen Kerne</b> des Servers. Microsoft verlangt mindestens 8 Kerne je Prozessor und 16 Kerne je Server.',
        'Basislizenz und Zusatzkerne müssen zusammen <b>mindestens alle Kerne</b> abdecken. Beispiel: 24 Kerne = Basislizenz mit 16 Kernen + 8 Zusatzkerne.',
        'Die Zusatzkerne ergänzen Ihre Basislizenz <b>Windows Server {v} {ed}</b>. An der laufenden Installation ändert sich nichts.'],
  ed={'Standard': 'Mit Standard dürfen Sie zwei virtuelle Maschinen betreiben. Für jeweils zwei weitere müssen <b>alle Kerne noch einmal</b> lizenziert werden.',
      'Datacenter': 'Mit Datacenter dürfen Sie <b>beliebig viele</b> virtuelle Maschinen auf diesem Server betreiben, sobald alle Kerne lizenziert sind.'},
  kopf_u=['Nr.', 'Name der Person', 'Abteilung', 'Zugeordnet am', 'Bemerkung'], kopf_d=['Nr.', 'Gerät / Seriennummer', 'Standort', 'Zugeordnet am', 'Bemerkung'],
  kopf_k=['Server / Seriennummer', 'Prozessoren', 'Kerne gesamt', 'Kerne Basislizenz', 'Zusatzkerne', 'Datum'],
  hilfe='Bei Fragen zur Lizenzierung erreichen Sie uns auf Deutsch oder Englisch. Halten Sie bitte Ihre Bestellnummer bereit.',
  quelle='Quelle: Microsoft, Lizenzierungsleitfaden und Produktbestimmungen. Maßgeblich sind die jeweils aktuellen Produktbestimmungen von Microsoft.'),
'en': dict(titel='Quick guide', chip='%s · no product key', zk='additional cores',
  ein='This licence works without installation and without a product key. This is how you assign it correctly and stay prepared for a licence audit.',
  box={'OEM': 'Your invoice is your proof of licence. Please keep it together with this sheet.',
       'Volume': 'Your proof of licence consists of the invoice, the licence certificate and the previous owner’s deletion certificate. Please keep everything together with this sheet.',
       'CSP': 'Your licence is registered in your Microsoft organisation account (tenant). You can find it in the Microsoft 365 admin center under Billing › Your products. Please also keep the invoice together with this sheet.'},
  t1='How to assign the CALs', t1k='How to assign the additional cores', t2='Your assignment list to fill in',
  user=['Assign each User CAL to <b>exactly one person</b>. This person may access your servers from all of their devices.',
        'Every person who accesses the server needs their own CAL. For shift work on shared devices, the Device CAL is often more economical.'],
  device=['Assign each Device CAL to <b>exactly one device</b>. Everyone who works on this device is then covered.',
          'Every device that accesses the server needs its own CAL.'],
  ver={'2025': 'The CAL is valid for <b>{p} 2025 and earlier versions</b>.', '2022': 'The CAL is valid for <b>{p} 2022 and earlier versions</b>, not for {p} 2025.',
       '2019': 'The CAL is valid for <b>{p} 2019 and earlier versions</b>, not for later versions.'},
  neu='You may reassign a CAL no sooner than <b>90 days</b> after the last assignment. Earlier reassignment is allowed if the person leaves the company or the device fails permanently.',
  extra={'Windows_Server': 'Working via Remote Desktop additionally requires an <b>RDS CAL</b>.',
         'SQL_Server': 'The SQL CAL does not replace the <b>Windows Server CAL</b>. If SQL Server runs on Windows Server, you need both.'},
  kern=['Count <b>all physical cores</b> in the server. Microsoft requires at least 8 cores per processor and 16 cores per server.',
        'The base licence and the additional cores together must cover <b>at least all cores</b>. Example: 24 cores = base licence with 16 cores + 8 additional cores.',
        'The additional cores extend your base licence for <b>Windows Server {v} {ed}</b>. Nothing changes in your running installation.'],
  ed={'Standard': 'Standard allows you to run two virtual machines. For every two more, <b>all cores must be licensed again</b>.',
      'Datacenter': 'Datacenter allows you to run <b>any number</b> of virtual machines on this server once all cores are licensed.'},
  kopf_u=['No.', 'Name of the person', 'Department', 'Assigned on', 'Notes'], kopf_d=['No.', 'Device / serial number', 'Location', 'Assigned on', 'Notes'],
  kopf_k=['Server / serial number', 'Processors', 'Total cores', 'Base licence cores', 'Additional cores', 'Date'],
  hilfe='If you have any questions about licensing, you can reach us in English or Greek. Please have your order number ready.',
  quelle='Source: Microsoft, licensing guidance and Product Terms. The current Microsoft Product Terms apply.'),
'el': dict(titel='Σύντομος οδηγός', chip='%s · χωρίς Product Key', zk='Add-On',
  ein='Η άδεια αυτή δεν χρειάζεται εγκατάσταση ούτε κλειδί προϊόντος λογισμικού (Product Key). Δείτε πώς την εκχωρείτε σωστά, ώστε να είστε έτοιμοι σε περίπτωση ελέγχου αδειών.',
  box={'OEM': 'Αποδεικτικό της άδειάς σας είναι το τιμολόγιο. Φυλάξτε το μαζί με αυτό το έντυπο.',
       'Volume': 'Αποδεικτικά της άδειάς σας είναι το τιμολόγιο, το πιστοποιητικό άδειας χρήσης και το πιστοποιητικό διαγραφής του προηγούμενου κατόχου. Φυλάξτε τα όλα μαζί με αυτό το έντυπο.',
       'CSP': 'Η άδειά σας είναι καταχωρισμένη στον λογαριασμό του οργανισμού σας στη Microsoft (tenant). Θα τη βρείτε στο Κέντρο διαχείρισης του Microsoft 365 (Billing › Your products). Φυλάξτε επίσης το τιμολόγιο μαζί με αυτό το έντυπο.'},
  t1='Εκχώρηση των αδειών CAL', t1k='Εκχώρηση των πρόσθετων πυρήνων', t2='Πίνακας εκχώρησης για συμπλήρωση',
  user=['Κάθε User CAL εκχωρείται σε <b>ένα συγκεκριμένο άτομο</b>, το οποίο έχει πρόσβαση στους διακομιστές σας από όλες τις συσκευές του.',
        'Κάθε άτομο που συνδέεται στον διακομιστή χρειάζεται δική του CAL. Για εργασία σε βάρδιες με κοινόχρηστες συσκευές, η Device CAL είναι συχνά πιο οικονομική.'],
  device=['Κάθε Device CAL εκχωρείται σε <b>μία συγκεκριμένη συσκευή</b> και καλύπτει όλους όσοι εργάζονται σε αυτήν.',
          'Κάθε συσκευή που συνδέεται στον διακομιστή χρειάζεται δική της CAL.'],
  ver={'2025': 'Η CAL ισχύει για <b>{p} 2025 και παλαιότερες εκδόσεις</b>.', '2022': 'Η CAL ισχύει για <b>{p} 2022 και παλαιότερες εκδόσεις</b>, όχι για {p} 2025.',
       '2019': 'Η CAL ισχύει για <b>{p} 2019 και παλαιότερες εκδόσεις</b>, όχι για νεότερες.'},
  neu='Νέα εκχώρηση επιτρέπεται το νωρίτερο <b>90 ημέρες</b> μετά την προηγούμενη. Εξαιρούνται η αποχώρηση του ατόμου από την εταιρεία και η οριστική βλάβη της συσκευής.',
  extra={'Windows_Server': 'Για εργασία μέσω απομακρυσμένης επιφάνειας εργασίας απαιτείται επιπλέον <b>RDS CAL</b>.',
         'SQL_Server': 'Η SQL CAL δεν αντικαθιστά τη <b>Windows Server CAL</b>. Αν ο SQL Server λειτουργεί σε Windows Server, χρειάζεστε και τις δύο.'},
  kern=['Μετρήστε <b>όλους τους φυσικούς πυρήνες</b> του διακομιστή. Η Microsoft απαιτεί τουλάχιστον 8 πυρήνες ανά επεξεργαστή και 16 ανά διακομιστή.',
        'Η βασική άδεια και οι πρόσθετοι πυρήνες πρέπει να καλύπτουν μαζί <b>όλους τους πυρήνες</b>. Παράδειγμα: 24 πυρήνες = βασική άδεια 16 πυρήνων + 8 πρόσθετοι πυρήνες.',
        'Οι πρόσθετοι πυρήνες συμπληρώνουν τη βασική άδεια <b>Windows Server {v} {ed}</b>. Στην υπάρχουσα εγκατάσταση δεν αλλάζει τίποτα.'],
  ed={'Standard': 'Η έκδοση Standard επιτρέπει δύο εικονικές μηχανές. Για κάθε δύο επιπλέον, πρέπει να αδειοδοτηθούν <b>ξανά όλοι οι πυρήνες</b>.',
      'Datacenter': 'Η έκδοση Datacenter επιτρέπει <b>απεριόριστες</b> εικονικές μηχανές στον διακομιστή, εφόσον έχουν αδειοδοτηθεί όλοι οι πυρήνες.'},
  kopf_u=['Α/Α', 'Ονοματεπώνυμο', 'Τμήμα', 'Ημερομηνία', 'Παρατηρήσεις'], kopf_d=['Α/Α', 'Συσκευή / αριθμός σειράς', 'Τοποθεσία', 'Ημερομηνία', 'Παρατηρήσεις'],
  kopf_k=['Διακομιστής / αρ. σειράς', 'Επεξεργαστές', 'Σύνολο πυρήνων', 'Πυρήνες βασικής', 'Πρόσθετοι', 'Ημερομηνία'],
  hilfe='Για απορίες σχετικά με την αδειοδότηση είμαστε στη διάθεσή σας. Παρακαλούμε να έχετε διαθέσιμο τον αριθμό παραγγελίας σας.',
  quelle='Πηγή: Microsoft, οδηγός αδειοδότησης και όροι προϊόντων. Ισχύουν οι εκάστοτε τρέχοντες όροι προϊόντων της Microsoft.'),
}
CSS2 = """li{text-align:justify;hyphens:auto} .nach{margin:2.5mm 0 0;padding:6px 12px;border:1px solid #23B8A6;border-radius:6px;background:#F2FBFA;color:#243734;font-size:9pt;text-align:justify;hyphens:auto}
table{width:100%;border-collapse:collapse;margin-top:7px;background:rgba(255,255,255,.75)} th{background:#1E3A8A;color:#fff;font-size:8.2pt;font-weight:600;text-align:left;padding:5px 8px;white-space:nowrap}
td{border:1px solid #C9DAD7;height:8.1mm;padding:0 8px;font-size:8.6pt;color:#5B6F6B} """


def name(k):
    p, v, x, art = k
    return '%s_%s_%s%s_%s' % (p, v, x, '' if 'CAL' in x else '_Zusatzkerne', art)


def bauen(k, lang):
    p, v, x, art = k; t = R[lang]; a = TA['W-RETAIL'][lang]; pn = p.replace('_', ' '); cal = 'CAL' in x
    if cal:
        typ = 'user' if x.startswith('User') else 'device'
        pts = t[typ] + [t['ver'][v].format(p=pn), t['neu'], t['extra'][p]]; kopf_t = t['kopf_u' if typ == 'user' else 'kopf_d']
        prod = '%s %s %s' % (pn, v, x); t1 = t['t1']; br = ['6%', '34%', '20%', '16%', '24%']; n = 13
    else:
        pts = [s.format(v=v, ed=x) for s in t['kern']] + [t['ed'][x]]; kopf_t = t['kopf_k']
        prod = '%s %s %s · %s' % (pn, v, x, t['zk']); t1 = t['t1k']; br = ['30%', '14%', '14%', '16%', '13%', '13%']; n = 11
    zeilen = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % (i + 1 if cal and j == 0 else '') for j in range(len(kopf_t))) for i in range(n))
    tab = '<table><colgroup>%s</colgroup><tr>%s</tr>%s</table>' % (''.join('<col style="width:%s">' % b for b in br), ''.join('<th>%s</th>' % e(h) for h in kopf_t), zeilen)
    nr, zus = C.kontakt(lang)
    kopf = C.band(lang, 'Microsoft %s %s' % (pn, v), prod, t['chip'] % art, t['titel'], '%s %s' % (STAND_W[lang], STAND_LTSC[lang]))
    return ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s%s</style></head><body>%s%s<div class="ci-inhalt"><p class="ein">%s</p>'
            '<div class="nach">%s</div><div class="blk"><h2>%s</h2><ol>%s</ol></div><div class="blk"><h2>%s</h2>%s</div>'
            '<div class="blk hilfe"><h2>%s</h2><div class="hz"><p>%s</p><div><div class="nr">%s%s</div><div class="nz">%s</div><div class="ml">%s</div></div></div></div>'
            '<p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, CSS2, C.wasserzeichen(), kopf, e(t['ein']), e(t['box'][art]), e(t1), ''.join('<li>%s</li>' % s for s in pts),
        e(t['t2']), tab, e(a['hilfe_t']), e(t['hilfe']), C.tel(), e(nr), e(zus), C.MAIL, e(t['quelle']))


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); liste = []; w = sys.argv[2:]
    for k in G:
        if w and name(k) not in w: continue
        for lang in ('de', 'en', 'el'):
            n = 'Softano_Kurzanleitung_%s_%s' % (name(k), lang)
            open(os.path.join(aus, n + '.html'), 'w').write(bauen(k, lang)); liste.append({'name': n, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
