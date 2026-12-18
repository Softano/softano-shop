# -*- coding: utf-8 -*-
"""Legt einen Hardware-Artikel aus Vorlage + Datensatz an (zunaechst unsichtbar)."""
import json, subprocess, sys
sys.path.insert(0, '/home/claude/hw')

BASIS = 'https://app.ecwid.com/api/v3/123703327'
SPR = ('de', 'en', 'el')


def token():
    return open('/home/claude/cards/zugang/token').read().strip()


def _ruf(methode, pfad, rumpf=None, binaer=None, typ='application/json'):
    befehl = ['curl', '-s', '-X', methode, BASIS + pfad,
              '-H', 'Authorization: Bearer ' + token(), '-H', 'Content-Type: ' + typ]
    if binaer is not None:
        befehl += ['--data-binary', '@' + binaer]
        p = subprocess.run(befehl, capture_output=True)
    else:
        befehl += ['--data-binary', '@-']
        p = subprocess.run(befehl, input=json.dumps(rumpf, ensure_ascii=False).encode(),
                           capture_output=True)
    return json.loads(p.stdout.decode() or '{}')


def merkmale(vorlage, neu):
    """neu: {merkmal_id: str oder {de,en,el}}"""
    aus = []
    for a in vorlage['attributes']:
        e = {'id': a['id'], 'value': a.get('value', ''),
             'valueTranslated': dict(a.get('valueTranslated') or {})}
        if a['id'] in neu:
            n = neu[a['id']]
            if isinstance(n, dict):
                e['value'] = n['en']
                e['valueTranslated'] = dict(n)
            else:
                e['value'] = n
                e['valueTranslated'] = {k: '' for k in e['valueTranslated']}
        aus.append(e)
    return aus


def anlegen(vorlage, spec, texte, modellname):
    p = {'sku': spec['sku'], 'name': modellname['en'], 'nameTranslated': dict(modellname),
         'enabled': False, 'price': 0, 'weight': 0,
         'productClassId': vorlage['productClassId'],
         'categoryIds': spec.get('kategorien', vorlage['categoryIds']),
         'defaultCategoryId': spec.get('hauptkategorie', vorlage['defaultCategoryId']),
         'description': texte['en'], 'descriptionTranslated': dict(texte),
         'attributes': merkmale(vorlage, spec['merkmale']),
         'seoTitle': spec['seo_titel']['en'], 'seoTitleTranslated': dict(spec['seo_titel']),
         'seoDescription': spec['seo_text']['en'], 'seoDescriptionTranslated': dict(spec['seo_text']),
         'unlimited': True, 'inStock': True, 'isShippingRequired': True, 'fixedShippingRate': 0,
         'warningLimit': vorlage.get('warningLimit', 1),
         'ribbon': vorlage['ribbon'], 'tax': vorlage['tax'], 'shipping': vorlage['shipping'],
         'nameYourPriceEnabled': False, 'isGiftCard': False}
    return _ruf('POST', '/products', p)


def bilder(pid, haupt, galerie):
    a = _ruf('POST', '/products/%s/image' % pid, binaer=haupt, typ='image/png')
    b = _ruf('POST', '/products/%s/gallery' % pid, binaer=galerie, typ='image/png')
    return a, b


def freischalten(pid):
    return _ruf('PUT', '/products/%s' % pid, {'enabled': True})


def pruefen(pid, spec, texte, modellname, vorlage):
    p = _ruf('GET', '/products/%s' % pid)
    pr = [('Artikelnummer', p['sku'], p['sku'] == spec['sku']),
          ('Kategorien', p['categoryIds'],
           sorted(p['categoryIds']) == sorted(spec.get('kategorien', vorlage['categoryIds']))),
          ('Produkttyp', p['productClassId'], p['productClassId'] == vorlage['productClassId']),
          ('Name DE', p['nameTranslated']['de'], p['nameTranslated']['de'] == modellname['de']),
          ('Merkmale', len(p.get('attributes') or []),
           len(p.get('attributes') or []) == len(vorlage['attributes'])),
          ('Hauptbild', bool(p.get('imageUrl')), bool(p.get('imageUrl'))),
          ('Galerie', len(p.get('galleryImages') or []), len(p.get('galleryImages') or []) == 1),
          ('Preis', p['price'], p['price'] == 0),
          ('Banderole', (p.get('ribbon') or {}).get('text'),
           (p.get('ribbon') or {}).get('text') == 'Refurbished')]
    for s in SPR:
        pr.append(('Beschreibung ' + s, len(p['descriptionTranslated'][s]),
                   p['descriptionTranslated'][s] == texte[s]))
    return p, pr
