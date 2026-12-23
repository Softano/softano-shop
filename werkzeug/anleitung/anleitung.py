"""Installationsanleitungen (PDF) für Software-Artikel — 20.12.2026.

Eine Anleitung je Produktgruppe und Aktivierungsweg, je Sprache eine Datei.
Gestaltung nach dem Softano-CI-Baustein ../ci/ci.py (eine A4-Seite).
Druck: ../ci/render.js mit liste.json (name, fuss).
"""
import json, os, sys, datetime
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'ci'))
import ci as C
e = C.e
STAND = {'de': '20.12.2026', 'en': '20 Dec 2026', 'el': '23.12.2026'}
STAND_LTSC = {'de': '23.12.2026', 'en': '23 Dec 2026', 'el': '23.12.2026'}

# ---------------------------------------------------------------- Texte
# Gruppe W-RETAIL: Windows Home / Pro / Pro for Workstations, Online-Aktivierung
T = {}
T['W-RETAIL'] = {
 'de': dict(
  titel='Installationsanleitung',
  einleitung='So laden Sie Windows bei Microsoft herunter, installieren es und aktivieren es mit '
             'Ihrem Product Key.',
  sicher='Ihren Product Key erhalten Sie in einer separaten E-Mail als AES-256-verschlüsseltes '
         'PDF-Lizenzzertifikat, das Passwort dazu getrennt per SMS. Ihr Product Key steht '
         'nie lesbar in einer E-Mail. Ohne das Passwort aus der SMS kann ihn niemand aus Ihrem Postfach '
         'auslesen – auch kein Bot und kein KI-Programm.',
  brauchen_t='Das brauchen Sie',
  brauchen=[('USB-Stick', 'mindestens 8 GB'),
            ('Internet', 'für Download und Aktivierung'),
            ('Rechte', 'Administratorkonto am PC'),
            ('Lizenzzertifikat', 'verschlüsseltes PDF, Passwort per SMS')],
  s1_t='1 · Windows bei Microsoft herunterladen',
  s1_text='Laden Sie Windows ausschließlich von der offiziellen Microsoft-Seite herunter:',
  s1_wege=[('Installationsmedien erstellen', 'Empfohlen. Das Media Creation Tool erstellt einen '
            'bootfähigen USB-Stick für eine Neuinstallation. Vorhandene Daten auf dem USB-Stick '
            'werden dabei überschrieben.'),
           ('Installations-Assistent', 'Für das Upgrade eines bereits installierten Windows auf '
            'diesem PC.'),
           ('Datenträgerimage (ISO)', 'Für virtuelle Maschinen oder eigene Installationswerkzeuge.')],
  s2_t='2 · Windows installieren',
  s2=['Sichern Sie Ihre Daten. Eine Neuinstallation löscht das Ziellaufwerk.',
      'Stecken Sie den USB-Stick ein, starten Sie den PC neu und starten Sie vom USB-Stick. Das '
      'Startmenü öffnet sich je nach Hersteller meist mit F12, F11, F8 oder Esc.',
      'Wählen Sie Sprache und Tastatur, dann <b>Windows {v} installieren</b>, und bestätigen Sie, dass '
      'dabei alle Daten auf dem PC gelöscht werden.',
      'Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort und geben Sie den Product Key ein, wenn '
      'Windows danach fragt. Windows wählt dann selbst die richtige Edition. Alternativ: '
      '<b>Ich habe keinen Product Key</b> und anschließend <b>{edition}</b> auswählen.',
      'Stimmen Sie den Lizenzbedingungen zu, wählen Sie das Ziellaufwerk und folgen Sie den '
      'Anweisungen.'],
  s3_t='3 · Windows aktivieren',
  s3=['Haben Sie den Product Key schon bei der Installation eingegeben, aktiviert sich Windows '
      'automatisch, sobald der PC mit dem Internet verbunden ist.',
      'Sonst: <b>{pfad}</b>, Product Key eingeben und <b>Aktivieren</b> wählen.',
      'Unter <b>{pfad_kurz}</b> sollte danach „Aktiv“ stehen.'],
  hinweis_t='Gut zu wissen',
  hinweise=['{upgrade}', '{zusatz}'],
  hilfe_t='Wir helfen Ihnen',
  hilfe='Bei Fragen zur Installation oder Aktivierung erreichen Sie uns auf Deutsch oder Englisch. '
        'Halten Sie bitte Ihre Bestellnummer bereit.',
  quelle='Quelle der Schritte: Microsoft, Download-Seite und Support-Artikel „Windows aktivieren“. '
         'Bezeichnungen können je nach Windows-Version leicht abweichen.',
 ),
 'en': dict(
  titel='Installation guide',
  einleitung='This guide shows you how to download Windows from Microsoft, install it and activate it '
             'with your product key.',
  sicher='You will receive your product key in a separate email as an AES-256-encrypted PDF licence '
         'certificate, with the password sent separately by text message (SMS). Your product key is never '
         'readable in an email. Without the password from the SMS, nobody can read it from your '
         'mailbox – not even a bot or an AI program.',
  brauchen_t='What you need',
  brauchen=[('USB flash drive', 'at least 8 GB'),
            ('Internet', 'for download and activation'),
            ('Permissions', 'administrator account on the PC'),
            ('Licence certificate', 'encrypted PDF, password by SMS')],
  s1_t='1 · Download Windows from Microsoft',
  s1_text='Download Windows only from the official Microsoft website:',
  s1_wege=[('Create installation media', 'Recommended. The Media Creation Tool creates a bootable USB '
            'flash drive for a clean installation. Any existing data on the USB drive will be '
            'overwritten.'),
           ('Installation Assistant', 'For upgrading a version of Windows that is already installed '
            'on this PC.'),
           ('Disk image (ISO)', 'For virtual machines or your own deployment tools.')],
  s2_t='2 · Install Windows',
  s2=['Back up your data. A clean installation erases the target drive.',
      'Insert the USB drive, restart the PC and boot from the USB drive. Depending on the manufacturer, '
      'the boot menu usually opens with F12, F11, F8 or Esc.',
      'Select your language and keyboard, then <b>Install Windows {v}</b>, and confirm that all data on '
      'the PC will be deleted.',
      'Open the licence certificate with your password and enter the product key when Windows asks for '
      'it. Windows then selects the correct edition automatically. Alternatively, choose '
      '<b>I don’t have a product key</b> and then select <b>{edition}</b>.',
      'Accept the licence terms, select the target drive and follow the instructions.'],
  s3_t='3 · Activate Windows',
  s3=['If you entered the product key during installation, Windows activates automatically as soon as '
      'the PC is connected to the internet.',
      'Otherwise: <b>{pfad}</b>, enter the product key and select <b>Activate</b>.',
      'Under <b>{pfad_kurz}</b>, the activation state should then show “Active”.'],
  hinweis_t='Good to know',
  hinweise=['{upgrade}', '{zusatz}'],
  hilfe_t='We are here to help',
  hilfe='If you have any questions about installation or activation, you can reach us in English or '
        'Greek. Please have your order number ready.',
  quelle='Source of the steps: Microsoft, download page and support article “Activate Windows”. '
         'Labels may differ slightly depending on the Windows version.',
 ),
 'el': dict(
  titel='Οδηγός εγκατάστασης',
  einleitung='Λήψη και εγκατάσταση των Windows και ενεργοποίηση με το κλειδί προϊόντος λογισμικού (Product Key).',
  sicher='Το κλειδί προϊόντος λογισμικού αποστέλλεται σε ξεχωριστό email, σε κρυπτογραφημένο πιστοποιητικό '
         'άδειας χρήσης PDF (AES-256), και ο κωδικός ανοίγματος χωριστά με SMS. Έτσι δεν εμφανίζεται ποτέ '
         'αναγνώσιμο σε email: χωρίς τον κωδικό του SMS κανείς δεν μπορεί να το διαβάσει – ούτε bot '
         'ούτε πρόγραμμα τεχνητής νοημοσύνης.',
  brauchen_t='Τι θα χρειαστείτε',
  brauchen=[('Μονάδα flash USB', 'τουλάχιστον 8 GB'),
            ('Σύνδεση στο Internet', 'για λήψη και ενεργοποίηση'),
            ('Δικαιώματα διαχειριστή', 'στον υπολογιστή'),
            ('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS')],
  s1_t='1 · Λήψη των Windows από τη Microsoft',
  s1_text='Κατεβάστε τα Windows μόνο από την επίσημη ιστοσελίδα της Microsoft:',
  s1_wege=[('Δημιουργία μέσων εγκατάστασης', 'Συνιστάται. Το Media Creation Tool δημιουργεί μονάδα flash USB '
            'για καθαρή εγκατάσταση. Τα δεδομένα της μονάδας USB διαγράφονται.'),
           ('Βοηθός εγκατάστασης', 'Για αναβάθμιση της υπάρχουσας εγκατάστασης των Windows στον υπολογιστή σας.'),
           ('Εικόνα δίσκου (ISO)', 'Για εικονικές μηχανές ή δικά σας εργαλεία εγκατάστασης.')],
  s2_t='2 · Εγκατάσταση των Windows',
  s2=['Δημιουργήστε αντίγραφα ασφαλείας: η καθαρή εγκατάσταση διαγράφει όλα τα δεδομένα του δίσκου.',
      'Συνδέστε τη μονάδα USB και επανεκκινήστε τον υπολογιστή από αυτήν (το μενού εκκίνησης ανοίγει '
      'συνήθως με F12, F11, F8 ή Esc, ανάλογα με τον κατασκευαστή).',
      'Επιλέξτε γλώσσα και διάταξη πληκτρολογίου, ξεκινήστε την εγκατάσταση των Windows {v} και '
      'επιβεβαιώστε τη διαγραφή των δεδομένων.',
      'Ανοίξτε το πιστοποιητικό με τον κωδικό του SMS και πληκτρολογήστε το κλειδί προϊόντος '
      'λογισμικού όταν σας ζητηθεί. Τα Windows επιλέγουν αυτόματα τη σωστή έκδοση. Εναλλακτικά, επιλέξτε '
      '<b>Δεν έχω αριθμό-κλειδί προϊόντος</b> και στη συνέχεια <b>{edition}</b>.',
      'Αποδεχτείτε τους όρους άδειας χρήσης, επιλέξτε τη μονάδα προορισμού και ακολουθήστε τις οδηγίες '
      'στην οθόνη.'],
  s3_t='3 · Ενεργοποίηση των Windows',
  s3=['Αν πληκτρολογήσατε το κλειδί προϊόντος λογισμικού κατά την εγκατάσταση, τα Windows ενεργοποιούνται '
      'αυτόματα μόλις ο υπολογιστής συνδεθεί στο Internet.',
      'Διαφορετικά, μεταβείτε σε <b>{pfad}</b>, πληκτρολογήστε το κλειδί προϊόντος λογισμικού και '
      'επιλέξτε <b>Ενεργοποίηση</b>.',
      'Στην ενότητα <b>{pfad_kurz}</b> θα εμφανίζεται η ένδειξη ότι τα Windows είναι ενεργοποιημένα.'],
  hinweis_t='Χρήσιμες πληροφορίες',
  hinweise=['{upgrade}', '{zusatz}'],
  hilfe_t='Υποστήριξη',
  hilfe='Για απορίες σχετικά με την εγκατάσταση ή την ενεργοποίηση είμαστε στη διάθεσή σας. Παρακαλούμε '
        'να έχετε διαθέσιμο τον αριθμό παραγγελίας σας.',
  quelle='Πηγή: Microsoft (σελίδα λήψης, «Ενεργοποίηση των Windows»). Οι ονομασίες ενδέχεται να διαφέρουν ελαφρώς.',
 ),
}
# Volumenlizenz: Key erst nach der Installation (Media-Creation-Tool-Setup lehnt
# Volumen-Keys oft ab), kein Upgrade-Hinweis Home→Pro
import copy
T['W-VOL'] = copy.deepcopy(T['W-RETAIL'])
_VOL = {
 'de': dict(s2_4='Wählen Sie <b>Ich habe keinen Product Key</b> und anschließend <b>{edition}</b>. Den '
                 'Product Key geben Sie erst nach der Installation ein (Schritt 3).',
            s3=['Verbinden Sie den PC mit dem Internet.',
                'Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. Dann: <b>{pfad}</b>, Product Key '
                'eingeben und <b>Aktivieren</b> wählen.',
                'Unter <b>{pfad_kurz}</b> sollte danach „Aktiv“ stehen.']),
 'en': dict(s2_4='Choose <b>I don’t have a product key</b> and then select <b>{edition}</b>. You enter the '
                 'product key only after installation (step 3).',
            s3=['Connect the PC to the internet.',
                'Open the licence certificate with your password. Then: <b>{pfad}</b>, enter the product '
                'key and select <b>Activate</b>.',
                'Under <b>{pfad_kurz}</b>, the activation state should then show “Active”.']),
 'el': dict(s2_4='Επιλέξτε <b>Δεν έχω αριθμό-κλειδί προϊόντος</b> και στη συνέχεια <b>{edition}</b>. Το '
                 'κλειδί προϊόντος λογισμικού το καταχωρίζετε μετά την εγκατάσταση (βήμα 3).',
            s3=['Συνδέστε τον υπολογιστή στο Internet.',
                'Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό του SMS. Στη συνέχεια μεταβείτε σε '
                '<b>{pfad}</b>, πληκτρολογήστε το κλειδί προϊόντος λογισμικού και επιλέξτε <b>Ενεργοποίηση</b>.',
                'Στην ενότητα <b>{pfad_kurz}</b> θα εμφανίζεται η ένδειξη ότι τα Windows είναι '
                'ενεργοποιημένα.']),
}
for _l, _w in _VOL.items():
    T['W-VOL'][_l]['s2'][3] = _w['s2_4']
    T['W-VOL'][_l]['s3'] = _w['s3']
    T['W-VOL'][_l]['hinweise'] = ['{zusatz}']

