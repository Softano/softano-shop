"""Legt die 9 HPE-Gen11-Artikel UNSICHTBAR an (Vorlage Rack: 51116, Tower: 51206)."""
import json, re, sys, os
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gen11')
import anlegen as A
os.chdir('/home/claude/hw/gen11')
src = open('specs_g11.py').read(); ns = {}
src = src.replace('MODELLE = [', 'RAW=[]\ndef _cap(**k):\n    RAW.append(k); return spec(**k)\nMODELLE = [', 1)
i = src.index('MODELLE = ['); src = src[:i] + re.sub(r'\bspec\(sku=', "_cap(sku=", src[i:]); exec(compile(src, 's', 'exec'), ns)
RAW = {k['sku']: k for k in ns['RAW']}
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
RAW['51126'] = dict(sku='51126', modell='DL380 Gen11', bauform='2U Rack', sockel=2, proz=ns['INTEL'], baenke=32,
                    max=d3('4 TB (RDIMM) · 8 TB (3DS RDIMM)', '4 TB (RDIMM) · 8 TB (3DS RDIMM)', '4 TB (RDIMM) · 8 TB (3DS RDIMM)'),
                    seo=dict(lw=d3('30× 2,5"', '30× 2.5"', '30× 2,5"')))
TEXTE = json.load(open('neun.json'))
VORLAGE = {'rack': A._ruf('GET', '/products?sku=51116')['items'][0], 'tower': A._ruf('GET', '/products?sku=51206')['items'][0]}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
MAXGB = {'51121': 128, '51122': 2048, '51123': 3072, '51124': 3072, '51125': 6144, '51126': 8192, '51127': 6144, '51207': 1536, '51208': 128}
BIS = d3('bis ', 'up to ', 'έως ')

def klasse(gb):
    return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    r = RAW[sku]; tower = r['bauform'] == 'Tower'
    m = {294459818: 'HPE', 338995087: 'Gen11', 338995088: 'HPE ProLiant', 338995089: r['modell'],
         338995090: d3('Neu oder Refurbished', 'New or Refurbished', 'Καινούριο ή Refurbished'),
         338995092: r['bauform'], 338995094: str(r['sockel']), 338995095: r['proz'],
         338995096: {s: BIS[s] + r['max'][s] for s in BIS}, 338995097: str(r['baenke']),
         338995098: {s: BIS[s] + r['seo']['lw'][s] for s in BIS},
         338995099: d3('Herstellergarantie oder bis 5 Jahre', 'Manufacturer’s warranty or up to 5 years', 'Εγγύηση κατασκευαστή ή έως 5 έτη'),
         339893507: klasse(MAXGB[sku])}
    if not tower: m[338995093] = r['bauform'].split()[0]
    return m

def daten(sku):
    r = RAW[sku]; v = VORLAGE['tower' if r['bauform'] == 'Tower' else 'rack']; t = TEXTE[sku]
    p = {'sku': sku, 'name': t['name']['en'], 'nameTranslated': t['name'], 'enabled': False, 'price': 0, 'weight': 0,
         'productClassId': v['productClassId'], 'categoryIds': v['categoryIds'], 'defaultCategoryId': v['defaultCategoryId'],
         'description': t['beschr']['en'], 'descriptionTranslated': t['beschr'],
         'attributes': A.merkmale(v, merkmale(sku)),
         'seoTitle': t['seo_titel']['en'], 'seoTitleTranslated': t['seo_titel'],
         'seoDescription': t['seo_text']['en'], 'seoDescriptionTranslated': t['seo_text'],
         'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0, 'warningLimit': 1,
         'ribbon': {'text': 'New or Refurbished', 'color': '#1E3A8A'},
         'ribbonTranslated': d3('Neu oder Refurbished', 'New or Refurbished', 'Καινούριο ή Refurbished'),
         'tax': v['tax'], 'shipping': v['shipping'], 'nameYourPriceEnabled': False, 'isGiftCard': False,
         'productCondition': 'REFURBISHED'}
    return p

SKUS = ['51121', '51122', '51123', '51124', '51125', '51126', '51127', '51207', '51208']
if __name__ == '__main__':
    modus = sys.argv[1]
    if modus == 'zeigen':
        for s in SKUS:
            p = daten(s); print(s, p['nameTranslated']['de'], p['categoryIds'], p['defaultCategoryId'])
            for a in p['attributes']: print('    ', a['id'], a['value'], '|', a['valueTranslated'].get('de'))
    if modus == 'anlegen':
        ids = json.load(open('ids_g11.json')) if os.path.exists('ids_g11.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_g11.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b)
