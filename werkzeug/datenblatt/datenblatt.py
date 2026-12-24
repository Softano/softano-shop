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
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ci'))
import anlegen as A  # noqa: E402
import ci as C  # noqa: E402  Softano-CI: Schrift, Farben, Kopfband, Fuß, Wasserzeichen
C.LOGO_BREITE = (560, 340)  # Ablage: je Sprache höchstens 50 MB (jsDelivr)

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


def fuss(lang):
    """Fußzeile aus dem CI-Baustein: je Sprache nur ihre Rufnummer."""
    return C.fuss(lang)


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
        lang=lang, css=C.schriften() + C.BASIS_CSS + CSS, wz=C.wasserzeichen(),
        band=C.band(lang, r.get('zeile', ''), r.get('modell', ''), r.get('zustand', ''),
                    T['titel'], '%s %s' % (T['stand'], DATUM[lang])),
        preis=e(T['preis']), preis2=e(T['preis2']),
        kacheln=kacheln, zeichnung=zeichnung, titel_tech=e(r['titel_tech']), tech=tech,
        titel_zustand=e(r['titel_zustand']), absaetze=absaetze,
        klasse_t=e(T['klasse_t']), klasse=e(T['klasse']) if refurb_moeglich else '',
        l_garantie=e(T['garantie']), garantie=e(garantie),
        l_lieferzeit=e(T['lieferzeit']), lieferzeit=e(r['lieferzeit']),
        hersteller=hersteller, gewaehr=gewaehr, l_quelle=e(T['quelle']), quelle=e(QUELLE[marke][lang]),
        hinweis=e(r.get('hinweis', '')))


# Ergänzt BASIS_CSS. Seite 1 beginnt mit dem Kopfband am Blattrand, Folgeseiten
# haben oben 14 mm Rand; das Wasserzeichen reicht deshalb nach oben hinaus.
CSS = r"""
@page { margin: 14mm 0 17mm; }
@page :first { margin-top: 0; }
body { font-size: 9.3pt; line-height: 1.43; }
.ci-wz { top: -14mm; height: 311mm; }
.preis { margin-top: 11px; display: flex; align-items: baseline; gap: 8px; }
.preis b { font-size: 12pt; color: %(blau)s; }
.preis span { font-size: 8.4pt; color: %(text)s; }
.kach { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7px; margin-top: 8px; }
.k { border: 1px solid %(linie)s; border-radius: 7px; padding: 6px 10px 7px; background: %(hell)s; }
.kl { font-size: 7pt; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: %(tuerkis_d)s; }
.kw { font-size: 10.8pt; font-weight: 700; margin-top: 1px; color: %(blau)s; }
.abschnitt { margin-top: 14px; border-bottom: 1px solid %(tuerkis)s; padding-bottom: 4px; }
h2 { margin: 0; font-size: 8.5pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: %(blau)s; }
.zeich { margin-top: 8px; break-inside: avoid; }
.zeich svg, .zeich svg text { font-family: SofRoboto, sans-serif !important; }
.zeich svg { width: 100%%; max-width: 150mm !important; height: auto; max-height: 95mm; display: block; margin: 0 auto; }
.tg { margin-top: 8px; }
.tg .abschnitt { margin: 14px 0 8px; }
.fest { break-inside: avoid; }
.tu { font-size: 7.6pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: %(tuerkis_d)s; margin-bottom: 1px; }
.tz { display: flex; gap: 12px; padding: 4.2px 0; border-bottom: 1px solid %(linie)s; break-inside: avoid; }
.ta { flex: 0 0 34%%; font-weight: 600; color: %(dunkel)s; }
.tb { flex: 1; color: %(text)s; }
.zust { display: flex; gap: 18px; margin-top: 8px; break-inside: avoid; }
.zust .l { flex: 1.1; }
.zust .l p { margin: 0 0 6px; color: %(text)s; }
.zust .r { flex: 1; }
.box { border-left: 3px solid %(tuerkis)s; background: %(hell)s; padding: 7px 10px; font-size: 8.5pt; margin-top: 4px;
       color: %(text)s; text-align: justify; hyphens: auto; }
.box b { display: block; margin-bottom: 1px; color: %(dunkel)s; }
.hst { margin-top: 11px; font-size: 8pt; color: %(text)s; break-inside: avoid; }
.hst b, .q b { color: %(dunkel)s; }
.hst.hd { margin-top: 4px; }
.gw { margin-top: 8px; font-size: 7.5pt; line-height: 1.45; color: %(text)s; text-align: justify; hyphens: auto; }
.q { margin-top: 6px; font-size: 8pt; color: %(text)s; }
.hinw { margin-top: 6px; font-size: 7.5pt; color: %(leise)s; text-align: justify; hyphens: auto; }
""" % C.F

SEITE = r"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">
<style>{css}</style></head><body>{wz}
{band}
<div class="ci-inhalt">
<div class="preis"><b>{preis}</b><span>{preis2}</span></div>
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
</div></body></html>"""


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
