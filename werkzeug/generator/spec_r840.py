# -*- coding: utf-8 -*-
# Quellen: Dell PowerEdge R840 Specsheet (de, i.dell.com) — Netzteile, PCIe, GPU, Schaechte,
#          Prozessor und Speicher; Gehaeusetiefe 812 mm aus der Abmessungstabelle (Zb)
SPEC = {
 'sku': '50136', 'vorlage': '50117', 'modellname': 'R840',
 'augenbraue': {'de': 'Dell PowerEdge · 2U Rack',
                'en': 'Dell PowerEdge · 2U Rack',
                'el': 'Dell PowerEdge · 2U Rack'},
 'kacheln': {
   'de': [('Sockel','4'),('Kerne','bis 28 je CPU'),('Speicher','bis 3 TB (RDIMM)'),
          ('Laufwerke','bis 24x 2,5"'),('Bauform','2U Rack'),('Garantie','bis 5 Jahre')],
   'en': [('Sockets','4'),('Cores','up to 28 per CPU'),('Memory','up to 3 TB (RDIMM)'),
          ('Drives','up to 24x 2.5"'),('Form factor','2U Rack'),('Warranty','up to 5 years')],
   'el': [('Υποδοχές','4'),('Πυρήνες','έως 28 ανά CPU'),('Μνήμη','έως 3 TB (RDIMM)'),
          ('Δίσκοι','έως 24x 2,5"'),('Μορφή','2U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen': {
   'de': [['14G'],
          ['4','Intel Xeon Scalable 2. Gen, bis 28 Kerne je Prozessor','48',
           'DDR4 RDIMM oder LRDIMM oder PMem, bis 2933 MT/s, ECC',
           '3 TB (RDIMM) · 6 TB (LRDIMM)','12 Bänke, bis 384 GB','24 Bänke'],
          ['PERC S140, PERC H330, PERC H730P, PERC H740P, HBA330 (HBA), '
           '12 Gbit/s SAS HBA (extern)',
           'BOSS, 2x M.2 SSD mit 240 GB oder 480 GB'],
          ['bis 6 Steckplätze PCIe 3.0, davon 4x x16 oder 2x x16 und 4x x8',
           'bis 2 Karten mit doppelter Breite, alternativ 2 FPGA-Karten in voller Höhe'
           '<br>nicht zusammen mit den hinteren Laufwerksschächten', None],
          ['750 W Titanium, 750 W Platinum, 1.100 W Platinum, 1.600 W Platinum, '
           '2.000 W Platinum, 2.400 W Platinum, 1.100 W Gold 48 VDC<br>hot-plug, redundant',
           '81,2 cm']],
   'en': [['14G'],
          ['4','Intel Xeon Scalable 2nd Gen, up to 28 cores per processor','48',
           'DDR4 RDIMM or LRDIMM or PMem, up to 2933 MT/s, ECC',
           '3 TB (RDIMM) · 6 TB (LRDIMM)','12 slots, up to 384 GB','24 slots'],
          ['PERC S140, PERC H330, PERC H730P, PERC H740P, HBA330 (HBA), '
           '12 Gbps SAS HBA (external)',
           'BOSS, 2x M.2 SSD with 240 GB or 480 GB'],
          ['up to 6 PCIe 3.0 slots, either 4x x16 or 2x x16 and 4x x8',
           'up to 2 double-width cards, alternatively 2 full-height FPGA cards'
           '<br>not together with the rear drive bays', None],
          ['750 W Titanium, 750 W Platinum, 1,100 W Platinum, 1,600 W Platinum, '
           '2,000 W Platinum, 2,400 W Platinum, 1,100 W Gold 48 VDC<br>hot-plug, redundant',
           '81.2 cm']],
   'el': [['14G'],
          ['4','Intel Xeon Scalable 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή','48',
           'DDR4 RDIMM ή LRDIMM ή PMem, έως 2933 MT/s, ECC',
           '3 TB (RDIMM) · 6 TB (LRDIMM)','12 υποδοχές, έως 384 GB','24 υποδοχές'],
          ['PERC S140, PERC H330, PERC H730P, PERC H740P, HBA330 (HBA), '
           '12 Gbit/s SAS HBA (εξωτερικός)',
           'BOSS, 2x M.2 SSD με 240 GB ή 480 GB'],
          ['έως 6 θέσεις PCIe 3.0, είτε 4x x16 είτε 2x x16 και 4x x8',
           'έως 2 κάρτες διπλού πλάτους, εναλλακτικά 2 κάρτες FPGA πλήρους ύψους'
           '<br>όχι μαζί με τις πίσω θέσεις δίσκων', None],
          ['750 W Titanium, 750 W Platinum, 1.100 W Platinum, 1.600 W Platinum, '
           '2.000 W Platinum, 2.400 W Platinum, 1.100 W Gold 48 VDC<br>hot-plug, redundant',
           '81,2 cm']]},
 'zeichnung': {
   'de': [('VORDERSEITE · VARIANTE 1',24,'2.5','24× 2,5"  ·  SAS/SATA oder NVMe  ·  bis 184,32 TB',None),
          ('VORDERSEITE · VARIANTE 2',8,'2.5','8× 2,5"  ·  SAS/SATA  ·  bis 61,44 TB',None),
          ('RÜCKSEITE · ZUSÄTZLICH',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  bis 15,36 TB',None)],
   'en': [('FRONT · VARIANT 1',24,'2.5','24× 2.5"  ·  SAS/SATA or NVMe  ·  up to 184.32 TB',None),
          ('FRONT · VARIANT 2',8,'2.5','8× 2.5"  ·  SAS/SATA  ·  up to 61.44 TB',None),
          ('REAR · ADDITIONAL',2,'2.5','2× 2.5"  ·  SAS/SATA  ·  up to 15.36 TB',None)],
   'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',24,'2.5','24× 2,5"  ·  SAS/SATA ή NVMe  ·  έως 184,32 TB',None),
          ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',8,'2.5','8× 2,5"  ·  SAS/SATA  ·  έως 61,44 TB',None),
          ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  έως 15,36 TB',None)]},
 'ueberblick_alt': {
   'de': 'Der Dell PowerEdge R740 ist ein Server im Format 2U Rack aus der Generation 14G.',
   'en': 'The Dell PowerEdge R740 is a 2U Rack server from the 14G generation.',
   'el': 'Ο Dell PowerEdge R740 είναι διακομιστής σε μορφή 2U Rack της γενιάς 14G.'},
 'ueberblick': {
   'de': 'Der Dell PowerEdge R840 ist ein Server im Format 2U Rack aus der Generation 14G.',
   'en': 'The Dell PowerEdge R840 is a 2U Rack server from the 14G generation.',
   'el': 'Ο Dell PowerEdge R840 είναι διακομιστής σε μορφή 2U Rack της γενιάς 14G.'},
 'ersetzen': {
   'de': [('Er nimmt zwei Prozessoren auf und bietet 24 Speicherbänke für bis zu 3 TB.',
           'Er nimmt vier Prozessoren auf und bietet 48 Speicherbänke für bis zu 3 TB mit RDIMM-Bausteinen und bis zu 6 TB mit LRDIMM.')],
   'en': [('It takes two processors and offers 24 memory slots for up to 3 TB.',
           'It takes four processors and offers 48 memory slots for up to 3 TB with RDIMM modules and up to 6 TB with LRDIMM.')],
   'el': [('Δέχεται δύο επεξεργαστές και διαθέτει 24 υποδοχές μνήμης για έως 3 TB.',
           'Δέχεται τέσσερις επεξεργαστές και διαθέτει 48 υποδοχές μνήμης για έως 3 TB με μονάδες RDIMM και έως 6 TB με LRDIMM.')],
 },
 'verboten': ['R740','bis 16x 2,5','up to 16x 2.5','1,5 TB (RDIMM)','1.5 TB (RDIMM)',
              '24 Bänke, bis 192','PERC H350','PERC H750','zwei Prozessoren','two processors','δύο επεξεργαστές','24 Speicherbänke','24 memory slots','24 υποδοχές μνήμης','73,8 cm','73.8 cm',
              'bis 3 Karten mit 300 W','up to 3 cards with 300 W','8 Steckplätze PCIe 3.0'],
}
