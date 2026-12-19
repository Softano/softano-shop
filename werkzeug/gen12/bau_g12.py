# -*- coding: utf-8 -*-
import json, sys, copy, html
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gen11'); sys.path.insert(0, '/home/claude/hw/gen12')
import neubau, zustand_neu as Z, generator as G, specs_g12 as S

SEO = {'de': '%s, %s, %d Sockel, bis %s Arbeitsspeicher, bis %s. %s – Angebot anfragen.',
       'en': '%s, %s, %d %s, up to %s memory, up to %s. %s – request a quotation.',
       'el': '%s, %s, %d %s, έως %s μνήμη, έως %s. %s – ζητήστε προσφορά.'}
SOCK = {'en': ('socket', 'sockets'), 'el': ('υποδοχή', 'υποδοχές')}

def seo_text(sp, s):
    k = sp['seo']; art = sp['art'][('de', 'en', 'el').index(s)]
    if s == 'de':
        return SEO['de'] % (art, Z.SEO_ZUSTAND[s], k['sockel'], k['max'][s], k['lw'][s], Z.SEO_GARANTIE[s])
    so = SOCK[s][0 if k['sockel'] == 1 else 1]
    return SEO[s] % (art, Z.SEO_ZUSTAND[s], k['sockel'], so, k['max'][s], k['lw'][s], Z.SEO_GARANTIE[s])

ergebnis = {}
for sp in S.MODELLE:
    sp = copy.deepcopy(sp)
    if sp['sku'] == '51208':
        sp['verboten'] = [v for v in sp['verboten'] if v != 'PCIe 4.0 ']
    vorlage = json.load(open('/home/claude/hw/gen11/vorlage_%s.json' % sp['vorlage']))
    d0 = {s: G.beschreibung_zerlegen(vorlage['descriptionTranslated'][s]) for s in S.S3}
    for s in S.S3:
        gr = [g for g in d0[s]['technik']['gruppen'] if not g['svg']]
        for i, neu in enumerate(sp['zeilen'][s]):
            if len(neu) == len(gr[i]['zeilen']):
                sp['zeilen'][s][i] = [w[1] if isinstance(w, (tuple, list)) else w for w in neu]
    aus = {'beschr': {}, 'name': {}, 'seo_titel': {}, 'seo_text': {}}
    for s in S.S3:
        h = neubau.beschreibung(vorlage, sp, s)
        h = Z.anwenden(h, s)
        reste = neubau.pruefe(h, sp, s)
        aus['beschr'][s] = h
        art = sp['art'][S.S3.index(s)]
        aus['name'][s] = 'HPE ProLiant %s – %s %s' % (sp['modellname'], art, Z.NAMENSZUSATZ[s])
        aus['seo_titel'][s] = 'HPE ProLiant %s – %s | Softano.eu' % (sp['modellname'], art)
        aus['seo_text'][s] = seo_text(sp, s)
        print(sp['sku'], s, 'Reste:', reste, '| SEO', len(aus['seo_text'][s]), '| Titel', len(aus['seo_titel'][s]))
    ergebnis[sp['sku']] = aus
json.dump(ergebnis, open('/home/claude/hw/gen12/gen12.json', 'w'), ensure_ascii=False)
