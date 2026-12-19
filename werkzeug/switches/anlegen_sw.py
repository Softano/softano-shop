# -*- coding: utf-8 -*-
"""Legt die Switches 551xx unsichtbar an (Typ wie Server/GPU, Merkmale wie GPU plus Bauform)."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/switches')
import anlegen as A
import alle, liste

SPR = ('de', 'en', 'el')
KLASSE = 46759501
KAT = [193565024, 203840757]
ZU = {'neu': ('NEW', {'text': 'New', 'color': '#0F7D70'}, {'de': 'Neu', 'el': 'Καινούριο', 'en': 'New'},
              {'en': 'New', 'de': 'Neu', 'el': 'Καινούριο'}),
      'ref': ('REFURBISHED', {'text': 'Refurbished', 'color': '#1E3A8A'}, {'de': '', 'el': '', 'en': 'Refurbished'},
              {'en': 'Refurbished', 'de': '', 'el': ''})}


def m(i, en, de='', el=''):
    return {'id': i, 'value': en, 'valueTranslated': {'de': de, 'el': el, 'en': en}}


def daten(nr):
    S = alle.K[nr]
    name, seot, seod = alle.kopf(nr)
    texte = {s: open('/home/claude/hw/switch/out_%s_%s.html' % (nr, s)).read() for s in SPR}
    cond, rib, ribt, zust = ZU[S['zustand']]
    merk = [m(294459818, alle.HERSTELLER.get(nr, 'Cisco')),
            m(294459819, 'Lead time on request', 'Lieferzeit auf Anfrage', 'Χρόνος παράδοσης κατόπιν αιτήματος'),
            m(338995088, alle.LINIE[nr]),
            m(338995089, S['modell']),
            {'id': 338995090, 'value': zust['en'], 'valueTranslated': zust},
            m(338995099, '12 months', '12 Monate', '12 μήνες')]
    if nr in alle.BAUFORM:
        merk.append(m(338995092, 'Compact', 'Kompakt', ''))
    else:
        merk += [m(338995092, '1U Rack'), m(338995093, '1U')]
    v = json.load(open('/home/claude/hw/v51119.json'))
    return {'sku': nr, 'name': name['en'], 'nameTranslated': name, 'enabled': False, 'price': 0, 'weight': 0,
            'productClassId': KLASSE, 'categoryIds': KAT, 'defaultCategoryId': KAT[0],
            'description': texte['en'], 'descriptionTranslated': texte, 'attributes': merk,
            'seoTitle': seot['en'], 'seoTitleTranslated': seot, 'seoDescription': seod['en'], 'seoDescriptionTranslated': seod,
            'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0,
            'warningLimit': v.get('warningLimit', 1), 'ribbon': rib, 'ribbonTranslated': ribt,
            'productCondition': cond, 'googleItemCondition': cond,
            'tax': v['tax'], 'shipping': v['shipping'], 'nameYourPriceEnabled': False, 'isGiftCard': False}


def anlegen(nr):
    if A._ruf('GET', '/products?sku=%s&responseFields=total' % nr)['total']:
        raise SystemExit('%s gibt es schon' % nr)
    r = A._ruf('POST', '/products', daten(nr))
    pid = r['id']
    b = A._ruf('POST', '/products/%s/image' % pid, binaer='/home/claude/hw/switch/bilder/%s_bild1.png' % nr, typ='image/png')
    return pid, b


def pruefen(nr, pid, ids=None):
    soll = daten(nr); p = A._ruf('GET', '/products/%s' % pid)
    mm = {a['id']: a for a in p.get('attributes') or []}
    pr = [('sku', p['sku'] == nr), ('unsichtbar', p['enabled'] is False), ('Typ', p['productClassId'] == KLASSE),
          ('Kategorien', sorted(p['categoryIds']) == sorted(KAT)), ('Bild', bool(p.get('imageUrl'))),
          ('Preis 0', p['price'] == 0), ('Banderole', p['ribbon']['text'] == soll['ribbon']['text']),
          ('Zustand', p.get('productCondition') == soll['productCondition']),
          ('Merkmale', all(mm.get(a['id'], {}).get('value') == a['value'] for a in soll['attributes'])),
          ('keine Zustandsklasse', 338995091 not in mm)]
    for s in SPR:
        pr += [('Name ' + s, p['nameTranslated'][s] == soll['nameTranslated'][s]),
               ('Text ' + s, p['descriptionTranslated'][s] == soll['descriptionTranslated'][s]),
               ('SEO ' + s, p['seoTitleTranslated'][s] == soll['seoTitleTranslated'][s] and p['seoDescriptionTranslated'][s] == soll['seoDescriptionTranslated'][s])]
    if ids:
        pr.append(('Empfehlungen', p.get('relatedProducts', {}).get('productIds') == [ids[str(x)] for x in liste.VERWANDT[nr]]))
    return p, pr


if __name__ == '__main__':
    if sys.argv[1:] == ['trocken']:
        for nr in sorted(alle.K):
            d = daten(nr); print(nr, d['nameTranslated']['de'], len(d['attributes']), d['ribbon']['text'])
    elif sys.argv[1:] == ['anlegen']:
        ids = {}
        for nr in sorted(alle.K):
            pid, b = anlegen(nr); ids[nr] = pid; print(nr, pid, b)
            json.dump(ids, open('/home/claude/hw/switch/ids.json', 'w'), indent=1)
    elif sys.argv[1:] == ['empfehlungen']:
        ids = json.load(open('/home/claude/hw/switch/ids.json'))
        for nr, pid in sorted(ids.items()):
            rel = [ids[str(x)] for x in liste.VERWANDT[nr]]
            r = A._ruf('PUT', '/products/%s' % pid, {'relatedProducts': {'productIds': rel, 'relatedCategory': {'enabled': False, 'categoryId': 0, 'productCount': 0}}})
            print(nr, r)
    elif sys.argv[1:] == ['pruefen']:
        ids = json.load(open('/home/claude/hw/switch/ids.json'))
        ok = 0
        for nr, pid in sorted(ids.items()):
            p, pr = pruefen(nr, pid, ids)
            f = [n for n, w in pr if not w]; ok += not f
            print(nr, pid, '%d/%d' % (sum(w for _, w in pr), len(pr)), f or '')
        print('fehlerfrei:', ok, 'von', len(ids))
