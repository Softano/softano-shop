"""Installationsanleitungen RDS-CALs (eine A4-Seite, DE/EN/EL) — 23.12.2026.
Quellen: Microsoft Learn (rds-activate-license-server, rds-install-cals, rds-license-session-hosts,
rds-client-access-license), Dell-KB 000191943 (Lizenzprogramm fuer 25-stellige Keys).
Griechisch mit englischen Menuenamen (Windows Server gibt es nicht mit griechischem Setup).
Aufruf: rds.py <ausgabe> [gruppe ...]; Gruppen siehe GRUPPEN (gleiche Anleitung fuer 1/5/10/50er-Pakete)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anleitung import C, e, CSS, STAND_W, STAND_LTSC, T as TA
GRUPPEN = {}
for _v, _oem in (('2025', ('3135', '3136')), ('2022', ('3137', '3138')), ('2019', None)):
    if _oem:
        GRUPPEN['%s_User_OEM' % _v] = [_oem[0] + n for n in '0123']
        GRUPPEN['%s_Device_OEM' % _v] = [_oem[1] + n for n in '0123']
for _v, _a, _b in (('2025', '3335', '3336'), ('2022', '3337', '3338'), ('2019', '3339', '3340')):
    GRUPPEN['%s_User_Volume' % _v] = [_a + n for n in '0123']
    GRUPPEN['%s_Device_Volume' % _v] = [_b + n for n in '0123']
HOSTS = {'2025': '2025, 2022, 2019 {u} 2016', '2022': '2022, 2019 {u} 2016', '2019': '2019 {u} 2016'}
R = {
 'de': dict(u='und', titel='Installationsanleitung', chip='%s · Product Key',
  ein='So installieren Sie Ihre RDS-CALs mit dem Product Key auf Ihrem Remotedesktop-Lizenzserver.',
  brauchen=[('Lizenzserver', '{ls}'), ('Internet', 'zum Aktivieren (TCP-Port 443)'),
            ('Rechte', 'Administrator auf dem Server'), ('Lizenzzertifikat', 'verschlüsseltes PDF, Passwort per SMS')],
  ls={'2025': 'Windows Server 2025', '2022': 'Windows Server 2022 oder neuer', '2019': 'Windows Server 2019 oder neuer'},
  t1='1 · Lizenzserver einrichten (nur beim ersten Mal)',
  s1=['<b>Server-Manager › Verwalten › Rollen und Features hinzufügen</b>, dann <b>Rollenbasierte oder '
      'featurebasierte Installation</b>. Unter <b>Remotedesktopdienste</b> die Rolle '
      '<b>Remotedesktoplizenzierung</b> auswählen und installieren.',
      '<b>Tools › Remotedesktopdienste › Remotedesktoplizenzierungs-Manager</b> öffnen, den Server auswählen, '
      'dann <b>Aktion › Server aktivieren</b>. Wählen Sie <b>Automatische Verbindung (empfohlen)</b>, geben Sie '
      'Ihre Firmendaten ein und schließen Sie den Assistenten ab.'],
  t2='2 · RDS-CALs installieren',
  s2=['Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort. Dort steht Ihr 25-stelliger Product Key.',
      'Klicken Sie im <b>Remotedesktoplizenzierungs-Manager</b> mit der rechten Maustaste auf den Lizenzserver, '
      'dann <b>Lizenzen installieren</b> und <b>Weiter</b>.',
      'Lizenzprogramm <b>Lizenzpaket (Kauf im Einzelhandel)</b> auswählen, Product Key eingeben, '
      '<b>Hinzufügen</b> und <b>Weiter</b>.',
      'Nach <b>Fertig stellen</b> erscheinen die neuen CALs in der Übersicht des Lizenzservers.'],
  t3='3 · Sitzungshost mit dem Lizenzserver verbinden',
  s3=['Öffnen Sie auf dem Remotedesktop-Sitzungshost den Editor für Gruppenrichtlinien (<b>gpedit.msc</b>): '
      '<b>Computerkonfiguration › Administrative Vorlagen › Windows-Komponenten › Remotedesktopdienste › '
      'Remotedesktop-Sitzungshost › Lizenzierung</b>.',
      '<b>Angegebene Remotedesktop-Lizenzserver verwenden</b>: aktivieren und den Namen des Lizenzservers eintragen.',
      '<b>Remotedesktop-Lizenzierungsmodus festlegen</b>: aktivieren und <b>{modus}</b> auswählen.'],
  modus={'User': 'Pro Benutzer', 'Device': 'Pro Gerät'},
  hin=['Diese CALs gelten für Sitzungshosts mit Windows Server {hosts}.', '{typ}',
       'Die normale Windows Server CAL ist zusätzlich nötig.'],
  typ={'User': 'Pro Benutzer setzt eine Active-Directory-Domäne voraus. In einer Arbeitsgruppe geht nur Pro Gerät.',
       'Device': 'Pro Gerät funktioniert in einer Domäne und in einer Arbeitsgruppe.'},
  quelle='Quellen: Microsoft Learn (Remotedesktopdienste: Lizenzserver aktivieren, RDS-CALs installieren, '
         'Sitzungshosts lizenzieren). Bezeichnungen können leicht abweichen.'),
 'en': dict(u='and', titel='Installation guide', chip='%s · Product Key',
  ein='This guide shows you how to install your RDS CALs on your Remote Desktop license server with the product key.',
  brauchen=[('License server', '{ls}'), ('Internet', 'for activation (TCP port 443)'),
            ('Permissions', 'administrator on the server'), ('Licence certificate', 'encrypted PDF, password by SMS')],
  ls={'2025': 'Windows Server 2025', '2022': 'Windows Server 2022 or later', '2019': 'Windows Server 2019 or later'},
  t1='1 · Set up the license server (first time only)',
  s1=['<b>Server Manager › Manage › Add Roles and Features</b>, then <b>Role-based or feature-based '
      'installation</b>. Under <b>Remote Desktop Services</b>, select <b>Remote Desktop Licensing</b> and install it.',
      'Open <b>Tools › Remote Desktop Services › Remote Desktop Licensing Manager</b>, select the server, then '
      '<b>Action › Activate Server</b>. Choose <b>Automatic connection (recommended)</b>, enter your company '
      'information and complete the wizard.'],
  t2='2 · Install the RDS CALs',
  s2=['Open the licence certificate with your password. It contains your 25-character product key.',
      'In <b>Remote Desktop Licensing Manager</b>, right-click the license server, then select '
      '<b>Install Licenses</b> and <b>Next</b>.',
      'Select the license program <b>License Pack (Retail Purchase)</b>, enter the product key, then <b>Add</b> '
      'and <b>Next</b>.',
      'After you select <b>Finish</b>, the new CALs appear in the license server overview.'],
  t3='3 · Connect the session host to the license server',
  s3=['On the Remote Desktop Session Host, open the Group Policy Editor (<b>gpedit.msc</b>): <b>Computer '
      'Configuration › Administrative Templates › Windows Components › Remote Desktop Services › Remote Desktop '
      'Session Host › Licensing</b>.',
      '<b>Use the specified Remote Desktop license servers</b>: enable it and enter the name of the license server.',
      '<b>Set the Remote Desktop licensing mode</b>: enable it and select <b>{modus}</b>.'],
  modus={'User': 'Per User', 'Device': 'Per Device'},
  hin=['These CALs are valid for session hosts running Windows Server {hosts}.', '{typ}',
       'The standard Windows Server CAL is required in addition.'],
  typ={'User': 'Per User requires an Active Directory domain. In a workgroup, only Per Device is possible.',
       'Device': 'Per Device works in a domain and in a workgroup.'},
  quelle='Sources: Microsoft Learn (Remote Desktop Services: activate the license server, install RDS CALs, '
         'license session hosts). Labels may differ slightly.'),
 'el': dict(u='και', titel='Οδηγός εγκατάστασης', chip='%s · Product Key',
  ein='Εγκατάσταση των αδειών RDS CAL στον διακομιστή αδειών σας με το κλειδί προϊόντος λογισμικού (Product Key).',
  brauchen=[('Διακομιστής αδειών', '{ls}'), ('Σύνδεση στο Internet', 'για την ενεργοποίηση (θύρα TCP 443)'),
            ('Δικαιώματα διαχειριστή', 'στον διακομιστή'), ('Πιστοποιητικό άδειας', 'κρυπτογραφημένο PDF, κωδικός με SMS')],
  ls={'2025': 'Windows Server 2025', '2022': 'Windows Server 2022 ή νεότερος', '2019': 'Windows Server 2019 ή νεότερος'},
  t1='1 · Ρύθμιση του διακομιστή αδειών (μόνο την πρώτη φορά)',
  s1=['Μεταβείτε σε <b>Server Manager › Manage › Add Roles and Features</b> και επιλέξτε <b>Role-based or '
      'feature-based installation</b>. Στην ενότητα <b>Remote Desktop Services</b> επιλέξτε τον ρόλο <b>Remote '
      'Desktop Licensing</b> και εγκαταστήστε τον.',
      'Ανοίξτε <b>Tools › Remote Desktop Services › Remote Desktop Licensing Manager</b>, επιλέξτε τον διακομιστή '
      'και πατήστε <b>Action › Activate Server</b>. Επιλέξτε <b>Automatic connection (recommended)</b>, '
      'συμπληρώστε τα στοιχεία της εταιρείας σας και ολοκληρώστε τον οδηγό.'],
  t2='2 · Εγκατάσταση των αδειών RDS CAL',
  s2=['Ανοίξτε το πιστοποιητικό άδειας χρήσης με τον κωδικό του SMS. Εκεί θα βρείτε το κλειδί προϊόντος λογισμικού '
      '(25 χαρακτήρες).',
      'Στο <b>Remote Desktop Licensing Manager</b> κάντε δεξί κλικ στον διακομιστή αδειών και επιλέξτε <b>Install '
      'Licenses</b> και <b>Next</b>.',
      'Επιλέξτε <b>License Pack (Retail Purchase)</b>, πληκτρολογήστε το κλειδί προϊόντος λογισμικού και πατήστε '
      '<b>Add</b> και <b>Next</b>.',
      'Μόλις πατήσετε <b>Finish</b>, οι νέες άδειες εμφανίζονται στην επισκόπηση του διακομιστή αδειών.'],
  t3='3 · Σύνδεση του Session Host με τον διακομιστή αδειών',
  s3=['Στον Remote Desktop Session Host ανοίξτε το πρόγραμμα <b>gpedit.msc</b> και μεταβείτε σε <b>Computer '
      'Configuration › Administrative Templates › Windows Components › Remote Desktop Services › Remote Desktop '
      'Session Host › Licensing</b>.',
      'Ενεργοποιήστε την πολιτική <b>Use the specified Remote Desktop license servers</b> και καταχωρίστε το όνομα '
      'του διακομιστή αδειών.',
      'Ενεργοποιήστε την πολιτική <b>Set the Remote Desktop licensing mode</b> και επιλέξτε <b>{modus}</b>.'],
  modus={'User': 'Per User', 'Device': 'Per Device'},
  hin=['Οι άδειες αυτές ισχύουν για Session Hosts με Windows Server {hosts}.', '{typ}',
       'Απαιτείται επιπλέον η βασική άδεια πρόσβασης Windows Server CAL.'],
  typ={'User': 'Η λειτουργία Per User απαιτεί τομέα Active Directory. Σε ομάδα εργασίας υποστηρίζεται μόνο η Per Device.',
       'Device': 'Η λειτουργία Per Device υποστηρίζεται τόσο σε τομέα όσο και σε ομάδα εργασίας.'},
  quelle='Πηγές: Microsoft Learn (Remote Desktop Services). Οι ονομασίες των μενού αναφέρονται στα αγγλικά και '
         'ενδέχεται να διαφέρουν ελαφρώς.'),
}


def bauen(gruppe, lang):
    v, typ, art = gruppe.split('_'); t = R[lang]; a = TA['W-RETAIL'][lang]
    fm = dict(ls=t['ls'][v], hosts=HOSTS[v].format(u=t['u']), modus=t['modus'][typ], typ=t['typ'][typ])
    f = lambda s: s.format(**fm)
    ol = lambda ti, xs: '<div class="blk"><h2>%s</h2><ol>%s</ol></div>' % (e(ti), ''.join('<li>%s</li>' % f(x) for x in xs))
    kach = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>' % (e(x), e(f(y))) for x, y in t['brauchen'])
    nr, zus = C.kontakt(lang)
    kopf = C.band(lang, 'Microsoft Windows Server %s' % v, 'Windows Server %s RDS %s-CAL' % (v, typ), t['chip'] % art,
                  t['titel'], '%s %s' % (STAND_W[lang], STAND_LTSC[lang]))
    html = ('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><style>%s%s%s%s</style></head><body>%s%s'
            '<div class="ci-inhalt"><p class="ein">%s</p><div class="sicher">%s<span>%s</span></div>'
            '<div class="blk"><h2>%s</h2><div class="kach">%s</div></div>%s%s%s'
            '<div class="zwei"><div class="blk"><h2>%s</h2><div class="box">%s</div></div>'
            '<div class="blk hilfe"><h2>%s</h2><p>%s</p><div class="nr">%s%s</div><div class="nz">%s</div>'
            '<div class="ml">%s</div></div></div><p class="q">%s</p></div></body></html>') % (
        lang, C.schriften(), C.BASIS_CSS, CSS, 'li{text-align:justify;hyphens:auto}', C.wasserzeichen(), kopf, e(t['ein']),
        C.schloss(groesse='18px'), e(a['sicher']), e(a['brauchen_t']), kach, ol(t['t1'], t['s1']), ol(t['t2'], t['s2']),
        ol(t['t3'], t['s3']), e(a['hinweis_t']), ''.join('<p>%s</p>' % e(f(x)) for x in t['hin']),
        e(a['hilfe_t']), e(a['hilfe']), C.tel(), e(nr), e(zus), C.MAIL, e(t['quelle']))
    return html


if __name__ == '__main__':
    aus = sys.argv[1]; os.makedirs(aus, exist_ok=True); liste = []
    for g in sys.argv[2:] or GRUPPEN:
        v, typ, art = g.split('_')
        for lang in ('de', 'en', 'el'):
            n = 'Softano_Anleitung_Windows_Server_%s_RDS_%s-CAL_%s_%s' % (v, typ, art, lang)
            open(os.path.join(aus, n + '.html'), 'w').write(bauen(g, lang)); liste.append({'name': n, 'fuss': C.fuss(lang)})
    json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
