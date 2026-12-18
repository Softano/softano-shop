# -*- coding: utf-8 -*-
"""Vollstaendige Bestandsaufnahme der Hardware-Kategorie.
Holt alle Produkte in einem Rutsch und wertet offline aus."""
import sys; sys.path.insert(0, '/home/claude/hw')
import json, re, collections
import anlegen as A
import generator as G

HARDWARE = 46759501
SPR = ('de', 'en', 'el')
KACHEL_SPEICHER = {'de': 'Speicher', 'en': 'Memory', 'el': 'Μνήμη'}
KACHEL_ANZAHL = 6
ZEILE_SPEICHER = {'de': 'Speicher maximal', 'en': 'Maximum memory',
                  'el': 'Μέγιστη μνήμη'}
DEUTSCHE_FORM = re.compile(r'\d+\.\s?Gen\b')


def alle_produkte():
    aus, off = [], 0
    while True:
        r = A._ruf('GET', '/products?limit=100&offset=%d' % off)
        aus += r['items']
        if off + 100 >= r['total']:
            return aus
        off += 100


def etikett(g):
    s = '%d× %s"' % (g['anzahl'], str(g.get('zoll', '')).replace('.', ','))
    if g.get('typen'):
        s += ' ' + '/'.join(g['typen'])
    return s


def pruefe():
    mf = json.load(open('/home/claude/softano-shop/lizenzen/modellfelder.json'))['modelle']
    hw = [p for p in alle_produkte() if p.get('productClassId') == HARDWARE]
    maengel = collections.defaultdict(list)
    for p in sorted(hw, key=lambda x: x['sku']):
        sku, name = p['sku'], p['nameTranslated']['de']
        def m(art, text=''):
            maengel[art].append('%s %s%s' % (sku, name[:34], (' — ' + text) if text else ''))

        # 1 Modelleintrag fuer den Konfigurator
        mod = mf.get(sku)
        if not mod:
            m('kein Modelleintrag (Konfigurator fehlt)')

        # 2 Bilder
        if not p.get('imageUrl'):
            m('kein Hauptbild')
        gal = len(p.get('galleryImages') or [])
        if gal != 1:
            m('Galeriebilder nicht genau 1', '%d' % gal)

        # 3 Merkmale: keine leeren Werte
        leer = [a.get('name') for a in p['attributes']
                if not ((a.get('valueTranslated') or {}).get('en') or a.get('value'))]
        if leer:
            m('leere Merkmale', ', '.join(x for x in leer if x))

        # 4 Texte in allen drei Sprachen, Kacheln und Speicherzeile
        zerlegt = {}
        for s in SPR:
            t = (p.get('descriptionTranslated') or {}).get(s) or ''
            if not t:
                m('Beschreibung fehlt', s); continue
            try:
                d = G.beschreibung_zerlegen(t); zerlegt[s] = d
            except Exception as e:
                m('Beschreibung nicht zerlegbar', '%s: %s' % (s, str(e)[:40])); continue
            k = d['kopf']['kacheln']
            if len(k) != KACHEL_ANZAHL:
                m('Kachelzahl nicht 6', '%s: %d' % (s, len(k)))
            if not any(n == KACHEL_SPEICHER[s] for n, _ in k):
                m('Speicher-Kachel fehlt', s)
            zeilen = [n for g in d['technik']['gruppen'] if not g['svg'] for n, _ in g['zeilen']]
            if ZEILE_SPEICHER[s] not in zeilen:
                m('Zeile "Speicher maximal" fehlt', s)
            # 5 deutsche Form in EN/EL
            if s in ('en', 'el') and DEUTSCHE_FORM.search(re.sub(r'<[^>]+>', '', t)):
                m('deutsche Generationsform in Fremdsprache', s)

        # 6 SEO in allen drei Sprachen
        for feld, titel in (('seoTitleTranslated', 'SEO-Titel'),
                            ('seoDescriptionTranslated', 'SEO-Text')):
            fehlt = [s for s in SPR if not (p.get(feld) or {}).get(s)]
            if fehlt:
                m(titel + ' fehlt', ', '.join(fehlt))

        # 7 Speicherwert einheitlich: Kachel, Zeile, Merkmal, modellfelder
        merk = {a.get('name'): ((a.get('valueTranslated') or {}).get('de')
                                or a.get('value', '')) for a in p['attributes']}
        if 'de' in zerlegt:
            kach = dict(zerlegt['de']['kopf']['kacheln']).get(KACHEL_SPEICHER['de'], '')
            zeil = {n: w for g in zerlegt['de']['technik']['gruppen'] if not g['svg']
                    for n, w in g['zeilen']}.get(ZEILE_SPEICHER['de'], '')
            mm = merk.get('Max. memory', '')
            zahlen = lambda t: set(re.findall(r'(\d+(?:[.,]\d+)?)\s*(TB|GB)', t or ''))
            if zahlen(kach) and zahlen(zeil) and not (zahlen(kach) <= zahlen(zeil)):
                m('Kachel und Tabellenzeile widersprechen sich', '%s / %s' % (kach, zeil))
            if zahlen(kach) and zahlen(mm) and not (zahlen(kach) <= zahlen(mm)):
                m('Kachel und Merkmal widersprechen sich', '%s / %s' % (kach, mm))

        # 8 modellfelder: Speicher und doppelte Laufwerksetiketten
        if mod:
            lw = mod.get('laufwerke') or []
            et = [etikett(g) for g in lw]
            dopp = [k for k, n in collections.Counter(et).items() if n > 1]
            if dopp:
                m('doppelte Laufwerkseintraege im Konfigurator', '; '.join(dopp))
            if not mod.get('kerne'):
                m('keine Kernstufen im Konfigurator')
            if not mod.get('speicher_gb'):
                m('keine Speicherstufen im Konfigurator')
    return hw, maengel