# Enterprise/Education: Pro über das Media Creation Tool installieren, dann
# Edition per Product Key wechseln (Microsoft „Windows edition upgrade“:
# Pro > Enterprise ohne Neustart, Pro > Education mit Neustart)
T['W-EDITION'] = copy.deepcopy(T['W-VOL'])
_ED = {
 'de': dict(s2_4='Wählen Sie <b>Ich habe keinen Product Key</b> und anschließend <b>Windows {v} Pro</b>. '
                 'Ihren {ed}-Key geben Sie erst nach der Installation ein (Schritt 3).',
            s3=['Verbinden Sie den PC mit dem Internet.',
                'Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. Dann: <b>{pfad}</b>, Ihren {ed}-Key '
                'eingeben und bestätigen. Windows wechselt damit von Pro zu {ed}.',
                'Unter <b>{pfad_kurz}</b> sollten danach {edition} und „Aktiv“ stehen.']),
 'en': dict(s2_4='Choose <b>I don’t have a product key</b> and then select <b>Windows {v} Pro</b>. You enter '
                 'your {ed} key only after installation (step 3).',
            s3=['Connect the PC to the internet.',
                'Open the licence certificate with your password. Then: <b>{pfad}</b>, enter your {ed} key '
                'and confirm. Windows then switches from Pro to {ed}.',
                'Under <b>{pfad_kurz}</b>, {edition} and the activation state “Active” should then be '
                'shown.']),
 'el': dict(s2_4='Επιλέξτε <b>Δεν έχω αριθμό-κλειδί προϊόντος</b> και στη συνέχεια <b>Windows {v} Pro</b>. '
                 'Το κλειδί προϊόντος λογισμικού για {ed} το καταχωρίζετε μετά την εγκατάσταση (βήμα 3).',
            s3=['Συνδέστε τον υπολογιστή στο Internet.',
                'Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό του SMS. Στη συνέχεια μεταβείτε σε '
                '<b>{pfad}</b>, πληκτρολογήστε το κλειδί προϊόντος λογισμικού για {ed} και επιβεβαιώστε. Έτσι τα Windows '
                'αναβαθμίζονται από Pro σε {ed}.',
                'Στην ενότητα <b>{pfad_kurz}</b> θα εμφανίζονται η έκδοση {edition} και η ένδειξη ότι τα '
                'Windows είναι ενεργοποιημένα.']),
}
for _l, _w in _ED.items():
    T['W-EDITION'][_l]['s2'][3] = _w['s2_4']
    T['W-EDITION'][_l]['s3'] = _w['s3']
    T['W-EDITION'][_l]['hinweise'] = ['{upgrade}', '{zusatz}']

