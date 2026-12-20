"""Softano-Datenblatt: baut je Hardware-Artikel und Sprache ein HTML, das
render.js zu einem A4-PDF druckt.

Die Inhalte kommen aus dem LIVE-Produkttext im Shop (nicht aus eigenen
Daten), damit Datenblatt und Produktseite nie auseinanderlaufen:
Kopfzeile, Modell, Zustand, die sechs Kacheln, die Schachtzeichnung, die
technischen Daten, „Zustand und Herkunft", Lieferzeit, Herstelleradresse und
der Hinweis zu Herstellerangaben. Fest im Generator stehen nur die
Beschriftungen des Blatts, die Kontaktdaten, die Quelle je Marke und der
Text zu Klasse A (wie auf der Seite Zustandsklassen).

Aufruf:  python3 datenblatt.py <ausgabeordner> <sku> [<sku> ...]
"""
import base64, datetime, html, json, os, re, sys

from bs4 import BeautifulSoup

sys.path.insert(0, '/home/claude/hw')
import anlegen as A  # noqa: E402

HIER = os.path.dirname(os.path.abspath(__file__))
STAND = datetime.date.today()

L = {
    'de': dict(titel='Datenblatt', stand='Stand', preis='Individueller Preis',
               preis2='3 Angebote zur Auswahl', zeich='Laufwerke und Controller',
               garantie='Garantie', lieferzeit='Lieferzeit',
               quelle='Quelle der technischen Angaben', seite='Seite',
               klasse_t='Klasse A — sehr gut',
               klasse='Feine Kratzer und leichte Rackspuren zulässig. Keine Dellen, '
                      'kein Rost, keine Fremdbeschriftung, alle Blenden vorhanden. '
                      'Voll funktionsfähig.'),
    'en': dict(titel='Datasheet', stand='As of', preis='Individual price',
               preis2='3 quotes to choose from', zeich='Drives and controllers',
               garantie='Warranty', lieferzeit='Delivery time',
               quelle='Source of technical data', seite='Page',
               klasse_t='Class A — very good',
               klasse='Fine scratches and light rack marks permissible. No dents, '
                      'no corrosion, no third-party markings, all bezels present. '
                      'Fully functional.'),
    'el': dict(titel='Datasheet', stand='Ενημέρωση', preis='Εξατομικευμένη τιμή',
               preis2='3 προσφορές προς επιλογή', zeich='Δίσκοι και ελεγκτές',
               garantie='Εγγύηση', lieferzeit='Χρόνος παράδοσης',
               quelle='Πηγή τεχνικών στοιχείων', seite='Σελίδα',
               klasse_t='Κατηγορία A — πολύ καλή',
               klasse='Επιτρέπονται λεπτές γρατζουνιές και ελαφρά ίχνη από ικρίωμα. '
                      'Χωρίς βαθουλώματα, χωρίς σκουριά, χωρίς ξένες σημάνσεις, με '
                      'όλες τις προσόψεις. Πλήρως λειτουργικό.'),
}

# Quelle je Marke — die Unterlagen, aus denen die Produkttexte gebaut sind.
QUELLE = {
    '50': {'de': 'Dell Technologies, Spezifikationsblätter und Technical Guides',
           'en': 'Dell Technologies, specification sheets and technical guides',
           'el': 'Dell Technologies, φύλλα προδιαγραφών και technical guides'},
    '51': {'de': 'HPE QuickSpecs', 'en': 'HPE QuickSpecs', 'el': 'HPE QuickSpecs'},
    '52': {'de': 'Lenovo Press, Product Guides', 'en': 'Lenovo Press, product guides',
           'el': 'Lenovo Press, product guides'},
    '53': {'de': 'Fsas Technologies, Datenblätter und Systemkonfiguratoren',
           'en': 'Fsas Technologies, data sheets and system configurators',
           'el': 'Fsas Technologies, datasheets και διαμορφωτές συστήματος'},
}

DATUM = {'de': STAND.strftime('%d.%m.%Y'),
         'el': STAND.strftime('%d.%m.%Y'),
         'en': STAND.strftime('%d %B %Y').lstrip('0')}


def _t(e):
    if not e:
        return ''
    x = re.sub(r'\s+', ' ', e.get_text(' ', strip=True)).strip()
    return re.sub(r' ([.,;:)])', r'\1', x).replace('( ', '(')


