"""HPE-Kategorien auf Gen12: Generationen Gen8 bis Gen12, Gen11/Gen12 auch neu, Speicher bis 8 TB,
Xeon 6 und AMD EPYC 9004/9005 ergaenzt. Nur gezielte Ersetzungen, jede genau einmal."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
SICH = '/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_hpe_kategorien_vor_gen12_2026-12-20.json'
GEN = {'de': [('Gen8 bis Gen11', 'Gen8 bis Gen12')], 'en': [('Gen8 to Gen11', 'Gen8 to Gen12')], 'el': [('Gen8 έως Gen11', 'Gen8 έως Gen12')]}
XEON = {'de': [('Xeon Scalable bis zur 5. Generation', 'Xeon Scalable bis zur 5. Generation sowie Xeon 6')],
        'en': [('Xeon Scalable up to 5th generation', 'Xeon Scalable up to 5th generation as well as Xeon 6')],
        'el': [('Xeon Scalable έως 5ης γενιάς', 'Xeon Scalable έως 5ης γενιάς καθώς και Xeon 6')]}
AMD = {'de': [('AMD EPYC 7001, 7002 und 7003', 'AMD EPYC 7001 bis 7003 sowie 9004 und 9005')],
       'en': [('AMD EPYC 7001, 7002 and 7003', 'AMD EPYC 7001 to 7003 as well as 9004 and 9005')],
       'el': [('AMD EPYC 7001, 7002 και 7003', 'AMD EPYC 7001 έως 7003 καθώς και 9004 και 9005')]}
AMD2 = {'de': [('AMD EPYC der Serien 7001, 7002 und 7003', 'AMD EPYC der Serien 7001 bis 7003, 9004 und 9005')],
        'en': [('AMD EPYC 7001, 7002 and 7003 series', 'AMD EPYC 7001 to 7003, 9004 and 9005 series')],
        'el': [('AMD EPYC των σειρών 7001, 7002 και 7003', 'AMD EPYC των σειρών 7001 έως 7003, 9004 και 9005')]}
TB6 = {'de': [('bis zu 6 TB Arbeitsspeicher', 'bis zu 8 TB Arbeitsspeicher')], 'en': [('up to 6 TB of memory', 'up to 8 TB of memory')],
       'el': [('έως 6 TB μνήμης', 'έως 8 TB μνήμης')]}
TB4 = {'de': [('bis zu 4 TB Arbeitsspeicher', 'bis zu 8 TB Arbeitsspeicher')], 'en': [('up to 4 TB of memory', 'up to 8 TB of memory')],
       'el': [('έως 4 TB μνήμης', 'έως 8 TB μνήμης')]}
def plus(*ds): return {s: sum((d[s] for d in ds), []) for s in ('de', 'en', 'el')}
TEXT = {210429788: plus(GEN, TB6), 210433544: plus(GEN, XEON, AMD2, TB6), 210429785: plus(GEN, XEON, AMD, TB6), 210429786: plus(GEN, TB4)}
SEO = {'de': [('Gen11 auch neu', 'Gen11 und Gen12 auch neu'), ('Gen8 bis Gen11', 'Gen8 bis Gen12')],
       'en': [('Gen11 also new', 'Gen11 and Gen12 also new'), ('Gen8 to Gen11', 'Gen8 to Gen12')],
       'el': [('οι Gen11 και καινούριοι', 'οι Gen11/Gen12 και καινούριοι'), ('Gen8 έως Gen11', 'Gen8 έως Gen12')]}
SEO_MARKE = {'de': [('ProLiant Gen11 auch neu', 'ProLiant Gen11 und Gen12 auch neu')], 'en': [('ProLiant Gen11 also new', 'ProLiant Gen11 and Gen12 also new')],
             'el': [('οι ProLiant Gen11 και καινούριοι', 'οι ProLiant Gen11/Gen12 και καινούριοι')]}
def ersetze(t, liste, wo):
    for a, b in liste:
        assert t.count(a) == 1, (wo, a, t.count(a)); t = t.replace(a, b)
    return t
def neu(c):
    d = {s: ersetze(c['descriptionTranslated'][s], TEXT[c['id']][s], (c['id'], s)) for s in ('de', 'en', 'el')}
    sl = SEO_MARKE if c['id'] == 210429788 else SEO
    x = {s: ersetze(c['seoDescriptionTranslated'][s], sl[s], (c['id'], s, 'seo')) for s in ('de', 'en', 'el')}
    return {'descriptionTranslated': d, 'description': d['en'], 'seoDescriptionTranslated': x, 'seoDescription': x['en']}
if __name__ == '__main__':
    alt = {c['id']: c for c in json.load(open(SICH))}
    for i, c in alt.items():
        o = neu(c); print(i, c['name'], 'SEO-Laengen', [len(o['seoDescriptionTranslated'][s]) for s in ('de', 'en', 'el')])
        if 'schreiben' in sys.argv:
            print('  ->', A._ruf('PUT', '/categories/%d' % i, o))
            f = A._ruf('GET', '/categories/%d' % i)
            print('  frisch gleich:', all(f['descriptionTranslated'][s] == o['descriptionTranslated'][s] and f['seoDescriptionTranslated'][s] == o['seoDescriptionTranslated'][s] for s in ('de', 'en', 'el')),
                  '| Name/Titel unveraendert:', f['nameTranslated'] == c['nameTranslated'] and f['seoTitleTranslated'] == c['seoTitleTranslated'])
