# -*- coding: utf-8 -*-
SPEC = {
 'sku': '50130', 'vorlage': '50129', 'modellname': 'R660',
 'augenbraue': {'de': 'Dell PowerEdge · 1U Rack',
                'en': 'Dell PowerEdge · 1U Rack',
                'el': 'Dell PowerEdge · 1U Rack'},
 'kacheln': {
   'de': [('Sockel','2'),('Kerne','bis 64 je CPU'),('Speicher','bis 4 TB (RDIMM)'),
          ('Laufwerke','bis 10x 2,5"'),('Bauform','1U Rack'),('Garantie','bis 5 Jahre')],
   'en': [('Sockets','2'),('Cores','up to 64 per CPU'),('Memory','up to 4 TB (RDIMM)'),
          ('Drives','up to 10x 2.5"'),('Form factor','1U Rack'),('Warranty','up to 5 years')],
   'el': [('Υποδοχές','2'),('Πυρήνες','έως 64 ανά CPU'),
          ('Μνήμη','έως 4 TB (RDIMM)'),('Δίσκοι','έως 10x 2,5"'),
          ('Μορφή','1U Rack'),('Εγγύηση','έως 5 έτη')]},
 # je Gruppe: None = Wert der Vorlage behalten
 'zeilen': {
   'de': [[None],[None,None,None,None,None],[None,None],
          [None,'bis 3 Karten mit 75 W',None],[None,'80,9 cm; 82,3 cm mit Blende']],
   'en': [[None],[None,None,None,None,None],[None,None],
          [None,'up to 3 cards with 75 W',None],[None,'80.9 cm; 82.3 cm with bezel']],
   'el': [[None],[None,None,None,None,None],[None,None],
          [None,'έως 3 κάρτες με 75 W',None],
          [None,'80,9 cm; 82,3 cm με πρόσοψη']]},
 'zeichnung': {
   'de': [('VORDERSEITE · VARIANTE 1',10,'2.5','10× 2,5"  ·  SAS/SATA/NVMe  ·  bis 153,6 TB',None),
          ('VORDERSEITE · VARIANTE 2',8,'2.5','8× 2,5"  ·  SAS/SATA/NVMe  ·  bis 122,88 TB',None),
          ('RÜCKSEITE · ZUSÄTZLICH',2,'2.5','2× 2,5"  ·  SAS/SATA/NVMe  ·  bis 30,72 TB',None)],
   'en': [('FRONT · VARIANT 1',10,'2.5','10× 2.5"  ·  SAS/SATA/NVMe  ·  up to 153.6 TB',None),
          ('FRONT · VARIANT 2',8,'2.5','8× 2.5"  ·  SAS/SATA/NVMe  ·  up to 122.88 TB',None),
          ('REAR · ADDITIONAL',2,'2.5','2× 2.5"  ·  SAS/SATA/NVMe  ·  up to 30.72 TB',None)],
   'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',10,'2.5','10× 2,5"  ·  SAS/SATA/NVMe  ·  έως 153,6 TB',None),
          ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',8,'2.5','8× 2,5"  ·  SAS/SATA/NVMe  ·  έως 122,88 TB',None),
          ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',2,'2.5','2× 2,5"  ·  SAS/SATA/NVMe  ·  έως 30,72 TB',None)]},
 'ueberblick_alt': {
   'de': 'Der Dell PowerEdge R760 ist ein Server im Format 2U Rack aus der Generation 16G.',
   'en': 'The Dell PowerEdge R760 is a 2U Rack server from the 16G generation.',
   'el': 'Ο Dell PowerEdge R760 είναι διακομιστής σε μορφή 2U Rack της γενιάς 16G.'},
 'ueberblick': {
   'de': 'Der Dell PowerEdge R660 ist ein Server im Format 1U Rack aus der Generation 16G.',
   'en': 'The Dell PowerEdge R660 is a 1U Rack server from the 16G generation.',
   'el': 'Ο Dell PowerEdge R660 είναι διακομιστής σε μορφή 1U Rack της γενιάς 16G.'},
 'garantie': ['125,00','270,00','430,00','620,00'],
 'ersetzen': {
   'de': [(', 2.400 W Platinum, 2.800 W Titanium, 3.200 W Titanium','')],
   'en': [(', 2,400 W Platinum, 2,800 W Titanium, 3,200 W Titanium','')],
   'el': [(', 2.400 W Platinum, 2.800 W Titanium, 3.200 W Titanium','')]},
 'verboten': ['R760','2U Rack','24x 2,5','24x 2.5','3.200 W','3,200 W','195,00'],
}
