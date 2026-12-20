"""Legt die 16 Lenovo-V3-Artikel UNSICHTBAR an (20.12.2026). Vorlagen fuer Kategorien und Klasse:
SR650 V3 (52105) Rack, ST550 (52201) Tower. Banderole 'NEU od. REFURBISHED' wie 51129; Refurbished-Modelle
(SR680a V3, SR685a V3, ST650 V3) mit der alten Refurbished-Banderole von 52105 (Sicherung)."""
import json, sys, os
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
os.chdir('/home/claude/hw/lenovo_neu')
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
TEXTE = json.load(open('lv3.json'))
_r = A._ruf('GET', '/products?sku=52105')['items'][0]; _t = A._ruf('GET', '/products?sku=52201')['items'][0]
_b = A._ruf('GET', '/products?sku=51129')['items'][0]
_alt = json.load(open('SICHERUNG_52105_52107_vor_neu_oder_ref.json'))['52105']
NEU_BAND = (_b['ribbon'], _b['ribbonTranslated']); REF_BAND = (_alt['ribbon'], _alt['ribbonTranslated'])
VORLAGE = {'rack': _r, 'tower': _t}
REFURB = {'52127', '52128', '52202'}
KLASSE = {128: d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'), 2048: d3('bis 2 TB', 'up to 2 TB', 'έως 2 TB'),
          99999: d3('über 2 TB', 'over 2 TB', 'άνω των 2 TB')}
BIS = d3('bis ', 'up to ', 'έως ')
Z = lambda n, g: d3('%d× %s"' % (n, g.replace('.', ',')), '%d× %s"' % (n, g), '%d× %s"' % (n, g.replace('.', ',')))
TB = lambda x: d3(x, x, x)
X45 = 'Intel Xeon Scalable 4. / 5. Gen'
DATEN = {'52118': ('SR630 V3', '1U Rack', 2, X45, 32, TB('8 TB'), Z(12, '2.5'), 8192),
         '52119': ('SR635 V3', '1U Rack', 1, 'AMD EPYC 9004 / 9005', 12, TB('3 TB'), Z(12, '2.5'), 3072),
         '52120': ('SR655 V3', '2U Rack', 1, 'AMD EPYC 9004 / 9005', 12, TB('3 TB'), Z(40, '2.5'), 3072),
         '52121': ('SR665 V3', '2U Rack', 2, 'AMD EPYC 9004 / 9005', 24, TB('6 TB'), Z(40, '2.5'), 6144),
         '52122': ('SR675 V3', '3U Rack', 2, 'AMD EPYC 9004 / 9005', 24, TB('3 TB'), Z(8, '2.5'), 3072),
         '52123': ('SR850 V3', '2U Rack', 4, 'Intel Xeon Scalable 4. Gen', 64, TB('16 TB'), Z(24, '2.5'), 16384),
         '52124': ('SR860 V3', '4U Rack', 4, 'Intel Xeon Scalable 4. Gen', 64, TB('16 TB'), Z(48, '2.5'), 16384),
         '52125': ('SR950 V3', '8U Rack', 8, 'Intel Xeon Scalable 4. Gen', 128, TB('32 TB'), Z(16, '2.5'), 32768),
         '52126': ('SR250 V3', '1U Rack', 1, 'Intel Xeon E-2400 / 6300', 4, TB('128 GB'), Z(10, '2.5'), 128),
         '52127': ('SR680a V3', '8U Rack', 2, 'Intel Xeon Scalable 5. Gen', 32, TB('4 TB'), Z(16, '2.5'), 4096),
         '52128': ('SR685a V3', '8U Rack', 2, 'AMD EPYC 9004 / 9005', 24, TB('3 TB'), Z(16, '2.5'), 3072),
         '52129': ('SR780a V3', '5U Rack', 2, 'Intel Xeon Scalable 5. Gen', 32, TB('4 TB'), Z(12, '2.5'), 4096),
         '52202': ('ST650 V3', 'Tower', 2, X45, 32, TB('4 TB'), Z(32, '2.5'), 4096),
         '52203': ('ST250 V3', 'Tower', 1, 'Intel Xeon E-2400 / 6300', 4, TB('128 GB'), Z(16, '2.5'), 128),
         '52204': ('ST50 V3', 'Tower', 1, 'Intel Xeon E-2400 / 6300', 4, TB('128 GB'), Z(3, '3.5'), 128),
         '52205': ('ST45 V3', 'Tower', 1, 'AMD EPYC 4005', 2, TB('64 GB'), Z(3, '3.5'), 64)}
AEHNLICH = {'52118': ['52119', '52110', '52105', '52107'], '52119': ['52118', '52107', '52120', '52110'],
            '52120': ['52121', '52119', '52105', '52111'], '52121': ['52120', '52105', '52111', '52122'],
            '52122': ['52121', '52112', '52127', '52105'], '52123': ['52124', '52113', '52105', '52125'],
            '52124': ['52123', '52114', '52125', '52108'], '52125': ['52108', '52124', '52123', '52114'],
            '52126': ['52118', '52119', '52115', '52203'], '52127': ['52128', '52129', '52117', '52122'],
            '52128': ['52127', '52129', '52117', '52122'], '52129': ['52127', '52128', '52117', '52122'],
            '52202': ['52201', '52203', '52105', '52204'], '52203': ['52204', '52202', '52205', '52126'],
            '52204': ['52205', '52203', '52202', '52126'], '52205': ['52204', '52203', '52202', '52126']}
SKUS = list(AEHNLICH)

def klasse(gb): return next(v for k, v in sorted(KLASSE.items()) if gb <= k)

def merkmale(sku):
    modell, bauform, sockel, proz, baenke, mx, lw, gb = DATEN[sku]
    ref = sku in REFURB
    m = {294459818: 'Lenovo', 338995087: 'V3', 338995088: 'Lenovo ThinkSystem', 338995089: modell,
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
        ids = json.load(open('ids_lv3.json')) if os.path.exists('ids_lv3.json') else {}
        for s in SKUS:
            if s in ids: continue
            assert not A._ruf('GET', '/products?sku=' + s)['items'], s + ' gibt es schon'
            r = A._ruf('POST', '/products', daten(s)); pid = r.get('id'); assert pid, r
            ids[s] = pid; json.dump(ids, open('ids_lv3.json', 'w'))
            b = A.bilder(pid, 'bilder/%s_bild1.png' % s, 'bilder/%s_bild2.png' % s)
            print(s, pid, b, flush=True)
    if modus == 'aehnlich':
        ids = json.load(open('ids_lv3.json'))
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
    ids = json.load(open('ids_lv3.json')); n = 0; fehl = []
    for s in SKUS:
        f = pruefen(s, ids); n += len(f); fehl += [(s, x) for x, ok in f if not ok]
    print('Punkte', n, 'Abweichungen', fehl)
