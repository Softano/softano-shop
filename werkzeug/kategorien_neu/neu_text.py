import json, re, sys
sys.path.insert(0, '/home/claude/hw'); import anlegen as A
alle = json.load(open('/home/claude/hw/gen11/SICHERUNG_kategorien_vor_neu_text.json')); byid = {c['id']: c for c in alle}
d3 = lambda de, en, el: {'de': de, 'en': en, 'el': el}
# Satz in den Beschreibungen (HPE, ProLiant, Rack, Tower)
ERS = {'de': [('Alle Geräte sind refurbished in ', 'Refurbished Geräte liefern wir in '),
              ('Garantie bis zu 5 Jahre.', 'Garantie bis zu 5 Jahre. Modelle mit dem Hinweis „Neu / Refurbished“ gibt es auf Wunsch auch fabrikneu, mit Herstellergarantie.')],
       'en': [('All units are refurbished in ', 'Refurbished units come in '),
              ('warranty up to 5 years.', 'warranty up to 5 years. Models marked “New / Refurbished” are also available factory-new, with the manufacturer’s warranty.')],
       'el': [('Όλα τα μηχανήματα είναι refurbished, ', 'Τα refurbished μηχανήματα παραδίδονται σε '),
              ('εγγύηση έως 5 έτη.', 'εγγύηση έως 5 έτη. Τα μοντέλα με την ένδειξη «Καινούριο / Refurbished» διατίθενται κατόπιν επιθυμίας και καινούρια, με εγγύηση κατασκευαστή.')]}
# Server-Hardware: Satz anhaengen
SH = {'de': ('in Zustandsklasse A oder besser.', 'in Zustandsklasse A oder besser. Ausgewählte aktuelle Modelle liefern wir auf Wunsch auch fabrikneu, mit Herstellergarantie.'),
      'en': ('in condition grade A or better.', 'in condition grade A or better. Selected current models are also available factory-new, with the manufacturer’s warranty.'),
      'el': ('σε κατηγορία κατάστασης A ή καλύτερη.', 'σε κατηγορία κατάστασης A ή καλύτερη. Επιλεγμένα σύγχρονα μοντέλα διατίθενται κατόπιν επιθυμίας και καινούρια, με εγγύηση κατασκευαστή.')}
SEO = {
 193565024: (None, d3('Server und Speichersysteme von Dell, HPE, Lenovo und Fujitsu – refurbished in Klasse A, ausgewählte Modelle auch neu. B2B bei Softano.eu.',
                      'Servers and storage systems from Dell, HPE, Lenovo and Fujitsu – refurbished in grade A, selected models also new. B2B at Softano.eu.',
                      'Servers και συστήματα αποθήκευσης Dell, HPE, Lenovo και Fujitsu – refurbished κατηγορίας A, επιλεγμένα μοντέλα και καινούρια. Softano.eu.')),
 210429788: (d3('HPE Server und Speichersysteme | Softano.eu', 'HPE servers and storage systems | Softano.eu', 'Διακομιστές και αποθήκευση HPE | Softano.eu'),
             d3('HPE ProLiant, MSA und Disk Enclosures refurbished in Klasse A, ProLiant Gen11 auch neu. Konfiguration nach Wunsch, Angebot binnen eines Werktages.',
                'HPE ProLiant, MSA and Disk Enclosures refurbished in grade A, ProLiant Gen11 also new. Configured to your needs, quote within one business day.',
                'HPE ProLiant, MSA και Disk Enclosures refurbished κατηγορίας A, οι ProLiant Gen11 και καινούριοι. Διαμόρφωση κατά βούληση, προσφορά σε μία εργάσιμη.')),
 210433544: (d3('HPE ProLiant Server neu & refurbished | Softano.eu', 'HPE ProLiant servers new & refurbished | Softano.eu', 'Διακομιστές HPE ProLiant καινούριοι & refurbished'),
             d3('HPE ProLiant Server refurbished (Klasse A), Gen11 auch neu: DL, ML und MicroServer, Gen8 bis Gen11, bis 8 TB RAM. Mit Garantie. Softano.eu.',
                'Refurbished HPE ProLiant servers (grade A), Gen11 also new: DL, ML and MicroServer, Gen8 to Gen11, up to 8 TB RAM. With warranty. Softano.eu.',
                'Διακομιστές HPE ProLiant refurbished (κατηγορία A), οι Gen11 και καινούριοι: DL, ML και MicroServer, Gen8 έως Gen11, έως 8 TB μνήμη. Softano.eu.')),
 210429785: (d3('HPE ProLiant Rack-Server neu & refurbished | Softano.eu', 'HPE ProLiant rack servers new & refurbished | Softano.eu', 'Διακομιστές rack HPE ProLiant καινούριοι & refurbished'),
             d3('HPE ProLiant DL Rack-Server refurbished (Klasse A), Gen11 auch neu: Gen8 bis Gen11, 1U bis 4U, bis 8 TB RAM. Mit Garantie. B2B bei Softano.eu.',
                'Refurbished HPE ProLiant DL rack servers (grade A), Gen11 also new: Gen8 to Gen11, 1U to 4U, up to 8 TB RAM. With warranty. B2B at Softano.eu.',
                'Διακομιστές rack HPE ProLiant DL refurbished (κατηγορία A), οι Gen11 και καινούριοι: Gen8 έως Gen11, 1U έως 4U, έως 8 TB μνήμη. Softano.eu.')),
 210429786: (d3('HPE ProLiant Tower-Server neu & refurbished | Softano.eu', 'HPE ProLiant tower servers new & refurbished | Softano.eu', 'Διακομιστές tower HPE ProLiant καινούριοι & refurbished'),
             d3('HPE ProLiant ML Tower-Server und MicroServer refurbished (Klasse A), Gen11 auch neu: Gen8 bis Gen11, ohne Rack nutzbar. Mit Garantie. Softano.eu.',
                'Refurbished HPE ProLiant ML tower servers and MicroServer (grade A), Gen11 also new: Gen8 to Gen11, no rack needed. With warranty. Softano.eu.',
                'Διακομιστές tower HPE ProLiant ML και MicroServer refurbished (κατηγορία A), οι Gen11 και καινούριοι: Gen8 έως Gen11, χωρίς ικρίωμα. Softano.eu.'))}

def neu(cid):
    c = byid[cid]; d = dict(c.get('descriptionTranslated') or {})
    for s in d:
        if cid == 193565024:
            a, b = SH[s]; assert d[s].count(a) == 1, (cid, s, a); d[s] = d[s].replace(a, b)
        else:
            for a, b in ERS[s]:
                assert d[s].count(a) == 1, (cid, s, a, d[s].count(a)); d[s] = d[s].replace(a, b)
    out = {'descriptionTranslated': d, 'description': d['en']}
    t, x = SEO[cid]
    if t: out['seoTitleTranslated'] = t; out['seoTitle'] = t['en']
    out['seoDescriptionTranslated'] = x; out['seoDescription'] = x['en']
    return out

if __name__ == '__main__':
    for cid in SEO:
        o = neu(cid)
        for s in ('de', 'en', 'el'):
            print(cid, s, 'Titel', len(o.get('seoTitleTranslated', {}).get(s, '')), '| Text', len(o['seoDescriptionTranslated'][s]))
        if len(sys.argv) > 1 and sys.argv[1] == 'schreiben':
            print('  ->', A._ruf('PUT', '/categories/%s' % cid, o))
