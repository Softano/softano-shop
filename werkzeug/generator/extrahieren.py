# -*- coding: utf-8 -*-
"""Liest aus den vorhandenen Server-Beschreibungen alle Werte heraus,
   die modellfelder.json nicht enthaelt. Ergebnis: beschreibungsfelder.json"""
import json, glob, re

SPR = ('de', 'en', 'el')

def zeichnung(t):
    for m in re.finditer(r'<svg.*?</svg>', t, re.S):
        if 'VORDERSEITE' in m.group(0) or 'RÜCKSEITE' in m.group(0) \
           or 'FRONT' in m.group(0) or 'ΕΜΠΡΟΣ' in m.group(0):
            return m.group(0)
    return None

def lese(t):
    d = {}
    m = re.search(r'margin-bottom:4px;">([^<]*)</div><h2[^>]*>([^<]*)</h2>', t)
    d['augenbraue'], d['modell'] = (m.group(1), m.group(2)) if m else ('', '')
    m = re.search(r'border:1px solid #23B8A6;">([^<]*)</span>', t)
    d['abzeichen'] = m.group(1) if m else ''
    d['kacheln'] = [(a, b) for a, b in re.findall(
        r'margin-bottom:3px;">([^<]{1,40})</div><div style="font-size:17px[^"]*">([^<]{0,80})</div>', t)]
    # Gruppen und Zeilen in Reihenfolge
    gruppen = []
    for m in re.finditer(
        r'(?:<div style="font-size:11px;font-weight:700;letter-spacing:\.07em;text-transform:uppercase;'
        r'color:#23B8A6;margin-bottom:5px;">([^<]{2,40})</div>)|'
        r'(?:class="sof-kopf"[^>]*>([^<]{1,40})</div><div style="flex:1;color:#374151;'
        r'min-width:0;overflow-wrap:anywhere;">([^<]{0,260})</div>)', t):
        if m.group(1):
            gruppen.append({'ueberschrift': m.group(1), 'zeilen': []})
        else:
            if not gruppen:
                gruppen.append({'ueberschrift': None, 'zeilen': []})
            gruppen[-1]['zeilen'].append((m.group(2), m.group(3)))
    d['gruppen'] = gruppen
    s = zeichnung(t)
    if s:
        marken = [(mm.start(), mm.group(1)) for mm in re.finditer(
            r'<text x="14" y="\d+" font-size="12\.5" fill="#374151">([^<]*)</text>', s)]
        etiketten = re.findall(r'font-size="10" font-weight="700" letter-spacing="\.07em" fill="#23B8A6">([^<]*)</text>', s)
        d['zeichnung'] = list(zip(etiketten, [x[1] for x in marken]))
        d['fusstext'] = (re.search(r'font-size="10\.5" fill="#7b8794">([^<]*)</text>', s) or [None, ''])[1] \
            if re.search(r'font-size="10\.5" fill="#7b8794">([^<]*)</text>', s) else ''
    else:
        d['zeichnung'] = []; d['fusstext'] = ''
    i = t.find('>Überblick<') if '>Überblick<' in t else -1
    m = re.search(r'overflow-wrap:break-word;">([^<]{80,900})</p>', t)
    d['ueberblick'] = m.group(1) if m else ''
    return d

prods = []
for f in sorted(glob.glob('all_*.json')):
    prods += json.load(open(f)).get('items', [])
mf = json.load(open('/home/claude/softano-shop/lizenzen/modellfelder.json'))['modelle']
aus = {}
for p in prods:
    sku = p.get('sku') or ''
    if sku not in mf:
        continue
    dt = p.get('descriptionTranslated') or {}
    if 'Speicherbänke' not in dt.get('de', ''):
        continue                      # nur Server, keine Speichergehaeuse
    aus[sku] = {s: lese(dt[s]) for s in SPR}
json.dump(aus, open('beschreibungsfelder.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
print('Server erfasst:', len(aus))
b = aus['50125']['de']
print('Beispiel R750:')
print('  Augenbraue:', b['augenbraue'], '| Modell:', b['modell'], '| Abzeichen:', b['abzeichen'])
print('  Kacheln:', len(b['kacheln']), b['kacheln'][:3])
print('  Gruppen:', [(g['ueberschrift'], len(g['zeilen'])) for g in b['gruppen']])
print('  Zeichnung:', len(b['zeichnung']), b['zeichnung'][:2])
print('  Fusstext:', b['fusstext'])
print('  Ueberblick:', b['ueberblick'][:120])
