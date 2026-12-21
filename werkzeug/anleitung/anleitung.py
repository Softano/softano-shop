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
STAND = {'de': '20.12.2026', 'en': '20 Dec 2026', 'el': '20.12.2026'}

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
  einleitung='Λήψη, εγκατάσταση και ενεργοποίηση των Windows με τον αριθμό-κλειδί προϊόντος σας.',
  sicher='Ο αριθμός-κλειδί προϊόντος έρχεται σε ξεχωριστό email ως πιστοποιητικό άδειας χρήσης σε PDF '
         'με κρυπτογράφηση AES-256 και ο κωδικός ξεχωριστά με SMS. Δεν εμφανίζεται ποτέ αναγνώσιμος σε '
         'email: χωρίς τον κωδικό από το SMS κανείς δεν μπορεί να τον διαβάσει από το γραμματοκιβώτιό '
         'σας – ούτε bot ούτε πρόγραμμα τεχνητής νοημοσύνης.',
  brauchen_t='Τι χρειάζεστε',
  brauchen=[('Μονάδα USB', 'τουλάχιστον 8 GB'),
            ('Internet', 'για λήψη και ενεργοποίηση'),
            ('Δικαιώματα', 'λογαριασμός διαχειριστή'),
            ('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS')],
  s1_t='1 · Λήψη των Windows από τη Microsoft',
  s1_text='Κατεβάστε τα Windows αποκλειστικά από την επίσημη ιστοσελίδα της Microsoft:',
  s1_wege=[('Δημιουργία μέσων εγκατάστασης', 'Συνιστάται. Δημιουργεί μονάδα USB εκκίνησης για '
            'καθαρή εγκατάσταση. Τα δεδομένα της μονάδας USB αντικαθίστανται.'),
           ('Βοηθός εγκατάστασης', 'Για αναβάθμιση των Windows που υπάρχουν ήδη στον υπολογιστή.'),
           ('Εικόνα δίσκου (ISO)', 'Για εικονικές μηχανές ή δικά σας εργαλεία εγκατάστασης.')],
  s2_t='2 · Εγκατάσταση των Windows',
  s2=['Δημιουργήστε αντίγραφα ασφαλείας των δεδομένων σας. Η καθαρή εγκατάσταση διαγράφει τη μονάδα '
      'προορισμού.',
      'Συνδέστε τη μονάδα USB, επανεκκινήστε τον υπολογιστή και ξεκινήστε από τη μονάδα USB. Ανάλογα '
      'με τον κατασκευαστή, το μενού εκκίνησης ανοίγει συνήθως με F12, F11, F8 ή Esc.',
      'Επιλέξτε γλώσσα και πληκτρολόγιο, στη συνέχεια την εγκατάσταση των Windows {v} και επιβεβαιώστε '
      'ότι θα διαγραφούν όλα τα δεδομένα του υπολογιστή.',
      'Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό σας και πληκτρολογήστε τον αριθμό-κλειδί '
      'προϊόντος, όταν σας ζητηθεί. Τα Windows επιλέγουν τότε αυτόματα τη σωστή έκδοση. Εναλλακτικά: '
      '<b>Δεν έχω αριθμό-κλειδί προϊόντος</b> και στη συνέχεια επιλέξτε <b>{edition}</b>.',
      'Αποδεχτείτε τους όρους άδειας χρήσης, επιλέξτε τη μονάδα προορισμού και ακολουθήστε τις οδηγίες.'],
  s3_t='3 · Ενεργοποίηση των Windows',
  s3=['Αν πληκτρολογήσατε τον αριθμό-κλειδί κατά την εγκατάσταση, τα Windows ενεργοποιούνται αυτόματα '
      'μόλις ο υπολογιστής συνδεθεί στο internet.',
      'Διαφορετικά: <b>{pfad}</b>, πληκτρολογήστε τον αριθμό-κλειδί και επιλέξτε <b>Ενεργοποίηση</b>.',
      'Στις <b>{pfad_kurz}</b> θα εμφανίζεται πλέον ότι τα Windows είναι ενεργοποιημένα.'],
  hinweis_t='Καλό να γνωρίζετε',
  hinweise=['{upgrade}', '{zusatz}'],
  hilfe_t='Σας βοηθάμε',
  hilfe='Για ερωτήσεις σχετικά με την εγκατάσταση ή την ενεργοποίηση μιλήστε μαζί μας στα ελληνικά '
        'ή στα αγγλικά. Έχετε έτοιμο τον αριθμό παραγγελίας σας.',
  quelle='Πηγή: Microsoft, σελίδα λήψης και άρθρο «Ενεργοποίηση των Windows». Οι ονομασίες ενδέχεται '
         'να διαφέρουν ελαφρώς ανά έκδοση.',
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
 'el': dict(s2_4='Επιλέξτε <b>Δεν έχω αριθμό-κλειδί προϊόντος</b> και στη συνέχεια <b>{edition}</b>. Τον '
                 'αριθμό-κλειδί τον πληκτρολογείτε μετά την εγκατάσταση (βήμα 3).',
            s3=['Συνδέστε τον υπολογιστή στο internet.',
                'Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό σας. Στη συνέχεια: <b>{pfad}</b>, '
                'πληκτρολογήστε τον αριθμό-κλειδί και επιλέξτε <b>Ενεργοποίηση</b>.',
                'Στις <b>{pfad_kurz}</b> θα εμφανίζεται πλέον ότι τα Windows είναι ενεργοποιημένα.']),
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
                 'Τον αριθμό-κλειδί {ed} τον πληκτρολογείτε μετά την εγκατάσταση (βήμα 3).',
            s3=['Συνδέστε τον υπολογιστή στο internet.',
                'Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό σας. Στη συνέχεια: <b>{pfad}</b>, '
                'πληκτρολογήστε τον αριθμό-κλειδί {ed} και επιβεβαιώστε. Τα Windows αλλάζουν έτσι από Pro '
                'σε {ed}.',
                'Στις <b>{pfad_kurz}</b> θα εμφανίζονται πλέον η έκδοση {edition} και ότι τα Windows '
                'είναι ενεργοποιημένα.']),
}
for _l, _w in _ED.items():
    T['W-EDITION'][_l]['s2'][3] = _w['s2_4']
    T['W-EDITION'][_l]['s3'] = _w['s3']
    T['W-EDITION'][_l]['hinweise'] = ['{upgrade}', '{zusatz}']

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
             zusatz='Τα Windows 11 απαιτούν TPM 2.0, Secure Boot και υποστηριζόμενο επεξεργαστή. '
                    'Ελέγξτε τα πρώτα με την εφαρμογή PC Health Check της Microsoft.'),
 },
}
UPGRADE = {
 'de': {'Pro': 'Ist bereits Windows {v} Home installiert, genügt Schritt 3: Mit Ihrem '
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
 'en': {'Pro': 'If Windows {v} Home is already installed, step 3 is all you need: your Pro key '
               'upgrades Home directly to Pro, without reinstalling.',
        'Home': 'Windows {v} Home requires an internet connection and a Microsoft account during '
                'initial setup.',
        'PfW': 'If Windows {v} Pro is already installed, step 3 is all you need: your Pro for '
               'Workstations key upgrades Pro directly to Pro for Workstations, without reinstalling.',
        'Enterprise': 'The switch from Pro to Enterprise is done with the product key, without '
                      'reinstalling and without a restart.',
        'Education': 'The switch from Pro to Education is done with the product key, without '
                     'reinstalling; a restart is required afterwards.'},
 'el': {'Pro': 'Αν είναι ήδη εγκατεστημένα τα Windows {v} Home, αρκεί το βήμα 3: με τον αριθμό-κλειδί '
               'Pro τα Home αναβαθμίζονται απευθείας σε Pro, χωρίς νέα εγκατάσταση.',
        'Home': 'Τα Windows {v} Home απαιτούν σύνδεση στο internet και λογαριασμό Microsoft κατά την '
                'αρχική ρύθμιση.',
        'PfW': 'Αν υπάρχουν ήδη Windows {v} Pro, αρκεί το βήμα 3: με τον αριθμό-κλειδί Pro for '
               'Workstations αναβαθμίζονται απευθείας, χωρίς νέα εγκατάσταση.',
        'Enterprise': 'Η αλλαγή από Pro σε Enterprise γίνεται με τον αριθμό-κλειδί, χωρίς νέα εγκατάσταση '
                      'και χωρίς επανεκκίνηση.',
        'Education': 'Η αλλαγή από Pro σε Education γίνεται με τον αριθμό-κλειδί, χωρίς νέα εγκατάσταση· '
                     'στη συνέχεια απαιτείται επανεκκίνηση.'},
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
}

CSS = r"""
.ein { margin: 3.5mm 0 0; color: #5B6F6B; }
h2 { margin: 3mm 0 0; font-size: 8.2pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase;
     color: #1E3A8A; border-bottom: 1.2px solid #23B8A6; padding-bottom: 3px; }
.blk { break-inside: avoid; }
.kach { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-top: 6px; }
.k { border: 1px solid #DCE8E6; border-radius: 6px; padding: 3px 9px 4px; background: rgba(255,255,255,.9); }
.kl { font-size: 9.2pt; font-weight: 700; color: #1E3A8A; } .kw { font-size: 7.8pt; color: #5B6F6B; }
.link { margin: 5px 0 4px; padding: 5px 11px; border-left: 3px solid #23B8A6; background: #F2FBFA;
        font-weight: 600; color: #0F7D70; word-break: break-all; }
.wege { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm; }
.weg { font-size: 8.3pt; color: #5B6F6B; text-align: justify; hyphens: auto; border-top: 1px solid #DCE8E6; padding-top: 4px; }
.weg b { display: block; color: #243734; font-size: 8.8pt; }
ol { margin: 4px 0 0; padding-left: 17px; } li { margin: 0 0 2px; color: #5B6F6B; }
li b { color: #243734; } li::marker { color: #0F7D70; font-weight: 700; }
.zwei { display: grid; grid-template-columns: 1.15fr 1fr; gap: 6mm; }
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


def bauen(gruppe, lang, produkt, edition, version, ed_kurz, lizenz):
    t = T[gruppe][lang]; v = V[version][lang]
    fmt = dict(edition=edition, v=version, **v)
    fmt['ed'] = ed_kurz
    fmt['upgrade'] = UPGRADE[lang].get(ed_kurz, '').format(v=version)
    f = lambda s: s.format(**fmt)
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(a), e(b))
                   for a, b in t['brauchen'])
    wege = ''.join('<div class="weg"><b>%s</b>%s</div>' % (e(a), e(b)) for a, b in t['s1_wege'])
    s2 = ''.join('<li>%s</li>' % f(x) for x in t['s2'])
    s3 = ''.join('<li>%s</li>' % f(x) for x in t['s3'])
    hin = ''.join('<p>%s</p>' % e(f(x)) for x in t['hinweise'] if f(x).strip())
    nr, zus = C.kontakt(lang)
    kopf = C.band(lang, 'Microsoft Windows %s' % version, produkt, lizenz, t['titel'],
                  '%s %s' % (STAND_W[lang], STAND[lang]))
    return ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s</style></head><body>'
            '%s%s<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>'
            '<div class="blk"><h2>%s</h2><p class="ein" style="margin-top:5px">%s</p>'
            '<div class="link">%s</div><div class="wege">%s</div></div>'
            '<div class="blk"><h2>%s</h2><ol>%s</ol></div>'
            '<div class="blk"><h2>%s</h2><ol>%s</ol></div>'
            '<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div>'
            '<div class="blk hilfe"><h2>%s</h2><p>%s</p><div class="nr">%s%s</div><div class="nz">%s</div>'
            '<div class="ml">%s</div></div></div>'
            '<p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, C.wasserzeichen(), kopf, e(t['einleitung']), C.schloss(groesse='18px'), e(t['sicher']),
        e(t['brauchen_t']), kach,
        e(t['s1_t']), e(t['s1_text']), e(v['link']), wege,
        e(t['s2_t']), s2, e(t['s3_t']), s3,
        e(t['hinweis_t']), hin, e(t['hilfe_t']), e(t['hilfe']), C.tel(), e(nr), e(zus), C.MAIL, e(t['quelle']))


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True)
    skus = sys.argv[2:] or list(ARTIKEL)
    liste = []
    for sku in skus:
        datei, produkt, edition, version, ed_kurz, art, gruppe = ARTIKEL[sku]
        for lang in ('de', 'en', 'el'):
            name = 'Softano_Anleitung_%s_%s' % (datei, lang)
            open(os.path.join(aus, name + '.html'), 'w').write(
                bauen(gruppe, lang, produkt, edition, version, ed_kurz, CHIP[art][lang]))
            liste.append({'name': name, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
