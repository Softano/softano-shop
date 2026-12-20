# -*- coding: utf-8 -*-
"""Baut die Texte der Fujitsu-vier neuen Fujitsu-Modelle -> fjn.json (20.12.2026)."""
import json, sys, copy
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gen11'); sys.path.insert(0, '/home/claude/hw/lenovo_neu'); sys.path.insert(0, '/home/claude/hw/fujitsu_neu')
import neubau, zustand_neu as Z, generator as G, specs_fjn as S

SEO = {'de': '%s, %s, %s Sockel, bis %s Arbeitsspeicher, bis %s. %s – Angebot anfragen.',
       'en': '%s, %s, %s %s, up to %s memory, up to %s. %s – request a quotation.',
       'el': '%s, %s, %s %s, έως %s μνήμη, έως %s. %s – ζητήστε προσφορά.'}
REF_ZUST = {'de': 'refurbished, Zustandsklasse A', 'en': 'refurbished, condition class A', 'el': 'refurbished, κατηγορία κατάστασης A'}
REF_GAR = {'de': 'Bis 5 Jahre Garantie', 'en': 'Up to 5 years warranty', 'el': 'Εγγύηση έως 5 έτη'}
REF_NAME = {'de': '(Refurbished)', 'en': '(Refurbished)', 'el': '(Refurbished)'}
SOCK = {'en': ('socket', 'sockets'), 'el': ('υποδοχή', 'υποδοχές')}


def seo_text(sp, s):
    k = sp['seo']; art = sp['art'][S.S3.index(s)]
    sock = {'1': '1', '2': '2', '8': '8', '4 oder 8': '8'}.get(sp['kacheln']['de'][0][1], '4')   # 4-Sockel-Modelle: Hoechstzahl, wie '2' bei 1-2
    zust = REF_ZUST[s] if sp['refurb'] else Z.SEO_ZUSTAND[s]
    gar = REF_GAR[s] if sp['refurb'] else Z.SEO_GARANTIE[s]
    if s == 'de':
        return SEO['de'] % (art, zust, sock, sp['kacheln']['de'][2][1][4:], k['lw'][s], gar)
    so = SOCK[s][0 if sock == '1' else 1]
    mx = sp['kacheln'][s][2][1].replace('up to ', '').replace('έως ', '')
    return SEO[s] % (art, zust, sock, so, mx, k['lw'][s], gar)


ergebnis = {}
for sp in S.MODELLE:
    sp = copy.deepcopy(sp)
    vorlage = json.load(open(S.VORL % sp['vorlage']))
    d0 = {s: G.beschreibung_zerlegen(vorlage['descriptionTranslated'][s]) for s in S.S3}
    for s in S.S3:
        gr = [g for g in d0[s]['technik']['gruppen'] if not g['svg']]
        for i, neu in enumerate(sp['zeilen'][s]):
            if len(neu) == len(gr[i]['zeilen']):
                sp['zeilen'][s][i] = [w[1] if isinstance(w, (tuple, list)) else w for w in neu]
    aus = {'beschr': {}, 'name': {}, 'seo_titel': {}, 'seo_text': {}}
    for s in S.S3:
        h = neubau.beschreibung(vorlage, sp, s)
        if not sp['refurb']:
            h = Z.anwenden(h, s)
        reste = neubau.pruefe(h, sp, s)
        aus['beschr'][s] = h
        art = sp['art'][S.S3.index(s)]
        aus['name'][s] = 'Fujitsu PRIMERGY %s – %s %s' % (sp['modellname'], art, REF_NAME[s] if sp['refurb'] else Z.NAMENSZUSATZ[s])
        aus['seo_titel'][s] = 'Fujitsu PRIMERGY %s – %s | Softano.eu' % (sp['modellname'], art)
        aus['seo_text'][s] = seo_text(sp, s)
        print(sp['sku'], s, 'Reste:', reste, '| SEO', len(aus['seo_text'][s]), '| Titel', len(aus['seo_titel'][s]))
    ergebnis[sp['sku']] = aus
json.dump(ergebnis, open('/home/claude/hw/fujitsu_neu/fjn.json', 'w'), ensure_ascii=False)
