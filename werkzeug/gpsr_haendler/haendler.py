"""GPSR (20.12.2026, Stergios: ja, Bezeichnung „Händler"): unsere Händlerangaben
unten in den Kasten „Herstellerhinweise" aller Hardware-Artikel. Firmendaten als
Platzhalter wie im Mail-Fuß; nach der Gründung in einem Zug ersetzen."""
import json, re, sys
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
LAB = {'de': 'Herstelleradresse EU:', 'en': 'EU manufacturer address:', 'el': 'Διεύθυνση κατασκευαστή ΕΕ:'}
NEU = {'de': ('Händleradresse EU:', '[Softano Enterprise Solutions IKE] · [Straße und Hausnummer] · [Postleitzahl] [Ort] · Griechenland · support@softano.eu'),
       'en': ('EU distributor address:', '[Softano Enterprise Solutions IKE] · [Street and number] · [Postcode] [City] · Greece · support@softano.eu'),
       'el': ('Διεύθυνση διανομέα ΕΕ:', '[Softano Enterprise Solutions IKE] · [Οδός και αριθμός] · [Τ.Κ.] [Πόλη] · Ελλάδα · support@softano.eu')}
def block(l):
    t, z = NEU[l]
    return ('<div style="margin:12px 0 8px;padding-top:10px;border-top:1px solid #e2e8ee;">'
            '<b style="color:#374151;">%s</b></div><div>%s</div>' % (t, z))
MUSTER = re.compile(r'(</div><div style="margin-bottom:8px;">[^<]*</div>(?:<a [^>]*>[^<]*</a>)?)(</div></div>)')
alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
ziel = [p for p in alle if p['sku'][:2] in ('50', '51', '52', '53', '55', '59')
        and LAB['de'] in p['descriptionTranslated'].get('de', '')]
print(len(ziel), 'Artikel')
json.dump(ziel, open('/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_hardware_vor_gpsr_haendler_2026-12-20.json', 'w'), ensure_ascii=False)
ok = 0
for p in ziel:
    neu = {}
    for l in LAB:
        d = p['descriptionTranslated'][l]
        assert d.count(LAB[l]) == 1 and NEU[l][0] not in d, (p['sku'], l)
        i = d.find(LAB[l])
        m = MUSTER.search(d, i)
        assert m and m.start() - i < 400, (p['sku'], l)
        neu[l] = d[:m.end(1)] + block(l) + d[m.end(1):]
        assert len(neu[l]) == len(d) + len(block(l))
    r = A._ruf('PUT', '/products/%d' % p['id'], {'descriptionTranslated': neu})
    assert r.get('updateCount') == 1, (p['sku'], r)
    f = A._ruf('GET', '/products/%d' % p['id'])
    gleich = all(f['descriptionTranslated'][l] == neu[l] for l in neu) and \
        f['nameTranslated'] == p['nameTranslated'] and f.get('attributes') == p.get('attributes')
    ok += gleich
    if not gleich: print('ABWEICHUNG', p['sku'])
print(ok, 'von', len(ziel), 'frisch geprüft')
