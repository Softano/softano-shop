"""Schreibt den einheitlichen Wert 338995095 (plan.json) in die Server-Artikel und prueft frisch.
Aufruf: python3 schreiben.py <sku,...|alle>  (nur Artikel, deren Wert abweicht)."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
PF = 338995095
plan = json.load(open('/home/claude/softano-shop/werkzeug/prozessorfamilie/plan.json'))
alt = {p['sku']: p for p in json.load(open('/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_server_vor_prozessorfamilie_2026-12-20.json'))}
norm = lambda a: (a.get('value'), {k: v for k, v in (a.get('valueTranslated') or {}).items() if v})


def braucht(p, w):
    a = [x for x in p.get('attributes', []) if x['id'] == PF]
    return not a or norm(a[0]) != (w['en'], {s: w[s] for s in ('de', 'en', 'el')})


auswahl = list(plan) if sys.argv[1] == 'alle' else sys.argv[1].split(',')
n = fehl = 0
for sku in auswahl:
    p = alt[sku]; w = plan[sku]
    if not braucht(p, w): continue
    attrs = [{'id': a['id'], 'value': a.get('value', ''), 'valueTranslated': a.get('valueTranslated') or {}} for a in p.get('attributes', []) if a['id'] != PF]
    attrs.append({'id': PF, 'value': w['en'], 'valueTranslated': {s: w[s] for s in ('de', 'en', 'el')}})
    r = A._ruf('PUT', '/products/%s' % p['id'], {'attributes': attrs})
    f = A._ruf('GET', '/products/%s' % p['id'])
    vorher = {a['id']: norm(a) for a in p.get('attributes', []) if a['id'] != PF}
    nachher = {a['id']: norm(a) for a in f.get('attributes', []) if a['id'] != PF}
    pf = [a for a in f['attributes'] if a['id'] == PF]
    ok = r.get('updateCount') == 1 and pf and norm(pf[0]) == (w['en'], {s: w[s] for s in ('de', 'en', 'el')}) and vorher == nachher \
         and f['nameTranslated'] == p['nameTranslated'] and f['descriptionTranslated'] == p['descriptionTranslated']
    n += 1; fehl += (not ok)
    if not ok or len(auswahl) < 3: print(sku, 'OK' if ok else 'ABWEICHUNG', r, norm(pf[0]) if pf else None, 'sonst gleich:', vorher == nachher)
print('geschrieben', n, 'Abweichungen', fehl)
