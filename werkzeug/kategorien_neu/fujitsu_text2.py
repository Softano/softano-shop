"""Fujitsu-Kategorien nachgezogen nach allen Fujitsu-Gruppen (20.12.2026, 40 Modelle):
Jahrgaenge M1, M2, M4-M8 · 1-8 Sockel · Xeon E-2100-E-2400, E5-2600 v4, Scalable 1.-5. Gen, Xeon 6 und AMD EPYC · bis 32 TB ·
Rack 1U-8U, GPU-Server mit bis zu acht GPUs · Tower: E-2100-E-2400, Xeon 6300, E5-2600 v4, Scalable 1., 2., 4., 5. Gen.
Setzt auf dem Stand von fujitsu_text.py (7c182e7) auf."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
SICH = '/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_fujitsu_kategorien_vor_nachtrag_2026-12-20.json'
MARKE, PG, RACK, TOWER = 210429789, 210536001, 210536002, 210536003

CPU = {'de': ('Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300, E5-2600 v4, Xeon Scalable der 1., 2., 4. und 5. Generation und Xeon 6',
              'Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2400, E5-2600 v4, Xeon Scalable der 1. bis 5. Generation und Xeon 6 sowie AMD-EPYC-Prozessoren'),
       'en': ('Intel Xeon processors of the E-2100 to E-2300 and E5-2600 v4 series, Xeon Scalable of the 1st, 2nd, 4th and 5th generation and Xeon 6',
              'Intel Xeon processors of the E-2100 to E-2400 and E5-2600 v4 series, Xeon Scalable of the 1st to 5th generation and Xeon 6, as well as AMD EPYC processors'),
       'el': ('επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2300 και E5-2600 v4, Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς και Xeon 6',
              'επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2400 και E5-2600 v4, Xeon Scalable 1ης έως 5ης γενιάς και Xeon 6, καθώς και επεξεργαστές AMD EPYC')}
SOCK = {'de': ('mit einer bis vier Prozessorfassungen', 'mit einer bis acht Prozessorfassungen'),
        'en': ('with one to four processor sockets', 'with one to eight processor sockets'),
        'el': ('με μία έως τέσσερις υποδοχές επεξεργαστή', 'με μία έως οκτώ υποδοχές επεξεργαστή')}
SOCK_GROSS = {'de': ('Mit einer bis vier Prozessorfassungen', 'Mit einer bis acht Prozessorfassungen'),
              'en': ('With one to four processor sockets', 'With one to eight processor sockets'),
              'el': ('Με μία έως τέσσερις υποδοχές επεξεργαστή', 'Με μία έως οκτώ υποδοχές επεξεργαστή')}
RAM = {'de': ('16 TB Arbeitsspeicher', '32 TB Arbeitsspeicher'), 'en': ('16 TB of memory', '32 TB of memory'), 'el': ('16 TB μνήμης', '32 TB μνήμης')}
GEN = {'de': ('M2, M4, M5, M7 und M8', 'M1, M2 und M4 bis M8'), 'en': ('M2, M4, M5, M7 and M8', 'M1, M2 and M4 to M8'),
       'el': ('M2, M4, M5, M7 και M8', 'M1, M2 και M4 έως M8')}
FAKT = {
 MARKE: {s: [GEN[s], SOCK_GROSS[s], CPU[s], RAM[s]] for s in ('de', 'en', 'el')},
 PG: {'de': [('Rack-Server von 1 bis 4 Höheneinheiten', 'Rack-Server von 1 bis 8 Höheneinheiten'), GEN['de'], SOCK['de'], CPU['de'], RAM['de']],
      'en': [('1U to 4U rack servers', '1U to 8U rack servers'), GEN['en'], SOCK['en'], CPU['en'], RAM['en']],
      'el': [('διακομιστές rack από 1U έως 4U', 'διακομιστές rack από 1U έως 8U'), GEN['el'], SOCK['el'], CPU['el'], RAM['el']]},
 RACK: {'de': [('Wir führen sie von 1U bis 4U,', 'Wir führen sie von 1U bis 8U,'), SOCK['de'], CPU['de'], RAM['de'],
               ('gibt es GPU-Server der Reihe GX.', 'gibt es GPU-Server der Reihe GX mit bis zu acht Grafikprozessoren.')],
        'en': [('We stock them from 1U to 4U,', 'We stock them from 1U to 8U,'), SOCK['en'], CPU['en'], RAM['en'],
               ('there are GX series GPU servers.', 'there are GX series GPU servers with up to eight GPUs.')],
        'el': [('Τους διαθέτουμε σε μεγέθη από 1U έως 4U,', 'Τους διαθέτουμε σε μεγέθη από 1U έως 8U,'), SOCK['el'], CPU['el'], RAM['el'],
               ('υπάρχουν διακομιστές GPU της σειράς GX.', 'υπάρχουν διακομιστές GPU της σειράς GX με έως οκτώ GPU.')]},
 TOWER: {'de': [('der Reihen E-2100 bis E-2300 und Xeon Scalable der 1., 2., 4. und 5. Generation',
                 'der Reihen E-2100 bis E-2400, Xeon 6300, E5-2600 v4 und Xeon Scalable der 1., 2., 4. und 5. Generation')],
         'en': [('of the E-2100 to E-2300 series and Xeon Scalable of the 1st, 2nd, 4th and 5th generation',
                 'of the E-2100 to E-2400, Xeon 6300 and E5-2600 v4 series and Xeon Scalable of the 1st, 2nd, 4th and 5th generation')],
         'el': [('των σειρών E-2100 έως E-2300 και Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς',
                 'των σειρών E-2100 έως E-2400, Xeon 6300 και E5-2600 v4 και Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς')]},
}
SEO = {  # nur Google-Texte, Titel bleiben
 MARKE: [('bis 16 TB RAM', 'bis 32 TB RAM'), ('up to 16 TB RAM', 'up to 32 TB RAM'), ('έως 16 TB μνήμη', 'έως 32 TB μνήμη')],
 PG: [('1 bis 4 Sockel, bis 16 TB RAM', '1 bis 8 Sockel, bis 32 TB RAM'), ('1 to 4 sockets, up to 16 TB RAM', '1 to 8 sockets, up to 32 TB RAM'),
      ('έως 4 υποδοχές, έως 16 TB μνήμη', 'έως 8 υποδοχές, έως 32 TB μνήμη')],
 RACK: [('1U bis 4U, bis 16 TB RAM', '1U bis 8U, bis 32 TB RAM'), ('1U to 4U, up to 16 TB RAM', '1U to 8U, up to 32 TB RAM'),
        ('1U έως 4U, έως 16 TB μνήμη', '1U έως 8U, έως 32 TB μνήμη')],
 TOWER: [],
}


def neu(c):
    d = dict(c['descriptionTranslated']); x = dict(c['seoDescriptionTranslated'])
    for s in ('de', 'en', 'el'):
        for a, b in FAKT[c['id']][s]:
            assert d[s].count(a) == 1, (c['id'], s, a, d[s].count(a)); d[s] = d[s].replace(a, b)
    for s, (a, b) in zip(('de', 'en', 'el'), SEO[c['id']]):
        assert x[s].count(a) == 1, (c['id'], s, a); x[s] = x[s].replace(a, b)
    o = {'descriptionTranslated': d, 'description': d['en']}
    if SEO[c['id']]:
        o.update({'seoDescriptionTranslated': x, 'seoDescription': x['en']})
    return o


if __name__ == '__main__':
    if 'sichern' in sys.argv:
        json.dump([A._ruf('GET', '/categories/%d' % i) for i in FAKT], open(SICH, 'w'), ensure_ascii=False, indent=1)
        print('gesichert', SICH)
    alt = {c['id']: c for c in json.load(open(SICH))}
    for i in FAKT:
        o = neu(alt[i])
        print(i, alt[i]['name'], 'Google', [len(o.get('seoDescriptionTranslated', alt[i]['seoDescriptionTranslated'])[s]) for s in ('de', 'en', 'el')])
        if 'schreiben' in sys.argv:
            print('  ->', A._ruf('PUT', '/categories/%d' % i, o))
        if 'pruefen' in sys.argv:
            f = A._ruf('GET', '/categories/%d' % i)
            G = {'description', 'descriptionTranslated', 'seoDescription', 'seoDescriptionTranslated'}
            ok = all(f['descriptionTranslated'][s] == o['descriptionTranslated'][s] and
                     f['seoDescriptionTranslated'][s] == o.get('seoDescriptionTranslated', alt[i]['seoDescriptionTranslated'])[s] for s in ('de', 'en', 'el'))
            sonst = [k for k in set(alt[i]) | set(f) if k not in G and alt[i].get(k) != f.get(k)]
            print('  frisch gleich:', ok, '| sonst geaendert:', sonst)