def zerlegen(desc):
    """Holt die Bausteine aus dem Produkttext einer Sprache."""
    s = BeautifulSoup(desc, 'html.parser')
    r = {}
    hw = s.find(class_='sof-hw')
    # Kopf: Zeile „HPE ProLiant · 2U Rack", Modell, Zustandsabzeichen
    kopf = hw.find('h2')
    r['modell'] = _t(kopf)
    chip = kopf.find_next_sibling('span')
    r['zustand'] = _t(chip)
    vor = kopf.find_previous_sibling('div')
    r['zeile'] = _t(vor)
    r['kacheln'] = []
    for k in s.find_all(class_='sof-kachel')[:6]:
        teile = [t.strip() for t in k.find_all(string=True) if t.strip()]
        if len(teile) >= 2:
            r['kacheln'].append((teile[0], ' '.join(teile[1:])))
    # Abschnitte
    dets = s.find_all('details')
    r['tech'] = []
    r['zeichnung'] = None
    tech = dets[0]
    inhalt = tech.find('div', style=re.compile('border-top'))
    for grp in inhalt.find_all('div', recursive=False):
        ueb = grp.find('div', style=re.compile('text-transform:uppercase'))
        if ueb is not None:
            r['tech'].append((_t(ueb), []))
        for z in grp.find_all(class_='sof-zeile'):
            zellen = z.find_all('div', recursive=False)
            if len(zellen) >= 2 and r['tech']:
                wert = zellen[1].decode_contents()
                wert = re.sub(r'<br\s*/?>', '\n', wert)
                wert = BeautifulSoup(wert, 'html.parser').get_text()
                wert = '\n'.join(re.sub(r'\s+', ' ', x).strip() for x in wert.split('\n') if x.strip())
                r['tech'][-1][1].append((_t(zellen[0]), wert))
    r['titel_tech'] = _t(tech.find('h3'))
    zust = dets[2]
    r['titel_zustand'] = _t(zust.find('h3'))
    r['zustand_absaetze'] = [_t(p) for p in zust.find_all('p')] or \
        [_t(x) for x in zust.find_all('div') if x.find('div') is None and len(_t(x)) > 40]
    # Hinweis-Absatz am Ende und Herstelleradresse
    txt = s.get_text('\n')
    for zeile in txt.split('\n'):
        z = zeile.strip()
        if z.startswith(('Angaben zu Ausstattung', 'Specifications and features',
                         'Οι πληροφορίες', 'Τα στοιχεία')):
            r['hinweis'] = z
    hst = s.find('b', string=re.compile(r'(Herstelleradresse|manufacturer address|Hersteller:|Manufacturer:|κατασκευαστή)'))
    if hst:
        r['hersteller_label'] = _t(hst)
        r['hersteller'] = _t(hst.find_parent('div').find_next_sibling('div'))
    # 20.12.2026: Händlerangaben (GPSR) und Gewährleistungssatz aus dem Produkttext
    hd = s.find('b', string=re.compile(r'(Händleradresse EU|EU distributor address|Διεύθυνση διανομέα)'))
    if hd:
        r['haendler_label'] = _t(hd)
        r['haendler'] = _t(hd.find_parent('div').find_next_sibling('div'))
    gw = s.find('p', class_='sof-gewaehr')
    if gw:
        r['gewaehr'] = _t(gw)
    m = re.search(r'(Lieferzeit|Delivery time|Χρόνος παράδοσης):\s*</[^>]+>\s*(?:<[^>]+>\s*)?([^<]+)', desc)
    r['lieferzeit'] = html.unescape(m.group(2)).strip() if m else ''
    return r


def zeichnung_roh(desc):
    """Die Schachtzeichnung als Original-SVG (Groß-/Kleinschreibung erhalten)."""
    for m in re.finditer(r'<svg[^>]*viewBox="0 0 \d+ \d+"[^>]*>.*?</svg>', desc, re.S):
        sv = m.group(0)
        kopf = sv[:sv.index('>') + 1]
        if 'max-width' in kopf and '<rect' in sv:
            return sv
    return None


