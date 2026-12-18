# -*- coding: utf-8 -*-
"""Schreibt den neuen Hinweiskasten (K1) und die Streichung von
"verbindliche" in alle 119 Hardware-Artikel, dreisprachig.

⚠ PUT ohne ?lang mit descriptionTranslated -- und updateCount PRUEFEN.
Der Weg ueber ?lang=de wird von Ecwid stillschweigend ignoriert: HTTP 200,
aber nichts geaendert. Am 18.12. passiert und nur durch die Gegenpruefung
aus dem Shop aufgefallen.
"""
import json, time, urllib.request, urllib.error, sys

T = open('/home/claude/cards/zugang/token').read().strip()
neu = json.load(open('/home/claude/k1/NEU_k1.json'))
alt = json.load(open('/home/claude/k1/SICHERUNG_vor_k1.json'))

ok, fehler = 0, []
for i, sku in enumerate(sorted(neu), 1):
    v = neu[sku]
    if len(v) != 3:
        fehler.append((sku, 'unvollstaendig'))
        continue
    body = {'descriptionTranslated': {'de': v['de'], 'en': v['en'], 'el': v['el']}}
    req = urllib.request.Request(
        'https://app.ecwid.com/api/v3/123703327/products/%d' % alt[sku]['de']['id'],
        data=json.dumps(body).encode('utf-8'), method='PUT',
        headers={'Authorization': 'Bearer ' + T, 'Content-Type': 'application/json'})
    for versuch in range(4):
        try:
            a = json.load(urllib.request.urlopen(req, timeout=90))
            if a.get('updateCount'):
                ok += 1
            else:
                fehler.append((sku, 'updateCount %s' % a.get('updateCount')))
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and versuch < 3:
                time.sleep(4 * (versuch + 1))
                continue
            fehler.append((sku, 'HTTP %d' % e.code))
            break
        except Exception as e:
            if versuch < 3:
                time.sleep(4 * (versuch + 1))
                continue
            fehler.append((sku, type(e).__name__))
            break
    time.sleep(0.3)
    if i % 30 == 0:
        print('  %d/%d ...' % (i, len(neu)))
        sys.stdout.flush()

print('geschrieben: %d von %d | Fehler: %d' % (ok, len(neu), len(fehler)))
for f in fehler[:10]:
    print('   ', f)
