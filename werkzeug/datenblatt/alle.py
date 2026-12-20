"""Baut die HTML-Datenblätter aller Hardware-Artikel (5[0-3]xxx) aus dem
frischen Shop-Stand. Aufruf: python3 alle.py <ausgabeordner>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datenblatt as D
A = D.A
aus = sys.argv[1]; os.makedirs(aus, exist_ok=True)
alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
hw = sorted((p for p in alle if re.match(r'5[0-3]\d{3}$', p['sku'])), key=lambda p: p['sku'])
liste = []
for p in hw:
    for lang in ('de', 'en', 'el'):
        name = D.dateiname(p, lang)
        with open(os.path.join(aus, name + '.html'), 'w') as f:
            f.write(D.bauen(p, lang))
        liste.append({'sku': p['sku'], 'lang': lang, 'name': name, 'fuss': D.fuss(lang)})
json.dump(liste, open(os.path.join(aus, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({p['sku']: p for p in hw}, open(os.path.join(aus, 'stand.json'), 'w'), ensure_ascii=False)
print(len(hw), 'Artikel,', len(liste), 'HTML')
