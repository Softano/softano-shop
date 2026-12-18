# -*- coding: utf-8 -*-
SPEC = {
 'sku': '50133', 'vorlage': '50119', 'modellname': 'R260',
 'augenbraue': {s: 'Dell PowerEdge · 1U Rack' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '1'), ('Kerne', 'bis 8 je CPU'), ('Speicher', 'bis 128 GB'),
         ('Laufwerke', 'bis 6x 2,5"'), ('Bauform', '1U Rack'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '1'), ('Cores', 'up to 8 per CPU'), ('Memory', 'up to 128 GB'),
         ('Drives', 'up to 6x 2.5"'), ('Form factor', '1U Rack'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '1'),
         ('Πυρήνες', 'έως 8 ανά CPU'),
         ('Μνήμη', 'έως 128 GB'),
         ('Δίσκοι', 'έως 6x 2,5"'),
         ('Μορφή', '1U Rack'),
         ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, bis 8 Kerne je Prozessor',
          None, 'DDR5 UDIMM, bis 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (extern, HBA), S160 (Software)',
          'BOSS-N1, 2x NVMe M.2 SSD'],
         ['2 Steckplätze PCIe 4.0, dazu ein Steckplatz für den Controller', None, None],
         ['450 W Platinum, 700 W Titanium', '46,1 cm; 49,7 cm mit Blende']],
  'en': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, up to 8 cores per processor',
          None, 'DDR5 UDIMM, up to 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (external, HBA), S160 (software)',
          'BOSS-N1, 2x NVMe M.2 SSD'],
         ['2 slots PCIe 4.0, plus one slot for the controller', None, None],
         ['450 W Platinum, 700 W Titanium', '46.1 cm; 49.7 cm with bezel']],
  'el': [['16G'],
         [None, 'Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium, έως 8 πυρήνες '
          'ανά επεξεργαστή',
          None, 'DDR5 UDIMM, έως 4400 MT/s, ECC', None],
         ['PERC H355, PERC H755, HBA355i (HBA), HBA355e (εξωτερικό, HBA), '
          'S160 (λογισμικού)', 'BOSS-N1, 2x NVMe M.2 SSD'],
         ['2 υποδοχές PCIe 4.0, και μία για τον ελεγκτή',
          None, None],
         ['450 W Platinum, 700 W Titanium', '46,1 cm · 49,7 cm με πρόσοψη']]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 6, '2.5', '6× 2,5"  ·  SAS/SATA  ·  bis 46,08 TB', None),
         ('VORDERSEITE · VARIANTE 2', 2, '3.5', '2× 3,5"  ·  SAS/SATA  ·  bis 32 TB', None)],
  'en': [('FRONT · VARIANT 1', 6, '2.5', '6× 2.5"  ·  SAS/SATA  ·  up to 46.08 TB', None),
         ('FRONT · VARIANT 2', 2, '3.5', '2× 3.5"  ·  SAS/SATA  ·  up to 32 TB', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 6, '2.5',
          '6× 2,5"  ·  SAS/SATA  ·  έως 46,08 TB', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 2, '3.5',
          '2× 3,5"  ·  SAS/SATA  ·  έως 32 TB', None)]},
 'ueberblick_alt': {
  'de': 'Der Dell PowerEdge R250 ist ein Server im Format 1U Rack aus der Generation 15G. '
        'Er nimmt einen Prozessor auf und bietet 4 Speicherbänke für bis zu 128 GB.',
  'en': 'The Dell PowerEdge R250 is a 1U Rack server from the 15G generation. It takes one '
        'processor and offers 4 memory slots for up to 128 GB.',
  'el': 'Ο Dell PowerEdge R250 είναι διακομιστής σε μορφή 1U Rack '
        'της γενιάς 15G. Δέχεται έναν επεξεργαστή και '
        'διαθέτει 4 υποδοχές μνήμης για έως 128 GB.'},
 'ueberblick': {
  'de': 'Der Dell PowerEdge R260 ist ein Server im Format 1U Rack aus der Generation 16G. '
        'Er nimmt einen Prozessor auf und bietet 4 Speicherbänke für bis zu 128 GB.',
  'en': 'The Dell PowerEdge R260 is a 1U Rack server from the 16G generation. It takes one '
        'processor and offers 4 memory slots for up to 128 GB.',
  'el': 'Ο Dell PowerEdge R260 είναι διακομιστής σε μορφή 1U Rack '
        'της γενιάς 16G. Δέχεται έναν επεξεργαστή και '
        'διαθέτει 4 υποδοχές μνήμης για έως 128 GB.'},
 'verboten': ['R250', '15G', 'DDR4', 'bis 4x 3,5', 'up to 4x 3.5', '59,9 cm', '59.9 cm',
              '450 W Bronze', 'BOSS-S1'],
}
