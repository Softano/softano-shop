"""Prüft jedes gedruckte Datenblatt gegen den Produkttext, aus dem es gebaut
wurde: Modell, Zustand, Kacheln, jede technische Zeile, Lieferzeit,
Herstelleradresse, Fußzeile je Sprache, Seitenzahl.
Aufruf: python3 pruefen.py <ordner>"""
import json, os, re, subprocess, sys, collections, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datenblatt as D
d = sys.argv[1]
liste = json.load(open(os.path.join(d, 'liste.json')))
stand = json.load(open(os.path.join(d, 'stand.json')))
def norm(x):
    # Akzente weg: griechische Großbuchstaben tragen keinen Tonos (ΔΙΣΚΟΙ = Δίσκοι)
    x = ''.join(c for c in unicodedata.normalize('NFD', x) if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', '', x.replace('\u00ad', '')).replace('-', '').replace('‐', '').casefold()
# 24.12.2026: je Sprache nur ihre eigene Rufnummer (CI-Regel 1.1)
FUSS_SOLL = {'de': ['0800 588 55 22', 'kostenfrei aus dem deutschen Festnetz', 'Mo–Fr 9:00–17:00 Uhr'],
             'en': ['+30 2311 768203', 'Mon–Fri 10:00–18:00'],
             'el': ['+30 2311 768203', 'Δευ–Παρ 10:00–18:00']}
FUSS_NICHT = ['Greek landline', 'χρέωση', 'Griechenland und international', '18 16 62']
NICHT = {'de': ['+30', '10:00–18:00'], 'en': ['0800', 'kostenfrei'], 'el': ['0800', 'kostenfrei']}
fehler = collections.defaultdict(list); seiten = collections.Counter(); punkte = 0
for e in liste:
    pdf = os.path.join(d, e['name'] + '.pdf')
    txt = subprocess.run(['pdftotext', '-raw', pdf, '-'], capture_output=True, text=True).stdout
    n = norm(txt)
    info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    s = int(re.search(r'Pages:\s+(\d+)', info).group(1)); seiten[s] += 1
    r = D.zerlegen(stand[e['sku']]['descriptionTranslated'][e['lang']])
    soll = [r['modell'], r['zustand'], r['lieferzeit'], r.get('hersteller', ''), r.get('hinweis', '')[:60],
            r.get('haendler', ''), r.get('gewaehr', '')[:60]]
    soll += [b for a, b in r['kacheln']] + [a for a, b in r['kacheln']]
    for ueb, zeilen in r['tech']:
        soll.append(ueb)
        for a, b in zeilen:
            soll.append(a); soll += b.split('\n')
    soll += FUSS_SOLL[e['lang']]
    for x in soll:
        punkte += 1
        if not x or norm(x) not in n:
            fehler[e['name']].append(x)
    # 20.12.2026: „χρέωση“ nur in der Telefonzeile verboten (Kostenhinweis bei +30);
    # im Gewährleistungssatz steht „χωρίς χρέωση“ (kostenlos) zu Recht.
    tel = '\n'.join(z for z in txt.split('\n') if '+30' in z or '2311' in z)
    for x in FUSS_NICHT + ['None', '{', '}']:
        punkte += 1
        if x in (tel if x == 'χρέωση' else txt):
            fehler[e['name']].append('VERBOTEN ' + x)
    for x in NICHT[e['lang']]:
        punkte += 1
        if x in txt:
            fehler[e['name']].append('FALSCHE NUMMER ' + x)
    if txt.count('softano.eu') < 15:
        fehler[e['name']].append('Wasserzeichen fehlt?')
    if s != 2:
        fehler[e['name']].append('%d Seiten' % s)
print(len(liste), 'Blätter,', punkte, 'Prüfpunkte, Seiten:', dict(seiten))
print(len(fehler), 'Blätter mit Abweichung')
for k, v in list(fehler.items())[:25]:
    print(' ', k, v[:4])
