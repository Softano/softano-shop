# -*- coding: utf-8 -*-
"""Die vier Fujitsu-Kategorietexte. Alle Zahlen aus modellfelder.json belegt."""
RAHMEN = ('<div style="max-width:760px;margin:18px 0 6px;padding:4px 0 4px 16px;'
          'border-left:3px solid #23b8a6;font-family:Roboto,Arial,sans-serif;font-size:15px;'
          'line-height:1.65;color:#243734;text-align:justify;">\n'
          '\t<p style="margin:0 0 10px;">%s\n\t</p>\n\t<p style="margin:0;">%s\n\t</p>\n</div>')
F = '<strong style="color:#1e3a8a;">%s</strong>'
K = '<strong style="color:#23b8a6;">%s</strong>'

SCHLUSS = {
 'de': ('Alle Geräte sind refurbished in %s: technisch geprüft und gereinigt, mit Rechnung und '
        'Herstellerunterlagen, Garantie bis zu 5 Jahre. Versand aus unserem Lager in der '
        'Europäischen Union. Konfiguration nach Ihren Vorgaben — Lieferzeit und Preis auf Anfrage.'
        % (K % 'Zustandsklasse A')),
 'en': ('All units are refurbished in %s: technically tested and cleaned, supplied with invoice and '
        'manufacturer documentation, warranty up to 5 years. Shipped from our warehouse in the '
        'European Union. Configured to your requirements — lead time and price on request.'
        % (K % 'condition grade A')),
 'el': ('Όλα τα μηχανήματα είναι refurbished, %s: ελεγμένα τεχνικά και καθαρισμένα, με τιμολόγιο και '
        'τεκμηρίωση κατασκευαστή, εγγύηση έως 5 έτη. Αποστολή από την αποθήκη μας στην Ευρωπαϊκή '
        'Ένωση. Διαμόρφωση σύμφωνα με τις απαιτήσεις σας — χρόνος παράδοσης και τιμή κατόπιν '
        'αιτήματος.' % (K % 'κατηγορία κατάστασης A'))}

FP  = F % 'Fujitsu PRIMERGY'
FJ  = F % 'Fujitsu'

