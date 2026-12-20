"""Garantiegeber + gesetzliche Gewährleistung in den Garantie-Abschnitt aller
Hardware-Artikel (20.12.2026, Stergios: ja). Aufruf: hinweis.py [--schreiben]"""
import json, re, sys
sys.path.insert(0, '/home/claude/hw'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/garantie')
import anlegen as A, regel
SCHREIBEN = '--schreiben' in sys.argv
STIL = '<p class="sof-gewaehr" style="margin:14px 0 0;padding-top:10px;border-top:1px solid #eef2f6;font-size:13px;line-height:1.6;color:#5f6368;max-width:640px;text-align:justify;text-justify:inter-word;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:break-word;">'
FIRMA = {'de': '[Softano Enterprise Solutions IKE] · [Straße und Hausnummer] · [Postleitzahl] [Ort] · Griechenland',
         'en': '[Softano Enterprise Solutions IKE] · [Street and number] · [Postcode] [City] · Greece',
         'el': '[Softano Enterprise Solutions IKE] · [Οδός και αριθμός] · [Τ.Κ.] [Πόλη] · Ελλάδα'}
GEBER = {'de': 'Garantiegeber: %s.', 'en': 'Warranty provided by %s.', 'el': 'Την εγγύηση παρέχει η %s.'}
GEBER_MIX = {'de': 'Garantiegeber für refurbished Geräte: %s. Bei Neugeräten ist der Hersteller Garantiegeber.',
             'en': 'Warranty for refurbished units provided by %s. For new units, the manufacturer provides the warranty.',
             'el': 'Για τις συσκευές refurbished την εγγύηση παρέχει η %s. Για τις καινούριες συσκευές την εγγύηση παρέχει ο κατασκευαστής.'}
GESETZ = {'de': 'Ihre gesetzlichen Gewährleistungsrechte gegenüber uns bleiben von jeder Garantie unberührt und sind kostenlos: für Verbraucher 2 Jahre ab Lieferung, für Unternehmer 1 Jahr.',
          'en': 'Your statutory rights under the legal guarantee of conformity remain unaffected by any warranty and are free of charge: 2 years from delivery for consumers, 1 year for business customers.',
          'el': 'Τα δικαιώματά σας από τη νόμιμη εγγύηση συμμόρφωσης δεν θίγονται από καμία εγγύηση και παρέχονται χωρίς χρέωση: 2 έτη από την παράδοση για καταναλωτές, 1 έτος για επαγγελματίες.'}
KOPF = {'server': 'Garantie nach Ihrer Wahl', 'switch': 'Garantie', 'komponente': 'Garantie'}

def absatz(k, l):
    g = (GEBER_MIX if (k['neu'] and k['refurbished']) else GEBER)[l] % FIRMA[l]
    return STIL + g + ' ' + GESETZ[l] + '</p>'

def details_bereiche(d):
    return [(m.start(), d.find('</details>', m.start())) for m in re.finditer(r'<details\b', d)]

def h3_text(seg):
    m = re.search(r'<h3[^>]*>(.*?)</h3>', seg, re.S)
    return re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else ''

alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
ziel = [(p, regel.kennzeichnung(p)) for p in alle]
ziel = [(p, k) for p, k in ziel if k]
print(len(ziel), 'Hardware-Artikel')
kopf_je_sprache = {}; neu_alle = {}; fehler = []
for p, k in ziel:
    neu = {}
    db = details_bereiche(p['descriptionTranslated']['de'])
    idx = [i for i, (a, b) in enumerate(db) if h3_text(p['descriptionTranslated']['de'][a:b]) == KOPF[k['bereich']]]
    if len(idx) != 1: fehler.append((p['sku'], 'de-Abschnitt', len(idx))); continue
    i = idx[0]
    for l in ('de', 'en', 'el'):
        d = p['descriptionTranslated'][l]
        if 'sof-gewaehr' in d: fehler.append((p['sku'], l, 'schon drin')); break
        b = details_bereiche(d)
        if len(b) != len(db): fehler.append((p['sku'], l, 'Abschnittszahl')); break
        a, e = b[i]
        kopf_je_sprache.setdefault((k['bereich'], l), set()).add(h3_text(d[a:e]))
        if not d[:e].endswith('</div>'): fehler.append((p['sku'], l, 'Ende')); break
        pos = e - len('</div>')
        neu[l] = d[:pos] + absatz(k, l) + d[pos:]
    else:
        neu_alle[p['sku']] = (p, neu)
print('Fehler:', fehler)
for k, v in sorted(kopf_je_sprache.items()): print(k, v)
print(len(neu_alle), 'bereit')
if SCHREIBEN and not fehler:
    json.dump([p for p, _ in ziel], open('/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_hardware_vor_gewaehrleistungssatz_2026-12-20.json', 'w'), ensure_ascii=False)
    ok = 0
    for sku, (p, neu) in neu_alle.items():
        r = A._ruf('PUT', '/products/%d' % p['id'], {'descriptionTranslated': neu})
        assert r.get('updateCount') == 1, (sku, r)
        f = A._ruf('GET', '/products/%d' % p['id'])
        g = all(f['descriptionTranslated'][l] == neu[l] for l in neu) and f['nameTranslated'] == p['nameTranslated'] and f.get('attributes') == p.get('attributes')
        ok += g
        if not g: print('ABWEICHUNG', sku)
    print(ok, 'von', len(neu_alle), 'frisch geprüft')