# LTSC 2024 (11060/11070): ISO über den Link in der Schlüssel-Mail (Softano-Ablage,
# Quelle Lieferant), USB-Stick mit Rufus, Key nach der Installation. Nur DE/EN-ISO
# bzw. nur EN-ISO → wo die ISO englisch ist, Schritt 4 Sprachwechsel
# (Microsoft „Sprach- und Tastatureinstellungen verwalten“), Menünamen englisch.
T['W-LTSC'] = copy.deepcopy(T['W-VOL'])
_LT = {
 'de': dict(
  einleitung='Download, USB-Stick, Installation und Aktivierung von {edition} mit Ihrem Product Key.',
  brauchen=[('USB-Stick', 'mindestens 8 GB'),
            ('Internet', 'für Download und Aktivierung'),
            ('Windows-PC', 'für Rufus, mit Administratorrechten'),
            ('Lizenzzertifikat', 'verschlüsseltes PDF, Passwort per SMS')],
  s1_t='1 · ISO herunterladen und USB-Stick erstellen',
  s1_text='Laden Sie die ISO-Datei ({iso}, rund 5 GB) über diesen Link herunter:',
  s1_wege=[('ISO herunterladen', 'Klicken Sie auf den Link und speichern Sie die Datei auf Ihrem PC.'),
           ('Rufus starten', 'Kostenloses Programm von rufus.ie, ohne Installation. Stecken Sie den '
            'USB-Stick ein und wählen Sie ihn als Laufwerk.'),
           ('Stick erstellen', 'ISO-Datei auswählen, Partitionsschema GPT, dann Start. Ein Fenster mit '
            'Anpassungen bestätigen Sie ohne Änderung. Daten auf dem Stick werden überschrieben.')],
  s2_3={'de': 'Wählen Sie Sprache und Tastatur, dann <b>Windows 11 installieren</b>, und bestätigen Sie, '
              'dass dabei alle Daten auf dem PC gelöscht werden.',
        'en': 'Die Installation läuft auf Englisch. Wählen Sie bei <b>Time and currency format</b> und '
              '<b>Keyboard</b> Deutsch, dann <b>Install Windows 11</b>, und bestätigen Sie, dass alle '
              'Daten auf dem PC gelöscht werden.'},
  s2_4='Fragt Windows nach einem Product Key, wählen Sie <b>{ohne_key}</b>. Fragt Windows nach der '
       'Edition, wählen Sie <b>{edition}</b>. Den Product Key geben Sie erst nach der Installation '
       'ein (Schritt 3).',
  s4_t='4 · Windows auf Deutsch umstellen',
  s4=['PC mit dem Internet verbunden: <b>Settings › Time &amp; language › Language &amp; region</b>, '
      'neben „Preferred languages“ <b>Add a language</b> wählen, „Deutsch“ suchen, <b>Next</b>.',
      '<b>Set as my Windows display language</b> aktivieren, <b>Install</b> wählen und sich danach '
      'abmelden (<b>Sign out</b>). Einzelne Systembereiche wie die Wiederherstellung können '
      'Englisch bleiben.'],
  quelle='Quellen: Microsoft („Windows aktivieren“, „Sprach- und Tastatureinstellungen verwalten“), '
         'rufus.ie. Bezeichnungen können leicht abweichen.',
 ),
 'en': dict(
  einleitung='Download, USB flash drive, installation and activation of {edition} with your product key.',
  brauchen=[('USB flash drive', 'at least 8 GB'),
            ('Internet', 'for download and activation'),
            ('Windows PC', 'for Rufus, with administrator rights'),
            ('Licence certificate', 'encrypted PDF, password by SMS')],
  s1_t='1 · Download the ISO and create a USB drive',
  s1_text='Download the ISO file ({iso}, about 5 GB) using this link:',
  s1_wege=[('Download the ISO', 'Click the link and save the file on your PC.'),
           ('Start Rufus', 'Free program from rufus.ie, no installation needed. Insert the USB flash '
            'drive and select it as the device.'),
           ('Create the drive', 'Select the ISO file, partition scheme GPT, then Start. Confirm any '
            'customisation window without changes. Data on the drive will be overwritten.')],
  s2_3={'en': 'Select your language and keyboard, then <b>Install Windows 11</b>, and confirm that all '
              'data on the PC will be deleted.'},
  s2_4='If Windows asks for a product key, choose <b>{ohne_key}</b>. If Windows asks for the edition, '
       'select <b>{edition}</b>. You enter the product key only after installation (step 3).',
  quelle='Sources: Microsoft (“Activate Windows”, “Manage the language and keyboard/input layout '
         'settings”), rufus.ie. Labels may differ slightly.',
 ),
 'el': dict(
  einleitung='Λήψη του ISO, δημιουργία μονάδας USB, εγκατάσταση των {edition} και ενεργοποίηση με το '
             'κλειδί προϊόντος λογισμικού (Product Key).',
  brauchen=[('Μονάδα flash USB', 'τουλάχιστον 8 GB'),
            ('Σύνδεση στο Internet', 'για λήψη και ενεργοποίηση'),
            ('Υπολογιστής με Windows', 'για τη χρήση του Rufus, με δικαιώματα διαχειριστή'),
            ('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS')],
  s1_t='1 · Λήψη του ISO και δημιουργία μονάδας USB',
  s1_text='Κατεβάστε το αρχείο ISO ({iso}, περίπου 5 GB) από τον παρακάτω σύνδεσμο:',
  s1_wege=[('Λήψη του ISO', 'Πατήστε τον σύνδεσμο και αποθηκεύστε το αρχείο στον υπολογιστή σας.'),
           ('Εκκίνηση του Rufus', 'Δωρεάν πρόγραμμα από το rufus.ie, χωρίς εγκατάσταση. Συνδέστε τη μονάδα USB '
            'και επιλέξτε την ως συσκευή.'),
           ('Δημιουργία μονάδας', 'Επιλέξτε το ISO και το σχήμα διαμερισμάτων GPT και ξεκινήστε. Στο '
            'παράθυρο προσαρμογής μην αλλάξετε τίποτα. Τα δεδομένα της μονάδας διαγράφονται.')],
  s2_1='Δημιουργήστε αντίγραφα ασφαλείας των αρχείων σας: η εγκατάσταση διαγράφει όλα τα δεδομένα του '
       'δίσκου. Εκκινήστε τον υπολογιστή από τη μονάδα USB (μενού εκκίνησης συνήθως με F12, F11, F8 ή Esc).',
  s2_3={'en': 'Η εγκατάσταση γίνεται στα αγγλικά. Στα <b>Time and currency format</b> και <b>Keyboard</b> '
              'επιλέξτε ελληνικά, πατήστε <b>Install Windows 11</b> και επιβεβαιώστε τη διαγραφή των δεδομένων.'},
  s2_4='Αν σας ζητηθεί το κλειδί προϊόντος λογισμικού, επιλέξτε <b>{ohne_key}</b> και, αν σας ζητηθεί '
       'έκδοση, <b>{edition}</b>. Το κλειδί προϊόντος λογισμικού θα το καταχωρίσετε στο βήμα 3.',
  s3=['Συνδεθείτε στο Internet και ανοίξτε το πιστοποιητικό με τον κωδικό του SMS. Στη συνέχεια μεταβείτε σε '
      '<b>{pfad}</b>, πληκτρολογήστε το κλειδί προϊόντος λογισμικού και επιλέξτε <b>Activate</b>.',
      'Στην ενότητα <b>{pfad_kurz}</b> θα εμφανίζεται η ένδειξη ότι τα Windows είναι ενεργοποιημένα.'],
  s4_t='4 · Ελληνικά ως γλώσσα των Windows',
  s4=['Συνδεθείτε στο Internet και ανοίξτε <b>Settings › Time &amp; language › Language &amp; region</b>. '
      'Δίπλα στο «Preferred languages» πατήστε <b>Add a language</b>, επιλέξτε «Ελληνικά» και πατήστε <b>Next</b>.',
      'Ενεργοποιήστε το <b>Set as my Windows display language</b>, πατήστε <b>Install</b> και αποσυνδεθείτε '
      '(<b>Sign out</b>). Ορισμένα στοιχεία, όπως η αποκατάσταση, ενδέχεται να μείνουν στα αγγλικά.'],
  quelle='Πηγές: Microsoft («Ενεργοποίηση των Windows», «Διαχείριση ρυθμίσεων γλώσσας») και rufus.ie.',
 ),
}
for _l, _w in _LT.items():
    _t = T['W-LTSC'][_l]
    for _k in ('einleitung', 'brauchen', 's1_t', 's1_text', 's1_wege', 'quelle'):
        _t[_k] = _w[_k]
    _t['s2_3'] = _w['s2_3']; _t['s2'][3] = _w['s2_4']
    _t['s2'] = [_w.get('s2_1', _t['s2'][0] + ' ' + _t['s2'][1])] + _t['s2'][2:]
    _t['s3'] = _w.get('s3', [_t['s3'][0] + ' ' + _t['s3'][1]] + _t['s3'][2:])
    if 's4' in _w:
        _t['s4_t'] = _w['s4_t']; _t['s4'] = _w['s4']
    _t['hinweise'] = ['{laufzeit}']

