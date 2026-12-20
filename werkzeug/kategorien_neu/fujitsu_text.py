"""Fujitsu-Kategorien auf 'neu & refurbished' (wie Dell/HPE/Lenovo) und auf den Bestand nach Gruppe 5 (M8/M7, 20.12.2026):
Jahrgaenge M2, M4, M5, M7, M8 · 1-4 Sockel · Xeon E/E5 v4/Scalable 1., 2., 4., 5. Gen/Xeon 6 · bis 16 TB · Rack 1U-4U,
bis 32 Schaechte, GPU-Server GX · Tower bis 4 TB. Google-Felder statt HTML. Nach den uebrigen Fujitsu-Gruppen nachpruefen."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/kategorien_neu'); from dell_text import NEU
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
SICH = '/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_fujitsu_kategorien_vor_neu_text_2026-12-20.json'
MARKE, PG, RACK, TOWER = 210429789, 210536001, 210536002, 210536003

CPU_DE = ('Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300, E5-2600 v4 und Xeon Scalable der 1. und 2. Generation',
          'Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300, E5-2600 v4, Xeon Scalable der 1., 2., 4. und 5. Generation und Xeon 6')
CPU_EN = ('Intel Xeon processors of the E-2100 to E-2300 and E5-2600 v4 series and Xeon Scalable of the 1st and 2nd generation',
          'Intel Xeon processors of the E-2100 to E-2300 and E5-2600 v4 series, Xeon Scalable of the 1st, 2nd, 4th and 5th generation and Xeon 6')
CPU_EL = ('επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2300 και E5-2600 v4 και Xeon Scalable 1ης και 2ης γενιάς',
          'επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2300 και E5-2600 v4, Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς και Xeon 6')

FAKT = {
 MARKE: {'de': [('Rack-Server der Reihe RX und Tower-Server der Reihe TX, in den Jahrgängen M2, M4 und M5.',
                 'Rack-Server der Reihe RX, GPU-Server der Reihe GX und Tower-Server der Reihe TX, in den Jahrgängen M2, M4, M5, M7 und M8.'),
                CPU_DE, ('und bis zu 6 TB Arbeitsspeicher', 'und bis zu 16 TB Arbeitsspeicher')],
         'en': [('RX series rack servers and TX series tower servers, in the M2, M4 and M5 generations.',
                 'RX series rack servers, GX series GPU servers and TX series tower servers, in the M2, M4, M5, M7 and M8 generations.'),
                CPU_EN, ('and up to 6 TB of memory', 'and up to 16 TB of memory')],
         'el': [('διακομιστές rack της σειράς RX και tower της σειράς TX, των γενιών M2, M4 και M5.',
                 'διακομιστές rack της σειράς RX, διακομιστές GPU της σειράς GX και tower της σειράς TX, των γενιών M2, M4, M5, M7 και M8.'),
                CPU_EL, ('και έως 6 TB μνήμης', 'και έως 16 TB μνήμης')]},
 PG: {'de': [('Rack-Server in 1, 2 und 4 Höheneinheiten sowie Tower-Server der Jahrgänge M2, M4 und M5',
              'Rack-Server von 1 bis 4 Höheneinheiten, darunter GPU-Server, sowie Tower-Server der Jahrgänge M2, M4, M5, M7 und M8'),
             CPU_DE, ('und bis zu 6 TB Arbeitsspeicher', 'und bis zu 16 TB Arbeitsspeicher')],
      'en': [('1U, 2U and 4U rack servers as well as tower servers of the M2, M4 and M5 generations',
              '1U to 4U rack servers, including GPU servers, as well as tower servers of the M2, M4, M5, M7 and M8 generations'),
             CPU_EN, ('and up to 6 TB of memory', 'and up to 16 TB of memory')],
      'el': [('διακομιστές rack 1U, 2U και 4U καθώς και tower, των γενιών M2, M4 και M5',
              'διακομιστές rack από 1U έως 4U, μεταξύ των οποίων διακομιστές GPU, καθώς και tower, των γενιών M2, M4, M5, M7 και M8'),
             CPU_EL, ('και έως 6 TB μνήμης', 'και έως 16 TB μνήμης')]},
 RACK: {'de': [('Wir führen sie in 1U, 2U und 4U,', 'Wir führen sie von 1U bis 4U,'), CPU_DE,
               ('bis zu 6 TB Arbeitsspeicher', 'bis zu 16 TB Arbeitsspeicher'),
               ('bis zu 32 Laufwerksschächten.', 'bis zu 32 Laufwerksschächten. Für KI und Hochleistungsrechnen gibt es GPU-Server der Reihe GX.')],
        'en': [('We stock them in 1U, 2U and 4U,', 'We stock them from 1U to 4U,'), CPU_EN,
               ('up to 6 TB of memory', 'up to 16 TB of memory'),
               ('up to 32 drive bays.', 'up to 32 drive bays. For AI and high-performance computing there are GX series GPU servers.')],
        'el': [('Τους διαθέτουμε σε 1U, 2U και 4U,', 'Τους διαθέτουμε σε μεγέθη από 1U έως 4U,'), CPU_EL,
               ('έως 6 TB μνήμης', 'έως 16 TB μνήμης'),
               ('έως 32 θέσεις δίσκων.', 'έως 32 θέσεις δίσκων. Για τεχνητή νοημοσύνη και υπολογιστική υψηλών επιδόσεων υπάρχουν διακομιστές GPU της σειράς GX.')]},
 TOWER: {'de': [('Xeon Scalable der 1. und 2. Generation, bis zu 1,5 TB Arbeitsspeicher',
                 'Xeon Scalable der 1., 2., 4. und 5. Generation, bis zu 4 TB Arbeitsspeicher')],
         'en': [('Xeon Scalable of the 1st and 2nd generation, up to 1.5 TB of memory',
                 'Xeon Scalable of the 1st, 2nd, 4th and 5th generation, up to 4 TB of memory')],
         'el': [('Xeon Scalable 1ης και 2ης γενιάς, έως 1,5 TB μνήμης',
                 'Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς, έως 4 TB μνήμης')]},
}
SEO = {
 MARKE: (d3('Fujitsu Server neu & refurbished | Softano.eu', 'Fujitsu servers new & refurbished | Softano.eu',
            'Διακομιστές Fujitsu καινούριοι & refurbished | Softano.eu'),
         d3('Fujitsu PRIMERGY Server refurbished in Klasse A, aktuelle Modelle auch neu: Rack, GPU und Tower, bis 16 TB RAM. Angebot binnen eines Werktages.',
            'Fujitsu PRIMERGY servers refurbished in grade A, current models also new: rack, GPU and tower, up to 16 TB RAM. Quote within one business day.',
            'Διακομιστές Fujitsu PRIMERGY refurbished κατηγορίας A, τα τρέχοντα μοντέλα και καινούρια: rack, GPU και tower, έως 16 TB μνήμη. Προσφορά σε μία εργάσιμη.')),
 PG: (d3('Fujitsu PRIMERGY Server neu & refurbished | Softano.eu', 'Fujitsu PRIMERGY servers new & refurbished | Softano.eu',
         'Διακομιστές Fujitsu PRIMERGY καινούριοι & refurbished'),
      d3('Fujitsu PRIMERGY Server refurbished (Klasse A), aktuelle Modelle auch neu: Rack und Tower, 1 bis 4 Sockel, bis 16 TB RAM. Mit Garantie. Softano.eu.',
         'Refurbished Fujitsu PRIMERGY servers (grade A), current models also new: rack and tower, 1 to 4 sockets, up to 16 TB RAM. With warranty. Softano.eu.',
         'Διακομιστές Fujitsu PRIMERGY refurbished (κατηγορία A), τα τρέχοντα μοντέλα και καινούρια: rack και tower, έως 4 υποδοχές, έως 16 TB μνήμη. Softano.eu.')),
 RACK: (d3('Fujitsu PRIMERGY Rack-Server neu & refurbished', 'Fujitsu PRIMERGY rack servers new & refurbished',
           'Διακομιστές rack Fujitsu PRIMERGY καινούριοι & refurbished'),
        d3('Fujitsu PRIMERGY Rack-Server refurbished (Klasse A), aktuelle Modelle auch neu: 1U bis 4U, bis 16 TB RAM, GPU-Server für KI. Mit Garantie. Softano.eu.',
           'Refurbished Fujitsu PRIMERGY rack servers (grade A), current models also new: 1U to 4U, up to 16 TB RAM, GPU servers for AI. With warranty. Softano.eu.',
           'Διακομιστές rack Fujitsu PRIMERGY refurbished (κατηγορία A), τα τρέχοντα και καινούρια: 1U έως 4U, έως 16 TB μνήμη, διακομιστές GPU για AI. Softano.eu.')),
 TOWER: (d3('Fujitsu PRIMERGY Tower-Server neu & refurbished', 'Fujitsu PRIMERGY tower servers new & refurbished',
            'Fujitsu PRIMERGY tower – καινούριοι & refurbished'),
         d3('Fujitsu PRIMERGY Tower-Server refurbished (Klasse A), aktuelle Modelle auch neu: ohne Rack nutzbar, bis 2 Sockel, bis 4 TB RAM. Mit Garantie. Softano.eu.',
            'Refurbished Fujitsu PRIMERGY tower servers (grade A), current models also new: no rack needed, up to 2 sockets, up to 4 TB RAM. With warranty. Softano.eu.',
            'Διακομιστές tower Fujitsu PRIMERGY refurbished (κατηγορία A), τα τρέχοντα και καινούρια: χωρίς ικρίωμα, έως 2 υποδοχές, έως 4 TB μνήμη. Softano.eu.')),
}


def neu(c):
    t, x = SEO[c['id']]
    o = {'seoTitleTranslated': t, 'seoTitle': t['en'], 'seoDescriptionTranslated': x, 'seoDescription': x['en']}
    d = dict(c['descriptionTranslated'])
    for s in ('de', 'en', 'el'):
        for a, b in FAKT[c['id']][s] + NEU[s]:
            assert d[s].count(a) == 1, (c['id'], s, a, d[s].count(a)); d[s] = d[s].replace(a, b)
    o.update({'descriptionTranslated': d, 'description': d['en']})
    return o


if __name__ == '__main__':
    if 'sichern' in sys.argv:
        json.dump([A._ruf('GET', '/categories/%d' % i) for i in SEO], open(SICH, 'w'), ensure_ascii=False, indent=1)
        print('gesichert', SICH)
    alt = {c['id']: c for c in json.load(open(SICH))}
    for i in SEO:
        o = neu(alt[i])
        print(i, alt[i]['name'], 'Titel', [len(o['seoTitleTranslated'][s]) for s in ('de', 'en', 'el')],
              'Text', [len(o['seoDescriptionTranslated'][s]) for s in ('de', 'en', 'el')])
        if 'zeigen' in sys.argv:
            for s in ('de', 'en', 'el'):
                print('  ', s, o['descriptionTranslated'][s].split('<p')[1][:900])
        if 'schreiben' in sys.argv:
            print('  ->', A._ruf('PUT', '/categories/%d' % i, o))
        if 'pruefen' in sys.argv:
            f = A._ruf('GET', '/categories/%d' % i)
            ok = all(f['descriptionTranslated'][s] == o['descriptionTranslated'][s]
                     and f['seoTitleTranslated'][s] == o['seoTitleTranslated'][s]
                     and f['seoDescriptionTranslated'][s] == o['seoDescriptionTranslated'][s] for s in ('de', 'en', 'el'))
            print('  frisch gleich:', ok, '| Name unveraendert:', f['nameTranslated'] == alt[i]['nameTranslated'])
