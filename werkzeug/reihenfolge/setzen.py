"""Setzt die Produktreihenfolge (Ecwid-Feld productIds) aller Hardware-
Kategorien nach regel_a.py. Gleiche Menge wie vorher, nur andere Reihenfolge;
danach frisch nachgelesen."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/reihenfolge')
import anlegen as A, regel_a as R

KATS = [193565024, 210433544, 210433547, 210433797, 210433799, 210502252,
        210503501, 210503751, 210536001, 203840757, 210429784, 210429786,
        210433545, 210433548, 210433798, 210503502, 210503503, 210433546,
        210536002, 210906761, 210906763, 210903507, 210536003, 210906762,
        210429785]

alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
by = {p['id']: p for p in alle}
ok = 0
for k in KATS:
    c = A._ruf('GET', '/categories/%d' % k)
    alt = c['productIds']
    neu = sorted(alt, key=lambda i: R.schluessel(by[i]))
    if neu != alt:
        r = A._ruf('PUT', '/categories/%d' % k, {'productIds': neu})
        assert r.get('updateCount') == 1, (k, r)
    f = A._ruf('GET', '/categories/%d' % k)
    gleich = f['productIds'] == neu and set(f['productIds']) == set(alt) and \
        f['descriptionTranslated'] == c['descriptionTranslated'] and f['nameTranslated'] == c['nameTranslated']
    ok += gleich
    print(k, c['name'], len(alt), 'unverändert' if neu == alt else 'gesetzt', 'OK' if gleich else 'ABWEICHUNG')
print(ok, 'von', len(KATS))
