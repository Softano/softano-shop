"""Legt die 8 Lenovo-V4/V5-Artikel (52110-52117) UNSICHTBAR an. Vorlage fuer Kategorien und Klasse:
SR650 V3 (52105, Lenovo ThinkSystem Rack); Banderole 'NEU od. REFURBISHED' von 51129. Danach je vier
'Aehnliche Modelle' und Pruefung frisch aus dem Shop (20.12.2026)."""
import json, sys, os
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
os.chdir('/home/claude/hw/lenovo_neu')
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
TEXTE = json.load(open('lv4.json'))
_v = A._ruf('GET', '/products?sku=52105')['items'][0]; _b = A._ruf('GET', '/products?sku=51129')['items'][0]
_v['ribbon'] = _b['ribbon']; _v['ribbonTranslated'] = _b['ribbonTranslated']
VORLAGE = {'rack': _v}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
MAXGB = {'52110': 8192, '52111': 8192, '52112': 8192, '52113': 16384, '52114': 16384, '52115': 512, '52116': 4096, '52117': 4096}
BIS = d3('bis ', 'up to ', 'έως ')
Z = lambda n, g: d3('%d× %s"' % (n, g.replace('.', ',')), '%d× %s"' % (n, g), '%d× %s"' % (n, g.replace('.', ',')))
TB = lambda x: d3(x, x, x)
DATEN = {'52110': ('SR630 V4', '1U Rack', 2, 'Intel Xeon 6', 32, TB('8 TB'), Z(12, '2.5')),
         '52111': ('SR650 V4', '2U Rack', 2, 'Intel Xeon 6700P/6500P', 32, TB('8 TB'), Z(40, '2.5')),
         '52112': ('SR650a V4', '2U Rack', 2, 'Intel Xeon 6700P/6500P', 32, TB('8 TB'), Z(8, '2.5')),
         '52113': ('SR850 V4', '2U Rack', 4, 'Intel Xeon 6700P', 64, TB('16 TB'), Z(24, '2.5')),
         '52114': ('SR860 V4', '4U Rack', 4, 'Intel Xeon 6700P', 64, TB('16 TB'), Z(48, '2.5')),
         '52115': ('SR450 V4', '2U Rack', 1, 'Intel Xeon 6700P/6500P', 8, TB('512 GB'), Z(8, '3.5')),
         '52116': ('SR755 V5', '2U Rack', 1, 'AMD EPYC 9006', 16, TB('4 TB'), d3('16× E3.S', '16× E3.S', '16× E3.S')),
         '52117': ('SR680a V4', '8U Rack', 2, 'Intel Xeon 6700P', 32, TB('4 TB'), Z(8, '2.5'))}
AEHNLICH = {'52110': ['52111', '52107', '52115', '52116'], '52111': ['52110', '52112', '52105', '52113'],
            '52112': ['52111', '52117', '52105', '52113'], '52113': ['52114', '52111', '52108', '52110'],
            '52114': ['52113', '52108', '52111', '52117'], '52115': ['52116', '52111', '52110', '52105'],
            '52116': ['52115', '52107', '52111', '52110'], '52117': ['52112', '52114', '52111', '52113']}
SKUS = list(AEHNLICH)

def klasse(gb): return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    modell, bauform, sockel, proz, baenke, mx, lw = DATEN[sku]
    m = {294459818: 'Lenovo', 338995087: modell.split()[-1], 338995088: 'Lenovo ThinkSystem', 338995089: modell,
         338995090: d3('Neu oder Refurbished', 'New or Refurbished', 'Καινούριο ή Refurbished'),
         338995092: bauform, 338995094: str(sockel), 338995095: proz,
         338995096: {s: BIS[s] + mx[s] for s in BIS}, 338995097: str(baenke), 338995098: {s: BIS[s] + lw[s] for s in BIS},
         338995099: d3('Herstellergarantie oder bis 5 Jahre', 'Manufacturer’s warranty or up to 5 years', 'Εγγύηση κατασκευαστή ή έως 5 έτη'),
         339893507: klasse(MAXGB[sku]), 338995093: bauform.split()[0]}
    return m

