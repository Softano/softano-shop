# -*- coding: utf-8 -*-
SPEC = {
 'sku': '51206', 'vorlage': '51203', 'modellname': 'ML350 Gen11',
 'augenbraue': {s: 'HPE ProLiant · Tower' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '2'), ('Kerne', 'bis 64 je CPU'), ('Speicher', 'bis 4 TB (RDIMM)'),
         ('Laufwerke', 'bis 24x 2,5"'), ('Bauform', 'Tower'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '2'), ('Cores', 'up to 64 per CPU'), ('Memory', 'up to 4 TB (RDIMM)'),
         ('Drives', 'up to 24x 2.5"'), ('Form factor', 'Tower'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '2'),
         ('Πυρήνες', 'έως 64 ανά CPU'),
         ('Μνήμη', 'έως 4 TB (RDIMM)'),
         ('Δίσκοι', 'έως 24x 2,5"'),
         ('Μορφή', 'Tower'),
         ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [['Gen11'],
         [None, '4th and 5th Generation Intel Xeon Scalable Processor Family, bis 64 Kerne je Prozessor',
          '32', 'DDR5 RDIMM, bis 5600 MT/s, ECC', '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID und HBA', 'Intel VROC, HPE Smart Array E208e-p SR Gen10 (extern), HPE MR216i-o Gen11, '
           'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
           'HPE SR932i-p Gen11'),
          ('Bootmodul', 'NS204i-u, 2x NVMe M.2 SSD mit 480 GB')],
         ['bis 10 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0',
          'NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA A16 64GB, NVIDIA RTX A1000 8GB',
          'Träger OCP 3.0, bis zwei Karten<br>eigener Anschluss für iLO'],
         [('Netzteile', '500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, '
           '1.800–2.200 W Titanium')]],
  'en': [['Gen11'],
         [None, '4th and 5th Generation Intel Xeon Scalable Processor Family, up to 64 cores per processor',
          '32', 'DDR5 RDIMM, up to 5600 MT/s, ECC', '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID and HBA', 'Intel VROC, HPE Smart Array E208e-p SR Gen10 (external), HPE MR216i-o Gen11, '
           'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
           'HPE SR932i-p Gen11'),
          ('Boot module', 'NS204i-u, 2x NVMe M.2 SSD with 480 GB')],
         ['up to 10 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
          'NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA A16 64GB, NVIDIA RTX A1000 8GB',
          'carrier OCP 3.0, up to two cards<br>dedicated port for iLO'],
         [('Power supplies', '500 W Platinum, 800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, '
           '1,800–2,200 W Titanium')]],
  'el': [['Gen11'],
         [None, '4th and 5th Generation Intel Xeon Scalable Processor Family, έως 64 '
          'πυρήνες ανά επεξεργαστή',
          '32', 'DDR5 RDIMM, έως 5600 MT/s, ECC', '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID και HBA', 'Intel VROC, HPE Smart Array E208e-p SR Gen10 (εξωτερικό), '
           'HPE MR216i-o Gen11, HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, '
           'HPE MR416i-p Gen11, HPE SR932i-p Gen11'),
          ('Μονάδα εκκίνησης', 'NS204i-u, 2x NVMe M.2 SSD με 480 GB')],
         ['έως 10 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0',
          'NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA A16 64GB, NVIDIA RTX A1000 8GB',
          'φορέας OCP 3.0, έως δύο κάρτες<br>ξεχωριστή θύρα για iLO'],
         [('Τροφοδοτικά', '500 W Platinum, 800 W Platinum, 1.000 W Titanium, '
           '1.600 W Platinum, 1.800–2.200 W Titanium')]]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 24, '2.5', '24× 2,5"  ·  SAS/SATA/NVMe', None),
         ('VORDERSEITE · VARIANTE 2', 12, '3.5', '12× 3,5"  ·  SAS/SATA', None),
         ('VORDERSEITE · VARIANTE 3', 8, '2.5', '8× 2,5"  ·  NVMe', None)],
  'en': [('FRONT · VARIANT 1', 24, '2.5', '24× 2.5"  ·  SAS/SATA/NVMe', None),
         ('FRONT · VARIANT 2', 12, '3.5', '12× 3.5"  ·  SAS/SATA', None),
         ('FRONT · VARIANT 3', 8, '2.5', '8× 2.5"  ·  NVMe', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 24, '2.5',
          '24× 2,5"  ·  SAS/SATA/NVMe', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 12, '3.5',
          '12× 3,5"  ·  SAS/SATA', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3', 8, '2.5',
          '8× 2,5"  ·  NVMe', None)]},
 'ueberblick_alt': {
  'de': 'Der HPE ProLiant ML350 Gen10 ist ein Server im Format Tower aus der Generation Gen10. '
        'Er nimmt zwei Prozessoren auf und bietet 24 Speicherbänke für bis zu 3 TB.',
  'en': 'The HPE ProLiant ML350 Gen10 is a Tower server from the Gen10 generation. It takes two '
        'processors and offers 24 memory slots for up to 3 TB.',
  'el': 'Ο HPE ProLiant ML350 Gen10 είναι διακομιστής σε μορφή Tower '
        'της γενιάς Gen10. Δέχεται δύο επεξεργαστές και '
        'διαθέτει 24 υποδοχές μνήμης για έως 3 TB.'},
 'ueberblick': {
  'de': 'Der HPE ProLiant ML350 Gen11 ist ein Server im Format Tower aus der Generation Gen11. '
        'Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 4 TB mit '
        'RDIMM-Bausteinen und bis zu 8 TB mit 3DS-RDIMM.',
  'en': 'The HPE ProLiant ML350 Gen11 is a Tower server from the Gen11 generation. It takes two '
        'processors and offers 32 memory slots for up to 4 TB with RDIMM modules and up to 8 TB '
        'with 3DS RDIMM.',
  'el': 'Ο HPE ProLiant ML350 Gen11 είναι διακομιστής σε μορφή Tower '
        'της γενιάς Gen11. Δέχεται δύο επεξεργαστές και '
        'διαθέτει 32 υποδοχές μνήμης για έως 4 TB με '
        'μονάδες RDIMM και έως 8 TB με 3DS RDIMM.'},
 'merkmale': {
  338995087: 'Gen11',
  338995089: 'ML350 Gen11',
  338995095: '4th and 5th Generation Intel Xeon Scalable Processor Family',
  338995096: '4 TB',
  338995097: '32'},
 'seo_titel': {
  'de': 'HPE ProLiant ML350 Gen11 \u2013 Tower-Server | Softano.eu',
  'en': 'HPE ProLiant ML350 Gen11 \u2013 Tower Server | Softano.eu',
  'el': 'HPE ProLiant ML350 Gen11 \u2013 \u0394\u03b9\u03b1\u03ba\u03bf\u03bc\u03b9\u03c3\u03c4\u03ae\u03c2 tower | Softano.eu'},
 'seo_text': {
  'de': 'Tower-Server, refurbished, Zustandsklasse A, 2 Sockel, bis 4 TB Arbeitsspeicher, '
        'bis 24\u00d7 2,5". Bis 5 Jahre Garantie \u2013 Angebot anfragen.',
  'en': 'Tower Server, refurbished, condition class A, 2 sockets, up to 4 TB memory, '
        'up to 24\u00d7 2.5". Up to 5 years warranty \u2013 request a quotation.',
  'el': '\u0394\u03b9\u03b1\u03ba\u03bf\u03bc\u03b9\u03c3\u03c4\u03ae\u03c2 tower, refurbished, '
        '\u03ba\u03b1\u03c4\u03b7\u03b3\u03bf\u03c1\u03af\u03b1 \u03ba\u03b1\u03c4\u03ac\u03c3\u03c4\u03b1\u03c3\u03b7\u03c2 A, '
        '2 \u03c5\u03c0\u03bf\u03b4\u03bf\u03c7\u03ad\u03c2, \u03ad\u03c9\u03c2 4 TB \u03bc\u03bd\u03ae\u03bc\u03b7, '
        '\u03ad\u03c9\u03c2 24\u00d7 2,5". \u0395\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03ad\u03c9\u03c2 5 \u03ad\u03c4\u03b7 '
        '\u2013 \u03b6\u03b7\u03c4\u03ae\u03c3\u03c4\u03b5 \u03c0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ac.'},
 'verboten': ['ML350 Gen10', 'DDR4', 'bis 28 je CPU', 'up to 28 per CPU',
              'Quadro', '64,8 cm', '64.8 cm', 'PCIe 3.0'],
}
