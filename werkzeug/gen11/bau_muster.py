# -*- coding: utf-8 -*-
import json, sys, copy, re
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gen11')
import neubau, zustand_neu as Z, generator as G
modul = sys.argv[1]
spec = copy.deepcopy(__import__(modul).SPEC)
vorlage = json.load(open('/home/claude/hw/gen11/vorlage_%s.json' % spec['vorlage']))
# Beschriftungen der Vorlage behalten, wenn die Zeilenzahl gleich ist
d0 = {s: G.beschreibung_zerlegen(vorlage['descriptionTranslated'][s]) for s in ('de','en','el')}
for s in ('de','en','el'):
    gr = [g for g in d0[s]['technik']['gruppen'] if not g['svg']]
    for i, neu in enumerate(spec['zeilen'][s]):
        if len(neu) == len(gr[i]['zeilen']):
            spec['zeilen'][s][i] = [w[1] if isinstance(w, (tuple, list)) else w for w in neu]
aus = {}
for s in ('de','en','el'):
    h = neubau.beschreibung(vorlage, spec, s)
    h = Z.anwenden(h, s)
    reste = neubau.pruefe(h, spec, s)
    if 'efurbished · ' in h or 'Refurbished, ' in h: reste.append('alter Zustand')
    print(s, len(h), 'Reste:', reste)
    aus[s] = h
json.dump(aus, open('/home/claude/hw/gen11/beschr_%s.json' % spec['sku'], 'w'), ensure_ascii=False)
