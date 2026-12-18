# -*- coding: utf-8 -*-
# Quellen: HPE QuickSpecs DL385 Gen10 (a00026913enw) und HPE Datenblatt 878712-B21.
# 32 Baenke, RDIMM 2 TB / LRDIMM 4 TB, bis 2933 MT/s; Gehaeuse 8/24 SFF und 8/12 LFF;
# 8 Steckplaetze PCIe 3.0; Netzteile 500/800 W Platinum, 800 W Titanium, 1.600 W Platinum;
# Masse SFF 8,73 x 44,55 x 67,94 cm, LFF 73,02 cm tief; EPYC 7702 mit 64 Kernen.
E = '–'
_RAID_DE = ('HPE Smart Array S100i SR Gen10 (Software), HPE Smart Array E208i-a, '
            'HPE Smart Array E208i-p, HPE Smart Array E208e-p (extern), HPE Smart Array P408i-a, '
            'HPE Smart Array P408i-p, HPE Smart Array P408e-p (extern), HPE Smart Array P816i-a, '
            'HPE Smart Array P824i-p MR Gen10')
_RAID_EN = ('HPE Smart Array S100i SR Gen10 (software), HPE Smart Array E208i-a, '
            'HPE Smart Array E208i-p, HPE Smart Array E208e-p (external), HPE Smart Array P408i-a, '
            'HPE Smart Array P408i-p, HPE Smart Array P408e-p (external), HPE Smart Array P816i-a, '
            'HPE Smart Array P824i-p MR Gen10')
_RAID_EL = ('HPE Smart Array S100i SR Gen10 (λογισμικό), HPE Smart Array E208i-a, '
            'HPE Smart Array E208i-p, HPE Smart Array E208e-p (εξωτερικό), '
            'HPE Smart Array P408i-a, HPE Smart Array P408i-p, '
            'HPE Smart Array P408e-p (εξωτερικό), HPE Smart Array P816i-a, '
            'HPE Smart Array P824i-p MR Gen10')
_GPU = ('NVIDIA Quadro RTX 6000, NVIDIA Quadro RTX 8000, NVIDIA P40 24GB, '
        'NVIDIA M10 Quad GPU, NVIDIA T4 16GB')