# je Artikel und Sprache: Sprache der ISO (= Sprache von Setup und Menüs)
# Gruppe W10-RETAIL: Windows 10 Home / Pro / Pro for Workstations — älteres Setup, anderer
# Aktivierungspfad, Media Creation Tool für alle drei Wege (microsoft.com/software-download/windows10)
T['W10-RETAIL'] = copy.deepcopy(T['W-RETAIL'])
_W10 = {
 'de': dict(
  s1_wege=[('Installationsmedium erstellen', 'Empfohlen. Das Media Creation Tool erstellt einen '
            'bootfähigen USB-Stick für eine Neuinstallation. Vorhandene Daten auf dem USB-Stick '
            'werden dabei gelöscht.'),
           ('Diesen PC aktualisieren', 'Dasselbe Tool aktualisiert ein bereits installiertes Windows. Sie '
            'wählen dabei, welche Dateien und Apps erhalten bleiben.'),
           ('ISO-Datei', 'Das Tool speichert auf Wunsch eine ISO-Datei, etwa für virtuelle Maschinen.')],
  s2_3='Wählen Sie Sprache und Tastatur, dann <b>Weiter</b> und <b>Jetzt installieren</b>.',
  s2_5='Stimmen Sie den Lizenzbedingungen zu, wählen Sie <b>Benutzerdefiniert</b> und danach das '
       'Ziellaufwerk. Folgen Sie dann den Anweisungen.',
  s3_3='Unter <b>{pfad_kurz}</b> sollte danach stehen, dass Windows aktiviert ist.'),
 'en': dict(
  s1_wege=[('Create installation media', 'Recommended. The Media Creation Tool creates a bootable USB '
            'flash drive for a clean installation. Any existing data on the USB drive will be deleted.'),
           ('Upgrade this PC', 'The same tool upgrades a version of Windows that is already installed. You '
            'choose which files and apps to keep.'),
           ('ISO file', 'The tool can also save an ISO file, for example for virtual machines.')],
  s2_3='Select your language and keyboard, then <b>Next</b> and <b>Install now</b>.',
  s2_5='Accept the licence terms, select <b>Custom</b> and then the target drive. Then follow the '
       'instructions.',
  s3_3='<b>{pfad_kurz}</b> should then show that Windows is activated.'),
 'el': dict(
  s1_wege=[('Δημιουργία μέσων εγκατάστασης', 'Συνιστάται. Το Media Creation Tool δημιουργεί μονάδα flash USB '
            'για καθαρή εγκατάσταση. Τα δεδομένα της μονάδας USB διαγράφονται.'),
           ('Αναβάθμιση αυτού του υπολογιστή', 'Το ίδιο εργαλείο αναβαθμίζει τα εγκατεστημένα Windows. '
            'Εσείς επιλέγετε ποια αρχεία και εφαρμογές θα διατηρηθούν.'),
           ('Αρχείο ISO', 'Το εργαλείο αποθηκεύει, αν θέλετε, και αρχείο ISO, π.χ. για εικονικές μηχανές.')],
  s2_3='Επιλέξτε γλώσσα και διάταξη πληκτρολογίου και ξεκινήστε την εγκατάσταση.',
  s2_5='Αποδεχτείτε τους όρους άδειας χρήσης και επιλέξτε προσαρμοσμένη εγκατάσταση και μονάδα προορισμού.',
  s3_3='Στην ίδια ενότητα θα εμφανίζεται η ένδειξη ότι τα Windows είναι ενεργοποιημένα.'),
}
for _l, _x in _W10.items():
    _t = T['W10-RETAIL'][_l]
    _t['s1_wege'] = _x['s1_wege']
    _t['s2'][2] = _x['s2_3']; _t['s2'][4] = _x['s2_5']
    _t['s3'][2] = _x['s3_3']
    _t['hinweise'] = ['{zusatz}', '{upgrade}']

# W10-VOL: Key erst nach der Installation (10012). W10-EDITION: Pro installieren, dann Edition per Key
# wechseln (Enterprise, Education, Pro for Workstations — Microsoft „Windows edition upgrade“)
_AKTIV = {
 'de': ('sollte danach „Aktiv“ stehen.', 'sollte danach stehen, dass Windows aktiviert ist.',
        'sollten danach {edition} und „Aktiv“ stehen.',
        'erscheint danach {edition} als aktiviert.'),
 'en': ('Under <b>{pfad_kurz}</b>, the activation state should then show “Active”.',
        '<b>{pfad_kurz}</b> should then show that Windows is activated.',
        'Under <b>{pfad_kurz}</b>, {edition} and the activation state “Active” should then be shown.',
        '<b>{pfad_kurz}</b> should then show {edition} as activated.'),
}
for _g, _q, _i in (('W10-VOL', _VOL, 0), ('W10-EDITION', _ED, 2)):
    T[_g] = copy.deepcopy(T['W10-RETAIL'])
    for _l, _w in _q.items():
        T[_g][_l]['s2'][3] = _w['s2_4']
        T[_g][_l]['s3'] = list(_w['s3'])
        if _l in _AKTIV:
            assert _AKTIV[_l][_i] in T[_g][_l]['s3'][2]
            T[_g][_l]['s3'][2] = T[_g][_l]['s3'][2].replace(_AKTIV[_l][_i], _AKTIV[_l][_i + 1])
    if _g == 'W10-VOL':
        for _l in T[_g]:
            T[_g][_l]['hinweise'] = ['{zusatz}']

