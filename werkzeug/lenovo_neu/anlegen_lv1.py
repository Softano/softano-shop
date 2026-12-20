"""Legt die 13 Lenovo-V1-Artikel (alle Refurbished) UNSICHTBAR an (20.12.2026). Vorlagen fuer Kategorien und Klasse:
SR650 V3 (52105) Rack, ST550 (52201) Tower. Banderole 'NEU od. REFURBISHED' wie 51129; Refurbished-Modelle
(SR680a V3, SR685a V3, ST650 V3) mit der alten Refurbished-Banderole von 52105 (Sicherung)."""
import json, sys, os
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
os.chdir('/home/claude/hw/lenovo_neu')
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
TEXTE = json.load(open('lv1.json'))
_r = A._ruf('GET', '/products?sku=52105')['items'][0]; _t = A._ruf('GET', '/products?sku=52201')['items'][0]
_b = A._ruf('GET', '/products?sku=51129')['items'][0]
_alt = json.load(open('SICHERUNG_52105_52107_vor_neu_oder_ref.json'))['52105']
NEU_BAND = (_b['ribbon'], _b['ribbonTranslated']); REF_BAND = (_alt['ribbon'], _alt['ribbonTranslated'])
VORLAGE = {'rack': _r, 'tower': _t}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
BIS = d3('bis ', 'up to ', 'έως ')
Z = lambda n, g: d3('%d× %s"' % (n, g.replace('.', ',')), '%d× %s"' % (n, g), '%d× %s"' % (n, g.replace('.', ',')))
TB = lambda x: d3(x, x, x)
X12 = d3('Intel Xeon Scalable 1. und 2. Gen', 'Intel Xeon Scalable 1st and 2nd Gen', 'Intel Xeon Scalable 1ης και 2ης γενιάς')
X2 = d3('Intel Xeon Scalable 2. Gen', 'Intel Xeon Scalable 2nd Gen', 'Intel Xeon Scalable 2ης γενιάς')
EP = d3('AMD EPYC 7002 und 7003', 'AMD EPYC 7002 and 7003', 'AMD EPYC 7002 και 7003')
E21 = d3('Intel Xeon E-2100 und E-2200', 'Intel Xeon E-2100 and E-2200', 'Intel Xeon E-2100 και E-2200')
DATEN = {'52136': ('SR530', '1U Rack', 2, X12, 12, TB('768 GB'), Z(8, '2.5'), 768),
         '52137': ('SR550', '2U Rack', 2, X12, 12, TB('768 GB'), Z(16, '2.5'), 768),
         '52138': ('SR570', '1U Rack', 2, X12, 16, TB('1 TB'), Z(10, '2.5'), 1024),
         '52139': ('SR590', '2U Rack', 2, X12, 16, TB('1 TB'), Z(16, '2.5'), 1024),
         '52140': ('SR850', '2U Rack', 4, X12, 48, TB('6 TB'), Z(16, '2.5'), 6144),
         '52141': ('SR860', '4U Rack', 4, X12, 48, TB('6 TB'), Z(16, '2.5'), 6144),
         '52142': ('SR635', '1U Rack', 1, EP, 16, TB('2 TB'), Z(16, '2.5'), 2048),
         '52143': ('SR655', '2U Rack', 1, EP, 16, TB('2 TB'), Z(32, '2.5'), 2048),
         '52144': ('SR665', '2U Rack', 2, EP, 32, TB('8 TB'), Z(40, '2.5'), 8192),
         '52145': ('SR670', '2U Rack', 2, X2, 24, d3('1,5 TB', '1.5 TB', '1,5 TB'), Z(8, '2.5'), 1536),
         '52146': ('SR250', '1U Rack', 1, E21, 4, TB('128 GB'), Z(10, '2.5'), 128),
         '52209': ('ST250', 'Tower', 1, E21, 4, TB('128 GB'), Z(16, '2.5'), 128),
         '52210': ('ST50', 'Tower', 1, E21, 4, TB('64 GB'), Z(4, '3.5'), 64)}
AEHNLICH = {'52136': ['52138', '52101', '52142', '52146'], '52137': ['52139', '52102', '52136', '52143'],
            '52138': ['52136', '52101', '52130', '52139'], '52139': ['52137', '52102', '52131', '52138'],
            '52140': ['52141', '52133', '52102', '52108'], '52141': ['52140', '52134', '52108', '52102'],
            '52142': ['52143', '52106', '52144', '52136'], '52143': ['52142', '52144', '52102', '52106'],
            '52144': ['52143', '52106', '52102', '52142'], '52145': ['52132', '52102', '52141', '52144'],
            '52146': ['52135', '52136', '52209', '52210'], '52209': ['52207', '52210', '52201', '52146'],
            '52210': ['52208', '52209', '52201', '52146']}
SKUS = list(AEHNLICH)
REFURB = set(DATEN)

def klasse(gb): return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    modell, bauform, sockel, proz, baenke, mx, lw, gb = DATEN[sku]
    ref = sku in REFURB
    m = {294459818: 'Lenovo', 338995087: 'V1', 338995088: 'Lenovo ThinkSystem', 338995089: modell,
         338995090: 'Refurbished' if ref else d3('Neu oder Refurbished', 'New or Refurbished', 'Καινούριο ή Refurbished'),
         338995092: bauform, 338995094: str(sockel), 338995095: proz,
         338995096: {s: BIS[s] + mx[s] for s in BIS}, 338995097: str(baenke), 338995098: {s: BIS[s] + lw[s] for s in BIS},
         338995099: d3('bis 5 Jahre', 'up to 5 years', 'έως 5 έτη') if ref else
                    d3('Herstellergarantie oder bis 5 Jahre', 'Manufacturer’s warranty or up to 5 years', 'Εγγύηση κατασκευαστή ή έως 5 έτη'),
         339893507: klasse(gb)}
    if bauform != 'Tower': m[338995093] = bauform.split()[0]
    return m

def daten(sku):
    v = VORLAGE['tower' if DATEN[sku][1] == 'Tower' else 'rack']; t = TEXTE[sku]
    band = REF_BAND if sku in REFURB else NEU_BAND
    return {'sku': sku, 'name': t['name']['en'], 'nameTranslated': t['name'], 'enabled': False, 'price': 0, 'weight': 0,
            'productClassId': v['productClassId'], 'categoryIds': v['categoryIds'], 'defaultCategoryId': v['defaultCategoryId'],
            'description': t['beschr']['en'], 'descriptionTranslated': t['beschr'],
            'attributes': A.merkmale(v, merkmale(sku)),
            'seoTitle': t['seo_titel']['en'], 'seoTitleTranslated': t['seo_titel'],
            'seoDescription': t['seo_text']['en'], 'seoDescriptionTranslated': t['seo_text'],
            'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0, 'warningLimit': 1,
            'ribbon': dict(band[0]), 'ribbonTranslated': dict(band[1]),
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
        ids = json.load(open('ids_lv1.json')) if os.path.exists('ids_lv1.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_lv1.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b, flush=True)
    if modus == 'aehnlich':
        ids = json.load(open('ids_lv1.json'))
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
    ids = json.load(open('ids_lv1.json')); n = 0; fehl = []
    for s in SKUS:
        f = pruefen(s, ids); n += len(f); fehl += [(s, x) for x, ok in f if not ok]
    print('Punkte', n, 'Abweichungen', fehl)
