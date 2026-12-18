# -*- coding: utf-8 -*-
"""Die drei fehlenden Markenseiten: Dell, HPE, Lenovo.

Vorgabe Stergios 13.12.2026: "Alle Markenseiten im Shop egal welche Kategorie
muessen eigene Texte bekommen." Fujitsu hat seinen seit dem 13.12.; diese drei
waren die letzten leeren.

Alle Zahlen aus modellfelder.json und dem Bestand im Shop gerechnet, nicht
geschaetzt. kategorietexte_pruefen.py rechnet sie nach.
"""
import sys
sys.path.insert(0, '/home/claude/hw')
from kategorietexte_fujitsu import RAHMEN, F, SCHLUSS

IDS = {'dell': 210429787, 'hpe': 210429788, 'lenovo': 210433551}

KOPF = {
 # ---- Dell: 63 Artikel, PowerEdge 12G-17G + PowerVault ----
 'dell': {
  'de': (F % 'Dell' + ' baut Server und Speichersysteme für den professionellen Dauerbetrieb. '
         'Wir führen zwei Reihen. ' + F % 'PowerEdge' + ' umfasst Rack-Server in 1, 2 und 3 '
         'Höheneinheiten sowie Tower-Server der Generationen 12G bis 17G — mit einer bis vier '
         'Prozessorfassungen, Intel-Xeon- und AMD-EPYC-Prozessoren und bis zu 8 TB '
         'Arbeitsspeicher. ' + F % 'PowerVault' + ' ergänzt sie um Disk-Arrays mit Controllern '
         'und um Erweiterungsgehäuse für den Speicherausbau.'),
  'en': (F % 'Dell' + ' builds servers and storage systems for continuous professional operation. '
         'We stock two lines. ' + F % 'PowerEdge' + ' covers 1U, 2U and 3U rack servers as well as '
         'tower servers of the 12G to 17G generations — with one to four processor sockets, Intel '
         'Xeon and AMD EPYC processors and up to 8 TB of memory. ' + F % 'PowerVault' + ' adds '
         'disk arrays with controllers and expansion enclosures for storage growth.'),
  'el': ('Η ' + F % 'Dell' + ' κατασκευάζει διακομιστές και συστήματα αποθήκευσης για '
         'επαγγελματική συνεχή λειτουργία. Διαθέτουμε δύο σειρές. Η ' + F % 'PowerEdge' + ' '
         'περιλαμβάνει διακομιστές rack 1U, 2U και 3U καθώς και tower, των γενιών 12G έως 17G — '
         'με μία έως τέσσερις υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon και AMD EPYC και έως '
         '8 TB μνήμης. Η ' + F % 'PowerVault' + ' τις συμπληρώνει με συστοιχίες δίσκων με '
         'ελεγκτές και με μονάδες επέκτασης αποθηκευτικού χώρου.')},
 # ---- HPE: 33 Artikel, ProLiant Gen8-Gen11 + MSA + Disk Enclosures ----
 'hpe': {
  'de': (F % 'HPE' + ' baut Server und Speichersysteme für den professionellen Dauerbetrieb. '
         'Wir führen drei Reihen. ' + F % 'ProLiant' + ' umfasst Rack-Server in 1, 2 und 4 '
         'Höheneinheiten sowie Tower-Server der Generationen Gen8 bis Gen11 — mit einer bis vier '
         'Prozessorfassungen, Intel-Xeon- und AMD-EPYC-Prozessoren und bis zu 6 TB '
         'Arbeitsspeicher, bis hinunter zum MicroServer für kleine Büros. ' + F % 'MSA' + ' sind '
         'Disk-Arrays mit Controllern, die ' + F % 'Disk Enclosures' + ' D3600, D3700 und D6020 '
         'erweitern vorhandene Systeme um weitere Laufwerke.'),
  'en': (F % 'HPE' + ' builds servers and storage systems for continuous professional operation. '
         'We stock three lines. ' + F % 'ProLiant' + ' covers 1U, 2U and 4U rack servers as well as '
         'tower servers of the Gen8 to Gen11 generations — with one to four processor sockets, '
         'Intel Xeon and AMD EPYC processors and up to 6 TB of memory, down to the MicroServer for '
         'small offices. ' + F % 'MSA' + ' are disk arrays with controllers; the '
         + F % 'Disk Enclosures' + ' D3600, D3700 and D6020 extend existing systems with further '
         'drives.'),
  'el': ('Η ' + F % 'HPE' + ' κατασκευάζει διακομιστές και συστήματα αποθήκευσης για '
         'επαγγελματική συνεχή λειτουργία. Διαθέτουμε τρεις σειρές. Η ' + F % 'ProLiant' + ' '
         'περιλαμβάνει διακομιστές rack 1U, 2U και 4U καθώς και tower, των γενιών Gen8 έως Gen11 '
         '— με μία έως τέσσερις υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon και AMD EPYC και '
         'έως 6 TB μνήμης, μέχρι και τον MicroServer για μικρά γραφεία. Οι ' + F % 'MSA' + ' '
         'είναι συστοιχίες δίσκων με ελεγκτές· τα ' + F % 'Disk Enclosures' + ' D3600, D3700 και '
         'D6020 επεκτείνουν υπάρχοντα συστήματα με επιπλέον δίσκους.')},
 # ---- Lenovo: 10 Artikel, ThinkSystem + System x ----
 'lenovo': {
  'de': (F % 'Lenovo' + ' baut Server für den professionellen Dauerbetrieb. Wir führen zwei '
         'Reihen. ' + F % 'ThinkSystem' + ' ist die aktuelle Linie mit Rack-Servern in 1, 2 und 4 '
         'Höheneinheiten und einem Tower-Server. ' + F % 'System x' + ' ist die ältere Linie aus '
         'den Jahren vor 2017, die Lenovo von IBM übernommen hat. Zusammen reichen sie von zwei '
         'bis acht Prozessorfassungen, mit Intel-Xeon- und AMD-EPYC-Prozessoren und bis zu 24 TB '
         'Arbeitsspeicher.'),
  'en': (F % 'Lenovo' + ' builds servers for continuous professional operation. We stock two '
         'lines. ' + F % 'ThinkSystem' + ' is the current line with 1U, 2U and 4U rack servers and '
         'one tower server. ' + F % 'System x' + ' is the older line from the years before 2017, '
         'which Lenovo took over from IBM. Together they range from two to eight processor '
         'sockets, with Intel Xeon and AMD EPYC processors and up to 24 TB of memory.'),
  'el': ('Η ' + F % 'Lenovo' + ' κατασκευάζει διακομιστές για επαγγελματική συνεχή λειτουργία. '
         'Διαθέτουμε δύο σειρές. Η ' + F % 'ThinkSystem' + ' είναι η τρέχουσα γραμμή με '
         'διακομιστές rack 1U, 2U και 4U και έναν διακομιστή tower. Η ' + F % 'System x' + ' '
         'είναι η παλαιότερη γραμμή από τα χρόνια πριν το 2017, την οποία η Lenovo παρέλαβε από '
         'την IBM. Μαζί καλύπτουν από δύο έως οκτώ υποδοχές επεξεργαστή, με επεξεργαστές Intel '
         'Xeon και AMD EPYC και έως 24 TB μνήμης.')},
}

def texte(schluessel):
    return {s: RAHMEN % (KOPF[schluessel][s], SCHLUSS[s]) for s in ('de', 'en', 'el')}
