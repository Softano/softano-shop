"""Dell-Kategorien auf 'neu & refurbished' (wie HPE, neu_text.py) und veraltete Angaben berichtigt:
Rack 1U-4U, AMD EPYC 2.-4. Gen, bis 16 TB, bis 32 Schaechte; Tower + Xeon 6300; Marke: SEO-Felder statt HTML."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
SICH = '/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_dell_kategorien_vor_neu_text_2026-12-19.json'
MARKE, PE, RACK, TOWER = 210429787, 210433797, 210433799, 210429784
NEU = {'de': [('Alle Geräte sind refurbished in ', 'Refurbished Geräte liefern wir in '),
              ('Garantie bis zu 5 Jahre.', 'Garantie bis zu 5 Jahre. Modelle mit dem Hinweis „NEU od. REFURBISHED“ gibt es auf Wunsch auch fabrikneu, mit Herstellergarantie.')],
       'en': [('All units are refurbished in ', 'Refurbished units come in '),
              ('warranty up to 5 years.', 'warranty up to 5 years. Models marked “NEW or REFURBISHED” are also available factory-new, with the manufacturer’s warranty.')],
       'el': [('Όλα τα μηχανήματα είναι refurbished, ', 'Τα refurbished μηχανήματα παραδίδονται σε '),
              ('εγγύηση έως 5 έτη.', 'εγγύηση έως 5 έτη. Τα μοντέλα με την ένδειξη «ΝΕΟ ή REFURBISHED» διατίθενται κατόπιν επιθυμίας και καινούρια, με εγγύηση κατασκευαστή.')]}
OBEN = {'de': [('Rack-Server in 1, 2 und 3 Höheneinheiten', 'Rack-Server mit 1 bis 4 Höheneinheiten'), ('bis zu 8 TB Arbeitsspeicher', 'bis zu 16 TB Arbeitsspeicher')],
        'en': [('1U, 2U and 3U rack servers', '1U to 4U rack servers'), ('up to 8 TB of memory', 'up to 16 TB of memory')],
        'el': [('διακομιστές rack 1U, 2U και 3U', 'διακομιστές rack από 1U έως 4U'), ('έως 8 TB μνήμης', 'έως 16 TB μνήμης')]}
FAKT = {MARKE: OBEN, PE: OBEN,
        RACK: {'de': [('<strong style="color:#23b8a6;">1U, 2U und 3U</strong>', '<strong style="color:#23b8a6;">1U bis 4U</strong>'),
                      ('AMD-EPYC-Prozessoren der 2. und 3. Generation', 'AMD-EPYC-Prozessoren der 2. bis 4. Generation'),
                      ('bis zu 8 TB Arbeitsspeicher', 'bis zu 16 TB Arbeitsspeicher'), ('bis zu 25 Laufwerkseinschüben', 'bis zu 32 Laufwerkseinschüben')],
               'en': [('<strong style="color:#23b8a6;">1U, 2U and 3U</strong>', '<strong style="color:#23b8a6;">1U to 4U</strong>'),
                      ('2nd and 3rd generation AMD EPYC processors', '2nd to 4th generation AMD EPYC processors'),
                      ('up to 8 TB of memory', 'up to 16 TB of memory'), ('up to 25 drive bays', 'up to 32 drive bays')],
               'el': [('Τους διαθέτουμε σε <strong style="color:#23b8a6;">1U, 2U και 3U</strong> από τη 12η', 'Τους διαθέτουμε σε μεγέθη <strong style="color:#23b8a6;">1U έως 4U</strong>, από τη 12η'),
                      ('AMD EPYC 2ης και 3ης γενιάς', 'AMD EPYC 2ης έως 4ης γενιάς'),
                      ('έως 8 TB μνήμης', 'έως 16 TB μνήμης'), ('έως 25 θέσεις δίσκων', 'έως 32 θέσεις δίσκων')]},
        TOWER: {'de': [('der Reihen E3, E-2100, E-2300 und E-2400', 'der Reihen E3, E-2100, E-2300, E-2400 und 6300')],
                'en': [('of the E3, E-2100, E-2300 and E-2400 series', 'of the E3, E-2100, E-2300, E-2400 and 6300 series')],
                'el': [('των σειρών E3, E-2100, E-2300 και E-2400', 'των σειρών E3, E-2100, E-2300, E-2400 και 6300')]}}
SEO = {
 MARKE: (d3('Dell Server und Speichersysteme | Softano.eu', 'Dell servers and storage systems | Softano.eu', 'Διακομιστές και αποθήκευση Dell | Softano.eu'),
         d3('Dell PowerEdge und PowerVault refurbished in Klasse A, PowerEdge 16G und 17G auch neu. Konfiguration nach Wunsch, Angebot binnen eines Werktages.',
            'Dell PowerEdge and PowerVault refurbished in grade A, PowerEdge 16G and 17G also new. Configured to your needs, quote within one business day.',
            'Dell PowerEdge και PowerVault refurbished κατηγορίας A, οι PowerEdge 16G και 17G και καινούριοι. Διαμόρφωση κατά βούληση, προσφορά σε μία εργάσιμη.')),
 PE: (d3('Dell PowerEdge Server neu & refurbished | Softano.eu', 'Dell PowerEdge servers new & refurbished | Softano.eu', 'Διακομιστές Dell PowerEdge καινούριοι & refurbished'),
      d3('Dell PowerEdge Server refurbished (Klasse A), 16G und 17G auch neu: Rack und Tower, 12G bis 17G, bis 16 TB RAM. Mit Garantie. Softano.eu.',
         'Refurbished Dell PowerEdge servers (grade A), 16G and 17G also new: rack and tower, 12G to 17G, up to 16 TB RAM. With warranty. Softano.eu.',
         'Διακομιστές Dell PowerEdge refurbished (κατηγορία A), οι 16G και 17G και καινούριοι: rack και tower, 12G έως 17G, έως 16 TB μνήμη. Softano.eu.')),
 RACK: (d3('Dell PowerEdge Rack-Server neu & refurbished | Softano.eu', 'Dell PowerEdge rack servers new & refurbished | Softano.eu', 'Διακομιστές rack Dell PowerEdge καινούριοι & refurbished'),
        d3('Dell PowerEdge Rack-Server refurbished (Klasse A), 16G und 17G auch neu: 12G bis 17G, 1U bis 4U, bis 16 TB RAM. Mit Garantie. B2B bei Softano.eu.',
           'Refurbished Dell PowerEdge rack servers (grade A), 16G and 17G also new: 12G to 17G, 1U to 4U, up to 16 TB RAM. With warranty. B2B at Softano.eu.',
           'Διακομιστές rack Dell PowerEdge refurbished (κατηγορία A), οι 16G και 17G και καινούριοι: 12G έως 17G, 1U έως 4U, έως 16 TB μνήμη. Softano.eu.')),
 TOWER: (d3('Dell PowerEdge Tower-Server neu & refurbished | Softano.eu', 'Dell PowerEdge tower servers new & refurbished | Softano.eu', 'Διακομιστές tower Dell PowerEdge καινούριοι & refurbished'),
         d3('Dell PowerEdge Tower-Server refurbished (Klasse A), 16G auch neu: 12G bis 16G, ohne Rack nutzbar, bis 3 TB RAM. Mit Garantie. Softano.eu.',
            'Refurbished Dell PowerEdge tower servers (grade A), 16G also new: 12G to 16G, no rack needed, up to 3 TB RAM. With warranty. Softano.eu.',
            'Διακομιστές tower Dell PowerEdge refurbished (κατηγορία A), οι 16G και καινούριοι: 12G έως 16G, χωρίς ικρίωμα, έως 3 TB μνήμη. Softano.eu.'))}

def neu(c):
    d = dict(c['descriptionTranslated'])
    for s in ('de', 'en', 'el'):
        for a, b in FAKT[c['id']][s] + NEU[s]:
            assert d[s].count(a) == 1, (c['id'], s, a, d[s].count(a)); d[s] = d[s].replace(a, b)
    t, x = SEO[c['id']]
    return {'descriptionTranslated': d, 'description': d['en'], 'seoTitleTranslated': t, 'seoTitle': t['en'],
            'seoDescriptionTranslated': x, 'seoDescription': x['en']}

if __name__ == '__main__':
    import os
    if not os.path.exists(SICH):
        json.dump([A._ruf('GET', '/categories/%d' % i) for i in SEO], open(SICH, 'w'), ensure_ascii=False, indent=1)
    alt = {c['id']: c for c in json.load(open(SICH))}
    for i in SEO:
        o = neu(alt[i])
        print(i, alt[i]['name'], 'Titel', [len(o['seoTitleTranslated'][s]) for s in ('de', 'en', 'el')],
              'Text', [len(o['seoDescriptionTranslated'][s]) for s in ('de', 'en', 'el')])
        if 'schreiben' in sys.argv:
            print('  ->', A._ruf('PUT', '/categories/%d' % i, o))
        if 'pruefen' in sys.argv:
            f = A._ruf('GET', '/categories/%d' % i)
            ok = all(f['descriptionTranslated'][s] == o['descriptionTranslated'][s] and f['seoTitleTranslated'][s] == o['seoTitleTranslated'][s]
                     and f['seoDescriptionTranslated'][s] == o['seoDescriptionTranslated'][s] for s in ('de', 'en', 'el'))
            print('  frisch gleich:', ok, '| Name unveraendert:', f['nameTranslated'] == alt[i]['nameTranslated'])
