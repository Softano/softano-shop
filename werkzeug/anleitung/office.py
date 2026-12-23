"""Installationsanleitungen Office (eine A4-Seite, DE/EN/EL) — 23.12.2026.
RETAIL: Key auf office.com/setup einloesen, Installation ueber das Microsoft-Konto.
VOL: Office Deployment Tool + fertige Konfigurationsdatei (xml()), MAK unter Datei > Konto.
Quellen: support.microsoft.com (Product Key einloesen, Volumeneditionen aktivieren), learn.microsoft.com
(Deploy Office LTSC 2024/2021, Office 2019, MAK, ODT-Optionen, Systemanforderungen LTSC 2024).
Aufruf: office.py <ausgabe> [SKU ...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anleitung import C, e, CSS, STAND_W, STAND_LTSC, T as TA
ODT = 'https://www.microsoft.com/download/details.aspx?id=49117'
# SKU: (Produkttitel, Jahr, Start-App, Produkt-ID, Dateiname)
VOL = {'20004': ('Office 2024 Professional Plus', '2024', 'Word', 'ProPlus2024Volume', 'office-2024-proplus'),
       '20002': ('Office 2024 Standard', '2024', 'Word', 'Standard2024Volume', 'office-2024-standard'),
       '20014': ('Office 2021 Professional Plus', '2021', 'Word', 'ProPlus2021Volume', 'office-2021-proplus'),
       '20012': ('Office 2021 Standard', '2021', 'Word', 'Standard2021Volume', 'office-2021-standard'),
       '20024': ('Office 2019 Professional Plus', '2019', 'Word', 'ProPlus2019Volume', 'office-2019-proplus'),
       '20022': ('Office 2019 Standard', '2019', 'Word', 'Standard2019Volume', 'office-2019-standard')}
for _k, _a in (('30', 'Word'), ('31', 'Excel'), ('32', 'Outlook'), ('33', 'PowerPoint'), ('34', 'Access')):
    for _n, _j in (('1', '2021'), ('2', '2019')):
        VOL['20' + _k + _n] = ('%s %s' % (_a, _j), _j, _a, '%s%sVolume' % (_a, _j), '%s-%s' % (_a.lower(), _j))
VOL['20350'] = ('Publisher 2021', '2021', 'Publisher', 'Publisher2021Volume', 'publisher-2021')
VOL['20351'] = ('Publisher 2019', '2019', 'Publisher', 'Publisher2019Volume', 'publisher-2019')
for _k, _a in (('5', 'Visio'), ('6', 'Project')):
    for _n, _j in (('0', '2024'), ('1', '2021'), ('2', '2019')):
        for _m, _e, _i in (('0', 'Standard', 'Std'), ('1', 'Professional', 'Pro')):
            VOL['20' + _k + _n + _m] = ('%s %s %s' % (_a, _j, _e), _j, _a, '%s%s%sVolume' % (_a, _i, _j), '%s-%s-%s' % (_a.lower(), _j, _e.lower()))
RETAIL = {'20000': ('Office 2024 Home', '2024', 'Word'), '20001': ('Office 2024 Home & Business', '2024', 'Word'),
          '20010': ('Office 2021 Home & Student', '2021', 'Word'), '20011': ('Office 2021 Home & Business', '2021', 'Word'),
          '20020': ('Office 2019 Home & Student', '2019', 'Word'), '20021': ('Office 2019 Home & Business', '2019', 'Word'),
          '20300': ('Word 2024', '2024', 'Word'), '20310': ('Excel 2024', '2024', 'Excel'), '20320': ('Outlook 2024', '2024', 'Outlook'),
          '20330': ('PowerPoint 2024', '2024', 'PowerPoint'), '20340': ('Access 2024', '2024', 'Access')}
PRIVAT = ('20000', '20010', '20020')   # nur private, nicht kommerzielle Nutzung


def xml(sku):
    p, j, app, pid, datei = VOL[sku]; k = 'PerpetualVL' + j
    return ('<Configuration>\n  <Add OfficeClientEdition="64" Channel="%s" AllowCdnFallback="TRUE">\n    <Product ID="%s">\n'
            '      <Language ID="MatchOS" Fallback="en-us" />\n    </Product>\n  </Add>\n  <Updates Enabled="TRUE" Channel="%s" />\n'
            '  <Display Level="Full" AcceptEULA="FALSE" />\n</Configuration>\n') % (k, pid, k)


a_ = lambda url, txt=None: '<a href="%s">%s</a>' % (url, txt or url.replace('https://www.', '').replace('https://', ''))
R = {
 'de': dict(titel='Installationsanleitung', chip_r='Retail · Online-Aktivierung', chip_v='Volume · Aktivierung mit MAK',
  sup={'2024': 'Microsoft unterstützt {f} 2024 bis Oktober 2029 mit Sicherheitsupdates.',
       '2021': 'Microsoft hat den Support für {f} 2021 im Oktober 2026 beendet. Sicherheitsupdates gibt es nicht mehr.',
       '2019': 'Microsoft hat den Support für {f} 2019 im Oktober 2025 beendet. Sicherheitsupdates gibt es nicht mehr.'},
  zert=('Lizenzzertifikat', 'verschlüsseltes PDF, Passwort per SMS'),
  R=dict(ein='So lösen Sie Ihren Product Key ein und installieren {p}.',
   br=[('Betriebssystem', 'Windows 11 oder Windows 10'), ('Speicherplatz', 'mindestens 4 GB frei'), ('Microsoft-Konto', 'vorhanden oder neu, kostenlos')],
   t1='1 · Product Key einlösen', s1=['Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. Dort steht Ihr 25-stelliger Product Key.',
    'Öffnen Sie im Browser die Seite <b>{setup}</b> und melden Sie sich mit Ihrem Microsoft-Konto an. Wenn Sie noch keines haben, legen Sie dort ein neues an.',
    'Geben Sie den Product Key ein, wählen Sie Land und Sprache und folgen Sie den Anweisungen auf dem Bildschirm.'],
   t2='2 · {p} installieren', s2=['Öffnen Sie <b>{konto}</b> und melden Sie sich mit <b>demselben Microsoft-Konto</b> an.',
    'Klicken Sie bei {p} auf <b>Installieren</b>. Wählen Sie die Sprache und die 64-Bit-Version und starten Sie den Download.',
    'Öffnen Sie die heruntergeladene Datei und bestätigen Sie die Abfrage von Windows mit <b>Ja</b>. Die Installation läuft danach von selbst.'],
   t3='3 · Starten und aktivieren', s3=['Öffnen Sie <b>{app}</b>. Melden Sie sich, wenn Sie dazu aufgefordert werden, mit demselben Microsoft-Konto an und stimmen Sie dem Lizenzvertrag zu.',
    'Unter <b>Datei › Konto</b> sehen Sie, dass Ihr Produkt aktiviert ist.'],
   hin=['Die Lizenz ist fest mit diesem Microsoft-Konto verbunden. Unternehmen verwenden am besten ein Konto, auf das sie dauerhaft Zugriff haben.',
        'Bei einer späteren Neuinstallation genügt die Anmeldung mit dem Konto. Der Product Key lässt sich nur einmal einlösen.', '{privat}', '{sup}'],
   privat='Diese Edition ist für die private, nicht kommerzielle Nutzung lizenziert.'),
  V=dict(ein='So installieren Sie {p} mit dem kostenlosen Office-Bereitstellungstool von Microsoft. Die passende Konfigurationsdatei erhalten Sie von uns.',
   br=[('Betriebssystem', '{os}'), ('Speicherplatz', 'mindestens 4 GB frei'), ('Rechte', 'Administrator auf dem PC')],
   t1='1 · Vorbereiten', s1=['Deinstallieren Sie ältere Office-Versionen unter <b>Einstellungen › Apps</b> und starten Sie den PC neu.',
    'Legen Sie den Ordner <b>C:\\Office</b> an. Speichern Sie dort die Datei <b>{datei}.xml</b>, die Sie zusammen mit dieser Anleitung erhalten.',
    'Laden Sie das <b>Office-Bereitstellungstool</b> herunter: {odt}. Starten Sie die Datei, stimmen Sie den Bedingungen zu und wählen Sie als Ziel den Ordner <b>C:\\Office</b>.'],
   einzel='Entfernen Sie eine ältere Version von {app}, falls vorhanden. Andere Office-Programme auf dem PC können bleiben, müssen aber ebenfalls 64-Bit-Versionen sein.',
   t2='2 · {p} installieren', s2=['Klicken Sie mit der rechten Maustaste auf <b>Start</b>, dann auf <b>Terminal (Administrator)</b> und bestätigen Sie mit <b>Ja</b>.{w10}',
    'Geben Sie diese Zeile ein und drücken Sie die <b>Eingabetaste</b>:'],
   nach='{p} wird direkt von Microsoft geladen und in der Sprache Ihres Windows installiert. Lassen Sie das Fenster geöffnet, bis die Installation abgeschlossen ist.',
   t3='3 · Mit Ihrem Product Key aktivieren', s3=['Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. Dort steht Ihr 25-stelliger Product Key.',
    'Öffnen Sie <b>{app}</b>, dann <b>Datei › Konto › Product Key ändern</b>. Geben Sie den Product Key ein und schließen Sie die Aktivierung über das Internet ab.',
    'Starten Sie {app} neu. Unter <b>Datei › Konto</b> sehen Sie, dass Ihr Produkt aktiviert ist.'],
   hin=['Ein Microsoft-Konto ist nicht nötig. Die Eingabe auf office.com/setup funktioniert mit diesem Product Key nicht.',
        'Der Product Key ist ein MAK (Mehrfachaktivierungsschlüssel). Verwenden Sie ihn nur für die Anzahl der PCs, die Sie lizenziert haben.', '{sup}']),
  w10=' In Windows 10 heißt der Eintrag <b>Windows PowerShell (Administrator)</b>.',
  os={'2024': 'Windows 11', '2021': 'Windows 11 oder Windows 10', '2019': 'Windows 11 oder Windows 10'},
  quelle='Quellen: Microsoft Support und Microsoft Learn. Bezeichnungen können je nach Version leicht abweichen.'),
 'en': dict(titel='Installation guide', chip_r='Retail · online activation', chip_v='Volume · activation with MAK',
  sup={'2024': 'Microsoft supports {f} 2024 with security updates until October 2029.',
       '2021': 'Microsoft ended support for {f} 2021 in October 2026. There are no further security updates.',
       '2019': 'Microsoft ended support for {f} 2019 in October 2025. There are no further security updates.'},
  zert=('Licence certificate', 'encrypted PDF, password by SMS'),
  R=dict(ein='This guide shows you how to redeem your product key and install {p}.',
   br=[('Operating system', 'Windows 11 or Windows 10'), ('Storage', 'at least 4 GB free'), ('Microsoft account', 'existing or new, free of charge')],
   t1='1 · Redeem your product key', s1=['Open the licence certificate with your password. It contains your 25-character product key.',
    'Go to <b>{setup}</b> in your browser and sign in with your Microsoft account. If you do not have one yet, you can create it there.',
    'Enter the product key, select your country and language, and follow the on-screen instructions.'],
   t2='2 · Install {p}', s2=['Go to <b>{konto}</b> and sign in with <b>the same Microsoft account</b>.',
    'Next to {p}, select <b>Install</b>. Choose the language and the 64-bit version, then start the download.',
    'Open the downloaded file and confirm the Windows prompt with <b>Yes</b>. The installation then runs by itself.'],
   t3='3 · Start and activate', s3=['Open <b>{app}</b>. If prompted, sign in with the same Microsoft account and accept the licence agreement.',
    'Under <b>File › Account</b>, you can see that your product is activated.'],
   hin=['The licence is permanently linked to this Microsoft account. Companies should use an account they can always access.',
        'If you reinstall later, simply sign in with the account. The product key can only be redeemed once.', '{privat}', '{sup}'],
   privat='This edition is licensed for private, non-commercial use.'),
  V=dict(ein='This guide shows you how to install {p} with Microsoft’s free Office Deployment Tool. We provide the matching configuration file.',
   br=[('Operating system', '{os}'), ('Storage', 'at least 4 GB free'), ('Permissions', 'administrator on the PC')],
   t1='1 · Prepare', s1=['Uninstall older Office versions under <b>Settings › Apps</b> and restart your PC.',
    'Create the folder <b>C:\\Office</b>. Save the file <b>{datei}.xml</b> there, which you receive together with this guide.',
    'Download the <b>Office Deployment Tool</b>: {odt}. Run the file, accept the terms and select the folder <b>C:\\Office</b> as the destination.'],
   einzel='Uninstall any older version of {app}. Other Office applications on the PC can stay, but they must also be 64-bit versions.',
   t2='2 · Install {p}', s2=['Right-click <b>Start</b>, select <b>Terminal (Admin)</b> and confirm with <b>Yes</b>.{w10}',
    'Enter this line and press <b>Enter</b>:'],
   nach='{p} is downloaded directly from Microsoft and installed in the language of your Windows. Keep the window open until the installation is complete.',
   t3='3 · Activate with your product key', s3=['Open the licence certificate with your password. It contains your 25-character product key.',
    'Open <b>{app}</b>, then <b>File › Account › Change Product Key</b>. Enter the product key and complete the activation via the internet.',
    'Restart {app}. Under <b>File › Account</b>, you can see that your product is activated.'],
   hin=['You do not need a Microsoft account. This product key cannot be redeemed on office.com/setup.',
        'The product key is a MAK (Multiple Activation Key). Only use it for the number of PCs you have licensed.', '{sup}']),
  w10=' In Windows 10, the entry is called <b>Windows PowerShell (Admin)</b>.',
  os={'2024': 'Windows 11', '2021': 'Windows 11 or Windows 10', '2019': 'Windows 11 or Windows 10'},
  quelle='Sources: Microsoft Support and Microsoft Learn. Labels may differ slightly depending on the version.'),
 'el': dict(titel='Οδηγός εγκατάστασης', chip_r='Retail · ηλεκτρονική ενεργοποίηση', chip_v='Volume · ενεργοποίηση με MAK',
  sup={'2024': 'Η Microsoft παρέχει ενημερώσεις ασφαλείας για το {f} 2024 έως τον Οκτώβριο του 2029.',
       '2021': 'Η υποστήριξη της Microsoft για το {f} 2021 έληξε τον Οκτώβριο του 2026. Δεν διατίθενται πλέον ενημερώσεις ασφαλείας.',
       '2019': 'Η υποστήριξη της Microsoft για το {f} 2019 έληξε τον Οκτώβριο του 2025. Δεν διατίθενται πλέον ενημερώσεις ασφαλείας.'},
  zert=('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS'),
  R=dict(ein='Εξαργύρωση του κλειδιού προϊόντος λογισμικού (Product Key) και εγκατάσταση του {p}.',
   br=[('Λειτουργικό σύστημα', 'Windows 11 ή Windows 10'), ('Χώρος στον δίσκο', 'τουλάχιστον 4 GB'), ('Λογαριασμός Microsoft', 'υπάρχων ή νέος, δωρεάν')],
   t1='1 · Εξαργύρωση του κλειδιού προϊόντος', s1=['Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό του SMS. Εκεί θα βρείτε το κλειδί προϊόντος λογισμικού (25 χαρακτήρες).',
    'Μεταβείτε στη σελίδα <b>{setup}</b> και συνδεθείτε με τον λογαριασμό σας Microsoft. Αν δεν έχετε, μπορείτε να δημιουργήσετε έναν στην ίδια σελίδα.',
    'Πληκτρολογήστε το κλειδί, επιλέξτε χώρα και γλώσσα και ακολουθήστε τις οδηγίες στην οθόνη.'],
   t2='2 · Εγκατάσταση του {p}', s2=['Μεταβείτε στη σελίδα <b>{konto}</b> και συνδεθείτε με <b>τον ίδιο λογαριασμό Microsoft</b>.',
    'Εντοπίστε το {p} και επιλέξτε <b>Εγκατάσταση</b>. Ορίστε τη γλώσσα και την έκδοση 64 bit και ξεκινήστε τη λήψη.',
    'Ανοίξτε το αρχείο που κατεβάσατε και πατήστε <b>Ναι</b> στο μήνυμα των Windows. Η εγκατάσταση συνεχίζεται αυτόματα.'],
   t3='3 · Εκκίνηση και ενεργοποίηση', s3=['Ανοίξτε το <b>{app}</b>. Αν σας ζητηθεί, συνδεθείτε με τον ίδιο λογαριασμό Microsoft και αποδεχτείτε τους όρους της άδειας χρήσης.',
    'Στο μενού <b>Αρχείο › Λογαριασμός</b> μπορείτε να ελέγξετε ότι το προϊόν έχει ενεργοποιηθεί.'],
   hin=['Η άδεια συνδέεται μόνιμα με τον συγκεκριμένο λογαριασμό Microsoft. Οι επιχειρήσεις καλό είναι να χρησιμοποιούν εταιρικό email στο οποίο θα έχουν πάντα πρόσβαση.',
        'Για μελλοντική επανεγκατάσταση αρκεί η σύνδεση με τον λογαριασμό σας. Το κλειδί εξαργυρώνεται μόνο μία φορά.', '{privat}', '{sup}'],
   privat='Η έκδοση αυτή προορίζεται για ιδιωτική, μη εμπορική χρήση.'),
  V=dict(ein='Εγκατάσταση του {p} με το δωρεάν εργαλείο Office Deployment Tool της Microsoft. Το έτοιμο αρχείο ρυθμίσεων σας το παρέχουμε εμείς.',
   br=[('Λειτουργικό σύστημα', '{os}'), ('Χώρος στον δίσκο', 'τουλάχιστον 4 GB'), ('Δικαιώματα διαχειριστή', 'στον υπολογιστή')],
   t1='1 · Προετοιμασία', s1=['Απεγκαταστήστε παλαιότερες εκδόσεις του Office (<b>Ρυθμίσεις › Εφαρμογές</b>) και επανεκκινήστε τον υπολογιστή.',
    'Δημιουργήστε τον φάκελο <b>C:\\Office</b> και αποθηκεύστε εκεί το αρχείο <b>{datei}.xml</b> που λάβατε με τον οδηγό.',
    'Κατεβάστε το <b>Office Deployment Tool</b>: {odt}. Εκτελέστε το αρχείο, αποδεχτείτε τους όρους και επιλέξτε ως προορισμό τον φάκελο <b>C:\\Office</b>.'],
   einzel='Απεγκαταστήστε τυχόν παλαιότερη έκδοση του {app}. Οι υπόλοιπες εφαρμογές Office μπορούν να παραμείνουν, αρκεί να είναι επίσης 64 bit.',
   t2='2 · Εγκατάσταση του {p}', s2=['Κάντε δεξί κλικ στην <b>Έναρξη</b>, επιλέξτε <b>Terminal (Admin)</b> και πατήστε <b>Ναι</b>.{w10}',
    'Πληκτρολογήστε την παρακάτω γραμμή και πατήστε <b>Enter</b>:'],
   nach='Το {p} κατεβαίνει απευθείας από τη Microsoft και εγκαθίσταται στη γλώσσα των Windows σας. Αφήστε το παράθυρο ανοιχτό μέχρι να ολοκληρωθεί η εγκατάσταση.',
   t3='3 · Ενεργοποίηση', s3=['Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό του SMS. Εκεί θα βρείτε το κλειδί προϊόντος λογισμικού (Product Key).',
    'Ανοίξτε το <b>{app}</b> και μεταβείτε σε <b>Αρχείο › Λογαριασμός › Αλλαγή αριθμού-κλειδιού προϊόντος</b>. Πληκτρολογήστε το κλειδί και ολοκληρώστε την ενεργοποίηση μέσω Internet.',
    'Ανοίξτε ξανά το {app}. Στο μενού <b>Αρχείο › Λογαριασμός</b> βλέπετε ότι το προϊόν έχει ενεργοποιηθεί.'],
   hin=['Δεν χρειάζεται λογαριασμός Microsoft. Το κλειδί αυτό δεν εξαργυρώνεται στη σελίδα office.com/setup.',
        'Το κλειδί είναι τύπου MAK (Multiple Activation Key). Χρησιμοποιήστε το μόνο για όσους υπολογιστές καλύπτει η άδειά σας.', '{sup}']),
  w10=' Στα Windows 10 η επιλογή ονομάζεται <b>Windows PowerShell (Admin)</b>.',
  os={'2024': 'Windows 11', '2021': 'Windows 11 ή Windows 10', '2019': 'Windows 11 ή Windows 10'},
  quelle='Πηγές: Microsoft Support και Microsoft Learn. Οι ονομασίες ενδέχεται να διαφέρουν ελαφρώς ανάλογα με την έκδοση.'),
}
CSS3 = ('li{text-align:justify;hyphens:auto} li a{color:#0F7D70;font-weight:600} .zeile{margin:5px 0 5px 17px;padding:7px 12px;border-radius:6px;background:#1E3A8A;color:#fff;'
        'font-family:"DejaVu Sans Mono",monospace;font-size:8.6pt} .nach{margin:4px 0 0 17px;color:#5B6F6B;text-align:justify;hyphens:auto}')


def bauen(sku, lang):
    vol = sku in VOL; t = R[lang]; b = t['V' if vol else 'R']; a = TA['W-RETAIL'][lang]
    p, j, app = (VOL if vol else RETAIL)[sku][:3]; datei = VOL[sku][4] if vol else ''
    fam = 'Office' if p.startswith('Office') else app
    h = lambda s: s.format(p=e(p), w10='' if j == '2024' else t['w10'], app=app, datei=datei, os=t['os'][j], sup=t['sup'][j].format(f=fam),
                           privat=b.get('privat', '') if sku in PRIVAT else '', odt=a_(ODT, 'microsoft.com/download/details.aspx?id=49117'),
                           setup=a_('https://office.com/setup'), konto=a_('https://account.microsoft.com/services'))
    ol = lambda ti, xs, n='': '<div class="blk"><h2>%s</h2><ol>%s</ol>%s</div>' % (h(ti), ''.join('<li>%s</li>' % h(x) for x in xs), n)
    zeile = '<div class="zeile">C:\\Office\\setup.exe /configure C:\\Office\\%s.xml</div><p class="nach">%s</p>' % (datei, h(b['nach'])) if vol else ''
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(x), h(y)) for x, y in b['br'] + [t['zert']])
    nr, zus = C.kontakt(lang)
    kopf = C.band(lang, 'Microsoft %s' % (fam + ' ' + j), p, t['chip_v' if vol else 'chip_r'], t['titel'], '%s %s' % (STAND_W[lang], STAND_LTSC[lang]))
    return ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s%s</style></head><body>%s%s'
            '<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>%s%s%s'
            '<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div>'
            '<div class="blk hilfe"><h2>%s</h2><p>%s</p><div class="nr">%s%s</div><div class="nz">%s</div>'
            '<div class="ml">%s</div></div></div><p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, CSS3, C.wasserzeichen(), kopf, h(b['ein']), C.schloss(groesse='18px'), e(a['sicher']),
        e(a['brauchen_t']), kach, ol(b['t1'], ([b['einzel']] + b['s1'][1:]) if vol and fam != 'Office' else b['s1']), ol(b['t2'], b['s2'], zeile), ol(b['t3'], b['s3']), e(a['hinweis_t']),
        ''.join('<p>%s</p>' % h(x) for x in b['hin'] if h(x)), e(a['hilfe_t']), e(a['hilfe']), C.tel(), e(nr), e(zus), C.MAIL, e(t['quelle']))


def name(sku):
    return (VOL if sku in VOL else RETAIL)[sku][0].replace(' & ', '_').replace(' ', '_') + ('_Volume' if sku in VOL else '')


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); liste = []
    for s in sys.argv[2:] or list(RETAIL) + list(VOL):
        if s in VOL:
            open(os.path.join(aus, VOL[s][4] + '.xml'), 'w').write(xml(s))
        for lang in ('de', 'en', 'el'):
            n = 'Softano_Anleitung_%s_%s' % (name(s), lang)
            open(os.path.join(aus, n + '.html'), 'w').write(bauen(s, lang)); liste.append({'name': n, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