def logo():
    with open(os.path.join(HIER, 'logo.png'), 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode()


def wasserzeichen():
    """Wie auf den Softwarekarten: kleine „softano.eu", schräg (+22°), Reihen
    versetzt. Als echte Schrift gesetzt, damit sie im PDF scharf bleibt; das
    feste Element wiederholt Chromium auf jeder Seite."""
    teile = []
    for zeile in range(9):
        for spalte in range(5):
            x = spalte * 50 + (25 if zeile % 2 else 0) - 8
            y = zeile * 38 + 6
            teile.append('<span style="left:%dmm;top:%dmm">softano.eu</span>' % (x, y))
    return ''.join(teile)


FUSS = {
    'de': [('0800 588 55 22', 'kostenfrei aus dem deutschen Festnetz · Mo–Fr 9:00–17:00 Uhr'),
           ('+30 2311 768203', 'Mo–Fr 10:00–18:00 Uhr')],
    'en': [('+30 2311 768203', 'Mon–Fri 10:00–18:00')],
    'el': [('+30 2311 768203', 'Δευ–Παρ 10:00–18:00')],
}
SEITE_W = {'de': 'Seite', 'en': 'Page', 'el': 'Σελίδα'}


def fuss(lang):
    """Fußzeile jeder Seite im Softano-Auftritt, Kontakt je Sprache."""
    zeilen = ''.join(
        '<div><b style="color:#1C3A88;font-weight:700;">%s</b>'
        '<span style="color:#6b7785;"> · %s</span></div>' % (e(n), e(t)) for n, t in FUSS[lang])
    return (
        '<div style="width:100%;margin:0 15mm;font-family:SofInter,sans-serif;font-size:7px;'
        'line-height:1.55;border-top:1.2px solid #13B8A7;padding-top:5px;display:flex;'
        'align-items:center;gap:14px;-webkit-print-color-adjust:exact;">'
        '<img src="' + logo() + '" style="height:15px;">'
        '<div style="flex:1;border-left:1px solid #e2e8ee;padding-left:12px;">' + zeilen +
        '<div><span style="color:#13B8A7;font-weight:600;">support@softano.eu</span>'
        '<span style="color:#6b7785;"> · softano.eu</span></div></div>'
        '<div style="color:#8792a0;white-space:nowrap;">' + SEITE_W[lang] +
        ' <span class="pageNumber"></span> / <span class="totalPages"></span></div></div>')


GEWICHTE = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}


def schriften(eingebettet=False):
    """@font-face für die TrueType-Fassung von Inter (werkzeug/datenblatt/schrift).
    Als TrueType bettet Chromium die Schrift klein ein; die installierte
    OTF-Fassung würde als großer Type-3-Font eingebettet."""
    css = ''
    for w, n in GEWICHTE.items():
        pfad = os.path.join(HIER, 'schrift', 'SofInter-%s.ttf' % n)
        if eingebettet:
            with open(pfad, 'rb') as f:
                src = 'data:font/ttf;base64,' + base64.b64encode(f.read()).decode()
        else:
            src = 'file://' + pfad
        css += "@font-face{font-family:SofInter;font-weight:%d;src:url('%s') format('truetype');}" % (w, src)
    return css


def e(x):
    return html.escape(x or '')


