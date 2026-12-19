import json, sys, re
sys.argv_orig = sys.argv; sys.argv = ['x']
exec(open('anlegen_komp.py').read().split('KOMP = {')[0])   # ruf, get, html, B1, T1, V
sys.argv = sys.argv_orig
KID = 203840757
TXT = {
 'de': (B1 % 'Netzwerk-Switches' + ' für Serverraum, Büro und Rechenzentrum: Gigabit-Access-Switches mit PoE+ von Cisco, Juniper, Aruba, Fortinet und Ubiquiti, dazu Switches mit 10 bis 100 Gbit/s von Cisco, Dell und Arista. Wir führen nur Reihen, für die der Hersteller noch Software-Updates liefert.',
        'Jeder Switch ist als neu oder refurbished gekennzeichnet und hat ' + T1 % '12 Monate Garantie' + '. ' + V['de']),
 'en': (B1 % 'Network switches' + ' for server rooms, offices and data centers: Gigabit access switches with PoE+ from Cisco, Juniper, Aruba, Fortinet and Ubiquiti, plus 10 to 100 Gbit/s switches from Cisco, Dell and Arista. We only carry product lines that still receive software updates from the manufacturer.',
        'Every switch is marked as new or refurbished and comes with a ' + T1 % '12-month warranty' + '. ' + V['en']),
 'el': (B1 % 'Μεταγωγείς δικτύου (switches)' + ' για αίθουσες διακομιστών, γραφεία και κέντρα δεδομένων: Gigabit switches πρόσβασης με PoE+ από Cisco, Juniper, Aruba, Fortinet και Ubiquiti, καθώς και switches 10 έως 100 Gbit/s από Cisco, Dell και Arista. Διαθέτουμε μόνο σειρές για τις οποίες ο κατασκευαστής εξακολουθεί να παρέχει ενημερώσεις λογισμικού.',
        'Κάθε switch επισημαίνεται ως καινούριο ή refurbished και συνοδεύεται από ' + T1 % 'εγγύηση 12 μηνών' + '. ' + V['el'])}
SEO_T = {'de': 'Netzwerk-Switches: Cisco, Juniper, Aruba & mehr | Softano',
         'en': 'Network switches: Cisco, Juniper, Aruba & more | Softano.eu',
         'el': 'Switches δικτύου: Cisco, Juniper, Aruba κ.ά. | Softano.eu'}
SEO_D = {'de': 'Netzwerk-Switches von Cisco, Juniper, Aruba, Fortinet, Dell, Arista und Ubiquiti. Neu oder refurbished, 12 Monate Garantie. Angebot anfragen.',
         'en': 'Network switches from Cisco, Juniper, Aruba, Fortinet, Dell, Arista and Ubiquiti. New or refurbished, 12-month warranty. Request a quotation.',
         'el': 'Switches δικτύου από Cisco, Juniper, Aruba, Fortinet, Dell, Arista και Ubiquiti. Καινούρια ή refurbished, εγγύηση 12 μηνών. Ζητήστε προσφορά.'}
for l in SEO_T: print(l, len(SEO_T[l]), len(SEO_D[l])); assert len(SEO_T[l]) <= 60 and len(SEO_D[l]) <= 160
NAME = {'de': 'Switches', 'en': 'Switches', 'el': 'Switches'}
if sys.argv[1:] == ['schreiben']:
    t = {l: html(*TXT[l]) for l in TXT}
    r = ruf('PUT', '/categories/%d' % KID, {'parentId': 193565024, 'orderBy': 95, 'enabled': False,
        'name': 'Switches', 'nameTranslated': NAME, 'customSlug': 'switches',
        'description': t['en'], 'descriptionTranslated': t,
        'seoTitle': SEO_T['en'], 'seoTitleTranslated': SEO_T,
        'seoDescription': SEO_D['en'], 'seoDescriptionTranslated': SEO_D})
    print('PUT', r)
    print('Bild', ruf('POST', '/categories/%d/image' % KID, datei='kat_switches.png', typ='image/png'))
    c = get('/categories/%d' % KID)
    print('parent', c['parentId'], 'enabled', c['enabled'], 'orderBy', c.get('orderBy'), 'name', c['nameTranslated'], 'url', c.get('url'))
    print('Texte gleich:', all(c['descriptionTranslated'][l].replace('&amp;', '&') == t[l] for l in t))
    print('SEO gleich:', c.get('seoTitleTranslated') == SEO_T, c.get('seoDescriptionTranslated') == SEO_D, 'Bild neu:', c.get('imageUrl'))
