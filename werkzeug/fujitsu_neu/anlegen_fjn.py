"""Legt die vier neuen Fujitsu-Artikel (53126-53129) UNSICHTBAR an (20.12.2026). Vorlagen RX2540 M5 (53106) fuer Kategorien
und Klasse, Banderole 'NEU od. REFURBISHED' fuer alle vier."""
import json, sys, os
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
os.chdir('/home/claude/hw/fujitsu_neu')
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
TEXTE = json.load(open('fjn.json'))
_r = A._ruf('GET', '/products?sku=53106')['items'][0]; _t = A._ruf('GET', '/products?sku=53204')['items'][0]
_b = A._ruf('GET', '/products?sku=51129')['items'][0]
NEU_BAND = (_b['ribbon'], _b['ribbonTranslated']); REF_BAND = (_r['ribbon'], _r['ribbonTranslated'])
VORLAGE = {'rack': _r, 'tower': _t}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
BIS = d3('bis ', 'up to ', 'έως ')
Z = lambda n, g: d3('%d× %s"' % (n, g.replace('.', ',')), '%d× %s"' % (n, g), '%d× %s"' % (n, g.replace('.', ',')))
TB = lambda x: d3(x, x, x)
X4 = d3('Intel Xeon Scalable 4. Gen', 'Intel Xeon Scalable 4th Gen', 'Intel Xeon Scalable 4ης γενιάς')
G = lambda x: d3(x, x, x)
DATEN = {'53126': ('RX1440 M2', '1U Rack', 1, G('AMD EPYC 9004 / 9005'), 24, TB('6 TB'), Z(12, '2.5'), 6144),
         '53127': ('RX8770 M7', '6U Rack', 8, X4, 128, TB('32 TB'), Z(24, '2.5'), 32768),
         '53128': ('GX2550 M8s', '4U Rack', 2, G('Intel Xeon 6'), 24, TB('6 TB'), Z(8, '2.5'), 6144),
         '53129': ('GX2580 M8s', '8U Rack', 2, G('Intel Xeon 6'), 32, TB('8 TB'), G('8× E1.S'), 8192)}
GEN = {k: v[0].split()[-1] for k, v in DATEN.items()}
AEHNLICH = {'53126': ['53110', '53102', '53118', '53121'], '53127': ['53112', '53115', '53120', '53109'],
            '53128': ['53129', '53123', '53116', '53111'], '53129': ['53128', '53123', '53116', '53112']}
SKUS = [s for s in AEHNLICH if os.path.exists('bilder/%s_bild1.png' % s)]
REFURB = set()

def klasse(gb): return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    modell, bauform, sockel, proz, baenke, mx, lw, gb = DATEN[sku]
    ref = sku in REFURB
    m = {294459818: 'Fujitsu', 338995087: GEN[sku], 338995088: 'Fujitsu PRIMERGY', 338995089: modell,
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
        ids = json.load(open('ids_fjn.json')) if os.path.exists('ids_fjn.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_fjn.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b, flush=True)
    if modus == 'aehnlich':
        ids = json.load(open('ids_fjn.json'))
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
    ids = json.load(open('ids_fjn.json')); n = 0; fehl = []
    for s in SKUS:
        f = pruefen(s, ids); n += len(f); fehl += [(s, x) for x, ok in f if not ok]
    print('Punkte', n, 'Abweichungen', fehl)
