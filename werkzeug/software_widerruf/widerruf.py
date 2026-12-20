"""Software: Widerrufsrecht + Gewährleistung (Wortlaut Stergios 20.12.2026).
Microsoft (10–33): letzter Absatz der Karte „Was erhalten Sie?“ — Variante
ohne Schlüssel (CALs, „Kein Product Key“) mit Lizenznachweis.
Abonnements (60–66): letzte Frage unter „Häufige Fragen“.  Aufruf: [--schreiben]"""
import json, re, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
SCHREIBEN = '--schreiben' in sys.argv
E = {'de': 'Sie erhalten Ihren Lizenzschlüssel bzw. Ihre Aktivierungsdaten per E-Mail. Mit Ihrer ausdrücklichen Zustimmung im Bestellprozess (an der Kasse) beginnen wir sofort mit der Bereitstellung, wodurch Ihr Widerrufsrecht erlischt. Ihre gesetzlichen Gewährleistungsrechte bleiben davon unberührt: Sollte ein Schlüssel ungültig sein oder sich nicht aktivieren lassen, liefern wir umgehend Ersatz oder erstatten Ihnen den Kaufpreis.',
     'en': 'You will receive your licence key or activation details by email. With your express consent during checkout, we begin delivery immediately, and your right of withdrawal expires accordingly. Your statutory warranty rights remain unaffected: if a key is invalid or cannot be activated, we will provide a replacement or refund the purchase price.',
     'el': 'Θα λάβετε το κλειδί άδειας χρήσης ή τα στοιχεία ενεργοποίησης μέσω email. Με τη ρητή συγκατάθεσή σας κατά την ολοκλήρωση της παραγγελίας (στο ταμείο), ξεκινάμε αμέσως την παράδοση και, κατά συνέπεια, το δικαίωμα υπαναχώρησής σας παύει να ισχύει. Τα νόμιμα δικαιώματα εγγύησής σας παραμένουν ανέπαφα: εάν ένα κλειδί δεν είναι έγκυρο ή δεν μπορεί να ενεργοποιηθεί, θα σας παρέχουμε αντικατάσταση ή θα σας επιστρέψουμε το ποσό αγοράς.'}
E2 = {'de': 'Sie erhalten Ihre Zugriffslizenz per E-Mail als offizielle Rechnung, die als Lizenznachweis dient; einen Lizenzschlüssel gibt es für Zugriffslizenzen nicht. Mit Ihrer ausdrücklichen Zustimmung im Bestellprozess (an der Kasse) beginnen wir sofort mit der Bereitstellung, wodurch Ihr Widerrufsrecht erlischt. Ihre gesetzlichen Gewährleistungsrechte bleiben davon unberührt: Sollte der Lizenznachweis fehlerhaft oder unvollständig sein, liefern wir umgehend Ersatz oder erstatten Ihnen den Kaufpreis.',
      'en': 'You will receive your access licence by email as an official invoice, which serves as proof of licence; access licences do not come with a licence key. With your express consent during checkout, we begin delivery immediately, and your right of withdrawal expires accordingly. Your statutory warranty rights remain unaffected: if the proof of licence is incorrect or incomplete, we will provide a replacement or refund the purchase price.',
      'el': 'Θα λάβετε την άδεια πρόσβασης μέσω email ως επίσημο τιμολόγιο, το οποίο αποτελεί αποδεικτικό άδειας· οι άδειες πρόσβασης δεν συνοδεύονται από κλειδί άδειας χρήσης. Με τη ρητή συγκατάθεσή σας κατά την ολοκλήρωση της παραγγελίας (στο ταμείο), ξεκινάμε αμέσως την παράδοση και, κατά συνέπεια, το δικαίωμα υπαναχώρησής σας παύει να ισχύει. Τα νόμιμα δικαιώματα εγγύησής σας παραμένουν ανέπαφα: εάν το αποδεικτικό άδειας είναι εσφαλμένο ή ελλιπές, θα σας παρέχουμε αντικατάσταση ή θα σας επιστρέψουμε το ποσό αγοράς.'}
