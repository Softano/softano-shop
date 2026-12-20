"""Gewährleistungs-Absatz (sof-gewaehr) im Blocksatz wie der übrige Text (20.12., Stergios)."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
ALT = 'max-width:640px;">'
KLASSE = '<p class="sof-gewaehr" style="margin:14px 0 0;padding-top:10px;border-top:1px solid #eef2f6;font-size:13px;line-height:1.6;color:#5f6368;max-width:640px;">'
NEU = KLASSE.replace(ALT, 'max-width:640px;text-align:justify;text-justify:inter-word;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:break-word;">')
alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
ziel = [p for p in alle if 'sof-gewaehr' in p['descriptionTranslated'].get('de', '')]
print(len(ziel))
json.dump(ziel, open('/tmp/SICHERUNG_vor_blocksatz_gewaehr.json', 'w'), ensure_ascii=False)
ok = 0
for p in ziel:
    neu = {}
    for l in ('de', 'en', 'el'):
        d = p['descriptionTranslated'][l]; assert d.count(KLASSE) == 1, (p['sku'], l)
        neu[l] = d.replace(KLASSE, NEU)
    r = A._ruf('PUT', '/products/%d' % p['id'], {'descriptionTranslated': neu}); assert r.get('updateCount') == 1
    f = A._ruf('GET', '/products/%d' % p['id'])
    ok += all(f['descriptionTranslated'][l] == neu[l] for l in neu)
print(ok, 'von', len(ziel), 'frisch geprüft')
