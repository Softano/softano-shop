# -*- coding: utf-8 -*-
SPEC = {
 'sku': '50132', 'vorlage': '50127', 'modellname': 'R6515',
 'augenbraue': {s: 'Dell PowerEdge · 1U Rack' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '1'), ('Kerne', 'bis 64 je CPU'), ('Speicher', 'bis 1 TB (RDIMM)'),
         ('Laufwerke', 'bis 10x 2,5"'), ('Bauform', '1U Rack'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '1'), ('Cores', 'up to 64 per CPU'), ('Memory', 'up to 1 TB (RDIMM)'),
         ('Drives', 'up to 10x 2.5"'), ('Form factor', '1U Rack'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '1'),
         ('Πυρήνες', 'έως 64 ανά CPU'),
         ('Μνήμη', 'έως 1 TB (RDIMM)'),
         ('Δίσκοι', 'έως 10x 2,5"'),
         ('Μορφή', '1U Rack'),
         ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [[None],
         [None, None, None, None, '1 TB (RDIMM) · 2 TB (3DS LRDIMM)'],
         ['HBA330 (HBA), PERC H330, PERC H730P, PERC H740P, PERC H840 (extern), '
          '12 Gbps SAS HBA (extern), S150 (Software)', 'BOSS S1, 2x M.2 SSD'],
         ['2 Steckplätze x16: PCIe 3.0 und PCIe 4.0, dazu x8 für den Controller',
          'bis 2 Karten mit 75 W<br>NVIDIA T4 16GB',
          '2x 1GbE oder 2x 10GbE oder 2x 10Gb SFP+ oder 2x 25Gb SFP+<br>Träger LOM<br>'
          'eigener Anschluss für iDRAC'],
         ['550 W Platinum, 700 W Platinum', '69,3 cm; 64,2 cm bei 8× 2,5 Zoll']],
  'en': [[None],
         [None, None, None, None, '1 TB (RDIMM) · 2 TB (3DS LRDIMM)'],
         ['HBA330 (HBA), PERC H330, PERC H730P, PERC H740P, PERC H840 (external), '
          '12 Gbps SAS HBA (external), S150 (software)', 'BOSS S1, 2x M.2 SSD'],
         ['2 slots x16: PCIe 3.0 and PCIe 4.0, plus x8 for the controller',
          'up to 2 cards with 75 W<br>NVIDIA T4 16GB',
          '2x 1GbE or 2x 10GbE or 2x 10Gb SFP+ or 2x 25Gb SFP+<br>carrier LOM<br>'
          'dedicated port for iDRAC'],
         ['550 W Platinum, 700 W Platinum', '69.3 cm; 64.2 cm with 8× 2.5-inch']],
  'el': [[None],
         [None, None, None, None, '1 TB (RDIMM) · 2 TB (3DS LRDIMM)'],
         ['HBA330 (HBA), PERC H330, PERC H730P, PERC H740P, PERC H840 (εξωτερικό), '
          '12 Gbps SAS HBA (εξωτερικό), S150 (λογισμικού)',
          'BOSS S1, 2x M.2 SSD'],
         ['2 υποδοχές x16: PCIe 3.0 και PCIe 4.0, και x8 για τον ελεγκτή',
          'έως 2 κάρτες με 75 W<br>NVIDIA T4 16GB',
          '2x 1GbE ή 2x 10GbE ή 2x 10Gb SFP+ ή 2x 25Gb SFP+<br>υποδοχή LOM<br>'
          'ξεχωριστή θύρα για iDRAC'],
         ['550 W Platinum, 700 W Platinum', '69,3 cm · 64,2 cm με 8× 2,5 ίντσες']]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 10, '2.5', '10× 2,5"  ·  SAS/SATA/NVMe', None),
         ('VORDERSEITE · VARIANTE 2', 8, '2.5', '8× 2,5"  ·  SAS/SATA', None),
         ('VORDERSEITE · VARIANTE 3', 4, '3.5', '4× 3,5"  ·  SAS/SATA', None)],
  'en': [('FRONT · VARIANT 1', 10, '2.5', '10× 2.5"  ·  SAS/SATA/NVMe', None),
         ('FRONT · VARIANT 2', 8, '2.5', '8× 2.5"  ·  SAS/SATA', None),
         ('FRONT · VARIANT 3', 4, '3.5', '4× 3.5"  ·  SAS/SATA', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 10, '2.5',
          '10× 2,5"  ·  SAS/SATA/NVMe', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 8, '2.5',
          '8× 2,5"  ·  SAS/SATA', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3', 4, '3.5',
          '4× 3,5"  ·  SAS/SATA', None)]},
 'ueberblick_alt': {
  'de': 'Der Dell PowerEdge R7515 ist ein Server im Format 2U Rack aus der Generation 15G. '
        'Er nimmt einen Prozessor auf und bietet 16 Speicherbänke für bis zu 2 TB.',
  'en': 'The Dell PowerEdge R7515 is a 2U Rack server from the 15G generation. It takes one '
        'processor and offers 16 memory slots for up to 2 TB.',
  'el': 'Ο Dell PowerEdge R7515 είναι διακομιστής σε μορφή 2U Rack της '
        'γενιάς 15G. Δέχεται έναν επεξεργαστή και διαθέτει 16 '
        'υποδοχές μνήμης για έως 2 TB.'},
 'ueberblick': {
  'de': 'Der Dell PowerEdge R6515 ist ein Server im Format 1U Rack aus der Generation 15G. '
        'Er nimmt einen Prozessor auf und bietet 16 Speicherbänke für bis zu 1 TB mit '
        'RDIMM-Bausteinen und bis zu 2 TB mit 3DS-LRDIMM.',
  'en': 'The Dell PowerEdge R6515 is a 1U Rack server from the 15G generation. It takes one '
        'processor and offers 16 memory slots for up to 1 TB with RDIMM modules and up to '
        '2 TB with 3DS LRDIMM.',
  'el': 'Ο Dell PowerEdge R6515 είναι διακομιστής σε μορφή 1U Rack της '
        'γενιάς 15G. Δέχεται έναν επεξεργαστή και διαθέτει 16 '
        'υποδοχές μνήμης για έως 1 TB με μονάδες RDIMM και '
        'έως 2 TB με 3DS LRDIMM.'},
 'verboten': ['R7515', '2U Rack', '24x 2,5', '24x 2.5', '68,2 cm', '68.2 cm',
              '495 W', '1.600 W', '1,600 W'],
}