# Windows 10 LTSC (10060/10065/10075): wie W-LTSC, Setup- und Menünamen von Windows 10.
# IoT Enterprise LTSC 2019 nutzt dasselbe Medium wie Enterprise LTSC 2019 (Microsoft Tech Community).
T['W10-LTSC'] = copy.deepcopy(T['W-LTSC'])
_LT10 = {
 'de': dict(s2_3={'de': 'Wählen Sie Sprache und Tastatur, dann <b>Weiter</b> und <b>Jetzt installieren</b>.',
                 'en': 'Die Installation läuft auf Englisch. Wählen Sie bei <b>Time and currency format</b> und <b>Keyboard</b> Deutsch, dann <b>Next</b> und <b>Install now</b>.'},
  s4=['PC mit dem Internet verbunden: Öffnen Sie <b>Settings › Time &amp; Language › Language</b>. Wählen Sie <b>Add a language</b>, dann „Deutsch“ und <b>Next</b>.',
      '<b>Set as my Windows display language</b> aktivieren, <b>Install</b> wählen und sich danach abmelden (<b>Sign out</b>). Einzelne Systembereiche können Englisch bleiben.'],
  s2_5='Stimmen Sie den Lizenzbedingungen zu, wählen Sie <b>Benutzerdefiniert</b> und danach das Ziellaufwerk. Folgen Sie dann den Anweisungen.',
  s3_2='Unter <b>{pfad_kurz}</b> sollte danach stehen, dass Windows aktiviert ist.'),
 'en': dict(s2_3={'en': 'Select your language and keyboard, then <b>Next</b> and <b>Install now</b>.'},
  s2_5='Accept the licence terms, select <b>Custom</b> and then the target drive. Then follow the instructions.',
  s3_2='<b>{pfad_kurz}</b> should then show that Windows is activated.'),
 'el': dict(s2_3={'en': 'Η εγκατάσταση γίνεται στα αγγλικά. Στα <b>Time and currency format</b> και <b>Keyboard</b> επιλέξτε '
                        'ελληνικά και πατήστε <b>Next</b> και <b>Install now</b>.'},
  s2_5='Αποδεχτείτε τους όρους άδειας χρήσης, επιλέξτε <b>Custom</b> και στη συνέχεια τη μονάδα προορισμού.',
  s4=['Συνδεθείτε στο Internet και ανοίξτε <b>Settings › Time &amp; Language › Language</b>. Πατήστε <b>Add a language</b>, '
      'επιλέξτε «Ελληνικά» και πατήστε <b>Next</b>.', 'Επιλέξτε τα ελληνικά ως γλώσσα εμφάνισης των Windows (<b>display language</b>), '
      'πατήστε <b>Install</b> και αποσυνδεθείτε (<b>Sign out</b>). Ορισμένα στοιχεία ενδέχεται να μείνουν στα αγγλικά.']),
}
for _l, _w in _LT10.items():
    _x = T['W10-LTSC'][_l]; _x['s2_3'] = _w['s2_3']; _x['s2'][3] = _w['s2_5']; _x['hinweise'] = ['{laufzeit}', '{iot}']
    if 's3_2' in _w: _x['s3'][1] = _w['s3_2']
    if 's4' in _w: _x['s4'] = _w['s4']
    _x['s1_text'] = _x['s1_text'].replace('rund 5 GB', 'rund {gb} GB').replace('about 5 GB', 'about {gb} GB').replace('περίπου 5 GB', 'περίπου {gb} GB')
IOT = {'de': 'Für IoT Enterprise LTSC 2019 verwendet Microsoft dasselbe Installationsmedium wie für Enterprise LTSC 2019. Windows zeigt '
             'deshalb „Enterprise LTSC“ ohne den Zusatz „IoT“ an.',
       'en': 'Microsoft uses the same installation media for IoT Enterprise LTSC 2019 and Enterprise LTSC 2019. Windows therefore shows '
             '“Enterprise LTSC” without “IoT”.',
       'el': 'Τα IoT Enterprise LTSC 2019 έχουν το ίδιο μέσο εγκατάστασης με τα Enterprise LTSC 2019, γι’ αυτό τα Windows εμφανίζονται ως '
             '«Enterprise LTSC», χωρίς την ένδειξη «IoT».'}
_LZ = {'10060': ('12.01.2027', '12 January 2027', '12/1/2027'), '10065': ('09.01.2029', '9 January 2029', '9/1/2029')}
_LZ['10075'] = _LZ['10065']; _LZ['10070'] = ('13.01.2032', '13 January 2032', '13/1/2032')

LTSC = {
 '10060': {'de': 'de', 'en': 'en', 'el': 'en'},
 '10065': {'de': 'de', 'en': 'en', 'el': 'en'},
 '10070': {'de': 'en', 'en': 'en', 'el': 'en'},
 '10075': {'de': 'de', 'en': 'en', 'el': 'en'},
 '11060': {'de': 'de', 'en': 'en', 'el': 'en'},
 '11070': {'de': 'en', 'en': 'en', 'el': 'en'},
}
ISO_NAME = {'de': {'de': 'Deutsch', 'en': 'Englisch'}, 'en': {'de': 'German', 'en': 'English'},
            'el': {'de': 'στα γερμανικά', 'en': 'στα αγγλικά'}}
OHNE_KEY = {'de': 'Ich habe keinen Product Key', 'en': 'I don’t have a product key'}
LAUFZEIT = {
 'Enterprise LTSC': {'de': 'Microsoft versorgt Windows 11 Enterprise LTSC 2024 fünf Jahre lang mit '
                           'Sicherheitsupdates. LTSC enthält keinen Microsoft Store.',
                     'en': 'Microsoft provides security updates for Windows 11 Enterprise LTSC 2024 for '
                           'five years. LTSC does not include the Microsoft Store.',
                     'el': 'Η Microsoft παρέχει ενημερώσεις ασφαλείας για πέντε χρόνια. Η έκδοση LTSC δεν διαθέτει '
                           'Microsoft Store.'},
 'IoT LTSC': {'de': 'Microsoft versorgt Windows 11 IoT Enterprise LTSC 2024 zehn Jahre lang mit '
                    'Sicherheitsupdates. LTSC enthält keinen Microsoft Store.',
              'en': 'Microsoft provides security updates for Windows 11 IoT Enterprise LTSC 2024 for ten '
                    'years. LTSC does not include the Microsoft Store.',
              'el': 'Η Microsoft παρέχει ενημερώσεις ασφαλείας για δέκα χρόνια. Η έκδοση LTSC δεν διαθέτει Microsoft '
                    'Store.'},
}
ESU21 = {'de': ' Danach gibt es das kostenpflichtige ESU-Programm für Unternehmen, bis zu drei Jahre.',
         'en': ' After that, businesses can buy the paid ESU programme for up to three years.',
         'el': ' Στη συνέχεια διατίθεται το πρόγραμμα ESU για επιχειρήσεις, επί πληρωμή, για έως τρία χρόνια.'}


def laufzeit10(sku, lang):
    d = _LZ[sku][('de', 'en', 'el').index(lang)]
    return {'de': 'Microsoft liefert Sicherheitsupdates bis %s.', 'en': 'Microsoft provides security updates until %s.',
            'el': 'Η Microsoft παρέχει ενημερώσεις ασφαλείας έως τις %s.'}[lang] % d + (ESU21[lang] if sku == '10060' else '') + {
            'de': ' LTSC enthält keinen Microsoft Store.', 'en': ' LTSC does not include the Microsoft Store.',
            'el': ' Η έκδοση LTSC δεν διαθέτει Microsoft Store.'}[lang]


