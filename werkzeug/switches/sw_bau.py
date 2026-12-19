# -*- coding: utf-8 -*-
"""Switch-Beschreibung aus der Server-Vorlage 51119 bauen (wie bauteile/bau.py,
   mit Switch-Ersetzungen und Herstelleradresse je Marke)."""
import re, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bauteile')
import bau as B
import gemein_sw as GS
G = B.G

def bauen(s, spr):
    t = B.VORLAGE[spr]; L = GS.T[spr]; K = s[spr]
    zg, zw, zr, zk = GS.ZUSTAND[spr][s['zustand']]
    f = dict(zustand_gross=zg, zw=zw, zrest=zr, zustand_kurz=zk, karte=s['karte'],
             link_de=s['link_de'], link_en=s['link_en'], hersteller_adr=GS.ADR[s['marke']])
    if s['marke'] in GS.AUSSER_EU:
        L = dict(L); L[9] = list(L[9]) + [GS.HERST_LABEL[spr]]
    paare = lambda lst: [(a, b.format(**f)) for a, b in lst]
    aus = []
    for i, (name, h) in enumerate(G.abschnitte(t)):
        if i == 0:
            k = G.kopf_lesen(h)
            k['augenbraue'], k['modell'], k['abzeichen'] = K['augenbraue'], s['modell'], zg
            k['kacheln'] = K['kacheln']
            h = G.kopf_bauen(k)
            for a, b in paare(L[0]): h = B.ersetze(h, a, b)
        elif i == 1:
            j = h.find('border-top:1px solid #eef2f6;">') + len('border-top:1px solid #eef2f6;">')
            gr = [{'ueberschrift': u, 'mb': 5, 'zeilen': z, 'svg': None} for u, z in K['technik']]
            h = h[:j] + G.technik_bauen(gr) + '</div></details>'
        elif i == 2:
            alt = [x for x in re.findall(r'>([^<]+)<', re.sub(r'<svg.*?</svg>', '', h, flags=re.S)) if x.strip()][1:6]
            for a, b in zip(alt, [K['ueberblick']] + K['einsatz']): h = B.ersetze(h, a, b)
        elif i == 4:
            for a, b in zip(L[4], [x for paar in K['auswahl'] for x in paar]): h = B.ersetze(h, a, b)
        elif i == 5:
            for a, b in L[5][0]: h = B.ersetze(h, a, b)
            h = B.zeilen_tauschen(h, L[5][1])
        elif i in L:
            for a, b in paare(L[i]): h = B.ersetze(h, a, b)
        aus.append(h)
    html = ''.join(aus)
    for v in [x for x in GS.VERBOTEN if x not in s.get('erlaubt', [])] + s.get('verboten', []):
        if v in html:
            raise SystemExit('Rest der Vorlage (%s): %r' % (spr, v))
    return html
