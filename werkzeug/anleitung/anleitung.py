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
  titel='Installationsanleitung', stand='Stand',
  einleitung='So laden Sie Windows bei Microsoft herunter, installieren es und aktivieren es mit '
             'Ihrem Product Key.',
  sicher='Ihren Product Key erhalten Sie in einer separaten E-Mail als AES-256-verschlüsseltes '
         'PDF-Lizenzzertifikat, das Passwort dazu getrennt, in der Regel per SMS. Ihr Product Key steht '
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
  s2=['Sichern Sie Ihre Daten. Eine Neuinstallation löscht die gewählte Partition.',
      'Stecken Sie den USB-Stick ein, starten Sie den PC neu und starten Sie vom USB-Stick. Das '
      'Startmenü öffnet sich je nach Hersteller meist mit F12, F11, F8 oder Esc.',
      'Wählen Sie Sprache, Uhrzeit und Tastatur, dann <b>Jetzt installieren</b>.',
      'Öffnen Sie das Lizenzzertifikat mit Ihrem Passwort und geben Sie den Product Key ein, wenn Windows danach fragt. Windows wählt dann selbst die '
      'richtige Edition. Alternativ: <b>Ich habe keinen Product Key</b> und anschließend '
      '<b>{edition}</b> auswählen.',
      'Wählen Sie <b>Benutzerdefiniert: nur Windows installieren</b>, das Ziellaufwerk, und folgen '
      'Sie den Anweisungen.'],
  s3_t='3 · Windows aktivieren',
  s3=['Haben Sie den Product Key schon bei der Installation eingegeben, aktiviert sich Windows '
      'automatisch, sobald der PC mit dem Internet verbunden ist.',
      'Sonst: <b>{pfad}</b>, Product Key eingeben und <b>Aktivieren</b> wählen.',
      'Unter <b>{pfad_kurz}</b> sollte danach „Aktiv“ stehen.'],
  hinweis_t='Gut zu wissen',
  hinweise=['{upgrade}',
            '{zusatz}'],
  hilfe_t='Wir helfen Ihnen',
  hilfe='Bei Fragen zur Installation oder Aktivierung erreichen Sie uns auf Deutsch, Englisch '
        'oder Griechisch. Halten Sie bitte Ihre Bestellnummer bereit.',
  quelle='Quelle der Schritte: Microsoft, Download-Seite und Support-Artikel „Windows aktivieren“. '
         'Bezeichnungen können je nach Windows-Version leicht abweichen.',
 ),
}
# Werte je Produkt (Windows-Version), je Sprache
V = {
 '11': {'de': dict(link='https://www.microsoft.com/de-de/software-download/windows11',
                   pfad='Start › Einstellungen › System › Aktivierung › Product Key ändern',
                   pfad_kurz='Einstellungen › System › Aktivierung',
                   zusatz='Windows 11 setzt TPM 2.0, Secure Boot und einen unterstützten Prozessor '
                          'voraus. Prüfen können Sie das vorab mit der App „PC-Integritätsprüfung“ '
                          'von Microsoft.')},
}
UPGRADE = {'de': {'Pro': 'Ist bereits Windows {v} Home installiert, genügt Schritt 3: Mit Ihrem '
                         'Pro-Schlüssel wird Home direkt zu Pro, ohne Neuinstallation.'}}

CSS = r"""
.ein { margin: 4mm 0 0; color: #5B6F6B; }
h2 { margin: 3mm 0 0; font-size: 8.2pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase;
     color: #1E3A8A; border-bottom: 1.2px solid #23B8A6; padding-bottom: 3px; }
.blk { break-inside: avoid; }
.kach { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-top: 6px; }
.k { border: 1px solid #DCE8E6; border-radius: 6px; padding: 4px 9px 5px; background: rgba(255,255,255,.9); }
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
    name = 'Softano_Anleitung_Windows_11_Pro_de'
    open(os.path.join(aus, name + '.html'), 'w').write(
        bauen('W-RETAIL', 'de', 'Windows 11 Pro', 'Windows 11 Pro', '11', 'Pro', 'Retail · Online-Aktivierung'))
    json.dump([{'name': name, 'fuss': C.fuss('de')}], open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False)