LINK_RUFUS = 'https://rufus.ie'
# ISO-Adressen NICHT ins öffentliche Repo: private Datei {sku: {iso-sprache: url}}
ISO_LINKS = os.environ.get('SOFTANO_ISO_LINKS', '/home/claude/cards/zugang/iso_links.json')

# Werte je Produkt (Windows-Version), je Sprache
V = {
 '11': {
  'de': dict(link='https://www.microsoft.com/de-de/software-download/windows11',
             pfad='Start › Einstellungen › System › Aktivierung › Product Key ändern',
             pfad_kurz='Einstellungen › System › Aktivierung',
             zusatz='Windows 11 setzt TPM 2.0, Secure Boot und einen unterstützten Prozessor '
                    'voraus. Prüfen können Sie das vorab mit der App „PC-Integritätsprüfung“ '
                    'von Microsoft.'),
  'en': dict(link='https://www.microsoft.com/software-download/windows11',
             pfad='Start › Settings › System › Activation › Change product key',
             pfad_kurz='Settings › System › Activation',
             zusatz='Windows 11 requires TPM 2.0, Secure Boot and a supported processor. You can '
                    'check this in advance with Microsoft’s PC Health Check app.'),
  'el': dict(link='https://www.microsoft.com/el-gr/software-download/windows11',
             pfad='Έναρξη › Ρυθμίσεις › Σύστημα › Ενεργοποίηση › Αλλαγή αριθμού-κλειδιού προϊόντος',
             pfad_kurz='Ρυθμίσεις › Σύστημα › Ενεργοποίηση',
             zusatz='Τα Windows 11 απαιτούν TPM 2.0, Secure Boot και συμβατό επεξεργαστή. Ελέγξτε τη '
                    'συμβατότητα με την εφαρμογή PC Health Check της Microsoft.'),
 },
 '10': {
  'de': dict(link='https://www.microsoft.com/de-de/software-download/windows10',
             pfad='Start › Einstellungen › Update und Sicherheit › Aktivierung › Product Key ändern',
             pfad_kurz='Einstellungen › Update und Sicherheit › Aktivierung',
             zusatz='Microsoft hat den Support für Windows 10 am 14.10.2025 beendet. Für privat genutzte PCs gibt '
                    'es über das ESU-Programm Sicherheitsupdates bis 12.10.2027 (Anmeldung unter Windows '
                    'Update, mit Microsoft-Konto).',
             zusatz_org='Microsoft hat den Support für Windows 10 am 14.10.2025 beendet. Unternehmen und '
                    'Bildungseinrichtungen erhalten Sicherheitsupdates über das kostenpflichtige '
                    'ESU-Programm, bis zu drei Jahre ab Support-Ende.',
             zusatz_firma='Microsoft hat den Support für Windows 10 am 14.10.2025 beendet. Sicherheitsupdates '
                    'gibt es über das ESU-Programm: für private PCs bis 12.10.2027, für '
                    'Unternehmen kostenpflichtig, bis zu drei Jahre ab Support-Ende.'),
  'en': dict(link='https://www.microsoft.com/software-download/windows10',
             pfad='Start › Settings › Update & Security › Activation › Change product key',
             pfad_kurz='Settings › Update & Security › Activation',
             zusatz='Microsoft ended support for Windows 10 on 14 October 2025. PCs in personal use can receive '
                    'security updates until 12 October 2027 through the ESU programme (enrol under Windows '
                    'Update with a Microsoft account).',
             zusatz_org='Microsoft ended support for Windows 10 on 14 October 2025. Businesses and educational '
                    'institutions can receive security updates through the paid ESU programme, up to '
                    'three years after end of support.',
             zusatz_firma='Microsoft ended support for Windows 10 on 14 October 2025. Security updates are '
                    'available through the ESU programme: until 12 October 2027 for PCs in personal '
                    'use; for businesses as a paid service, up to three years after end of support.'),
  'el': dict(link='https://www.microsoft.com/el-gr/software-download/windows10',
             pfad='Έναρξη › Ρυθμίσεις › Ενημέρωση και ασφάλεια › Ενεργοποίηση › Αλλαγή αριθμού-κλειδιού προϊόντος',
             pfad_kurz='Ρυθμίσεις › Ενημέρωση και ασφάλεια › Ενεργοποίηση',
             zusatz='Η υποστήριξη των Windows 10 έληξε στις 14/10/2025. Για υπολογιστές προσωπικής χρήσης, το '
                    'πρόγραμμα ESU της Microsoft παρέχει ενημερώσεις ασφαλείας έως τις 12/10/2027 (εγγραφή '
                    'από το Windows Update με λογαριασμό Microsoft).',
             zusatz_org='Η υποστήριξη των Windows 10 έληξε στις 14/10/2025. Για επιχειρήσεις και εκπαιδευτικά '
                    'ιδρύματα διατίθενται ενημερώσεις ασφαλείας μέσω του προγράμματος ESU, επί πληρωμή, '
                    'για έως τρία χρόνια μετά τη λήξη.',
             zusatz_firma='Η υποστήριξη των Windows 10 έληξε στις 14/10/2025. Ενημερώσεις ασφαλείας παρέχονται '
                    'μέσω του προγράμματος ESU: για προσωπική χρήση έως τις 12/10/2027, για '
                    'επιχειρήσεις επί πληρωμή, για έως τρία χρόνια μετά τη λήξη.'),
 },
}
UPGRADE = {
 'de': {'PfW10': 'Ist Windows 10 Pro bereits installiert, genügt Schritt 3.',
        'Pro10': 'Ist Windows 10 Home installiert und aktiviert, genügt Schritt 3: Ihr Pro-Schlüssel macht '
                 'daraus direkt Pro.',
        'Home10': 'Erfüllt Ihr PC die Voraussetzungen, können Sie kostenlos auf Windows 11 umsteigen.',
        'Pro': 'Ist Windows {v} Home bereits installiert und aktiviert, genügt Schritt 3: Mit Ihrem '
               'Pro-Schlüssel wird Home direkt zu Pro, ohne Neuinstallation.',
        'Home': 'Windows {v} Home verlangt bei der ersten Einrichtung eine Internetverbindung und ein '
                'Microsoft-Konto.',
        'PfW': 'Ist bereits Windows {v} Pro installiert, genügt Schritt 3: Mit Ihrem '
               'Pro-for-Workstations-Schlüssel wird Pro direkt zu Pro for Workstations, ohne '
               'Neuinstallation.',
        'Enterprise': 'Der Wechsel von Pro auf Enterprise läuft per Product Key, ohne Neuinstallation und '
                      'ohne Neustart.',
        'Education': 'Der Wechsel von Pro auf Education läuft per Product Key, ohne Neuinstallation; '
                     'danach ist ein Neustart nötig.'},
 'en': {'PfW10': 'If Windows 10 Pro is already installed, step 3 is all you need.',
        'Pro10': 'If Windows 10 Home is already installed and activated, step 3 is all you need: your Pro '
                 'key upgrades Home directly to Pro, without reinstalling.',
        'Home10': 'If your PC meets the requirements, you can upgrade to Windows 11 free of charge.',
        'Pro': 'If Windows {v} Home is already installed and activated, step 3 is all you need: your Pro key '
               'upgrades Home directly to Pro, without reinstalling.',
        'Home': 'Windows {v} Home requires an internet connection and a Microsoft account during '
                'initial setup.',
        'PfW': 'If Windows {v} Pro is already installed, step 3 is all you need: your Pro for '
               'Workstations key upgrades Pro directly to Pro for Workstations, without reinstalling.',
        'Enterprise': 'The switch from Pro to Enterprise is done with the product key, without '
                      'reinstalling and without a restart.',
        'Education': 'The switch from Pro to Education is done with the product key, without '
                     'reinstalling; a restart is required afterwards.'},
 'el': {'PfW10': 'Έχετε ήδη Windows 10 Pro; Αρκεί το βήμα 3.',
        'Pro10': 'Έχετε ήδη ενεργοποιημένα Windows 10 Home; Για την αναβάθμιση σε Pro αρκεί το βήμα 3.',
        'Home10': 'Αν ο υπολογιστής σας πληροί τις απαιτήσεις, μπορείτε να αναβαθμίσετε δωρεάν σε Windows 11.',
        'Pro': 'Έχετε ήδη ενεργοποιημένα Windows {v} Home; Για την αναβάθμιση σε Pro αρκεί το βήμα 3.',
        'Home': 'Τα Windows {v} Home απαιτούν σύνδεση στο Internet και λογαριασμό Microsoft κατά την '
                'αρχική ρύθμιση.',
        'PfW': 'Έχετε ήδη Windows {v} Pro; Αρκεί το βήμα 3: με το κλειδί προϊόντος λογισμικού για Pro for '
               'Workstations η αναβάθμιση γίνεται απευθείας, χωρίς επανεγκατάσταση.',
        'Enterprise': 'Η αναβάθμιση από Pro σε Enterprise γίνεται με το κλειδί προϊόντος λογισμικού, χωρίς '
                      'επανεγκατάσταση ή επανεκκίνηση.',
        'Education': 'Η αναβάθμιση από Pro σε Education γίνεται με το κλειδί προϊόντος λογισμικού, χωρίς '
                     'επανεγκατάσταση. Απαιτείται μόνο επανεκκίνηση.'},
}
CHIP = {
 'Retail': {'de': 'Retail · Online-Aktivierung', 'en': 'Retail · Online activation',
            'el': 'Retail · Ενεργοποίηση online'},
 'VOL': {'de': 'Volume · Online-Aktivierung', 'en': 'Volume · Online activation',
         'el': 'Volume · Ενεργοποίηση online'},
 'SB': {'de': 'System Builder (OEM) · Online-Aktivierung', 'en': 'System Builder (OEM) · Online activation',
        'el': 'System Builder (OEM) · Ενεργοποίηση online'},
}
# Artikel → (Dateiname, Produkt, Edition, Version, Kurzedition, Lizenzart, Textgruppe)
ARTIKEL = {
 '10000': ('Windows_10_Home', 'Windows 10 Home', 'Windows 10 Home', '10', 'Home', 'Retail',
           'W10-RETAIL'),
 '10010': ('Windows_10_Pro', 'Windows 10 Pro', 'Windows 10 Pro', '10', 'Pro', 'Retail', 'W10-RETAIL'),
 '10011': ('Windows_10_Pro_System_Builder', 'Windows 10 Pro', 'Windows 10 Pro', '10', 'Pro', 'SB',
           'W10-RETAIL'),
 '10012': ('Windows_10_Pro_Volume', 'Windows 10 Pro', 'Windows 10 Pro', '10', 'Pro', 'VOL', 'W10-VOL'),
 '10020': ('Windows_10_Pro_for_Workstations', 'Windows 10 Pro for Workstations',
           'Windows 10 Pro for Workstations', '10', 'PfW', 'Retail', 'W10-EDITION'),
 '10030': ('Windows_10_Enterprise', 'Windows 10 Enterprise', 'Windows 10 Enterprise', '10',
           'Enterprise', 'VOL', 'W10-EDITION'),
 '10040': ('Windows_10_Education', 'Windows 10 Education', 'Windows 10 Education', '10', 'Education',
           'VOL', 'W10-EDITION'),
 '10060': ('Windows_10_Enterprise_LTSC_2021', 'Windows 10 Enterprise LTSC 2021', 'Windows 10 Enterprise LTSC', '10',
           'Enterprise LTSC', 'VOL', 'W10-LTSC'),
 '10065': ('Windows_10_Enterprise_LTSC_2019', 'Windows 10 Enterprise LTSC 2019', 'Windows 10 Enterprise LTSC', '10',
           'Enterprise LTSC', 'VOL', 'W10-LTSC'),
 '10070': ('Windows_10_IoT_Enterprise_LTSC_2021', 'Windows 10 IoT Enterprise LTSC 2021', 'Windows 10 IoT Enterprise LTSC', '10',
           'IoT LTSC', 'VOL', 'W10-LTSC'),
 '10075': ('Windows_10_IoT_Enterprise_LTSC_2019', 'Windows 10 IoT Enterprise LTSC 2019', 'Windows 10 Enterprise LTSC', '10',
           'IoT LTSC', 'VOL', 'W10-LTSC'),
 '11000': ('Windows_11_Home', 'Windows 11 Home', 'Windows 11 Home', '11', 'Home', 'Retail',
           'W-RETAIL'),
 '11010': ('Windows_11_Pro', 'Windows 11 Pro', 'Windows 11 Pro', '11', 'Pro', 'Retail', 'W-RETAIL'),
 '11011': ('Windows_11_Pro_System_Builder', 'Windows 11 Pro', 'Windows 11 Pro', '11', 'Pro', 'SB',
           'W-RETAIL'),
 '11020': ('Windows_11_Pro_for_Workstations', 'Windows 11 Pro for Workstations',
           'Windows 11 Pro for Workstations', '11', 'PfW', 'Retail', 'W-RETAIL'),
 '11030': ('Windows_11_Enterprise', 'Windows 11 Enterprise', 'Windows 11 Enterprise', '11',
           'Enterprise', 'VOL', 'W-EDITION'),
 '11040': ('Windows_11_Education', 'Windows 11 Education', 'Windows 11 Education', '11',
           'Education', 'VOL', 'W-EDITION'),
 '11012': ('Windows_11_Pro_Volume', 'Windows 11 Pro', 'Windows 11 Pro', '11', 'Pro', 'VOL', 'W-VOL'),
 '11060': ('Windows_11_Enterprise_LTSC_2024', 'Windows 11 Enterprise LTSC 2024',
           'Windows 11 Enterprise LTSC', '11', 'Enterprise LTSC', 'VOL', 'W-LTSC'),
 '11070': ('Windows_11_IoT_Enterprise_LTSC_2024', 'Windows 11 IoT Enterprise LTSC 2024',
           'Windows 11 IoT Enterprise LTSC', '11', 'IoT LTSC', 'VOL', 'W-LTSC'),
}

