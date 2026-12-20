"""Lenovo-Kategorien auf 'neu & refurbished' (wie Dell/HPE) und auf den Bestand nach Gruppe 1+2 (20.12.2026):
ThinkSystem Rack 1U-8U, 1-8 Sockel, bis 32 TB, bis 48 Schaechte, KI-Systeme; Tower Einstieg bis 2 Sockel, bis 4 TB,
bis 32 Schaechte; Google-Felder statt HTML (alle sechs Lenovo-Kategorien). System x: nur Google-Felder."""
import json, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/kategorien_neu'); from dell_text import NEU
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
SICH = '/home/claude/softano-shop/werkzeug/sicherungen/SICHERUNG_lenovo_kategorien_vor_neu_text_2026-12-20.json'
MARKE, TS, RACK, TOWER, SX, SXR = 210433551, 210502252, 210503501, 210503503, 210503502, 210503751
FAKT = {
 MARKE: {'de': [('mit Rack-Servern in 1, 2 und 4 Höheneinheiten und einem Tower-Server',
                 'mit Rack-Servern von 1 bis 8 Höheneinheiten, KI-Systemen mit acht Grafikprozessoren und Tower-Servern'),
                ('von zwei bis acht Prozessorfassungen', 'von einer bis acht Prozessorfassungen'), ('bis zu 24 TB', 'bis zu 32 TB')],
         'en': [('with 1U, 2U and 4U rack servers and one tower server', 'with 1U to 8U rack servers, AI systems with eight GPUs and tower servers'),
                ('from two to eight processor sockets', 'from one to eight processor sockets'), ('up to 24 TB', 'up to 32 TB')],
         'el': [('με διακομιστές rack 1U, 2U και 4U και έναν διακομιστή tower',
                 'με διακομιστές rack από 1U έως 8U, συστήματα τεχνητής νοημοσύνης με οκτώ GPU και διακομιστές tower'),
                ('από δύο έως οκτώ υποδοχές', 'από μία έως οκτώ υποδοχές'), ('έως 24 TB', 'έως 32 TB')]},
 TS: {'de': [('Rack-Server in 1, 2 und 4 Höheneinheiten sowie Tower-Server der ersten und dritten ThinkSystem-Fassung — mit zwei bis acht Prozessorfassungen, Intel-Xeon-Scalable-Prozessoren der 1. bis 5. Generation und AMD-EPYC-Prozessoren, und bis zu 24 TB Arbeitsspeicher.',
              'Rack-Server von 1 bis 8 Höheneinheiten, darunter KI-Systeme mit acht Grafikprozessoren, sowie Tower-Server — mit einer bis acht Prozessorfassungen, Intel-Xeon-Prozessoren (Xeon E, Xeon Scalable der 1. bis 5. Generation und Xeon 6) und AMD-EPYC-Prozessoren, und bis zu 32 TB Arbeitsspeicher.')],
      'en': [('1U, 2U and 4U rack servers as well as tower servers of the first and third ThinkSystem generation — with two to eight processor sockets, 1st to 5th generation Intel Xeon Scalable processors and AMD EPYC processors, and up to 24 TB of memory.',
              '1U to 8U rack servers, including AI systems with eight GPUs, as well as tower servers — with one to eight processor sockets, Intel Xeon processors (Xeon E, 1st to 5th generation Xeon Scalable and Xeon 6) and AMD EPYC processors, and up to 32 TB of memory.')],
      'el': [('διακομιστές rack 1U, 2U και 4U καθώς και tower, της πρώτης και της τρίτης γενιάς ThinkSystem — με δύο έως οκτώ υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon Scalable 1ης έως 5ης γενιάς και επεξεργαστές AMD EPYC, και έως 24 TB μνήμης.',
              'διακομιστές rack από 1U έως 8U, μεταξύ των οποίων συστήματα τεχνητής νοημοσύνης με οκτώ GPU, καθώς και διακομιστές tower — με μία έως οκτώ υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon (Xeon E, Xeon Scalable 1ης έως 5ης γενιάς και Xeon 6) και επεξεργαστές AMD EPYC, και έως 32 TB μνήμης.')]},
 RACK: {'de': [('Wir führen sie in 1U, 2U und 4U, mit zwei bis acht Prozessorfassungen, Intel-Xeon-Scalable-Prozessoren der 1. bis 5. Generation und AMD-EPYC-Prozessoren, bis zu 24 TB Arbeitsspeicher und je nach Modell bis zu 24 Laufwerksschächten.',
                'Wir führen sie von 1U bis 8U, mit einer bis acht Prozessorfassungen, Intel-Xeon-Prozessoren (Xeon E, Xeon Scalable der 1. bis 5. Generation und Xeon 6) und AMD-EPYC-Prozessoren, bis zu 32 TB Arbeitsspeicher und je nach Modell bis zu 48 Laufwerksschächten. Für KI und Hochleistungsrechnen gibt es Systeme mit acht fest verbauten Grafikprozessoren.')],
        'en': [('We stock them in 1U, 2U and 4U, with two to eight processor sockets, 1st to 5th generation Intel Xeon Scalable processors and AMD EPYC processors, up to 24 TB of memory and, depending on the model, up to 24 drive bays.',
                'We stock them from 1U to 8U, with one to eight processor sockets, Intel Xeon processors (Xeon E, 1st to 5th generation Xeon Scalable and Xeon 6) and AMD EPYC processors, up to 32 TB of memory and, depending on the model, up to 48 drive bays. For AI and high-performance computing there are systems with eight built-in GPUs.')],
        'el': [('Τους διαθέτουμε σε 1U, 2U και 4U, με δύο έως οκτώ υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon Scalable 1ης έως 5ης γενιάς και επεξεργαστές AMD EPYC, έως 24 TB μνήμης και, ανάλογα με το μοντέλο, έως 24 θέσεις δίσκων.',
                'Τους διαθέτουμε σε μεγέθη από 1U έως 8U, με μία έως οκτώ υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon (Xeon E, Xeon Scalable 1ης έως 5ης γενιάς και Xeon 6) και επεξεργαστές AMD EPYC, έως 32 TB μνήμης και, ανάλογα με το μοντέλο, έως 48 θέσεις δίσκων. Για τεχνητή νοημοσύνη και υπολογιστική υψηλών επιδόσεων υπάρχουν συστήματα με οκτώ ενσωματωμένες GPU.')]},
 TOWER: {'de': [('Wir führen sie mit zwei Prozessorfassungen, Intel-Xeon-Scalable-Prozessoren der 1. und 2. Generation, bis zu 768 GB Arbeitsspeicher und bis zu 20 Laufwerksschächten.',
                 'Wir führen sie vom kompakten Einstiegsmodell bis zum Gerät mit zwei Prozessorfassungen, mit Intel-Xeon-Prozessoren (Xeon E, Xeon 6 und Xeon Scalable der 1., 2., 4. und 5. Generation) oder AMD EPYC, bis zu 4 TB Arbeitsspeicher und bis zu 32 Laufwerksschächten.')],
         'en': [('We stock them with two processor sockets, 1st and 2nd generation Intel Xeon Scalable processors, up to 768 GB of memory and up to 20 drive bays.',
                 'We stock them from compact entry-level models to two-socket systems, with Intel Xeon processors (Xeon E, Xeon 6 and 1st, 2nd, 4th and 5th generation Xeon Scalable) or AMD EPYC, up to 4 TB of memory and up to 32 drive bays.')],
         'el': [('Τους διαθέτουμε με δύο υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon Scalable 1ης και 2ης γενιάς, έως 768 GB μνήμης και έως 20 θέσεις δίσκων.',
                 'Τους διαθέτουμε από συμπαγή μοντέλα εισαγωγικού επιπέδου έως συστήματα με δύο υποδοχές επεξεργαστή, με επεξεργαστές Intel Xeon (Xeon E, Xeon 6 και Xeon Scalable 1ης, 2ης, 4ης και 5ης γενιάς) ή AMD EPYC, έως 4 TB μνήμης και έως 32 θέσεις δίσκων.')]},
}
SX_TEXT = d3('Lenovo System x Rack-Server refurbished in Klasse A: Reihen M5 und X6, 1U bis 4U, 2 bis 4 Sockel, bis 12 TB RAM. Garantie bis 5 Jahre. Softano.eu.',
             'Refurbished Lenovo System x rack servers in grade A: M5 and X6 series, 1U to 4U, 2 to 4 sockets, up to 12 TB RAM. Warranty up to 5 years. Softano.eu.',
             'Διακομιστές rack Lenovo System x refurbished κατηγορίας A: σειρές M5 και X6, 1U έως 4U, 2 έως 4 υποδοχές, έως 12 TB μνήμη. Εγγύηση έως 5 έτη.')
