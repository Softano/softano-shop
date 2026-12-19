# -*- coding: utf-8 -*-
"""Legt die NVIDIA-Karten 591xx unsichtbar an (Typ wie Server, nur passende Merkmale)."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gpu')
import anlegen as A
import karten
from k59101 import S as A2

SPR = ('de', 'en', 'el')
KARTEN = dict(karten.K); KARTEN['59101'] = A2
KLASSE = 46759501
KAT = [193565024, 210906762, 210906763]
TYP = {'rb': ('Rechenbeschleuniger', 'Compute Accelerator', 'Επιταχυντής υπολογισμών'),
       'pg': ('Profi-Grafikkarte', 'Professional Graphics Card', 'Επαγγελματική κάρτα γραφικών')}
ZU = {'neu': (('Neu', 'New', 'Καινούριο'), ('neu', 'new', 'καινούριο')),
      'ref': (('Refurbished',) * 3, ('refurbished',) * 3)}
LINIE = {'59101': 'NVIDIA Tensor Core GPU', '59102': 'NVIDIA Tensor Core GPU', '59103': 'NVIDIA Tensor Core GPU',
         '59104': 'NVIDIA RTX PRO Blackwell', '59105': 'NVIDIA RTX PRO Blackwell', '59109': 'NVIDIA RTX PRO Blackwell',
         '59106': 'NVIDIA RTX Ampere', '59107': 'NVIDIA RTX Ampere', '59108': 'NVIDIA Quadro'}
VERWANDT = {'59101': [59102, 59103, 59104, 59107], '59102': [59101, 59103, 59104, 59106],
            '59103': [59101, 59102, 59104, 59107], '59104': [59101, 59102, 59105, 59109],
            '59105': [59104, 59106, 59107, 59109], '59109': [59104, 59105, 59106, 59107],
            '59106': [59105, 59107, 59108, 59109], '59107': [59101, 59105, 59106, 59108],
            '59108': [59101, 59105, 59106, 59107]}
ENDE = (' 6 Monate Garantie – Angebot anfragen.', ' 6 months warranty – request a quotation.', ' Εγγύηση 6 μηνών – ζητήστε προσφορά.')


def daten(nr):
    S = KARTEN[nr]
    art = 'rb' if nr in ('59101', '59102', '59103', '59104') else 'pg'
    gross, klein = ZU[S['zustand']]
    name, seot, seod, texte = {}, {}, {}, {}
    for i, s in enumerate(SPR):
        name[s] = '%s – %s (%s)' % (S['karte'], TYP[art][i], gross[i])
        t = '%s – %s | Softano.eu' % (S['karte'], TYP[art][i])
        if len(t) > 60:
            t = '%s | Softano.eu' % S['karte']
        if len(t) > 60:
            t = '%s | Softano.eu' % S['karte'].replace(' 96 GB', '').replace(' Workstation Edition', ' Workstation')
        assert len(t) <= 60, t
        seot[s] = t
        k = [w for _, w in S[s]['kacheln']]
        kl = klein[i]
        if s == 'el' and S['zustand'] == 'neu':
            kl = 'καινούριος' if art == 'rb' else 'καινούρια'
        d = '%s, %s, %s, %s, %s, %s.%s' % (TYP[art][i], kl, k[1], k[2], k[3], k[4], ENDE[i])
        assert len(d) <= 160, (nr, s, len(d))
        seod[s] = d
        texte[s] = open('/home/claude/hw/gpu/out_%s_%s.html' % (nr, s)).read()
    zust = {'en': gross[1], 'de': gross[0], 'el': gross[2]} if S['zustand'] == 'neu' else {'en': 'Refurbished', 'de': '', 'el': ''}
    merk = [
        {'id': 294459818, 'value': 'NVIDIA', 'valueTranslated': {'de': '', 'el': '', 'en': 'NVIDIA'}},
        {'id': 294459819, 'value': 'Lead time on request', 'valueTranslated': {'de': 'Lieferzeit auf Anfrage', 'el': 'Χρόνος παράδοσης κατόπιν αιτήματος', 'en': 'Lead time on request'}},
        {'id': 338995088, 'value': LINIE[nr], 'valueTranslated': {'de': '', 'el': '', 'en': LINIE[nr]}},
        {'id': 338995089, 'value': S['modell'], 'valueTranslated': {'de': '', 'el': '', 'en': S['modell']}},
        {'id': 338995090, 'value': zust['en'], 'valueTranslated': zust},
        {'id': 338995099, 'value': '6 months', 'valueTranslated': {'de': '6 Monate', 'el': '6 μήνες', 'en': '6 months'}},
    ]
    if S['zustand'] == 'neu':
        rib = {'text': 'New', 'color': '#0F7D70'}; ribt = {'de': 'Neu', 'el': 'Καινούριο', 'en': 'New'}
        cond = 'NEW'
    else:
        rib = {'text': 'Refurbished', 'color': '#1E3A8A'}; ribt = {'de': '', 'el': '', 'en': 'Refurbished'}
        cond = 'REFURBISHED'
    v = json.load(open('/home/claude/hw/v51119.json'))
    p = {'sku': nr, 'name': name['en'], 'nameTranslated': name, 'enabled': False, 'price': 0, 'weight': 0,
         'productClassId': KLASSE, 'categoryIds': KAT, 'defaultCategoryId': KAT[0],
         'description': texte['en'], 'descriptionTranslated': texte, 'attributes': merk,
         'seoTitle': seot['en'], 'seoTitleTranslated': seot, 'seoDescription': seod['en'], 'seoDescriptionTranslated': seod,
         'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0,
         'warningLimit': v.get('warningLimit', 1), 'ribbon': rib, 'ribbonTranslated': ribt,
         'productCondition': cond, 'googleItemCondition': cond,
         'tax': v['tax'], 'shipping': v['shipping'], 'nameYourPriceEnabled': False, 'isGiftCard': False}
    return p


def anlegen(nr):
    if A._ruf('GET', '/products?sku=%s&responseFields=total' % nr)['total']:
        raise SystemExit('%s gibt es schon' % nr)
    p = daten(nr)
    r = A._ruf('POST', '/products', p)
    pid = r['id']
    b = A._ruf('POST', '/products/%s/image' % pid, binaer='/home/claude/hw/gpu/bilder/%s_bild1.png' % nr, typ='image/png')
    return pid, b


def pruefen(nr, pid):
    soll = daten(nr); p = A._ruf('GET', '/products/%s' % pid)
    m = {a['id']: a for a in p.get('attributes') or []}
    pr = [('sku', p['sku'] == nr), ('unsichtbar', p['enabled'] is False), ('Typ', p['productClassId'] == KLASSE),
          ('Kategorien', sorted(p['categoryIds']) == sorted(KAT)), ('Bild', bool(p.get('imageUrl'))),
          ('Preis 0', p['price'] == 0), ('Banderole', p['ribbon']['text'] == soll['ribbon']['text']),
          ('Zustand Google', p.get('googleItemCondition') == soll['googleItemCondition']),
          ('Merkmale', all(m.get(a['id'], {}).get('value') == a['value'] for a in soll['attributes'])),
          ('keine Zustandsklasse', 338995091 not in m)]
    for s in SPR:
        pr += [('Name ' + s, p['nameTranslated'][s] == soll['nameTranslated'][s]),
               ('Text ' + s, p['descriptionTranslated'][s] == soll['descriptionTranslated'][s]),
               ('SEO ' + s, p['seoTitleTranslated'][s] == soll['seoTitleTranslated'][s] and p['seoDescriptionTranslated'][s] == soll['seoDescriptionTranslated'][s])]
    return p, pr