FRAGE = {'de': 'Gibt es ein Widerrufsrecht, und welche Gewährleistung gilt?',
         'en': 'Is there a right of withdrawal, and which warranty rights apply?',
         'el': 'Υπάρχει δικαίωμα υπαναχώρησης και ποια δικαιώματα εγγύησης ισχύουν;'}
STIL = '<p class="sof-widerruf" style="margin:14px 0 0;padding-top:10px;border-top:1px solid #eef2f6;font-size:13px;line-height:1.6;color:#5f6368;text-align:justify;text-justify:inter-word;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:break-word;">'
KARTE = '<div style="border:1px solid #e2e8ee;border-radius:14px;'

def ms_neu(d, idx, text):
    starts = [m.start() for m in re.finditer(re.escape(KARTE), d)]
    a = starts[idx]; b = starts[idx + 1]
    vor = d[a:b]; kern = vor.rstrip()
    assert kern.endswith('</ul></div>'), 'Kartenende'
    pos = a + len(kern) - len('</div>')
    return d[:pos] + STIL + text + '</p>' + d[pos:], re.sub(r'<[^>]+>', '', re.search(r'<h3[^>]*>(.*?)</h3>', vor, re.S).group(1)).strip()

def faq_neu(d, l):
    i = d.find('<div class="sof-faq">'); assert i > 0 and d.count('<div class="sof-faq">') == 1
    tiefe = 0
    for m in re.finditer(r'<(/?)div\b', d[i:]):
        tiefe += -1 if m.group(1) else 1
        if tiefe == 0: ende = i + m.start(); break
    eintrag = '<details><summary>%s</summary><div>%s</div></details>' % (FRAGE[l], E[l])
    return d[:ende] + eintrag + d[ende:]

alle = []; off = 0
while True:
    r = A._ruf('GET', '/products?limit=100&offset=%d' % off); alle += r['items']; off += 100
    if off >= r['total']: break
sw = [p for p in alle if p['sku'][:2] not in ('50', '51', '52', '53', '55', '59')]
plan = {}; fehler = []; koepfe = {}; zahl = {'E': 0, 'E2': 0, 'FAQ': 0}
for p in sw:
    de = p['descriptionTranslated'].get('de', '')
    if 'sof-widerruf' in de or FRAGE['de'] in de: fehler.append((p['sku'], 'schon drin')); continue
    neu = {}
    try:
        if p['sku'][:2] in ('60', '61', '62', '63', '64', '65', '66'):
            for l in ('de', 'en', 'el'): neu[l] = faq_neu(p['descriptionTranslated'][l], l)
            zahl['FAQ'] += 1
        else:
            starts = [m.start() for m in re.finditer(re.escape(KARTE), de)]
            idx = [k for k in range(len(starts) - 1) if 'Was erhalten Sie?' in de[starts[k]:starts[k + 1]]]
            assert len(idx) == 1, 'Karte DE %d' % len(idx)
            ohne = 'Kein Product Key' in de
            T = E2 if ohne else E; zahl['E2' if ohne else 'E'] += 1
            for l in ('de', 'en', 'el'):
                d = p['descriptionTranslated'][l]
                assert d.count(KARTE) == de.count(KARTE), 'Kartenzahl ' + l
                neu[l], kopf = ms_neu(d, idx[0], T[l]); koepfe.setdefault(l, set()).add(kopf)
        plan[p['sku']] = (p, neu)
    except AssertionError as e:
        fehler.append((p['sku'], str(e)))
print(len(sw), 'Software ·', zahl, '· Fehler', fehler)
print(koepfe)
if SCHREIBEN and not fehler:
    json.dump([p for p, _ in plan.values()], open('/tmp/SICHERUNG_software_vor_widerruf.json', 'w'), ensure_ascii=False)
    ok = 0
    for sku, (p, neu) in plan.items():
        r = A._ruf('PUT', '/products/%d' % p['id'], {'descriptionTranslated': neu}); assert r.get('updateCount') == 1, sku
        f = A._ruf('GET', '/products/%d' % p['id'])
        g = all(f['descriptionTranslated'][l] == neu[l] for l in neu) and f['nameTranslated'] == p['nameTranslated']
        ok += g
        if not g: print('ABWEICHUNG', sku)
    print(ok, 'von', len(plan), 'frisch geprüft')