CSS = r"""
.ein { margin: 3.5mm 0 0; color: #5B6F6B; }
h2 { margin: 3mm 0 0; font-size: 8.2pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase;
     color: #1E3A8A; border-bottom: 1.2px solid #23B8A6; padding-bottom: 3px; }
.blk { break-inside: avoid; }
.kach { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-top: 6px; }
.k { border: 1px solid #DCE8E6; border-radius: 6px; padding: 3px 9px 4px; background: rgba(255,255,255,.9); }
.kl { font-size: 9.2pt; font-weight: 700; color: #1E3A8A; } .kw { font-size: 7.8pt; color: #5B6F6B; }
.link a { color: #0F7D70; } .link .iso { font-size: 7.9pt; }
.weg a { color: #0F7D70; font-weight: 600; }
.link { margin: 5px 0 4px; padding: 5px 11px; border-left: 3px solid #23B8A6; background: #F2FBFA;
        font-weight: 600; color: #0F7D70; word-break: break-all; }
.wege { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }
.weg { font-size: 8.3pt; color: #5B6F6B; text-align: justify; hyphens: auto; border-top: 1px solid #DCE8E6; padding-top: 4px; }
.weg b { display: block; color: #243734; font-size: 8.8pt; }
ol { margin: 4px 0 0; padding-left: 17px; } li { margin: 0 0 2px; color: #5B6F6B; }
li b { color: #243734; } li::marker { color: #0F7D70; font-weight: 700; }
.zwei { display: grid; grid-template-columns: 1.15fr 1fr; gap: 6mm; }
.paar { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
.paar li { text-align: justify; hyphens: auto; }
.hz { display: grid; grid-template-columns: 1.15fr 1fr; gap: 6mm; align-items: center; }
.hz p { margin: 4px 0 0; }
.box { margin-top: 6px; border-left: 3px solid #23B8A6; background: #F2FBFA; padding: 6px 11px; }
.box p { margin: 0 0 4px; color: #5B6F6B; } .box p:last-child { margin: 0; }
.hilfe p { margin: 6px 0 5px; color: #5B6F6B; }
.nr { font-size: 11pt; font-weight: 700; color: #1E3A8A; } .nz { font-size: 8pt; color: #5B6F6B; }
.ml { margin-top: 3px; font-weight: 600; color: #0F7D70; }
.sicher { margin: 2.5mm 0 0; padding: 5px 11px; border: 1px solid #23B8A6; border-radius: 6px;
          background: #F2FBFA; color: #243734; font-size: 8.8pt; display: flex; align-items: center; gap: 2px; }
.sicher svg { flex: 0 0 auto; }
.sicher span { text-align: justify; hyphens: auto; }
.q { margin-top: 2mm; font-size: 7.2pt; color: #8A9A97; }
"""