SEO = {
 MARKE: (d3('Lenovo Server neu & refurbished | Softano.eu', 'Lenovo servers new & refurbished | Softano.eu',
            'Διακομιστές Lenovo καινούριοι & refurbished | Softano.eu'),
         d3('Lenovo ThinkSystem und System x refurbished in Klasse A, aktuelle ThinkSystem-Modelle auch neu. Konfiguration nach Wunsch, Angebot binnen eines Werktages.',
            'Lenovo ThinkSystem and System x refurbished in grade A, current ThinkSystem models also new. Configured to your needs, quote within one business day.',
            'Lenovo ThinkSystem και System x refurbished κατηγορίας A, τα τρέχοντα μοντέλα ThinkSystem και καινούρια. Διαμόρφωση κατά βούληση, προσφορά σε μία εργάσιμη.')),
 TS: (d3('Lenovo ThinkSystem Server neu & refurbished | Softano.eu', 'Lenovo ThinkSystem servers new & refurbished | Softano.eu',
         'Διακομιστές Lenovo ThinkSystem καινούριοι & refurbished'),
      d3('Lenovo ThinkSystem Server refurbished (Klasse A), aktuelle Modelle auch neu: Rack und Tower, 1 bis 8 Sockel, bis 32 TB RAM. Mit Garantie. Softano.eu.',
         'Refurbished Lenovo ThinkSystem servers (grade A), current models also new: rack and tower, 1 to 8 sockets, up to 32 TB RAM. With warranty. Softano.eu.',
         'Διακομιστές Lenovo ThinkSystem refurbished (κατηγορία A), τα τρέχοντα μοντέλα και καινούρια: rack και tower, έως 8 υποδοχές, έως 32 TB μνήμη. Softano.eu.')),
 RACK: (d3('Lenovo ThinkSystem Rack-Server neu & refurbished', 'Lenovo ThinkSystem rack servers new & refurbished',
           'Διακομιστές rack Lenovo ThinkSystem καινούριοι & refurbished'),
        d3('Lenovo ThinkSystem Rack-Server refurbished (Klasse A), aktuelle Modelle auch neu: 1U bis 8U, bis 32 TB RAM, KI-Systeme mit 8 GPUs. Softano.eu.',
           'Refurbished Lenovo ThinkSystem rack servers (grade A), current models also new: 1U to 8U, up to 32 TB RAM, AI systems with 8 GPUs. Softano.eu.',
           'Διακομιστές rack Lenovo ThinkSystem refurbished (κατηγορία A), τα τρέχοντα και καινούρια: 1U έως 8U, έως 32 TB μνήμη, συστήματα AI με 8 GPU.')),
 TOWER: (d3('Lenovo ThinkSystem Tower-Server neu & refurbished', 'Lenovo ThinkSystem tower servers new & refurbished',
            'Lenovo ThinkSystem tower – καινούριοι & refurbished'),
         d3('Lenovo ThinkSystem Tower-Server refurbished (Klasse A), aktuelle Modelle auch neu: ohne Rack nutzbar, bis 2 Sockel, bis 4 TB RAM. Mit Garantie. Softano.eu.',
            'Refurbished Lenovo ThinkSystem tower servers (grade A), current models also new: no rack needed, up to 2 sockets, up to 4 TB RAM. With warranty. Softano.eu.',
            'Διακομιστές tower Lenovo ThinkSystem refurbished (κατηγορία A), τα τρέχοντα και καινούρια: χωρίς ικρίωμα, έως 2 υποδοχές, έως 4 TB μνήμη. Softano.eu.')),
 SX: (d3('Lenovo System x Server refurbished | Softano.eu', 'Lenovo System x servers refurbished | Softano.eu',
         'Διακομιστές Lenovo System x refurbished | Softano.eu'), SX_TEXT),
 SXR: (d3('Lenovo System x Rack-Server refurbished | Softano.eu', 'Lenovo System x rack servers refurbished | Softano.eu',
          'Διακομιστές rack Lenovo System x refurbished'), SX_TEXT)}


