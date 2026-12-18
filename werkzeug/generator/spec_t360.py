# -*- coding: utf-8 -*-
SPEC = {
 'sku': '50215', 'vorlage': '50213', 'modellname': 'T360',
 'augenbraue': {s: 'Dell PowerEdge · Tower' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '1'), ('Kerne', 'bis 8 je CPU'), ('Speicher', 'bis 128 GB'),
         ('Laufwerke', 'bis 8x 3,5"'), ('Bauform', 'Tower'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '1'), ('Cores', 'up to 8 per CPU'), ('Memory', 'up to 128 GB'),
         ('Drives', 'up to 8x 3.5"'), ('Form factor', 'Tower'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '1'),
         ('Πυρήνες', 'έως 8 ανά CPU'),
         ('Μνήμη', 'έως 128 GB'),
         ('Δίσκοι', 'έως 8x 3,5"'),
         ('Μορφή', 'Tower'),
         ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, bis 8 Kerne je Prozessor',
          None, 'DDR5 UDIMM, bis 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (extern, HBA), S160 (Software)',
          'BOSS-N1, 2x NVMe M.2 SSD'],
         ['4 Steckplätze: 1x x16 PCIe 5.0, 2x x8 PCIe 4.0, 1x x1 PCIe 4.0',
          'bis 1 Karte mit 60 W<br>NVIDIA A2', None],
         ['450 W Platinum, 600 W Platinum, 700 W Titanium', '56,2 cm; 58,0 cm mit Blende']],
  'en': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, up to 8 cores per processor',
          None, 'DDR5 UDIMM, up to 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (external, HBA), S160 (software)',
          'BOSS-N1, 2x NVMe M.2 SSD'],
         ['4 slots: 1x x16 PCIe 5.0, 2x x8 PCIe 4.0, 1x x1 PCIe 4.0',
          'up to 1 card with 60 W<br>NVIDIA A2', None],
         ['450 W Platinum, 600 W Platinum, 700 W Titanium', '56.2 cm; 58.0 cm with bezel']],
  'el': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, έως 8 πυρήνες '
          'ανά επεξεργαστή',
          None, 'DDR5 UDIMM, έως 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (εξωτερικό, HBA), '
          'S160 (λογισμικού)', 'BOSS-N1, 2x NVMe M.2 SSD'],
         ['4 υποδοχές: 1x x16 PCIe 5.0, 2x x8 PCIe 4.0, 1x x1 PCIe 4.0',
          'έως 1 κάρτα με 60 W<br>NVIDIA A2', None],
         ['450 W Platinum, 600 W Platinum, 700 W Titanium',
          '56,2 cm · 58,0 cm με πρόσοψη']]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 8, '3.5', '8× 3,5"  ·  SAS/SATA  ·  bis 128 TB', None),
         ('VORDERSEITE · VARIANTE 2', 4, '3.5', '4× 3,5"  ·  SATA  ·  bis 64 TB', None),
         ('VORDERSEITE · VARIANTE 3', 8, '2.5', '8× 2,5"  ·  SAS/SATA  ·  bis 61,44 TB', None)],
  'en': [('FRONT · VARIANT 1', 8, '3.5', '8× 3.5"  ·  SAS/SATA  ·  up to 128 TB', None),
         ('FRONT · VARIANT 2', 4, '3.5', '4× 3.5"  ·  SATA  ·  up to 64 TB', None),
         ('FRONT · VARIANT 3', 8, '2.5', '8× 2.5"  ·  SAS/SATA  ·  up to 61.44 TB', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 8, '3.5',
          '8× 3,5"  ·  SAS/SATA  ·  έως 128 TB', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 4, '3.5',
          '4× 3,5"  ·  SATA  ·  έως 64 TB', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3', 8, '2.5',
          '8× 2,5"  ·  SAS/SATA  ·  έως 61,44 TB', None)]},
 'ueberblick_alt': {
  'de': 'Der Dell PowerEdge T350 ist ein Server im Format Tower aus der Generation 15G. '
        'Er nimmt einen Prozessor auf und bietet 4 Speicherbänke für bis zu 128 GB.',
  'en': 'The Dell PowerEdge T350 is a Tower server from the 15G generation. It takes one '
        'processor and offers 4 memory slots for up to 128 GB.',
  'el': 'Ο Dell PowerEdge T350 είναι διακομιστής σε μορφή Tower '
        'της γενιάς 15G. Δέχεται έναν επεξεργαστή και '
        'διαθέτει 4 υποδοχές μνήμης για έως 128 GB.'},
 'ueberblick': {
  'de': 'Der Dell PowerEdge T360 ist ein Server im Format Tower aus der Generation 16G. '
        'Er nimmt einen Prozessor auf und bietet 4 Speicherbänke für bis zu 128 GB.',
  'en': 'The Dell PowerEdge T360 is a Tower server from the 16G generation. It takes one '
        'processor and offers 4 memory slots for up to 128 GB.',
  'el': 'Ο Dell PowerEdge T360 είναι διακομιστής σε μορφή Tower '
        'της γενιάς 16G. Δέχεται έναν επεξεργαστή και '
        'διαθέτει 4 υποδοχές μνήμης για έως 128 GB.'},
 'verboten': ['T350', '15G', 'DDR4', '58,1 cm', '58.1 cm', 'BOSS-S2', '450 W Bronze',
              'nicht unterstützt', 'not supported'],
}