STAND_W = {'de': 'Stand', 'en': 'As of', 'el': 'Ενημέρωση'}


def bauen(gruppe, lang, produkt, edition, version, ed_kurz, lizenz, sku=None):
    t = T[gruppe][lang]; v = dict(V[version][lang])
    if version == '10' and ed_kurz != 'Home':
        # Privat-ESU gilt laut Microsoft nur für Home, Pro, Pro Education, Workstations
        v['zusatz'] = v['zusatz_org' if ed_kurz in ('Enterprise', 'Education') else 'zusatz_firma']
    if gruppe.endswith('-LTSC'):
        ui = LTSC[sku][lang]
        v['pfad'] = V[version][ui]['pfad']; v['pfad_kurz'] = V[version][ui]['pfad_kurz']
        v['link'] = json.load(open(ISO_LINKS))[sku][ui]
        t = dict(t); t['s2'] = list(t['s2']); t['s2'][1] = t['s2_3'][ui]
        if ui == lang:
            t.pop('s4', None)
        elif lang == 'de':   # englische ISO: Schaltflaechen bis zur Sprachumstellung englisch nennen
            en = lambda x: x.replace('<b>Benutzerdefiniert</b>', '<b>Custom</b>').replace('<b>Aktivieren</b>', '<b>Activate</b>').replace('„Aktiv“', '„Active“')
            t['s2'] = [en(x) for x in t['s2']]; t['s3'] = [en(x) for x in t['s3']]
    fmt = dict(edition=edition, v=version, **v)
    if gruppe.endswith('-LTSC'):
        fmt['iso'] = ISO_NAME[lang][ui]; fmt['ohne_key'] = OHNE_KEY[ui]
        fmt['laufzeit'] = laufzeit10(sku, lang) if version == '10' else LAUFZEIT[ed_kurz][lang]
        fmt['iot'] = IOT[lang] if sku == '10075' else ''
        fmt['gb'] = '5' if sku in ('10060', '10070') else ('4.5' if lang == 'en' else '4,5')
    fmt['ed'] = {'PfW': 'Pro for Workstations'}.get(ed_kurz, ed_kurz)
    fmt['upgrade'] = UPGRADE[lang].get(ed_kurz + version, UPGRADE[lang].get(ed_kurz, '')).format(v=version)
    f = lambda s: s.format(**fmt)
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(a), e(b))
                   for a, b in t['brauchen'])
    wege = ''.join('<div class="weg"><b>%s</b>%s</div>' % (e(a), e(b)) for a, b in t['s1_wege'])
    link = e(v['link'])
    if gruppe.endswith('-LTSC'):
        link = '<a class="iso" href="%s">%s</a>' % (link, link)
        wege = wege.replace('rufus.ie', '<a href="%s">rufus.ie</a>' % LINK_RUFUS)
    s2 = ''.join('<li>%s</li>' % f(x) for x in t['s2'])
    s3 = ''.join('<li>%s</li>' % f(x) for x in t['s3'])
    b3 = '<div class="blk"><h2>%s</h2><ol>%s</ol></div>' % (e(t['s3_t']), s3)
    if t.get('s4'):
        b4 = '<div class="blk"><h2>%s</h2><ol>%s</ol></div>' % (e(t['s4_t']), ''.join('<li>%s</li>' % x for x in t['s4']))
        s34 = '<div class="paar">%s%s</div>' % (b3, b4)
    else:
        s34 = b3
    hin = ''.join('<p>%s</p>' % e(f(x)) for x in t['hinweise'] if f(x).strip())
    nr, zus = C.kontakt(lang)
    ein = e(f(t['einleitung']))
    if t.get('s4'):
        # Platz für Schritt 4: Hinweis in die Einleitung, Hilfe als flache Zeile
        ein += ' ' + ' '.join(e(f(x)) for x in t['hinweise'] if f(x).strip())
        unten = ('<div class="blk hilfe"><h2>%s</h2><div class="hz"><p>%s</p><div><div class="nr">%s%s</div>'
                 '<div class="nz">%s</div><div class="ml">%s</div></div></div></div>') % (
                 e(t['hilfe_t']), e(t['hilfe']), C.tel(), e(nr), e(zus), C.MAIL)
    else:
        unten = ('<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div>'
                 '<div class="blk hilfe"><h2>%s</h2><p>%s</p><div class="nr">%s%s</div><div class="nz">%s</div>'
                 '<div class="ml">%s</div></div></div>') % (
                 e(t['hinweis_t']), hin, e(t['hilfe_t']), e(t['hilfe']), C.tel(), e(nr), e(zus), C.MAIL)
    stand = STAND_LTSC if gruppe == 'W-LTSC' or version == '10' or (ed_kurz, gruppe) == ('Pro', 'W-RETAIL') else STAND
    kopf = C.band(lang, 'Microsoft Windows %s' % version, produkt, lizenz, t['titel'],
                  '%s %s' % (STAND_W[lang], stand[lang]))
    html = ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s</style></head><body>'
            '%s%s<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>'
            '<div class="blk"><h2>%s</h2><p class="ein" style="margin-top:5px">%s</p>'
            '<div class="link">%s</div><div class="wege">%s</div></div>'
            '<div class="blk"><h2>%s</h2><ol>%s</ol></div>'
            '%s%s'
            '<p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, C.wasserzeichen(), kopf, ein, C.schloss(groesse='18px'), e(t['sicher']),
        e(t['brauchen_t']), kach,
        e(t['s1_t']), e(f(t['s1_text'])), link, wege,
        e(t['s2_t']), s2, s34, unten, e(t['quelle']))
    html = html.replace('Pro for Workstations-Key', 'Pro-for-Workstations-Key')
    # Griechisch: „κλειδί προϊόντος λογισμικού“ immer, „(Product Key)“ nur beim ersten Mal (Stergios 23.12.)
    zus_pk = ' (Product Key)'; i = html.find('κλειδί προϊόντος λογισμικού' + zus_pk)
    if i >= 0:
        j = i + len('κλειδί προϊόντος λογισμικού' + zus_pk)
        html = html[:j] + html[j:].replace('κλειδί προϊόντος λογισμικού' + zus_pk, 'κλειδί προϊόντος λογισμικού')
    return html


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True)
    skus = sys.argv[2:] or list(ARTIKEL)
    liste = []
    for sku in skus:
        datei, produkt, edition, version, ed_kurz, art, gruppe = ARTIKEL[sku]
        for lang in ('de', 'en', 'el'):
            name = 'Softano_Anleitung_%s_%s' % (datei, lang)
            open(os.path.join(aus, name + '.html'), 'w').write(
                bauen(gruppe, lang, produkt, edition, version, ed_kurz, CHIP[art][lang], sku))
            liste.append({'name': name, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