KOPF = {
 # ---- Markenseite Fujitsu (210429789) ----
 'marke': {
  'de': (FJ + ' baut Server für den professionellen Dauerbetrieb; die Serversparte firmiert heute als '
         'Fsas Technologies. Wir führen die Serverreihe PRIMERGY — Rack-Server der Reihe RX und '
         'Tower-Server der Reihe TX, in den Jahrgängen M2, M4 und M5. Mit einer bis vier '
         'Prozessorfassungen, Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300, E5-2600 v4 und '
         'Xeon Scalable der 1. und 2. Generation, und bis zu 6 TB Arbeitsspeicher.'),
  'en': (FJ + ' builds servers for continuous professional operation; the server division now trades as '
         'Fsas Technologies. We stock the PRIMERGY server line — RX series rack servers and TX series '
         'tower servers, in the M2, M4 and M5 generations. With one to four processor sockets, Intel '
         'Xeon processors of the E-2100 to E-2300 and E5-2600 v4 series and Xeon Scalable of the 1st '
         'and 2nd generation, and up to 6 TB of memory.'),
  'el': ('Η ' + FJ + ' κατασκευάζει διακομιστές για επαγγελματική συνεχή λειτουργία· ο τομέας '
         'διακομιστών δραστηριοποιείται σήμερα ως Fsas Technologies. Διαθέτουμε τη σειρά διακομιστών '
         'PRIMERGY — διακομιστές rack της σειράς RX και tower της σειράς TX, των γενιών M2, M4 και M5. '
         'Με μία έως τέσσερις υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon των σειρών E-2100 έως '
         'E-2300 και E5-2600 v4 και Xeon Scalable 1ης και 2ης γενιάς, και έως 6 TB μνήμης.')},
 # ---- Fujitsu PRIMERGY (210536001) ----
 'primergy': {
  'de': (FP + ' ist die Serverreihe von Fujitsu für den professionellen Dauerbetrieb. Unser Bestand '
         'umfasst Rack-Server in 1, 2 und 4 Höheneinheiten sowie Tower-Server der Jahrgänge M2, M4 '
         'und M5 — mit einer bis vier Prozessorfassungen, Intel-Xeon-Prozessoren der Reihen E-2100 '
         'bis E-2300, E5-2600 v4 und Xeon Scalable der 1. und 2. Generation, und bis zu 6 TB '
         'Arbeitsspeicher.'),
  'en': (FP + ' is Fujitsu’s server line for continuous professional operation. Our stock covers 1U, '
         '2U and 4U rack servers as well as tower servers of the M2, M4 and M5 generations — with one '
         'to four processor sockets, Intel Xeon processors of the E-2100 to E-2300 and E5-2600 v4 '
         'series and Xeon Scalable of the 1st and 2nd generation, and up to 6 TB of memory.'),
  'el': ('Η σειρά ' + FP + ' είναι η γραμμή διακομιστών της Fujitsu για επαγγελματική συνεχή '
         'λειτουργία. Το απόθεμά μας περιλαμβάνει διακομιστές rack 1U, 2U και 4U καθώς και tower, των '
         'γενιών M2, M4 και M5 — με μία έως τέσσερις υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon των '
         'σειρών E-2100 έως E-2300 και E5-2600 v4 και Xeon Scalable 1ης και 2ης γενιάς, και έως 6 TB '
         'μνήμης.')},
 # ---- Rack Servers (210536002) ----
 'rack': {
  'de': (FP + ' Rack-Server werden liegend in ein 19-Zoll-Gestell montiert und in Höheneinheiten '
         'gemessen. Wir führen sie in 1U, 2U und 4U, mit einer bis vier Prozessorfassungen, '
         'Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300, E5-2600 v4 und Xeon Scalable der 1. '
         'und 2. Generation, bis zu 6 TB Arbeitsspeicher und je nach Modell bis zu 32 '
         'Laufwerksschächten.'),
  'en': (FP + ' rack servers are mounted horizontally in a 19-inch rack and measured in rack units. We '
         'stock them in 1U, 2U and 4U, with one to four processor sockets, Intel Xeon processors of '
         'the E-2100 to E-2300 and E5-2600 v4 series and Xeon Scalable of the 1st and 2nd generation, '
         'up to 6 TB of memory and, depending on the model, up to 32 drive bays.'),
  'el': ('Οι διακομιστές rack ' + FP + ' τοποθετούνται οριζόντια σε ικρίωμα 19 ιντσών και μετρώνται σε '
         'μονάδες ύψους. Τους διαθέτουμε σε 1U, 2U και 4U, με μία έως τέσσερις υποδοχές επεξεργαστή, '
         'επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2300 και E5-2600 v4 και Xeon Scalable 1ης '
         'και 2ης γενιάς, έως 6 TB μνήμης και, ανάλογα με το μοντέλο, έως 32 θέσεις δίσκων.')},
 # ---- Tower Servers (210536003) ----
 'tower': {
  'de': (FP + ' Tower-Server stehen frei und brauchen kein 19-Zoll-Gestell — geeignet für Büro und '
         'Nebenraum ohne Serverschrank. Wir führen sie mit einer oder zwei Prozessorfassungen, '
         'Intel-Xeon-Prozessoren der Reihen E-2100 bis E-2300 und Xeon Scalable der 1. und 2. '
         'Generation, bis zu 1,5 TB Arbeitsspeicher und bis zu 32 Laufwerksschächten.'),
  'en': (FP + ' tower servers stand on their own and need no 19-inch rack — suitable for offices and '
         'side rooms without a server cabinet. We stock them with one or two processor sockets, Intel '
         'Xeon processors of the E-2100 to E-2300 series and Xeon Scalable of the 1st and 2nd '
         'generation, up to 1.5 TB of memory and up to 32 drive bays.'),
  'el': ('Οι διακομιστές tower ' + FP + ' στέκονται ελεύθερα και δεν χρειάζονται ικρίωμα 19 ιντσών — '
         'κατάλληλοι για γραφείο και βοηθητικό χώρο χωρίς ερμάριο διακομιστών. Τους διαθέτουμε με μία '
         'ή δύο υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon των σειρών E-2100 έως E-2300 και Xeon '
         'Scalable 1ης και 2ης γενιάς, έως 1,5 TB μνήμης και έως 32 θέσεις δίσκων.')},
}

IDS = {'marke': 210429789, 'primergy': 210536001, 'rack': 210536002, 'tower': 210536003}

def texte(schluessel):
    return {s: RAHMEN % (KOPF[schluessel][s], SCHLUSS[s]) for s in ('de','en','el')}
