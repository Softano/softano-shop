# -*- coding: utf-8 -*-
# Quellen: HPE QuickSpecs DL580 Gen10 (DA-16053) und HPE Datenblatt.
# 48 DIMM-Baenke / 6 TB, bis 48 SFF (max. 20 NVMe), 16 Steckplaetze PCIe 3.0,
# bis 4 Netzteile 800 W oder 1.600 W, Masse 17,47 x 44,55 x 75,18 cm,
# bis 4 GPU-Karten, bis 28 Kerne je Prozessor.
E = '–'
SPEC = {
 'sku': '51117', 'vorlage': '51115', 'modellname': 'DL580 Gen10',
 'augenbraue': {s: 'HPE ProLiant · 4U Rack' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '4'), ('Kerne', 'bis 28 je CPU'), ('Speicher', 'bis 6 TB'),
         ('Laufwerke', 'bis 48x 2,5"'), ('Bauform', '4U Rack'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '4'), ('Cores', 'up to 28 per CPU'), ('Memory', 'up to 6 TB'),
         ('Drives', 'up to 48x 2.5"'), ('Form factor', '4U Rack'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '4'),
         ('Πυρήνες', 'έως 28 ανά CPU'),
         ('Μνήμη', 'έως 6 TB'),
         ('Δίσκοι', 'έως 48x 2,5"'),
         ('Μορφή', '4U Rack'),
         ('Εγγύηση', 'έως 5 έτη')]},
 # G0 System, G1 Prozessor und Speicher: beim DL580 Gen10 wie beim DL560 Gen10
 # (Gen10, 4 Sockel, 48 Baenke, 6 TB, 24 NVDIMM-Baenke, 12 TB persistenter Speicher)
 'zeilen': {
  'de': [[None],
         [None, None, None, None, None, None, None],
         ['HPE Smart Array S100i SR Gen10 (Software), HPE Smart Array E208i-p SR Gen10, '
          'HPE Smart Array E208e-p SR Gen10, HPE Smart Array P408i-p SR Gen10, '
          'HPE Smart Array P408e-p SR Gen10, HPE Smart Array P824i-p MR Gen10'],
         ['bis 16 Steckplätze PCIe 3.0',
          'bis 4 Karten<br>NVIDIA Tesla P40 24GB, NVIDIA Tesla V100 PCIe 16GB, '
          'NVIDIA Tesla P100 PCIe 16GB, NVIDIA Quadro P6000',
          '4x 1GbE oder 2x 10GbE oder 4x 10GbE oder 2x 25GbE oder 1x 100GbE<br>'
          'Träger FlexibleLOM<br>eigener Anschluss für iLO'],
         ['800 W oder 1.600 W Flex Slot, bis 4 Netzteile<br>1.600 W nur bei 200–240 V',
          '75,2 cm']],
  'en': [[None],
         [None, None, None, None, None, None, None],
         ['HPE Smart Array S100i SR Gen10 (software), HPE Smart Array E208i-p SR Gen10, '
          'HPE Smart Array E208e-p SR Gen10, HPE Smart Array P408i-p SR Gen10, '
          'HPE Smart Array P408e-p SR Gen10, HPE Smart Array P824i-p MR Gen10'],
         ['up to 16 slots PCIe 3.0',
          'up to 4 cards<br>NVIDIA Tesla P40 24GB, NVIDIA Tesla V100 PCIe 16GB, '
          'NVIDIA Tesla P100 PCIe 16GB, NVIDIA Quadro P6000',
          '4x 1GbE or 2x 10GbE or 4x 10GbE or 2x 25GbE or 1x 100GbE<br>'
          'carrier FlexibleLOM<br>dedicated port for iLO'],
         ['800 W or 1,600 W Flex Slot, up to 4 power supplies<br>1,600 W only at 200–240 V',
          '75.2 cm']],
  'el': [[None],
         [None, None, None, None, None, None, None],
         ['HPE Smart Array S100i SR Gen10 (λογισμικό), '
          'HPE Smart Array E208i-p SR Gen10, HPE Smart Array E208e-p SR Gen10, '
          'HPE Smart Array P408i-p SR Gen10, HPE Smart Array P408e-p SR Gen10, '
          'HPE Smart Array P824i-p MR Gen10'],
         ['έως 16 υποδοχές PCIe 3.0',
          'έως 4 κάρτες<br>NVIDIA Tesla P40 24GB, '
          'NVIDIA Tesla V100 PCIe 16GB, NVIDIA Tesla P100 PCIe 16GB, NVIDIA Quadro P6000',
          '4x 1GbE ή 2x 10GbE ή 4x 10GbE ή 2x 25GbE ή 1x 100GbE<br>'
          'φορέας FlexibleLOM<br>ξεχωριστή θύρα για iLO'],
         ['800 W ή 1.600 W Flex Slot, έως 4 τροφοδοτικά<br>'
          '1.600 W μόνο στα 200–240 V',
          '75,2 cm']]},
 'zeichnung': {
  'de': [('VORDERSEITE', 48, '2.5', '48× 2,5"  ·  SAS/SATA/SSD', None)],
  'en': [('FRONT', 48, '2.5', '48× 2.5"  ·  SAS/SATA/SSD', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ', 48, '2.5',
          '48× 2,5"  ·  SAS/SATA/SSD', None)]},
 'ueberblick_alt': {
  'de': 'Der HPE ProLiant DL560 Gen10 ist ein Server im Format 4U Rack aus der Generation Gen10. '
        'Er nimmt vier Prozessoren auf und bietet 48 Speicherbänke für bis zu 6 TB.',
  'en': 'The HPE ProLiant DL560 Gen10 is a 4U Rack server from the Gen10 generation. It takes '
        'four processors and offers 48 memory slots for up to 6 TB.',
  'el': 'Ο HPE ProLiant DL560 Gen10 είναι διακομιστής σε μορφή '
        '4U Rack της γενιάς Gen10. Δέχεται τέσσερις '
        'επεξεργαστές και διαθέτει 48 υποδοχές '
        'μνήμης για έως 6 TB.'},
 'ueberblick': {
  'de': 'Der HPE ProLiant DL580 Gen10 ist ein Server im Format 4U Rack aus der Generation Gen10. '
        'Er nimmt vier Prozessoren auf und bietet 48 Speicherbänke für bis zu 6 TB.',
  'en': 'The HPE ProLiant DL580 Gen10 is a 4U Rack server from the Gen10 generation. It takes '
        'four processors and offers 48 memory slots for up to 6 TB.',
  'el': 'Ο HPE ProLiant DL580 Gen10 είναι διακομιστής σε μορφή '
        '4U Rack της γενιάς Gen10. Δέχεται τέσσερις '
        'επεξεργαστές και διαθέτει 48 υποδοχές '
        'μνήμης για έως 6 TB.'},
 'merkmale': {
  338995089: 'DL580 Gen10',
  338995098: {'de': 'bis 48× 2,5"', 'en': 'up to 48× 2.5"',
              'el': 'έως 48× 2,5"'}},
 'seo_titel': {
  'de': 'HPE ProLiant DL580 Gen10 ' + E + ' 4U Rack-Server | Softano.eu',
  'en': 'HPE ProLiant DL580 Gen10 ' + E + ' 4U Rack Server | Softano.eu',
  'el': 'HPE ProLiant DL580 Gen10 ' + E + ' Διακομιστής rack 4U | Softano.eu'},
 'seo_text': {
  'de': '4U Rack-Server, refurbished, Zustandsklasse A, 4 Sockel, bis 6 TB Arbeitsspeicher, '
        'bis 48× 2,5". Bis 5 Jahre Garantie ' + E + ' Angebot anfragen.',
  'en': '4U Rack Server, refurbished, condition class A, 4 sockets, up to 6 TB memory, '
        'up to 48× 2.5". Up to 5 years warranty ' + E + ' request a quotation.',
  'el': 'Διακομιστής rack 4U, refurbished, '
        'κατηγορία κατάστασης A, 4 υποδοχές, '
        'έως 6 TB μνήμη, έως 48× 2,5". '
        'Εγγύηση έως 5 έτη ' + E +
        ' ζητήστε προσφορά.'},
 'verboten': ['DL560 Gen10', 'bis 24× 2,5"', 'up to 24× 2.5"', '75,5 cm', '75.5 cm',
              '8 Steckplätze', 'Quadro P2200', 'Tesla T4', '367 TB'],
}
