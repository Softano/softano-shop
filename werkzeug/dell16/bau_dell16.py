# -*- coding: utf-8 -*-
"""Baut die 13 Dell-16G-Texte (Neu oder Refurbished) -> dell16.json"""
import json, sys, copy
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gen11'); sys.path.insert(0, '/home/claude/hw/dell16')
import neubau, zustand_neu as Z, generator as G, specs_dell16 as S
SEO = {'de': '%s, %s, %d Sockel, bis %s Arbeitsspeicher, bis %s. %s – Angebot anfragen.',
       'en': '%s, %s, %d %s, up to %s memory, up to %s. %s – request a quotation.',
       'el': '%s, %s, %d %s, έως %s μνήμη, έως %s. %s – ζητήστε προσφορά.'}
SOCK = {'en': ('socket', 'sockets'), 'el': ('υποδοχή', 'υποδοχές')}
def seo_text(sp, s):
    k = sp['seo']; art = sp['art'][S.S3.index(s)]
    if s == 'de':
        return SEO['de'] % (art, Z.SEO_ZUSTAND[s], k['sockel'], k['max'][s], k['lw'][s], Z.SEO_GARANTIE[s])
    so = SOCK[s][0 if k['sockel'] == 1 else 1]
    return SEO[s] % (art, Z.SEO_ZUSTAND[s], k['sockel'], so, k['max'][s], k['lw'][s], Z.SEO_GARANTIE[s])
erg = {}
for sp in S.MODELLE:
    sp = copy.deepcopy(sp)
    v = json.load(open('/home/claude/hw/gen11/vorlage_%s.json' % sp['vorlage']))
    for s in S.S3:
        gr = [g for g in G.beschreibung_zerlegen(v['descriptionTranslated'][s])['technik']['gruppen'] if not g['svg']]
        for i, neu in enumerate(sp['zeilen'][s]):
            if len(neu) == len(gr[i]['zeilen']):
                sp['zeilen'][s][i] = [w[1] if isinstance(w, (tuple, list)) else w for w in neu]
    aus = {'beschr': {}, 'name': {}, 'seo_titel': {}, 'seo_text': {}}
    for s in S.S3:
        h = Z.anwenden(neubau.beschreibung(v, sp, s), s)
        aus['beschr'][s] = h
        art = sp['art'][S.S3.index(s)]
        aus['name'][s] = 'Dell PowerEdge %s – %s %s' % (sp['modellname'], art, Z.NAMENSZUSATZ[s])
        aus['seo_titel'][s] = 'Dell PowerEdge %s – %s | Softano.eu' % (sp['modellname'], art)
        aus['seo_text'][s] = seo_text(sp, s)
        print(sp['sku'], sp['modellname'], s, 'Reste:', neubau.pruefe(h, sp, s), '| SEO', len(aus['seo_text'][s]), '| Titel', len(aus['seo_titel'][s]))
    erg[sp['sku']] = aus
json.dump(erg, open('/home/claude/hw/dell16/dell16.json', 'w'), ensure_ascii=False)
