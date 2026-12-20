"""GARAN-Label (EU-Garantielabel) bei allen Artikeln, für die regel.py garan=True liefert."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/garantie')
import anlegen as A, regel
alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
ziel = []
for p in alle:
    k = regel.kennzeichnung(p)
    if not (k and k['garan']): continue
    a = {x.get('name'): x.get('value') for x in p.get('attributes', [])}
    marke = a['Manufacturer']; linie = a['Product line']; var = a['Variant']
    modell = (linie[len(marke):].strip() + ' ' + var).strip() if linie.startswith(marke) else var
    ziel.append((p, {'guaranteeYears': k['garan_jahre'], 'modelNumber': modell, 'brand': marke, 'acknowledged': True, 'enabled': True}))
print(len(ziel))
for p, s in ziel: print(p['sku'], s['brand'], '|', s['modelNumber'])
if '--schreiben' in sys.argv:
    json.dump([p for p, _ in ziel], open('/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_27_vor_garan_2026-12-20.json', 'w'), ensure_ascii=False)
    ok = 0
    for p, s in ziel:
        r = A._ruf('PUT', '/products/%d' % p['id'], {'euGuaranteeLabelSettings': s}); assert r.get('updateCount') == 1, p['sku']
        f = A._ruf('GET', '/products/%d' % p['id'])
        g = f.get('euGuaranteeLabelSettings') == s and f['descriptionTranslated'] == p['descriptionTranslated'] and f.get('attributes') == p.get('attributes')
        ok += g
        if not g: print('ABWEICHUNG', p['sku'], f.get('euGuaranteeLabelSettings'))
    print(ok, 'von', len(ziel), 'frisch geprüft')
    ohne = [p['sku'] for p in alle if p.get('euGuaranteeLabelSettings') and p['sku'] not in {q['sku'] for q, _ in ziel}]
    print('Label ausserhalb der Regel:', ohne)