SPEC = {
 'sku': '51118', 'vorlage': '51114', 'modellname': 'DL385 Gen10',
 'augenbraue': {s: 'HPE ProLiant · 2U Rack' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '2'), ('Kerne', 'bis 64 je CPU'), ('Speicher', 'bis 2 TB (RDIMM)'),
         ('Laufwerke', 'bis 24x 2,5"'), ('Bauform', '2U Rack'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '2'), ('Cores', 'up to 64 per CPU'), ('Memory', 'up to 2 TB (RDIMM)'),
         ('Drives', 'up to 24x 2.5"'), ('Form factor', '2U Rack'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '2'),
         ('Πυρήνες', 'έως 64 ανά CPU'),
         ('Μνήμη', 'έως 2 TB (RDIMM)'),
         ('Δίσκοι', 'έως 24x 2,5"'),
         ('Μορφή', '2U Rack'),
         ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [['Gen10'],
         [None, None, None, 'DDR4 RDIMM oder LRDIMM, bis 2933 MT/s, ECC',
          '2 TB (RDIMM) · 4 TB (LRDIMM)'],
         [_RAID_DE, 'zwei M.2-Anschlüsse auf der Hauptplatine'],
         ['8 Steckplätze PCIe 3.0',
          'bis 3 Karten in doppelter Breite<br>' + _GPU,
          '4x 1GbE<br>Träger FlexibleLOM<br>eigener Anschluss für iLO'],
         ['500 W Platinum, 800 W Platinum, 800 W Titanium, 1.600 W Platinum<br>'
          'im Betrieb wechselbar, redundant',
          '67,9 cm; 73,0 cm mit 3,5"-Einschüben']],
  'en': [['Gen10'],
         [None, None, None, 'DDR4 RDIMM or LRDIMM, up to 2933 MT/s, ECC',
          '2 TB (RDIMM) · 4 TB (LRDIMM)'],
         [_RAID_EN, 'two M.2 connectors on the system board'],
         ['8 slots PCIe 3.0',
          'up to 3 double-width cards<br>' + _GPU,
          '4x 1GbE<br>carrier FlexibleLOM<br>dedicated port for iLO'],
         ['500 W Platinum, 800 W Platinum, 800 W Titanium, 1,600 W Platinum<br>'
          'hot-swappable, redundant',
          '67.9 cm; 73.0 cm with 3.5" bays']],
  'el': [['Gen10'],
         [None, None, None, 'DDR4 RDIMM ή LRDIMM, έως 2933 MT/s, ECC',
          '2 TB (RDIMM) · 4 TB (LRDIMM)'],
         [_RAID_EL, 'δύο υποδοχές M.2 στη μητρική κάρτα'],
         ['8 υποδοχές PCIe 3.0',
          'έως 3 κάρτες διπλού πλάτους<br>' + _GPU,
          '4x 1GbE<br>φορέας FlexibleLOM<br>ξεχωριστή θύρα για iLO'],
         ['500 W Platinum, 800 W Platinum, 800 W Titanium, 1.600 W Platinum<br>'
          'εν λειτουργία αντικαθιστάμενα, εφεδρικά',
          '67,9 cm· 73,0 cm με θέσεις 3,5"']]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 24, '2.5', '24× 2,5"  ·  SAS/SATA/SSD', None),
         ('VORDERSEITE · VARIANTE 2', 8, '2.5', '8× 2,5"  ·  SAS/SATA/SSD', None),
         ('VORDERSEITE · VARIANTE 3', 12, '3.5', '12× 3,5"  ·  SAS/SATA/SSD', None),
         ('VORDERSEITE · VARIANTE 4', 8, '3.5', '8× 3,5"  ·  SAS/SATA/SSD', None)],
  'en': [('FRONT · VARIANT 1', 24, '2.5', '24× 2.5"  ·  SAS/SATA/SSD', None),
         ('FRONT · VARIANT 2', 8, '2.5', '8× 2.5"  ·  SAS/SATA/SSD', None),
         ('FRONT · VARIANT 3', 12, '3.5', '12× 3.5"  ·  SAS/SATA/SSD', None),
         ('FRONT · VARIANT 4', 8, '3.5', '8× 3.5"  ·  SAS/SATA/SSD', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 24, '2.5',
          '24× 2,5"  ·  SAS/SATA/SSD', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 8, '2.5',
          '8× 2,5"  ·  SAS/SATA/SSD', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3', 12, '3.5',
          '12× 3,5"  ·  SAS/SATA/SSD', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 4', 8, '3.5',
          '8× 3,5"  ·  SAS/SATA/SSD', None)]},
 'ueberblick_alt': {
  'de': 'Der HPE ProLiant DL385 Gen10 Plus ist ein Server im Format 2U Rack aus der Generation '
        'Gen10 Plus. Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu '
        '2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.',
  'en': 'The HPE ProLiant DL385 Gen10 Plus is a 2U Rack server from the Gen10 Plus generation. '
        'It takes two processors and offers 32 memory slots for up to 2 TB with RDIMM modules '
        'and up to 8 TB with LRDIMM.',
  'el': 'Ο HPE ProLiant DL385 Gen10 Plus είναι διακομιστής σε '
        'μορφή 2U Rack της γενιάς Gen10 Plus. Δέχεται '
        'δύο επεξεργαστές και διαθέτει 32 '
        'υποδοχές μνήμης για έως 2 TB με '
        'μονάδες RDIMM και έως 8 TB με LRDIMM.'},
 'ueberblick': {
  'de': 'Der HPE ProLiant DL385 Gen10 ist ein Server im Format 2U Rack aus der Generation Gen10. '
        'Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 2 TB mit '
        'RDIMM-Bausteinen und bis zu 4 TB mit LRDIMM.',
  'en': 'The HPE ProLiant DL385 Gen10 is a 2U Rack server from the Gen10 generation. It takes '
        'two processors and offers 32 memory slots for up to 2 TB with RDIMM modules and up to '
        '4 TB with LRDIMM.',
  'el': 'Ο HPE ProLiant DL385 Gen10 είναι διακομιστής σε '
        'μορφή 2U Rack της γενιάς Gen10. Δέχεται '
        'δύο επεξεργαστές και διαθέτει 32 '
        'υποδοχές μνήμης για έως 2 TB με '
        'μονάδες RDIMM και έως 4 TB με LRDIMM.'},
 'merkmale': {
  338995087: 'Gen10',
  338995089: 'DL385 Gen10',
  338995096: {'de': 'bis 2 TB (RDIMM) · 4 TB (LRDIMM)',
              'en': 'up to 2 TB (RDIMM) · 4 TB (LRDIMM)',
              'el': 'έως 2 TB (RDIMM) · 4 TB (LRDIMM)'}},
 'seo_titel': {
  'de': 'HPE ProLiant DL385 Gen10 ' + E + ' 2U Rack-Server | Softano.eu',
  'en': 'HPE ProLiant DL385 Gen10 ' + E + ' 2U Rack Server | Softano.eu',
  'el': 'HPE ProLiant DL385 Gen10 ' + E + ' Διακομιστής rack 2U | Softano.eu'},
 'seo_text': {
  'de': '2U Rack-Server, refurbished, Zustandsklasse A, 2 Sockel, bis 2 TB Arbeitsspeicher, '
        'bis 24× 2,5". Bis 5 Jahre Garantie ' + E + ' Angebot anfragen.',
  'en': '2U Rack Server, refurbished, condition class A, 2 sockets, up to 2 TB memory, '
        'up to 24× 2.5". Up to 5 years warranty ' + E + ' request a quotation.',
  'el': 'Διακομιστής rack 2U, refurbished, '
        'κατηγορία κατάστασης A, 2 υποδοχές, '
        'έως 2 TB μνήμη, έως 24× 2,5". '
        'Εγγύηση έως 5 έτη ' + E +
        ' ζητήστε προσφορά.'},
 'verboten': ['Gen10 Plus', '8 TB (LRDIMM)', '3200 MT/s', 'SR100i', 'NS204i-p',
              'Tesla V100S', 'Alveo', 'PCIe 4.0', '71,1 cm', '71.1 cm', 'OCP 3.0'],
}
