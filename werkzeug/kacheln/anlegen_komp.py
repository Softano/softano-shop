import json, subprocess, urllib.request
T = open('/home/claude/cards/zugang/token').read().strip()
B = 'https://app.ecwid.com/api/v3/123703327'
def ruf(m, p, rumpf=None, datei=None, typ='application/json'):
    c = ['curl', '-s', '-X', m, B + p, '-H', 'Authorization: Bearer ' + T, '-H', 'Content-Type: ' + typ]
    if datei: c += ['--data-binary', '@' + datei]; r = subprocess.run(c, capture_output=True)
    else: c += ['--data-binary', '@-']; r = subprocess.run(c, input=json.dumps(rumpf, ensure_ascii=False).encode(), capture_output=True)
    return json.loads(r.stdout.decode() or '{}')
def get(p): return json.load(urllib.request.urlopen(urllib.request.Request(B + p, headers={'Authorization': 'Bearer ' + T})))

KOPF = ('<div style="max-width:760px;margin:18px 0 6px;padding:4px 0 4px 16px;border-left:3px solid #23b8a6;'
        'font-family:Roboto,Arial,sans-serif;font-size:15px;line-height:1.65;color:#243734;text-align:justify;">\n')
def html(p1, p2):
    return KOPF + '\t<p style="margin:0 0 10px;">' + p1 + '\n\t</p>\n\t<p style="margin:0;">' + p2 + '\n\t</p>\n</div>'
B1 = '<strong style="color:#1e3a8a;">%s</strong>'; T1 = '<strong style="color:#23b8a6;">%s</strong>'
V = {'de': 'Versand aus unserem Lager in der Europäischen Union — Preis und Lieferzeit auf Anfrage.',
     'en': 'Shipped from our warehouse in the European Union — price and lead time on request.',
     'el': 'Αποστολή από την αποθήκη μας στην Ευρωπαϊκή Ένωση — τιμή και χρόνος παράδοσης κατόπιν αιτήματος.'}
KOMP = {
 'de': (B1 % 'Komponenten' + ' sind Bauteile, die in Server jedes Herstellers passen, angefangen mit Grafikkarten und Rechenbeschleunigern. Damit rüsten Sie vorhandene Server auf oder ergänzen eine neue Konfiguration.',
        'Jedes Bauteil ist als neu oder refurbished gekennzeichnet und hat ' + T1 % '6 Monate Garantie' + '. ' + V['de']),
 'en': (B1 % 'Components' + ' are parts that fit servers from any manufacturer, starting with graphics cards and accelerators. Use them to upgrade existing servers or to complete a new configuration.',
        'Every part is marked as new or refurbished and comes with a ' + T1 % '6-month warranty' + '. ' + V['en']),
 'el': ('Τα ' + B1 % 'εξαρτήματα' + ' είναι μέρη που ταιριάζουν σε διακομιστές κάθε κατασκευαστή, ξεκινώντας από κάρτες γραφικών και επιταχυντές. Με αυτά αναβαθμίζετε υπάρχοντες διακομιστές ή συμπληρώνετε μια νέα διαμόρφωση.',
        'Κάθε εξάρτημα επισημαίνεται ως καινούργιο ή refurbished και συνοδεύεται από ' + T1 % 'εγγύηση 6 μηνών' + '. ' + V['el'])}
GPU = {
 'de': (B1 % 'NVIDIA-Grafikkarten und Rechenbeschleuniger' + ' für Server und Arbeitsplätze: passiv gekühlte Karten wie A2, L4 und T4 für KI-Inferenz, Videoanalyse und virtuelle Desktops im Rechenzentrum, die RTX PRO 6000 Blackwell Server Edition mit ' + T1 % '96 GB' + ' für große KI-Modelle und dazu aktiv gekühlte RTX-Karten für Workstations. Nennen Sie uns bei der Anfrage Ihren Server — wir prüfen, ob Bauhöhe, Steckplatz, Stromversorgung und Kühlung passen.',
        'Jede Karte ist als neu oder refurbished gekennzeichnet und hat ' + T1 % '6 Monate Garantie' + '. ' + V['de']),
 'en': (B1 % 'NVIDIA graphics cards and accelerators' + ' for servers and workstations: passively cooled cards such as A2, L4 and T4 for AI inference, video analytics and virtual desktops in the data center, the RTX PRO 6000 Blackwell Server Edition with ' + T1 % '96 GB' + ' for large AI models, and actively cooled RTX cards for workstations. Tell us your server when you enquire — we check that height, slot, power supply and cooling fit.',
        'Each card is marked as new or refurbished and comes with a ' + T1 % '6-month warranty' + '. ' + V['en']),
 'el': (B1 % 'Κάρτες γραφικών και επιταχυντές NVIDIA' + ' για διακομιστές και σταθμούς εργασίας: παθητικά ψυχόμενες κάρτες όπως οι A2, L4 και T4 για AI inference, ανάλυση βίντεο και virtual desktops (VDI) στο κέντρο δεδομένων, η RTX PRO 6000 Blackwell Server Edition με ' + T1 % '96 GB' + ' για μεγάλα μοντέλα AI, καθώς και ενεργά ψυχόμενες κάρτες RTX για σταθμούς εργασίας. Αναφέρετε στο αίτημά σας τον διακομιστή σας — ελέγχουμε αν ταιριάζουν ύψος, υποδοχή, τροφοδοσία και ψύξη.',
        'Κάθε κάρτα επισημαίνεται ως καινούργια ή refurbished και συνοδεύεται από ' + T1 % 'εγγύηση 6 μηνών' + '. ' + V['el'])}