def bauen(p, lang):
    T = L[lang]
    desc = p['descriptionTranslated'][lang]
    r = zerlegen(desc)
    zeich = zeichnung_roh(desc)
    marke = p['sku'][:2]
    kacheln = ''.join('<div class="k"><div class="kl">%s</div><div class="kw">%s</div></div>'
                      % (e(a), e(b)) for a, b in r['kacheln'])
    tech = ''
    erst = True
    for ueb, zeilen in r['tech']:
        zz = ['<div class="tz"><div class="ta">%s</div><div class="tb">%s</div></div>' % (
            e(a), '<br>'.join(e(x) for x in b.split('\n'))) for a, b in zeilen]
        # Überschrift nie allein am Seitenende: mit der ersten Zeile zusammenhalten
        kopf = ('<div class="abschnitt"><h2>%s</h2></div>' % e(r['titel_tech'])) if erst else ''
        erst = False
        tech += '<div class="tg"><div class="fest">%s<div class="tu">%s</div>%s</div>%s</div>' % (
            kopf, e(ueb), zz[0] if zz else '', ''.join(zz[1:]))
    refurb_moeglich = True
    absaetze = ''.join('<p>%s</p>' % e(a) for a in r['zustand_absaetze'])
    garantie = next((b for a, b in r['kacheln'] if a in ('Garantie', 'Warranty', 'Εγγύηση')), '')
    hersteller = ''
    if r.get('hersteller'):
        hersteller = '<div class="hst"><b>%s</b> %s</div>' % (e(r['hersteller_label']), e(r['hersteller']))
    if r.get('haendler'):
        hersteller += '<div class="hst hd"><b>%s</b> %s</div>' % (e(r['haendler_label']), e(r['haendler']))
    gewaehr = ('<div class="gw">%s</div>' % e(r['gewaehr'])) if r.get('gewaehr') else ''
    zeichnung = ''
    if zeich:
        zeichnung = ('<div class="abschnitt"><h2>%s</h2></div><div class="zeich">%s</div>'
                     % (e(T['zeich']), zeich))
    return SEITE.format(
        lang=lang, schrift=schriften(), logo=logo(), wz=wasserzeichen(), titel=e(T['titel']),
        stand='%s %s' % (e(T['stand']), DATUM[lang]),
        zeile=e(r.get('zeile', '')).upper(), modell=e(r.get('modell', '')),
        zustand=e(r.get('zustand', '')), preis=e(T['preis']), preis2=e(T['preis2']),
        kacheln=kacheln, zeichnung=zeichnung, titel_tech=e(r['titel_tech']), tech=tech,
        titel_zustand=e(r['titel_zustand']), absaetze=absaetze,
        klasse_t=e(T['klasse_t']), klasse=e(T['klasse']) if refurb_moeglich else '',
        l_garantie=e(T['garantie']), garantie=e(garantie),
        l_lieferzeit=e(T['lieferzeit']), lieferzeit=e(r['lieferzeit']),
        hersteller=hersteller, gewaehr=gewaehr, l_quelle=e(T['quelle']), quelle=e(QUELLE[marke][lang]),
        hinweis=e(r.get('hinweis', '')))


SEITE = r"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">
<style>{schrift}
@page {{ size: A4; margin: 15mm 15mm 24mm; }}
* {{ box-sizing: border-box; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ margin: 0; font-family: SofInter, sans-serif; color: #0F2933; font-size: 9.6pt;
        line-height: 1.45; }}
.wz {{ position: fixed; top: -15mm; left: -15mm; width: 210mm; height: 297mm;
       overflow: hidden; z-index: -1; }}
.wz span {{ position: absolute; font-size: 8.5pt; font-weight: 600; color: #1C3A88;
            opacity: .13; transform: rotate(22deg); transform-origin: 0 0;
            white-space: nowrap; letter-spacing: .01em; }}
