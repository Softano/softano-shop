"""Softano-CI-Baustein für alle Kunden-PDFs — 20.12.2026.

Eine Quelle für Schrift, Farben, Logo, Kopfband, Fuß und Wasserzeichen.
Regeln: Projektdokument claude/softano-ci-plan.md (Stergios, 20.12.):
  · Schrift Roboto überall (hier als feste Schnitte „SofRoboto“ eingebettet)
  · Kopf: dunkles Band im Verlauf der Startseite, helles Logo
  · Rufnummer je Sprache: DE nur 0800 (kostenfrei), EN/EL nur +30
Druck: node ci/render.js <ordner> [liste.json]  (liste: name, fuss)
"""
import base64, html, io, os

HIER = os.path.dirname(os.path.abspath(__file__))
SHOP = os.path.abspath(os.path.join(HIER, '..', '..'))

# ---------------------------------------------------------------- Farben (Startseite)
F = dict(
    blau='#1E3A8A',        # Überschriften
    tuerkis='#23B8A6',     # Akzent, Linien
    tuerkis_d='#0F7D70',   # kleine Hervorhebung auf Weiß
    text='#5B6F6B',        # Fließtext
    dunkel='#243734',      # Haupttext dunkel
    nacht='#1B232B',       # dunkle Flächen
    hell='#F2FBFA',        # helle Kästen
    linie='#DCE8E6',       # feine Linien
    leise='#8A9A97',       # Quellen, Seitenzahl
)
VERLAUF = 'linear-gradient(118deg,#0D6F66 0%,#125F6E 38%,#1A3F7E 72%,#1E3A8A 100%)'

# ---------------------------------------------------------------- Kontakt je Sprache
KONTAKT = {
    'de': ('0800 588 55 22', 'kostenfrei aus dem deutschen Festnetz · Mo–Fr 9:00–17:00 Uhr'),
    'en': ('+30 2311 768203', 'Mon–Fri 10:00–18:00'),
    'el': ('+30 2311 768203', 'Δευ–Παρ 10:00–18:00'),
}
MAIL = 'support@softano.eu'
SEITE = {'de': 'Seite', 'en': 'Page', 'el': 'Σελίδα'}

GEWICHTE = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}


def e(x):
    return html.escape(x or '')


def _b64(pfad, mime):
    with open(pfad, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())


def schriften():
    """@font-face für SofRoboto (feste Roboto-Schnitte mit Griechisch)."""
    return ''.join(
        "@font-face{font-family:SofRoboto;font-weight:%d;src:url('file://%s') format('truetype');}"
        % (w, os.path.join(HIER, 'schrift', 'SofRoboto-%s.ttf' % n)) for w, n in GEWICHTE.items())


LOGO_BREITE = None  # z. B. (560, 340): Logos hell/dunkel verkleinert einbetten (Datenblätter)
_LOGO = {}


def _logo(pfad, i):
    if not LOGO_BREITE:
        return _b64(pfad, 'image/png')
    if pfad not in _LOGO:
        from PIL import Image
        b = Image.open(pfad).convert('RGBA')
        w = LOGO_BREITE[i]
        b = b.resize((w, round(b.height * w / b.width)), Image.LANCZOS)
        puf = io.BytesIO()
        b.save(puf, 'PNG')
        _LOGO[pfad] = 'data:image/png;base64,' + base64.b64encode(puf.getvalue()).decode()
    return _LOGO[pfad]


def logo_hell():
    return _logo(os.path.join(SHOP, 'mail', 'logo-hell.png'), 0)


def logo_dunkel():
    return _logo(os.path.join(SHOP, 'werkzeug', 'datenblatt', 'logo.png'), 1)


def wasserzeichen():
    """Kleine „softano.eu“, schräg, Reihen versetzt — wie auf den Produktkarten."""
    t = []
    for z in range(9):
        for s in range(5):
            t.append('<span style="left:%dmm;top:%dmm">softano.eu</span>'
                     % (s * 50 + (25 if z % 2 else 0) - 8, z * 38 + 6))
    return '<div class="ci-wz">' + ''.join(t) + '</div>'


# Telefonzeichen (Material-Symbol „phone“, Apache 2.0) als SVG — bleibt im PDF scharf
TEL_PFAD = ('M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 '
            '3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 '
            '1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z')


def tel(farbe=None, groesse='1em'):
    """Telefonzeichen, wird vor jede Rufnummer gesetzt."""
    return ('<svg viewBox="0 0 24 24" style="width:%s;height:%s;vertical-align:-0.12em;margin-right:.3em;">'
            '<path fill="%s" d="%s"/></svg>') % (groesse, groesse, farbe or F['tuerkis_d'], TEL_PFAD)


