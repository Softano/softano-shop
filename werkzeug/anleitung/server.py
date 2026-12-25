"""Installationsanleitungen Windows Server (eine A4-Seite, DE/EN/EL) - 24.12.2026.
Quellen: Microsoft Learn (Installation von Medien, upgrade-conversion-options, download-software-licenses-csp),
Dell-KB 000214039 (Essentials ab 2022 ueber das Standard-Medium). Weg C (Stergios): unsere Vollversions-ISO,
als Reserve die Umwandlung einer Testversion per DISM. ISO-Adressen: iso_links.json (srv2025/srv2022/srv2019).
Griechisch mit englischer ISO und englischen Menuenamen. Aufruf: python3 server.py <ausgabe> [SKU ...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anleitung import C, e, CSS, STAND_W, T as TA, ISO_LINKS, LINK_RUFUS
from office import _C as CSP_T, a_, ADM
STAND = {'de': '25.12.2026', 'en': '25 Dec 2026', 'el': '25.12.2026'}
ART = {'30000': ('2025', 'Standard', 16, 'CSP'), '30030': ('2025', 'Datacenter', 16, 'CSP'),
       '30020': ('2025', 'Essentials', 0, 'OEM'), '30120': ('2022', 'Essentials', 0, 'OEM'), '30170': ('2019', 'Essentials', 0, 'OEM')}
for _j, _o, _v in (('2025', 3100, '3300'), ('2022', 3110, '3310'), ('2019', 3115, '3315')):
    for _d, _e in ((0, 'Standard'), (3, 'Datacenter')):
        ART['%d0' % (_o + _d)] = (_j, _e, 16, 'OEM'); ART['%d5' % (_o + _d)] = (_j, _e, 24, 'OEM')
        ART['%d0' % (int(_v) + _d)] = (_j, _e, 16, 'Volume')
GB = {'2025': {'de': '5,2', 'en': '7.2'}, '2022': {'de': '5,5', 'en': '5.5'}, '2019': {'de': '5', 'en': '5'}}
R = {
 'de': dict(ein='Installation und Aktivierung von {p} mit Ihrem Product Key.', chip='%s · Online-Aktivierung', iso='Deutsch', s1='Die ISO-Datei ({iso}, rund {gb} GB) enthält Standard und Datacenter. Laden Sie sie über diesen Link herunter:',
  s1c=['Öffnen Sie <b>{adm}</b> und melden Sie sich als <b>Globaler Administrator</b> an. Wählen Sie unter <b>Abrechnung › Ihre Produkte</b> im Abschnitt <b>Software</b> Ihren Windows Server aus.',
       'Laden Sie unter <b>Downloads & Schlüssel</b> die ISO-Datei herunter und kopieren Sie Ihren Product Key.',
       'Erstellen Sie mit dem kostenlosen Programm {rufus} einen USB-Stick: ISO-Datei auswählen, Partitionsschema GPT, dann <b>Start</b>. Daten auf dem Stick werden überschrieben.'],
  t1c='1 · ISO und Product Key abrufen, USB-Stick erstellen', t2='2 · Windows Server installieren',
  s2=['Sichern Sie Ihre Daten. Eine Neuinstallation löscht das Ziellaufwerk. Starten Sie den Server vom USB-Stick. Das Startmenü öffnet sich je nach Hersteller meist mit F11, F12, F10 oder Esc.',
      '{start}',
      'Fragt das Setup nach einem Product Key, wählen Sie <b>Ich habe keinen Product Key</b>. Wählen Sie dann <b>{img} (Desktopdarstellung)</b>. Ohne diesen Zusatz fehlt die grafische Oberfläche.{ess}',
      'Stimmen Sie den Lizenzbedingungen zu, wählen Sie {cust}das Ziellaufwerk und starten Sie die Installation. Vergeben Sie danach ein Kennwort für den Administrator.'],
  start={'neu': 'Wählen Sie Sprache und Tastatur, dann <b>Windows Server installieren</b>, und bestätigen Sie das Löschen aller Daten.', 'alt': 'Wählen Sie Sprache und Tastatur, dann <b>Weiter</b> und <b>Jetzt installieren</b>.'},
  cust='<b>Benutzerdefiniert</b> und dann ', ess=' Essentials nutzt dasselbe Medium wie Standard.',
  t3='3 · Aktivieren',
  s3=['Verbinden Sie den Server mit dem Internet. {key}Dann: <b>{pfad}</b>, Product Key eingeben und <b>Aktivieren</b> wählen.', 'Dort sollte danach stehen, dass Windows aktiviert ist.'],
  keyz='Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. ',
  pfad={'neu': 'Start › Einstellungen › System › Aktivierung › Product Key ändern', 'alt': 'Start › Einstellungen › Update und Sicherheit › Aktivierung › Product Key ändern'},
  t4='4 · Testversion schon installiert?',
  s4='Öffnen Sie die Eingabeaufforderung als Administrator, geben Sie den Befehl mit Ihrem Key ein und starten Sie neu. Wird der Key nicht angenommen, melden Sie sich bei uns. Auf Domänencontrollern ist das nicht möglich.',
  bef='XXXXX-XXXXX-XXXXX-XXXXX-XXXXX',
  hin={'kern': 'Die Lizenz gilt für {k} Kerne, für weitere brauchen Sie Zusatzkerne.', 'cal': 'Für den Zugriff sind Windows Server CALs nötig.',
       'ess1': 'Essentials ist für einen Server mit einer CPU und höchstens 10 Kernen gedacht, für bis zu 25 Benutzer und 50 Geräte. CALs sind nicht nötig.', 'ess2': 'Windows zeigt auch nach der Aktivierung „Standard“ an. Das ist bei Essentials normal.',
       'dvd': 'Mit der Original-DVD überspringen Sie Schritt 1.'},
  quelle='Quellen: Microsoft Learn („Installieren von Windows Server“, „Upgrade- und Konvertierungsoptionen“), rufus.ie. Bezeichnungen können leicht abweichen.'),
 'en': dict(ein='Installation and activation of {p} with your product key.', chip='%s · Online activation', iso='English', s1='The ISO file ({iso}, about {gb} GB) contains both Standard and Datacenter. Download it using this link:',
  s1c=['Go to <b>{adm}</b> and sign in as a <b>Global Administrator</b>. Under <b>Billing › Your products</b>, select your Windows Server in the <b>Software</b> section.',
       'Under <b>Downloads & keys</b>, download the ISO file and copy your product key.',
       'Create a USB drive with the free program {rufus}: select the ISO file, partition scheme GPT, then <b>Start</b>. Data on the drive will be overwritten.'],
  t1c='1 · Get the ISO and product key, create a USB drive', t2='2 · Install Windows Server',
  s2=['Back up your data. A clean installation erases the target drive. Boot the server from the USB drive. Depending on the manufacturer, the boot menu usually opens with F11, F12, F10 or Esc.',
      '{start}',
      'If Setup asks for a product key, choose <b>I don’t have a product key</b>. Then select <b>{img} (Desktop Experience)</b>. Without this addition, there is no graphical interface.{ess}',
      'Accept the licence terms, select {cust}the target drive and start the installation. Then set a password for the administrator.'],
  start={'neu': 'Select your language and keyboard, then <b>Install Windows Server</b>, and confirm that everything will be deleted.', 'alt': 'Select your language and keyboard, then <b>Next</b> and <b>Install now</b>.'},
  cust='<b>Custom</b> and then ', ess=' Essentials uses the same media as Standard.',
  t3='3 · Activate',
  s3=['Connect the server to the internet. {key}Then: <b>{pfad}</b>, enter the product key and select <b>Activate</b>.', 'The page should then show that Windows is activated.'],
  keyz='Open the licence certificate with your password. ',
  pfad={'neu': 'Start › Settings › System › Activation › Change product key', 'alt': 'Start › Settings › Update & Security › Activation › Change product key'},
  t4='4 · Evaluation already installed?',
  s4='Open Command Prompt as administrator and enter the following command with your key. Then restart. If Windows does not accept the key, please contact us. Domain controllers cannot be converted.',
  bef='XXXXX-XXXXX-XXXXX-XXXXX-XXXXX',
  hin={'kern': 'The licence covers {k} cores; more cores require additional core licences.', 'cal': 'Windows Server CALs are required for access.',
       'ess1': 'Essentials is intended for one server with a single CPU and no more than 10 cores, for up to 25 users and 50 devices. CALs are not required.', 'ess2': 'Windows still shows “Standard” after activation. This is normal for Essentials.',
       'dvd': 'If you have the original DVD, skip step 1.'},
  quelle='Sources: Microsoft Learn (“Install Windows Server”, “Upgrade and conversion options”), rufus.ie. Labels may differ slightly.'),
 'el': dict(ein='Εγκατάσταση και ενεργοποίηση του {p} με το κλειδί προϊόντος λογισμικού (Product Key).', chip='%s · Online', iso='στα αγγλικά', s1='Κατεβάστε το αρχείο ISO ({iso}, περίπου {gb} GB). Περιλαμβάνει Standard και Datacenter.',
  s1c=['Μεταβείτε στη σελίδα <b>{adm}</b> και συνδεθείτε ως <b>Global Administrator</b>. Στο μενού <b>Billing › Your products</b>, στην ενότητα <b>Software</b>, επιλέξτε τον Windows Server που αγοράσατε.',
       'Στην ενότητα <b>Downloads & keys</b> κατεβάστε το αρχείο ISO και αντιγράψτε το κλειδί σας.',
       'Δημιουργήστε μονάδα USB με το δωρεάν πρόγραμμα {rufus}: επιλέξτε το ISO, σχήμα διαμερισμάτων GPT και <b>Start</b>. Τα δεδομένα της μονάδας διαγράφονται.'],
  t1c='1 · Λήψη ISO και κλειδιού, δημιουργία μονάδας USB', t2='2 · Εγκατάσταση του Windows Server',
  s2=['Δημιουργήστε αντίγραφα ασφαλείας: η εγκατάσταση διαγράφει όλα τα δεδομένα του δίσκου. Εκκινήστε τον διακομιστή από τη μονάδα USB (μενού εκκίνησης συνήθως με F11, F12, F10 ή Esc).',
      '{start}',
      'Αν σας ζητηθεί κλειδί, επιλέξτε <b>I don’t have a product key</b>. Στη συνέχεια επιλέξτε <b>{img} (Desktop Experience)</b>. Χωρίς αυτή την ένδειξη δεν υπάρχει γραφικό περιβάλλον.{ess}',
      'Αποδεχτείτε τους όρους άδειας χρήσης, επιλέξτε {cust}τη μονάδα προορισμού και ξεκινήστε την εγκατάσταση. Στο τέλος ορίστε κωδικό πρόσβασης για τον διαχειριστή.'],
  start={'neu': 'Η εγκατάσταση γίνεται στα αγγλικά. Επιλέξτε πληκτρολόγιο, <b>Install Windows Server</b> και επιβεβαιώστε τη διαγραφή.', 'alt': 'Η εγκατάσταση γίνεται στα αγγλικά. Επιλέξτε πληκτρολόγιο και πατήστε <b>Next</b> και <b>Install now</b>.'},
  cust='<b>Custom</b> και μετά ', ess=' Η έκδοση Essentials χρησιμοποιεί το ίδιο μέσο με τη Standard.',
  t3='3 · Ενεργοποίηση',
  s3=['Συνδέστε τον διακομιστή στο Internet. {key}Μεταβείτε σε <b>{pfad}</b>, πληκτρολογήστε το κλειδί και πατήστε <b>Activate</b>.', 'Στην ίδια σελίδα θα εμφανιστεί ότι τα Windows είναι ενεργοποιημένα.'],
  keyz='Ανοίξτε το πιστοποιητικό με τον κωδικό του SMS. ',
  pfad={'neu': 'Start › Settings › System › Activation › Change product key', 'alt': 'Start › Settings › Update & Security › Activation › Change product key'},
  t4='4 · Έχετε ήδη τη δοκιμαστική έκδοση;',
  s4='Ανοίξτε το Command Prompt ως διαχειριστής, εκτελέστε την παρακάτω εντολή με το κλειδί σας και επανεκκινήστε. Αν το κλειδί δεν γίνει δεκτό, επικοινωνήστε μαζί μας. Η μετατροπή δεν υποστηρίζεται σε domain controller.',
  bef='XXXXX-XXXXX-XXXXX-XXXXX-XXXXX',
  hin={'kern': 'Η άδεια καλύπτει {k} πυρήνες, για περισσότερους απαιτούνται πρόσθετες.', 'cal': 'Για την πρόσβαση απαιτούνται CAL.',
       'ess1': 'Η έκδοση Essentials προορίζεται για έναν διακομιστή με μία CPU και έως 10 πυρήνες, για έως 25 χρήστες και 50 συσκευές. Δεν απαιτούνται CAL.', 'ess2': 'Τα Windows εμφανίζουν «Standard» και μετά την ενεργοποίηση. Για την Essentials αυτό είναι φυσιολογικό.',
       'dvd': 'Με το πρωτότυπο DVD παραλείψτε το βήμα 1.'},
  quelle='Πηγές: Microsoft Learn (εγκατάσταση και μετατροπή εκδόσεων του Windows Server) και rufus.ie. Οι ονομασίες των μενού αναφέρονται στα αγγλικά.'),
}
CSS5 = ('li{text-align:justify;hyphens:auto} li a{color:#0F7D70;font-weight:600} .ein{text-align:justify;hyphens:auto} .um{margin:4px 0 0;color:#5B6F6B;text-align:justify;hyphens:auto} '
        '.zeile{margin:5px 0 0;padding:5px 11px;border-radius:6px;background:#1E3A8A;color:#fff;font-family:"DejaVu Sans Mono",monospace;font-size:7.8pt}')


def bauen(sku, lang):
    j, ed, k, kan = ART[sku]; t = R[lang]; a = TA['W10-LTSC'][lang]; csp = kan == 'CSP'; c = CSP_T[lang]; ess = ed == 'Essentials'
    neu = 'neu' if j == '2025' else 'alt'; ui = 'de' if lang == 'de' else 'en'; h = t['hin']
    p = 'Windows Server %s %s%s' % (j, ed, ' %d-Core' % k if k else '')
    fm = dict(p=e(p), adm=a_(ADM), rufus=a_(LINK_RUFUS, 'rufus.ie'), img='Windows Server %s %s' % (j, 'Standard' if ess else ed), start=t['start'][neu], cust='' if neu == 'neu' else t['cust'],
              ess=t['ess'] if ess else '', key='' if csp else t['keyz'], pfad=e(t['pfad'][neu]), iso=t['iso'], gb=GB[j][ui].replace('.', '.' if lang == 'en' else ','), k=k)
    f = lambda s: s.format(**fm)
    ol = lambda ti, xs: '<div class="blk"><h2>%s</h2><ol>%s</ol></div>' % (e(ti), ''.join('<li>%s</li>' % f(x) for x in xs))
    br = [tuple(x) for x in a['brauchen']]
    if j == '2025' and ui == 'en' and not csp: br[0] = (br[0][0], br[0][1].replace('8 GB', '16 GB'))   # ISO 7,2 GB
    if csp: br[3] = c['rolle']
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(x), e(y)) for x, y in br)
    if csp:
        b1 = ol(t['t1c'], t['s1c'])
    else:
        u = e(json.load(open(ISO_LINKS))['srv' + j][ui])
        wege = ''.join('<div class="weg"><b>%s</b>%s</div>' % (e(x), e(y)) for x, y in a['s1_wege']).replace('rufus.ie', '<a href="%s">rufus.ie</a>' % LINK_RUFUS)
        b1 = ('<div class="blk"><h2>%s</h2><p class="ein" style="margin-top:5px">%s</p><div class="link"><a class="iso" href="%s">%s</a></div><div class="wege">%s</div></div>'
              % (e(a['s1_t']), e(f(a['s1_text'] if ess else t['s1'])), u, u, wege))
    b34 = ol(t['t3'], t['s3'])
    if not ess:
        b34 += ('<div class="blk"><h2>%s</h2><p class="um">%s</p><div class="zeile">DISM /online /Set-Edition:Server%s /ProductKey:%s /AcceptEula</div></div>'
                % (e(t['t4']), e(t['s4']), ed, t['bef']))
    hin = ([h['ess1'], h['ess2']] if ess else [h['kern'], h['cal']]) + ([h['dvd']] if kan == 'OEM' else []) + ([c['neu']] if csp else [])
    ein = f(t['ein'])
    nr, zus = C.kontakt(lang)
    if ess:
        unten = ('<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div><div class="blk hilfe"><h2>%s</h2><p>%s</p>'
                 '<div class="nr">%s%s</div><div class="nz">%s</div><div class="ml">%s</div></div></div>') % (
                 e(a['hinweis_t']), ''.join('<p>%s</p>' % f(x) for x in hin), e(a['hilfe_t']), e(a['hilfe']), C.tel(), e(nr), e(zus), C.MAIL)
    else:   # Platz fuer Schritt 4: Hinweise in die Einleitung, Hilfe als flache Zeile (wie Windows 10 LTSC)
        ein += ' ' + ' '.join(f(x) for x in hin)
        unten = ('<div class="blk hilfe"><h2>%s</h2><div class="hz"><p>%s</p><div><div class="nr">%s%s</div><div class="nz">%s</div>'
                 '<div class="ml">%s</div></div></div></div>') % (e(a['hilfe_t']), e(a['hilfe']), C.tel(), e(nr), e(zus), C.MAIL)
    sicher = c['sicher'].format(was=c['key']) if csp else a['sicher']
    kopf = C.band(lang, 'Microsoft Windows Server %s' % j, p, 'CSP · Admin Center' if csp else t['chip'] % kan, a['titel'], '%s %s' % (STAND_W[lang], STAND[lang]))
    return ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s%s</style></head><body>%s%s'
            '<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>%s%s%s'
            '%s<p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, CSS5, C.wasserzeichen(), kopf, ein, C.schloss(groesse='18px'), e(sicher), e(a['brauchen_t']), kach,
        b1, ol(t['t2'], t['s2']), b34, unten, e(t['quelle']))


def name(sku):
    j, ed, k, kan = ART[sku]
    return 'Windows_Server_%s_%s%s_%s' % (j, ed, '_%d-Core' % k if k else '', kan)


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); liste = []
    for s in sys.argv[2:] or [x for x in ART if x != '30170']:   # 30170: Essentials 2019 braucht ein eigenes Medium
        for lang in ('de', 'en', 'el'):
            n = 'Softano_Anleitung_%s_%s' % (name(s), lang)
            open(os.path.join(aus, n + '.html'), 'w').write(bauen(s, lang)); liste.append({'name': n, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