.kopf {{ display: flex; justify-content: space-between; align-items: center;
         padding-bottom: 9px; border-bottom: 1.6px solid #23B8A6; }}
.kopf img {{ height: 34px; }}
.kopf .r {{ text-align: right; }}
.kopf .r b {{ font-size: 12.5pt; font-weight: 700; display: block; }}
.kopf .r span {{ font-size: 8pt; color: #6b7785; }}
.zeile {{ margin-top: 13px; font-size: 8pt; font-weight: 600; letter-spacing: .09em;
          color: #23B8A6; }}
.titel {{ display: flex; justify-content: space-between; align-items: flex-end; }}
h1 {{ font-size: 21pt; margin: 1px 0 4px; font-weight: 700; letter-spacing: -.01em; }}
.chip {{ display: inline-block; font-size: 8pt; font-weight: 600; padding: 3px 10px;
         border: 1px solid #23B8A6; border-radius: 20px; background: #eaf8f6; }}
.preis {{ text-align: right; }}
.preis b {{ font-size: 12.5pt; display: block; }}
.preis span {{ font-size: 8pt; color: #6b7785; }}
.kach {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 7px; margin-top: 10px; }}
.k {{ border: 1px solid #e2e8ee; border-radius: 7px; padding: 7px 10px 8px;
      background: rgba(255,255,255,.85); }}
.kl {{ font-size: 7pt; font-weight: 600; letter-spacing: .08em; text-transform: uppercase;
       color: #6b7785; }}
.kw {{ font-size: 11pt; font-weight: 700; margin-top: 2px; }}
.abschnitt {{ margin-top: 16px; border-bottom: 1px solid #e2e8ee; padding-bottom: 5px; }}
h2 {{ margin: 0; font-size: 8.5pt; font-weight: 700; letter-spacing: .09em;
      text-transform: uppercase; color: #23B8A6; }}
.zeich {{ margin-top: 8px; break-inside: avoid; }}
.zeich svg, .zeich svg text {{ font-family: SofInter, sans-serif !important; }}
.zeich svg {{ width: 100%; max-width: 150mm !important; height: auto; max-height: 95mm;
              display: block; margin: 0 auto; }}
.tg {{ margin-top: 9px; }}
.tg .abschnitt {{ margin: 16px 0 9px; }}
.fest {{ break-inside: avoid; }}
.tu {{ font-size: 7.5pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase;
       color: #23B8A6; margin-bottom: 1px; }}
.tz {{ display: flex; gap: 12px; padding: 4.5px 0; border-bottom: 1px solid #eef2f6;
       break-inside: avoid; }}
.ta {{ flex: 0 0 34%; font-weight: 600; }}
.tb {{ flex: 1; color: #374151; }}
.zust {{ display: flex; gap: 18px; margin-top: 9px; break-inside: avoid; }}
.zust .l {{ flex: 1.1; }}
.zust .l p {{ margin: 0 0 6px; color: #374151; text-align: justify; hyphens: auto; }}
.zust .r {{ flex: 1; }}
.box {{ border-left: 3px solid #23B8A6; background: #eaf8f6; padding: 7px 10px;
        font-size: 8.5pt; margin-top: 4px; }}
.box b {{ display: block; margin-bottom: 1px; }}
.hst {{ margin-top: 12px; font-size: 8pt; color: #5f6368; break-inside: avoid; }}
.hst b {{ color: #374151; }}
.hst.hd {{ margin-top: 4px; }}
.gw {{ margin-top: 8px; font-size: 7.5pt; line-height: 1.45; color: #5f6368; text-align: justify; hyphens: auto; }}
.q {{ margin-top: 6px; font-size: 8pt; color: #5f6368; }}
.q b {{ color: #374151; }}
.hinw {{ margin-top: 6px; font-size: 7.5pt; color: #8792a0; text-align: justify; }}
.kont {{ margin-top: 10px; padding-top: 8px; border-top: 1px solid #e2e8ee; font-size: 8pt;
         color: #374151; line-height: 1.7; break-inside: avoid; }}
.kont .g {{ color: #6b7785; }}
</style></head><body><div class="wz">{wz}</div>
<div class="kopf"><img src="{logo}"><div class="r"><b>{titel}</b><span>{stand}</span></div></div>
<div class="zeile">{zeile}</div>
<div class="titel"><div><h1>{modell}</h1><span class="chip">{zustand}</span></div>
<div class="preis"><b>{preis}</b><span>{preis2}</span></div></div>
<div class="kach">{kacheln}</div>
{zeichnung}
{tech}
<div class="fest"><div class="abschnitt"><h2>{titel_zustand}</h2></div>
<div class="zust"><div class="l">{absaetze}
<div class="box"><b>{klasse_t}</b>{klasse}</div></div>
<div class="r"><div class="tz"><div class="ta">{l_garantie}</div><div class="tb">{garantie}</div></div>
<div class="tz"><div class="ta">{l_lieferzeit}</div><div class="tb">{lieferzeit}</div></div>{gewaehr}</div></div></div>
{hersteller}
<div class="q"><b>{l_quelle}:</b> {quelle}</div>
<div class="hinw">{hinweis}</div>
</body></html>"""


def dateiname(p, lang):
    mod = re.sub(r'[^A-Za-z0-9]+', '_', zerlegen(p['descriptionTranslated']['de'])['modell']).strip('_')
    return 'Softano_%s_%s' % (mod, lang)


if __name__ == '__main__':
    aus = sys.argv[1]
    os.makedirs(aus, exist_ok=True)
    liste = []
    for sku in sys.argv[2:]:
        p = A._ruf('GET', '/products?sku=' + sku)['items'][0]
        for lang in ('de', 'en', 'el'):
            name = dateiname(p, lang)
            with open(os.path.join(aus, name + '.html'), 'w') as f:
                f.write(bauen(p, lang))
            liste.append({'sku': sku, 'lang': lang, 'name': name, 'fuss': fuss(lang)})
    with open(os.path.join(aus, 'liste.json'), 'w') as f:
        json.dump(liste, f, ensure_ascii=False, indent=1)
    print(len(liste), 'HTML gebaut')