def neu(c):
    t, x = SEO[c['id']]
    o = {'seoTitleTranslated': t, 'seoTitle': t['en'], 'seoDescriptionTranslated': x, 'seoDescription': x['en']}
    if c['id'] in FAKT:
        d = dict(c['descriptionTranslated'])
        for s in ('de', 'en', 'el'):
            for a, b in FAKT[c['id']][s] + NEU[s]:
                assert d[s].count(a) == 1, (c['id'], s, a, d[s].count(a)); d[s] = d[s].replace(a, b)
        o.update({'descriptionTranslated': d, 'description': d['en']})
    return o


if __name__ == '__main__':
    alt = {c['id']: c for c in json.load(open(SICH))}
    for i in SEO:
        o = neu(alt[i])
        print(i, alt[i]['name'], 'Titel', [len(o['seoTitleTranslated'][s]) for s in ('de', 'en', 'el')],
              'Text', [len(o['seoDescriptionTranslated'][s]) for s in ('de', 'en', 'el')])
        if 'schreiben' in sys.argv:
            print('  ->', A._ruf('PUT', '/categories/%d' % i, o))
        if 'pruefen' in sys.argv:
            f = A._ruf('GET', '/categories/%d' % i)
            ok = all(f['descriptionTranslated'][s] == o.get('descriptionTranslated', alt[i]['descriptionTranslated'])[s]
                     and f['seoTitleTranslated'][s] == o['seoTitleTranslated'][s]
                     and f['seoDescriptionTranslated'][s] == o['seoDescriptionTranslated'][s] for s in ('de', 'en', 'el'))
            print('  frisch gleich:', ok, '| Name unveraendert:', f['nameTranslated'] == alt[i]['nameTranslated'])
