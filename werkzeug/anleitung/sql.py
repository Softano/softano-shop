"""Installationsanleitungen SQL Server (eine A4-Seite, DE/EN/EL) - 24.12.2026.
Quellen: Microsoft Learn (Installationsassistent, Upgrade auf eine andere Edition, Systemanforderungen),
Microsoft Evaluation Center, Dell-KB 000133149. Medium: Microsofts Evaluation-Medium, der Product Key wird
schon beim Setup eingegeben; laufende Testversionen per Edition Upgrade. CSP: Medium und Key im Admin Center.
Griechisch mit englischen Menuenamen (SQL Server gibt es nicht auf Griechisch).
Aufruf: python3 sql.py <ausgabe> [SKU ...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anleitung import C, e, CSS, STAND_W, T as TA
from office import _C as CSP_T, a_, ADM
STAND = {'de': '24.12.2026', 'en': '24 Dec 2026', 'el': '24.12.2026'}
# SKU: (Jahr, Edition, Modell, Kanal)
ART = {'30200': ('2025', 'Standard', '', 'CSP'), '30210': ('2025', 'Standard', '2-Core', 'CSP'), '30220': ('2025', 'Enterprise', '2-Core', 'CSP'),
       '31230': ('2022', 'Standard', '', 'OEM'), '31240': ('2022', 'Standard', '2-Core', 'OEM'), '32200': ('2025', 'Standard', '', 'Retail'),
       '33200': ('2025', 'Standard', '', 'Volume'), '33210': ('2025', 'Standard', '2-Core', 'Volume'), '33220': ('2025', 'Enterprise', '2-Core', 'Volume'),
       '33230': ('2022', 'Standard', '', 'Volume'), '33240': ('2022', 'Standard', '2-Core', 'Volume'), '33250': ('2022', 'Enterprise', '2-Core', 'Volume'),
       '33260': ('2019', 'Standard', '', 'Volume'), '33270': ('2019', 'Standard', '2-Core', 'Volume'), '33280': ('2019', 'Enterprise', '2-Core', 'Volume')}
OS = {'2025': '2019', '2022': '2016', '2019': '2016'}
EVAL = 'https://www.microsoft.com/evalcenter/evaluate-sql-server-%s'
R = {
 'de': dict(titel='Installationsanleitung', chip='%s · Product Key im Setup',
  ein='So installieren Sie {p} und geben Ihren Product Key direkt im Setup ein.',
  br=[('Server', 'Windows Server {os} oder neuer'), ('Speicher', '6 GB frei, 4 GB RAM empfohlen'), ('Rechte', 'Administrator auf dem Server')],
  zert=('Lizenzzertifikat', 'verschlüsseltes PDF, Passwort per SMS'),
  t1='1 · SQL Server herunterladen',
  s1=['Öffnen Sie {link}, registrieren Sie sich und laden Sie die Datei (EXE) herunter. Microsoft stellt das Installationsmedium als Testversion bereit. Mit Ihrem Product Key installieren Sie daraus die Vollversion.',
      'Starten Sie die Datei und wählen Sie <b>Medien herunterladen</b> (<b>Download Media</b>), Ihre Sprache und <b>ISO</b>. Auf einem englischen Windows Server wählen Sie Englisch.'],
  t1c='1 · Installationsmedium und Product Key abrufen',
  s1c=['Öffnen Sie <b>{adm}</b> und melden Sie sich als <b>Globaler Administrator</b> an. Wählen Sie unter <b>Abrechnung › Ihre Produkte</b> im Abschnitt <b>Software</b> Ihren SQL Server aus.',
       'Laden Sie unter <b>Downloads & Schlüssel</b> die ISO-Datei herunter. Wird dort ein Product Key angezeigt, kopieren Sie ihn.'],
  t2='2 · Installieren und Product Key eingeben',
  s2=['Öffnen Sie die ISO-Datei per Doppelklick und starten Sie <b>setup.exe</b>. Wählen Sie im <b>SQL Server-Installationscenter</b> links <b>Installation</b>, dann <b>Neue eigenständige SQL Server-Installation</b>.',
      '{key}', '{azure}Wählen Sie bei der <b>Featureauswahl</b> mindestens <b>Datenbank-Engine-Dienste</b>.',
      'Klicken Sie bei der <b>Konfiguration der Datenbank-Engine</b> auf <b>Aktuellen Benutzer hinzufügen</b>. Starten Sie danach die Installation. Am Ende steht der Status <b>Erfolgreich</b>.'],
  key='Öffnen Sie das Lizenzzertifikat. Wählen Sie im Setup <b>Product Key eingeben</b> und tragen Sie Ihren Key ein.{nur}',
  keyc='Wählen Sie im Setup <b>Product Key eingeben</b>. Oft ist der Key schon eingetragen, sonst fügen Sie ihn aus dem Admin Center ein.{nur}',
  nur=' Geben Sie an, dass Sie nur eine SQL Server-Lizenz haben (ohne Software Assurance).',
  azure='Entfernen Sie das Häkchen bei <b>Azure-Erweiterung für SQL Server</b>, wenn Sie Azure nicht nutzen. ',
  t3='3 · Testversion läuft schon?',
  s3=['Starten Sie <b>setup.exe</b> und wählen Sie <b>Wartung › Edition-Upgrade</b>.', 'Geben Sie den Product Key ein, wählen Sie die Instanz und klicken Sie auf <b>Upgrade</b>. Die Dienste starten dabei neu, planen Sie eine kurze Unterbrechung ein.'],
  t4='4 · Edition prüfen',
  s4=['Wählen Sie im <b>SQL Server-Installationscenter</b> links <b>Tools</b> und dort den Bericht über die installierten SQL Server-Features.', 'In der Spalte „Edition“ steht <b>{ed} Edition</b>, nicht „Evaluation“.'],
  hin=['Ohne Product Key läuft die Testversion nach 180 Tagen ab.', '{core}', 'Das Verwaltungsprogramm SQL Server Management Studio (SSMS) laden Sie kostenlos bei Microsoft herunter.'],
  hinc=['{neu}', '{core}', 'SQL Server Management Studio (SSMS) laden Sie kostenlos bei Microsoft herunter.'],
  core={'2-Core': 'Lizenzieren Sie alle Kerne des Servers, mindestens vier (zwei 2-Core-Pakete). CALs sind nicht nötig.', '': 'Jeder Benutzer oder jedes Gerät mit Zugriff braucht eine SQL Server CAL.',
        'R': 'Zehn CALs sind enthalten. Für weitere Benutzer oder Geräte brauchen Sie zusätzliche SQL Server CALs.'},
  quelle='Quellen: Microsoft Learn („SQL Server mit dem Installations-Assistenten installieren“, „Upgrade auf eine andere Edition“). Bezeichnungen können leicht abweichen.'),
 'en': dict(titel='Installation guide', chip='%s · Product key in Setup',
  ein='This guide shows you how to install {p} and enter your product key directly in Setup.',
  br=[('Server', 'Windows Server {os} or later'), ('Storage', '6 GB free, 4 GB RAM recommended'), ('Permissions', 'administrator on the server')],
  zert=('Licence certificate', 'encrypted PDF, password by SMS'),
  t1='1 · Download SQL Server',
  s1=['Go to {link}, register and download the file (EXE). Microsoft provides the installation media as an evaluation version. With your product key, you install the full version from it.',
      'Run the file and select <b>Download Media</b>, your language and <b>ISO</b>.'],
  t1c='1 · Get the installation media and product key',
  s1c=['Go to <b>{adm}</b> and sign in as a <b>Global Administrator</b>. Under <b>Billing › Your products</b>, select your SQL Server in the <b>Software</b> section.',
       'Under <b>Downloads & keys</b>, download the ISO file. If a product key is shown there, copy it.'],
  t2='2 · Install and enter the product key',
  s2=['Double-click the ISO file and run <b>setup.exe</b>. In the <b>SQL Server Installation Center</b>, select <b>Installation</b> on the left, then <b>New SQL Server standalone installation</b>.',
      '{key}', '{azure}On the <b>Feature Selection</b> page, select at least <b>Database Engine Services</b>.',
      'On the <b>Database Engine Configuration</b> page, select <b>Add Current User</b>. Then start the installation. At the end, the status should be <b>Successful</b>.'],
  key='Open the licence certificate. In Setup, select <b>Enter the product key</b> and type in your key.{nur}',
  keyc='In Setup, select <b>Enter the product key</b>. The key is often already filled in; if not, paste it from the admin center.{nur}',
  nur=' Indicate that you have a SQL Server license only (without Software Assurance).',
  azure='Clear the <b>Azure Extension for SQL Server</b> check box if you do not use Azure. ',
  t3='3 · Already running an evaluation?',
  s3=['Run <b>setup.exe</b> and select <b>Maintenance › Edition Upgrade</b>.', 'Enter the product key, select the instance and then <b>Upgrade</b>. The services restart during this step, so plan for a short interruption.'],
  t4='4 · Check the edition',
  s4=['In the <b>SQL Server Installation Center</b>, select <b>Tools</b> on the left, then <b>Installed SQL Server features discovery report</b>.', 'The “Edition” column should show <b>{ed} Edition</b>, not “Evaluation”.'],
  hin=['Without a product key, the evaluation version expires after 180 days.', '{core}', 'SQL Server Management Studio (SSMS), the management tool, is available from Microsoft free of charge.'],
  hinc=['{neu}', '{core}', 'SQL Server Management Studio (SSMS) is available from Microsoft free of charge.'],
  core={'2-Core': 'License all cores of the server, at least four (two 2-core packs). CALs are not required.', '': 'Every user or device with access needs a SQL Server CAL.',
        'R': 'Ten CALs are included. Additional users or devices need further SQL Server CALs.'},
  quelle='Sources: Microsoft Learn (“Install SQL Server from the Installation Wizard”, “Upgrade to a different edition”). Labels may differ slightly.'),
 'el': dict(titel='Οδηγός εγκατάστασης', chip='%s · Product Key',
  ein='Εγκατάσταση του {p} με καταχώριση του κλειδιού προϊόντος λογισμικού (Product Key) κατά την εγκατάσταση.',
  br=[('Διακομιστής', 'Windows Server {os} ή νεότερος'), ('Χώρος και μνήμη', '6 GB στον δίσκο, συνιστώνται 4 GB RAM'), ('Δικαιώματα', 'διαχειριστή στον διακομιστή')],
  zert=('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS'),
  t1='1 · Λήψη του SQL Server',
  s1=['Μεταβείτε στη σελίδα {link}, εγγραφείτε και κατεβάστε το αρχείο EXE. Η Microsoft διαθέτει το μέσο εγκατάστασης ως δοκιμαστική έκδοση. Με το κλειδί σας εγκαθιστάτε από αυτό την πλήρη έκδοση.',
      'Εκτελέστε το αρχείο, πατήστε <b>Download Media</b> και επιλέξτε γλώσσα <b>English</b> και μορφή <b>ISO</b>.'],
  t1c='1 · Λήψη του μέσου εγκατάστασης και του κλειδιού',
  s1c=['Μεταβείτε στη σελίδα <b>{adm}</b> και συνδεθείτε ως <b>Global Administrator</b>. Στο μενού <b>Billing › Your products</b>, στην ενότητα <b>Software</b>, επιλέξτε τον SQL Server που αγοράσατε.',
       'Στην ενότητα <b>Downloads & keys</b> κατεβάστε το αρχείο ISO. Αν εμφανίζεται εκεί κλειδί προϊόντος, αντιγράψτε το.'],
  t2='2 · Εγκατάσταση και καταχώριση του κλειδιού',
  s2=['Ανοίξτε το αρχείο ISO με διπλό κλικ και εκτελέστε το <b>setup.exe</b>. Στο <b>SQL Server Installation Center</b> επιλέξτε <b>Installation</b> και μετά <b>New SQL Server standalone installation</b>.',
      '{key}', '{azure}Στη σελίδα <b>Feature Selection</b> επιλέξτε τουλάχιστον <b>Database Engine Services</b>.',
      'Στη σελίδα <b>Database Engine Configuration</b> πατήστε <b>Add Current User</b> και ξεκινήστε την εγκατάσταση. Στο τέλος θα εμφανιστεί η ένδειξη <b>Successful</b>.'],
  key='Ανοίξτε το πιστοποιητικό άδειας χρήσης. Στην εγκατάσταση επιλέξτε <b>Enter the product key</b> και πληκτρολογήστε το κλειδί σας.{nur}',
  keyc='Στην εγκατάσταση επιλέξτε <b>Enter the product key</b>. Συχνά το κλειδί είναι ήδη συμπληρωμένο, διαφορετικά επικολλήστε το από το admin center.{nur}',
  nur=' Δηλώστε ότι διαθέτετε μόνο άδεια SQL Server, χωρίς Software Assurance.',
  azure='Αν δεν χρησιμοποιείτε το Azure, αποεπιλέξτε το <b>Azure Extension for SQL Server</b>. ',
  t3='3 · Έχετε ήδη τη δοκιμαστική έκδοση;',
  s3=['Εκτελέστε το <b>setup.exe</b> και επιλέξτε <b>Maintenance › Edition Upgrade</b>.', 'Καταχωρίστε το κλειδί, επιλέξτε το instance και πατήστε <b>Upgrade</b>. Οι υπηρεσίες επανεκκινούνται, οπότε προγραμματίστε μια σύντομη διακοπή.'],
  t4='4 · Έλεγχος της έκδοσης',
  s4=['Στο <b>SQL Server Installation Center</b> επιλέξτε <b>Tools</b> και μετά <b>Installed SQL Server features discovery report</b>.', 'Στη στήλη «Edition» πρέπει να εμφανίζεται <b>{ed} Edition</b> και όχι «Evaluation».'],
  hin=['Χωρίς κλειδί, η δοκιμαστική έκδοση λήγει μετά από 180 ημέρες.', '{core}', 'Το εργαλείο διαχείρισης SQL Server Management Studio (SSMS) διατίθεται δωρεάν από τη Microsoft.'],
  hinc=['{neu}', '{core}', 'Το SQL Server Management Studio (SSMS) διατίθεται δωρεάν από τη Microsoft.'],
  core={'2-Core': 'Απαιτείται άδεια για όλους τους πυρήνες του διακομιστή, τουλάχιστον τέσσερις (δύο πακέτα 2-Core). Δεν απαιτούνται CAL.', '': 'Κάθε χρήστης ή συσκευή με πρόσβαση χρειάζεται SQL Server CAL.',
        'R': 'Περιλαμβάνονται δέκα CAL. Για περισσότερους χρήστες ή συσκευές απαιτούνται πρόσθετες SQL Server CAL.'},
  quelle='Πηγές: Microsoft Learn (εγκατάσταση και αναβάθμιση έκδοσης του SQL Server). Οι ονομασίες των μενού αναφέρονται στα αγγλικά.'),
}
CSS4 = 'li{text-align:justify;hyphens:auto} li a{color:#0F7D70;font-weight:600}'


def bauen(sku, lang):
    j, ed, mod, kan = ART[sku]; t = R[lang]; a = TA['W-RETAIL'][lang]; csp = kan == 'CSP'; c = CSP_T[lang]
    p = 'SQL Server %s %s%s' % (j, ed, ' ' + mod if mod else '')
    nur = '' if j == '2019' else t['nur']
    fm = dict(p=e(p), os=OS[j], link=a_(EVAL % j), adm=a_(ADM), ed=ed, neu=c['neu'], azure='' if j == '2019' else t['azure'],
              core=t['core']['R' if kan == 'Retail' else mod], key=t['keyc' if csp else 'key'].format(nur=nur))
    f = lambda s: s.format(**fm)
    ol = lambda ti, xs: '<div class="blk"><h2>%s</h2><ol>%s</ol></div>' % (e(ti), ''.join('<li>%s</li>' % f(x) for x in xs))
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(x), e(f(y))) for x, y in t['br'] + [c['rolle'] if csp else t['zert']])
    sicher = c['sicher'].format(was=c['key']) if csp else a['sicher']
    nr, zus = C.kontakt(lang)
    kopf = C.band(lang, 'Microsoft SQL Server %s' % j, p, c['chip'] if csp else t['chip'] % kan, t['titel'], '%s %s' % (STAND_W[lang], STAND[lang]))
    return ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s%s</style></head><body>%s%s'
            '<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>%s%s<div class="zwei">%s%s</div>'
            '<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div>'
            '<div class="blk hilfe"><h2>%s</h2><p>%s</p><div class="nr">%s%s</div><div class="nz">%s</div>'
            '<div class="ml">%s</div></div></div><p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, CSS4, C.wasserzeichen(), kopf, f(t['ein']), C.schloss(groesse='18px'), e(sicher), e(a['brauchen_t']), kach,
        ol(t['t1c' if csp else 't1'], t['s1c' if csp else 's1']), ol(t['t2'], t['s2']), ol(t['t3'], t['s3']), ol(t['t4'], t['s4']), e(a['hinweis_t']),
        ''.join('<p>%s</p>' % f(x) for x in t['hinc' if csp else 'hin']), e(a['hilfe_t']), e(a['hilfe']), C.tel(), e(nr), e(zus), C.MAIL, e(t['quelle']))


def name(sku):
    j, ed, mod, kan = ART[sku]
    return 'SQL_Server_%s_%s%s_%s' % (j, ed, '_' + mod if mod else '', kan)


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); liste = []
    for s in sys.argv[2:] or list(ART):
        for lang in ('de', 'en', 'el'):
            n = 'Softano_Anleitung_%s_%s' % (name(s), lang)
            open(os.path.join(aus, n + '.html'), 'w').write(bauen(s, lang)); liste.append({'name': n, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