def daten(sku):
    v = VORLAGE['rack']; t = TEXTE[sku]
    return {'sku': sku, 'name': t['name']['en'], 'nameTranslated': t['name'], 'enabled': False, 'price': 0, 'weight': 0,
            'productClassId': v['productClassId'], 'categoryIds': v['categoryIds'], 'defaultCategoryId': v['defaultCategoryId'],
            'description': t['beschr']['en'], 'descriptionTranslated': t['beschr'],
            'attributes': A.merkmale(v, merkmale(sku)),
            'seoTitle': t['seo_titel']['en'], 'seoTitleTranslated': t['seo_titel'],
            'seoDescription': t['seo_text']['en'], 'seoDescriptionTranslated': t['seo_text'],
            'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0, 'warningLimit': 1,
            'ribbon': dict(v['ribbon']), 'ribbonTranslated': dict(v['ribbonTranslated']),
            'tax': v['tax'], 'shipping': v['shipping'], 'nameYourPriceEnabled': False, 'isGiftCard': False,
            'productCondition': 'REFURBISHED'}

def pid_von(sku, ids):
    return ids.get(sku) or A._ruf('GET', '/products?sku=' + sku)['items'][0]['id']

if __name__ == '__main__':
    modus = sys.argv[1]
    if modus == 'zeigen':
        for s in SKUS:
            p = daten(s); print(s, p['nameTranslated']['de'], p['categoryIds'], p['defaultCategoryId'])
            for a in p['attributes']: print('    ', a['id'], a['value'], '|', a['valueTranslated'].get('de'), '|', a['valueTranslated'].get('el'))
    if modus == 'anlegen':
        ids = json.load(open('ids_lv4.json')) if os.path.exists('ids_lv4.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_lv4.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b, flush=True)
    if modus == 'aehnlich':
        ids = json.load(open('ids_lv4.json'))
        for s in SKUS:
            rel = [pid_von(x, ids) for x in AEHNLICH[s]]
            r = A._ruf('PUT', '/products/%s' % ids[s], {'relatedProducts': {'productIds': rel,
                       'relatedCategory': {'enabled': False, 'categoryId': 0, 'productCount': 5}}})
            print(s, r)

def pruefen(sku, ids):
    p = A._ruf('GET', '/products/%s' % ids[sku]); soll = daten(sku); t = TEXTE[sku]; f = []
    def chk(name, ok): f.append((name, bool(ok)))
    chk('sku', p['sku'] == sku); chk('unsichtbar', p['enabled'] is False); chk('preis 0', p['price'] == 0)
    chk('klasse', p['productClassId'] == soll['productClassId'])
    chk('kategorien', sorted(p['categoryIds']) == sorted(soll['categoryIds'])); chk('hauptkategorie', p['defaultCategoryId'] == soll['defaultCategoryId'])
    for s in ('de', 'en', 'el'):
        chk('name ' + s, p['nameTranslated'].get(s) == t['name'][s])
        chk('beschr ' + s, p['descriptionTranslated'].get(s) == t['beschr'][s])
        chk('seo-titel ' + s, p['seoTitleTranslated'].get(s) == t['seo_titel'][s])
        chk('seo-text ' + s, p['seoDescriptionTranslated'].get(s) == t['seo_text'][s])
    chk('banderole', p.get('ribbon', {}).get('text') == soll['ribbon']['text'] and p.get('ribbonTranslated') == soll['ribbonTranslated'])
    chk('zustandsfeld', p.get('productCondition') == 'REFURBISHED')
    ist = {a['id']: (a.get('value'), {k: v for k, v in (a.get('valueTranslated') or {}).items() if v}) for a in p.get('attributes', [])}
    sol = {a['id']: (a['value'], {k: v for k, v in a['valueTranslated'].items() if v}) for a in soll['attributes'] if a['value']}
    chk('merkmale', all(ist.get(k, (None,))[0] == v[0] and all(ist[k][1].get(x) == y for x, y in v[1].items()) for k, v in sol.items()))
    chk('bild 1', bool(p.get('imageUrl'))); chk('bild 2', len((p.get('media') or {}).get('images', [])) == 2)
    rel = [pid_von(x, ids) for x in AEHNLICH[sku]]
    chk('aehnliche', (p.get('relatedProducts') or {}).get('productIds') == rel)
    return f

if __name__ == '__main__' and sys.argv[1] == 'pruefen':
    ids = json.load(open('ids_lv4.json')); n = 0; fehl = []
    for s in SKUS:
        f = pruefen(s, ids); n += len(f); fehl += [(s, x) for x, ok in f if not ok]
    print('Punkte', n, 'Abweichungen', fehl)