SEO = {
 'komp_t': {'de': 'Server-Komponenten: GPUs & Beschleuniger | Softano.eu',
            'en': 'Server components: GPUs & accelerators | Softano.eu',
            'el': 'Εξαρτήματα διακομιστών: GPU & επιταχυντές | Softano'},
 'komp_d': {'de': 'Server-Komponenten für alle Hersteller: NVIDIA-Grafikkarten und Beschleuniger. Neu oder refurbished, 6 Monate Garantie. Softano.eu.',
            'en': 'Server components for any manufacturer: NVIDIA graphics cards and accelerators. New or refurbished, 6-month warranty. B2B at Softano.eu.',
            'el': 'Εξαρτήματα διακομιστών για κάθε κατασκευαστή: κάρτες γραφικών και επιταχυντές NVIDIA. Καινούργια ή refurbished, εγγύηση 6 μηνών. Softano.eu.'},
 'gpu_t': {'de': 'NVIDIA Grafikkarten & Beschleuniger für Server | Softano',
           'en': 'NVIDIA GPUs & accelerators for servers | Softano.eu',
           'el': 'Κάρτες γραφικών & επιταχυντές NVIDIA | Softano.eu'},
 'gpu_d': {'de': 'NVIDIA A2, L4, T4, RTX PRO 6000 und RTX-Karten für Server und Workstations. Neu oder refurbished, 6 Monate Garantie. Angebot anfragen.',
           'en': 'NVIDIA A2, L4, T4, RTX PRO 6000 and RTX cards for servers and workstations. New or refurbished, 6-month warranty. Request a quotation.',
           'el': 'NVIDIA A2, L4, T4, RTX PRO 6000 και κάρτες RTX για διακομιστές και σταθμούς εργασίας. Καινούργιες ή refurbished, εγγύηση 6 μηνών. Ζητήστε προσφορά.'}}
for k in ('komp_t', 'gpu_t'):
    for l, t in SEO[k].items(): print(k, l, len(t)); assert len(t) <= 60, t

import sys
if sys.argv[1:] == ['schreiben']:
    tk = {l: html(*KOMP[l]) for l in KOMP}; tg = {l: html(*GPU[l]) for l in GPU}
    a = ruf('POST', '/categories', {'parentId': 193565024, 'name': 'Components',
        'nameTranslated': {'de': 'Komponenten', 'en': 'Components', 'el': 'Εξαρτήματα'}, 'orderBy': 90, 'enabled': False,
        'description': tk['en'], 'descriptionTranslated': tk, 'customSlug': 'server-components',
        'seoTitle': SEO['komp_t']['en'], 'seoTitleTranslated': SEO['komp_t'],
        'seoDescription': SEO['komp_d']['en'], 'seoDescriptionTranslated': SEO['komp_d']})
    print('Komponenten', a); kid = a['id']
    b = ruf('POST', '/categories', {'parentId': kid, 'name': 'GPUs & Accelerators',
        'nameTranslated': {'de': 'Grafikkarten & Beschleuniger', 'en': 'GPUs & Accelerators', 'el': 'Κάρτες γραφικών & επιταχυντές'},
        'orderBy': 10, 'enabled': False, 'description': tg['en'], 'descriptionTranslated': tg, 'customSlug': 'gpus-and-accelerators',
        'seoTitle': SEO['gpu_t']['en'], 'seoTitleTranslated': SEO['gpu_t'],
        'seoDescription': SEO['gpu_d']['en'], 'seoDescriptionTranslated': SEO['gpu_d']})
    print('GPU', b); gid = b['id']
    print(ruf('POST', '/categories/%d/image' % kid, datei='kat_komponenten.png', typ='image/png'))
    print(ruf('POST', '/categories/%d/image' % gid, datei='kat_gpu.png', typ='image/png'))
    json.dump({'komponenten': kid, 'gpu': gid}, open('komp_ids.json', 'w'))
    for cid, soll in ((kid, tk), (gid, tg)):
        c = get('/categories/%d' % cid)
        gleich = all(c['descriptionTranslated'][l].replace('&amp;', '&') == soll[l].replace('&amp;', '&') for l in soll)
        print(cid, c.get('parentId'), c['enabled'], c['nameTranslated'], bool(c.get('imageUrl')), 'Texte gleich:', gleich, c.get('url'))
