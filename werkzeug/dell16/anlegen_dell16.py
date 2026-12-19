"""Legt die 13 Dell-16G-Artikel UNSICHTBAR an (Vorlage Rack: 50129 R760, Tower: 50215 T360),
setzt je vier 'Aehnliche Modelle' und prueft frisch aus dem Shop."""
import json, sys, os
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/dell16')
import anlegen as A
from konfig_dell16 import RAW
os.chdir('/home/claude/hw/dell16')
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
TEXTE = json.load(open('dell16.json'))
VORLAGE = {'rack': A._ruf('GET', '/products?sku=50129')['items'][0], 'tower': A._ruf('GET', '/products?sku=50215')['items'][0]}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
MAXGB = {'50137': 128, '50138': 1536, '50139': 3072, '50140': 6144, '50141': 8192, '50142': 1536, '50143': 1536,
         '50144': 3072, '50145': 6144, '50146': 16384, '50147': 16384, '50216': 128, '50217': 1536}
BIS = d3('bis ', 'up to ', 'έως ')
KLEIN = d3('Intel Xeon E-2400 / 6300', 'Intel Xeon E-2400 / 6300', 'Intel Xeon E-2400 / 6300')  # wie R260/T360
LW_T160 = d3('bis 3× 3,5" + 2× 2,5"', 'up to 3× 3.5" + 2× 2.5"', 'έως 3× 3,5" + 2× 2,5"')
AEHNLICH = {'50137': ['50133', '50138', '50130', '50216'], '50138': ['50130', '50137', '50143', '50139'],
            '50139': ['50140', '50144', '50138', '50132'], '50140': ['50139', '50145', '50130', '50138'],
            '50141': ['50129', '50145', '50143', '50131'], '50142': ['50129', '50143', '50145', '50146'],
            '50143': ['50129', '50138', '50142', '50217'], '50144': ['50145', '50139', '50129', '50127'],
            '50145': ['50144', '50140', '50129', '50128'], '50146': ['50147', '50129', '50145', '50136'],
            '50147': ['50146', '50135', '50129', '50141'], '50216': ['50215', '50217', '50137', '50212'],
            '50217': ['50215', '50216', '50143', '50214']}
SKUS = list(AEHNLICH)

def klasse(gb): return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    r = RAW[sku]; modell, bauform, sockel, proz, baenke, mx, seo = r[2], r[3], r[5], r[6], r[8], r[11], r[26]
    proz = KLEIN if 'Pentium' in proz['de'] else proz
    maxs = mx if mx['de'] == '128 GB' else {s: BIS[s] + mx[s] for s in BIS}
    lw = LW_T160 if sku == '50216' else {s: BIS[s] + seo['lw'][s] for s in BIS}
    m = {294459818: 'Dell', 338995087: '16G', 338995088: 'Dell PowerEdge', 338995089: modell,
         338995090: d3('Neu oder Refurbished', 'New or Refurbished', 'Καινούριο ή Refurbished'),
         338995092: bauform, 338995094: str(sockel), 338995095: proz, 338995096: maxs, 338995097: str(baenke),
         338995098: lw,
         338995099: d3('Herstellergarantie oder bis 5 Jahre', 'Manufacturer’s warranty or up to 5 years', 'Εγγύηση κατασκευαστή ή έως 5 έτη'),
         339893507: klasse(MAXGB[sku])}
    if bauform != 'Tower': m[338995093] = bauform.split()[0]
    return m

def daten(sku):
    r = RAW[sku]; v = VORLAGE['tower' if r[3] == 'Tower' else 'rack']; t = TEXTE[sku]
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
        ids = json.load(open('ids_dell16.json')) if os.path.exists('ids_dell16.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_dell16.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b, flush=True)
    if modus == 'aehnlich':
        ids = json.load(open('ids_dell16.json'))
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
    ids = json.load(open('ids_dell16.json')); n = 0; fehl = []
    for s in SKUS:
        f = pruefen(s, ids); n += len(f); fehl += [(s, x) for x, ok in f if not ok]
    print('Punkte', n, 'Abweichungen', fehl)