SCHLOSS_PFAD = ('M18 8h-1V6c0-2.76-2.24-5-5-5S7 3.24 7 6v2H6c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 '
                '2-.9 2-2V10c0-1.1-.9-2-2-2zm-6 9c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2zm3.1-9H8.9V6c0-1.71 '
                '1.39-3.1 3.1-3.1 1.71 0 3.1 1.39 3.1 3.1v2z')


def schloss(farbe=None, groesse='1em'):
    """Schloss-Zeichen (Material-Symbol „lock“, Apache 2.0) für den sicheren Schlüsselversand."""
    return ('<svg viewBox="0 0 24 24" style="width:%s;height:%s;vertical-align:-0.14em;margin-right:.35em;">'
            '<path fill="%s" d="%s"/></svg>') % (groesse, groesse, farbe or F['tuerkis_d'], SCHLOSS_PFAD)


def kontakt(lang):
    """(Nummer, Zusatz) nach der Rufnummernregel."""
    return KONTAKT[lang]


# Grundgerüst: Seite, Schrift, Kopfband, Wasserzeichen, Blocksatz
BASIS_CSS = r"""
@page { size: A4; margin: 0 0 17mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: SofRoboto, Roboto, Arial, sans-serif; color: %(dunkel)s;
       font-size: 9.4pt; line-height: 1.46; }
.ci-wz { position: fixed; top: 0; left: 0; width: 210mm; height: 297mm; overflow: hidden; z-index: 50; pointer-events: none; }
.ci-wz span { position: absolute; font-size: 9.5pt; font-weight: 700; color: %(blau)s; opacity: .13;
              transform: rotate(22deg); transform-origin: 0 0; white-space: nowrap; }
.ci-band { background: %(verlauf)s; color: #fff; padding: 7mm 15mm 5.5mm; }
.ci-band .o { display: flex; justify-content: space-between; align-items: center; }
.ci-band .o img { height: 30px; }
.ci-band .o .r { text-align: right; font-size: 8pt; color: rgba(255,255,255,.78); }
.ci-band .o .r b { display: block; font-size: 11pt; font-weight: 600; color: #fff; }
.ci-band .z { margin-top: 4mm; font-size: 7.8pt; font-weight: 600; letter-spacing: .12em;
              color: #9FE8DE; text-transform: uppercase; }
.ci-band .t { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.ci-band h1 { margin: 1px 0 0; font-size: 21pt; font-weight: 700; letter-spacing: -.01em; line-height: 1.15; }
.ci-band .chip { display: inline-block; font-size: 7.8pt; font-weight: 600; padding: 2px 10px;
                 border: 1px solid rgba(255,255,255,.55); border-radius: 20px; background: rgba(255,255,255,.10); }
.ci-inhalt { padding: 0 15mm; }
p, li, .bs { text-align: justify; hyphens: auto; -webkit-hyphens: auto; }
""" % dict(F, verlauf=VERLAUF)


def band(lang, zeile, titel, chip, dok, stand):
    """Dunkles Kopfband: Logo hell, rechts Dokumentart und Stand, darunter Titel."""
    return ('<div class="ci-band"><div class="o"><img src="%s"><div class="r"><b>%s</b>%s</div></div>'
            '<div class="z">%s</div><div class="t"><h1>%s</h1>%s</div></div>') % (
        logo_hell(), e(dok), e(stand), e(zeile), e(titel),
        ('<span class="chip">%s</span>' % e(chip)) if chip else '')


def fuss(lang):
    """Fußzeile (Puppeteer-Vorlage): Logo · Kontakt nach Sprache · Mail · Seitenzahl."""
    nr, zus = KONTAKT[lang]
    return (
        '<div style="width:100%%;margin:0 15mm;font-family:SofRoboto,Roboto,sans-serif;font-size:7px;'
        'line-height:1.55;border-top:1.2px solid %(t)s;padding-top:5px;display:flex;align-items:center;'
        'gap:14px;-webkit-print-color-adjust:exact;">'
        '<img src="%(logo)s" style="height:14px;">'
        '<div style="flex:1;border-left:1px solid %(l)s;padding-left:12px;">'
        '<div>%(tel)s<b style="color:%(b)s;font-weight:700;">%(nr)s</b><span style="color:%(x)s;"> · %(zus)s</span></div>'
        '<div><span style="color:%(td)s;font-weight:600;">%(mail)s</span><span style="color:%(x)s;"> · softano.eu</span></div></div>'
        '<div style="color:%(le)s;white-space:nowrap;">%(s)s <span class="pageNumber"></span> / '
        '<span class="totalPages"></span></div></div>') % dict(
        t=F['tuerkis'], l=F['linie'], b=F['blau'], x=F['text'], td=F['tuerkis_d'], le=F['leise'],
        logo=logo_dunkel(), tel=tel(groesse='8px'), nr=e(nr), zus=e(zus), mail=MAIL, s=SEITE[lang])
