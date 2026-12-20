"""Lenovo-Herstellerhinweis (20.12.2026, Stergios: ja): Adresse Bratislava
bleibt (laut Lenovo EU-Kontakt fuer Regulatorisches), dazu Telefon wie bei HPE;
Link statt Stuttgarter Impressum auf Lenovos EU-Konformitaetsseite
(DE deutsch, EN/EL englisch - eine griechische Seite gibt es nicht)."""
import json, sys
sys.path.insert(0, '/home/claude/hw')
import anlegen as A
ALT_ADR = 'Lenovo (Slovakia) · Landererova 12 · 811 09 Bratislava · Slovakia</div>'
NEU_ADR = 'Lenovo (Slovakia) · Landererova 12 · 811 09 Bratislava · Slovakia · +421 2 6868 3018</div>'
ALT_LINK = 'href="https://www.lenovo.com/de/de/legal/impressum/"'
NEU_LINK = {'de': 'href="https://www.lenovo.com/de/de/compliance/eu-doc/"',
            'en': 'href="https://www.lenovo.com/gb/en/compliance/eu-doc/"',
            'el': 'href="https://www.lenovo.com/gb/en/compliance/eu-doc/"'}
alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
ziel = [p for p in alle if p['sku'].startswith('52')]
json.dump(ziel, open('/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_lenovo_vor_gpsr_link_2026-12-20.json', 'w'), ensure_ascii=False)
ok = 0
for p in ziel:
    neu = {}
    for l in ('de', 'en', 'el'):
        d = p['descriptionTranslated'][l]
        assert d.count(ALT_ADR) == 1 and d.count(ALT_LINK) == 1, (p['sku'], l)
        neu[l] = d.replace(ALT_ADR, NEU_ADR).replace(ALT_LINK, NEU_LINK[l])
    r = A._ruf('PUT', '/products/%d' % p['id'], {'descriptionTranslated': neu})
    assert r.get('updateCount') == 1, (p['sku'], r)
    f = A._ruf('GET', '/products/%d' % p['id'])
    gleich = all(f['descriptionTranslated'][l] == neu[l] for l in neu) and \
        f['nameTranslated'] == p['nameTranslated'] and f.get('attributes') == p.get('attributes') and \
        f.get('seoTitleTranslated') == p.get('seoTitleTranslated')
    ok += gleich
    if not gleich: print('ABWEICHUNG', p['sku'])
print(ok, 'von', len(ziel), 'frisch geprüft')
