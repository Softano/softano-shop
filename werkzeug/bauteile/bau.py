# -*- coding: utf-8 -*-
"""Bauteil-Beschreibung (Karte) aus der Server-Vorlage 51119 bauen."""
import json, re, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/hw/gpu')
import generator as G
from gemein import T, ZUSTAND, VERBOTEN

VORLAGE = json.load(open('/home/claude/hw/v51119.json'))['descriptionTranslated']

def ersetze(h, alt, neu, n=1):
    if alt.startswith('RAW'):
        alt = alt[3:]
    else:
        alt, neu = '>' + alt + '<', '>' + neu + '<'
    c = h.count(alt)
    if c != n:
        raise SystemExit('%d statt %d Treffer: %r' % (c, n, alt[:80]))
    return h.replace(alt, neu)

def zeilen_tauschen(h, zeilen):
    m = list(re.finditer(r'<div class="sof-zeile".*?</div></div>', h, re.S))
    return h[:m[0].start()] + ''.join(G.ZEILE.format(k=k, v=v) for k, v in zeilen) + h[m[-1].end():]

def bauen(s, spr):
    t = VORLAGE[spr]; L = T[spr]; K = s[spr]
    zg, zw, zr, zk = ZUSTAND[spr][s['zustand']]
    f = dict(zustand_gross=zg, zw=zw, zrest=zr, zustand_kurz=zk, karte=s['karte'],
             link_de=s['link_de'], link_en=s['link_en'])
    paare = lambda lst: [(a, b.format(**f)) for a, b in lst]
    aus = []
    for i, (name, h) in enumerate(G.abschnitte(t)):
        if i == 0:
            k = G.kopf_lesen(h)
            k['augenbraue'], k['modell'], k['abzeichen'] = K['augenbraue'], s['modell'], zg
            k['kacheln'] = K['kacheln']
            h = G.kopf_bauen(k)
            for a, b in paare(L[0]): h = ersetze(h, a, b)
        elif i == 1:
            j = h.find('border-top:1px solid #eef2f6;">') + len('border-top:1px solid #eef2f6;">')
            gr = [{'ueberschrift': u, 'mb': 5, 'zeilen': z, 'svg': None} for u, z in K['technik']]
            h = h[:j] + G.technik_bauen(gr) + '</div></details>'
        elif i == 2:
            alt = [x for x in re.findall(r'>([^<]+)<', re.sub(r'<svg.*?</svg>', '', h, flags=re.S)) if x.strip()][1:6]
            for a, b in zip(alt, [K['ueberblick']] + K['einsatz']): h = ersetze(h, a, b)
        elif i == 4:
            for a, b in zip(L[4], [x for paar in K['auswahl'] for x in paar]): h = ersetze(h, a, b)
        elif i == 5:
            for a, b in L[5][0]: h = ersetze(h, a, b)
            h = zeilen_tauschen(h, L[5][1])
        elif i in L:
            for a, b in paare(L[i]): h = ersetze(h, a, b)
        aus.append(h)
    html = ''.join(aus)
    for v in VERBOTEN + s.get('verboten', []):
        if v in html:
            raise SystemExit('Rest der Vorlage (%s): %r' % (spr, v))
    return html
