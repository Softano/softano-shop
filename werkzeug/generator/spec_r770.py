# -*- coding: utf-8 -*-
# Quellen: Dell PowerEdge R770 Spec Sheet (delltechnologies.com, Maerz 2025, Rev. A02),
#          Dell Support "PowerEdge 17th Generation Servers"
SPEC = {
 'sku': '50134', 'vorlage': '50129', 'modellname': 'R770',
 'augenbraue': {'de': 'Dell PowerEdge · 2U Rack',
                'en': 'Dell PowerEdge · 2U Rack',
                'el': 'Dell PowerEdge · 2U Rack'},
 'kacheln': {
   'de': [('Sockel','2'),('Kerne','bis 144 je CPU'),('Speicher','bis 8 TB (RDIMM)'),
          ('Laufwerke','bis 24x 2,5"'),('Bauform','2U Rack'),('Garantie','bis 5 Jahre')],
   'en': [('Sockets','2'),('Cores','up to 144 per CPU'),('Memory','up to 8 TB (RDIMM)'),
          ('Drives','up to 24x 2.5"'),('Form factor','2U Rack'),('Warranty','up to 5 years')],
   'el': [('Υποδοχές','2'),('Πυρήνες','έως 144 ανά CPU'),('Μνήμη','έως 8 TB (RDIMM)'),
          ('Δίσκοι','έως 24x 2,5"'),('Μορφή','2U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen': {
   'de': [['17G'],
          [('Prozessorsockel','2'),
           ('Prozessoren','Intel Xeon 6, bis 144 E-Kerne oder 86 P-Kerne je Prozessor'),
           ('Speicherbänke','32'),
           ('Speichertyp','DDR5 RDIMM, bis 6400 MT/s, ECC'),
           ('Speicher maximal','8 TB (RDIMM)'),
           ('EDSFF E3.S','bis 40 Laufwerke, PCIe 5.0 NVMe')],
          ['PERC H365i, PERC H965i','BOSS-N1 (DC-MHS), 2x NVMe M.2 SSD'],
          ['PCIe 5.0, bis 8 Steckplätze mit x8 und x16',
           'bis 6 Karten mit 75 W, alternativ 2 Karten mit 450 W',
           'OCP NIC 3.0, 2 Steckplätze vorn oder hinten<br>eigener Anschluss für iDRAC'],
          ['800 W Platinum, 1.100 W Platinum, 800 W Titanium, 1.100 W Titanium, '
           '1.500 W Titanium, 3.200 W Titanium, 1.400 W -48 VDC<br>hot-plug, redundant',
           '80,2 cm; 80,2 cm mit Blende']],
   'en': [['17G'],
          [('Processor sockets','2'),
           ('Processors','Intel Xeon 6, up to 144 E-cores or 86 P-cores per processor'),
           ('Memory slots','32'),
           ('Memory type','DDR5 RDIMM, up to 6400 MT/s, ECC'),
           ('Maximum memory','8 TB (RDIMM)'),
           ('EDSFF E3.S','up to 40 drives, PCIe 5.0 NVMe')],
          ['PERC H365i, PERC H965i','BOSS-N1 (DC-MHS), 2x NVMe M.2 SSD'],
          ['PCIe 5.0, up to 8 slots with x8 and x16',
           'up to 6 cards with 75 W, alternatively 2 cards with 450 W',
           'OCP NIC 3.0, 2 slots at the front or rear<br>dedicated iDRAC port'],
          ['800 W Platinum, 1,100 W Platinum, 800 W Titanium, 1,100 W Titanium, '
           '1,500 W Titanium, 3,200 W Titanium, 1,400 W -48 VDC<br>hot-plug, redundant',
           '80.2 cm; 80.2 cm with bezel']],
   'el': [['17G'],
          [('Υποδοχές επεξεργαστή','2'),
           ('Επεξεργαστές','Intel Xeon 6, έως 144 E-πυρήνες ή 86 P-πυρήνες ανά επεξεργαστή'),
           ('Υποδοχές μνήμης','32'),
           ('Τύπος μνήμης','DDR5 RDIMM, έως 6400 MT/s, ECC'),
           ('Μέγιστη μνήμη','8 TB (RDIMM)'),
           ('EDSFF E3.S','έως 40 δίσκοι, PCIe 5.0 NVMe')],
          ['PERC H365i, PERC H965i','BOSS-N1 (DC-MHS), 2x NVMe M.2 SSD'],
          ['PCIe 5.0, έως 8 θέσεις με x8 και x16',
           'έως 6 κάρτες με 75 W, εναλλακτικά 2 κάρτες με 450 W',
           'OCP NIC 3.0, 2 θέσεις εμπρός ή πίσω<br>ξεχωριστή θύρα για iDRAC'],
          ['800 W Platinum, 1.100 W Platinum, 800 W Titanium, 1.100 W Titanium, '
           '1.500 W Titanium, 3.200 W Titanium, 1.400 W -48 VDC<br>hot-plug, redundant',
           '80,2 cm; 80,2 cm με πρόσοψη']]},
 'zeichnung': {
   'de': [('VORDERSEITE · VARIANTE 1',24,'2.5','24× 2,5"  ·  SATA',None),
          ('VORDERSEITE · VARIANTE 2',16,'2.5','16× 2,5"  ·  SATA',None),
          ('VORDERSEITE · ZUSÄTZLICH',8,'2.5','8× 2,5"  ·  NVMe  ·  zusätzlich zu 16× 2,5" SATA',None),
          ('VORDERSEITE · VARIANTE 3',8,'2.5','8× 2,5"  ·  SATA/NVMe',None)],
   'en': [('FRONT · VARIANT 1',24,'2.5','24× 2.5"  ·  SATA',None),
          ('FRONT · VARIANT 2',16,'2.5','16× 2.5"  ·  SATA',None),
          ('FRONT · ADDITIONAL',8,'2.5','8× 2.5"  ·  NVMe  ·  in addition to 16× 2.5" SATA',None),
          ('FRONT · VARIANT 3',8,'2.5','8× 2.5"  ·  SATA/NVMe',None)],
   'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',24,'2.5','24× 2,5"  ·  SATA',None),
          ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',16,'2.5','16× 2,5"  ·  SATA',None),
          ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',8,'2.5','8× 2,5"  ·  NVMe  ·  επιπλέον σε 16× 2,5" SATA',None),
          ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3',8,'2.5','8× 2,5"  ·  SATA/NVMe',None)]},
 'ueberblick_alt': {
   'de': 'Der Dell PowerEdge R760 ist ein Server im Format 2U Rack aus der Generation 16G.',
   'en': 'The Dell PowerEdge R760 is a 2U Rack server from the 16G generation.',
   'el': 'Ο Dell PowerEdge R760 είναι διακομιστής σε μορφή 2U Rack της γενιάς 16G.'},
 'ueberblick': {
   'de': 'Der Dell PowerEdge R770 ist ein Server im Format 2U Rack aus der Generation 17G.',
   'en': 'The Dell PowerEdge R770 is a 2U Rack server from the 17G generation.',
   'el': 'Ο Dell PowerEdge R770 είναι διακομιστής σε μορφή 2U Rack της γενιάς 17G.'},
 'ersetzen': {
   'de': [('Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 4 TB mit '
           'RDIMM-Bausteinen und bis zu 8 TB mit 3DS-RDIMM.',
           'Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 8 TB mit '
           'RDIMM-Bausteinen.')],
   'en': [('It takes two processors and offers 32 memory slots for up to 4 TB with RDIMM '
           'modules and up to 8 TB with 3DS RDIMM.',
           'It takes two processors and offers 32 memory slots for up to 8 TB with RDIMM '
           'modules.')],
   'el': [('Δέχεται δύο επεξεργαστές και διαθέτει 32 υποδοχές μνήμης για έως 4 TB με μονάδες '
           'RDIMM και έως 8 TB με 3DS RDIMM.',
           'Δέχεται δύο επεξεργαστές και διαθέτει 32 υποδοχές μνήμης για έως 8 TB με μονάδες '
           'RDIMM.')]},
 'verboten': ['R760','16G','bis 24x 2,5" SAS','5600 MT/s','HBA355e','75,8 cm','75.8 cm',
              '4. und 5. Gen','4th and 5th','bis 64 je CPU','up to 64 per CPU','4 TB (RDIMM)',
              '3DS RDIMM','3DS-RDIMM','HBA355i','700 W Titanium','4 TB mit RDIMM','4 TB with RDIMM','4 TB με μονάδες'],
}
