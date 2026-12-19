# -*- coding: utf-8 -*-
# HPE ProLiant DL380 Gen11 (51126), Vorlage DL360 Gen11 (51116).
# Quelle: HPE QuickSpecs a50004307enw (HTML-Fassung hpe.com, 19.12.2026, in Chrome
# ausgelesen). 2U, 2 Sockel, Xeon Scalable 4./5. Gen bis 64 Kerne, 32 Baenke
# DDR5 RDIMM bis 5600, 8 TB = 32 x 256 GB; groesstes RDIMM 128 GB -> 4 TB.
# Gehaeuse: 8SFF (bis 24SFF) + bis 6 SFF hinten = 30; 12LFF + 4LFF hinten = 16;
# 8LFF; 12 EDSFF (bis 36) -> nicht gezeichnet (Schema kennt nur Zoll).
# Steckplaetze 1-8 PCIe 5.0, 2 OCP-3.0-Plaetze, kein eingebautes Netzwerk.
# GPU als Option: L40S, L4, A16 (H100 nur in einer Kabelnotiz -> weggelassen).
# Tiefe 72,7 cm (SFF/EDSFF), 73,25 cm (LFF).
E = '–'
N = '<tspan fill="#23B8A6">■</tspan> '

_PROZ = '4th and 5th Generation Intel Xeon Scalable Processor Family'
_RAID = {
 'de': ('Intel VROC, HPE Smart Array E208e-p SR Gen10 (extern), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
 'en': ('Intel VROC, HPE Smart Array E208e-p SR Gen10 (external), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
 'el': ('Intel VROC, HPE Smart Array E208e-p SR Gen10 (εξωτερικό), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
}
_GPU = 'NVIDIA L4 24GB, NVIDIA L40S 48GB, NVIDIA A16 64GB'

SPEC = {
 'sku': '51126', 'vorlage': '51116', 'modellname': 'DL380 Gen11',
 'augenbraue': {s: 'HPE ProLiant · 2U Rack' for s in ('de', 'en', 'el')},
 'kacheln': {
  'de': [('Sockel', '2'), ('Kerne', 'bis 64 je CPU'), ('Speicher', 'bis 4 TB (RDIMM)'),
         ('Laufwerke', 'bis 30x 2,5"'), ('Bauform', '2U Rack'), ('Garantie', 'bis 5 Jahre')],
  'en': [('Sockets', '2'), ('Cores', 'up to 64 per CPU'), ('Memory', 'up to 4 TB (RDIMM)'),
         ('Drives', 'up to 30x 2.5"'), ('Form factor', '2U Rack'), ('Warranty', 'up to 5 years')],
  'el': [('Υποδοχές', '2'), ('Πυρήνες', 'έως 64 ανά CPU'), ('Μνήμη', 'έως 4 TB (RDIMM)'),
         ('Δίσκοι', 'έως 30x 2,5"'), ('Μορφή', '2U Rack'), ('Εγγύηση', 'έως 5 έτη')]},
 'zeilen': {
  'de': [['Gen11'],
         [None, _PROZ + ', bis 64 Kerne je Prozessor', '32', 'DDR5 RDIMM, bis 5600 MT/s, ECC',
          '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID und HBA', _RAID['de']), ('Bootmodul', 'NS204i-u, 2x NVMe M.2 SSD mit 480 GB')],
         [('Erweiterung', 'bis 8 Steckplätze PCIe 5.0'), ('Grafikbeschleuniger', _GPU),
          ('Netzwerk', '2 Träger OCP 3.0<br>eigener Anschluss für iLO')],
         [('Netzteile', '800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
           '1.800–2.200 W Titanium<br>im Betrieb wechselbar, redundant'),
          ('Einbautiefe', '72,7 cm; 73,3 cm mit 3,5"-Einschüben')]],
  'en': [['Gen11'],
         [None, _PROZ + ', up to 64 cores per processor', '32', 'DDR5 RDIMM, up to 5600 MT/s, ECC',
          '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID and HBA', _RAID['en']), ('Boot module', 'NS204i-u, 2x NVMe M.2 SSD with 480 GB')],
         [('Expansion', 'up to 8 slots PCIe 5.0'), ('Graphics accelerators', _GPU),
          ('Networking', '2 OCP 3.0 carriers<br>dedicated port for iLO')],
         [('Power supplies', '800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, 1,600 W −48 V DC, '
           '1,800–2,200 W Titanium<br>hot-plug, redundant'),
          ('Mounting depth', '72.7 cm; 73.3 cm with 3.5" bays')]],
  'el': [['Gen11'],
         [None, _PROZ + ', έως 64 πυρήνες ανά επεξεργαστή', '32', 'DDR5 RDIMM, έως 5600 MT/s, ECC',
          '4 TB (RDIMM) · 8 TB (3DS RDIMM)'],
         [('RAID και HBA', _RAID['el']), ('Μονάδα εκκίνησης', 'NS204i-u, 2x NVMe M.2 SSD με 480 GB')],
         [('Επέκταση', 'έως 8 υποδοχές PCIe 5.0'), ('Επιταχυντές γραφικών', _GPU),
          ('Δίκτυο', '2 φορείς OCP 3.0<br>ξεχωριστή θύρα για iLO')],
         [('Τροφοδοτικά', '800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
           '1.800–2.200 W Titanium<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
          ('Βάθος τοποθέτησης', '72,7 cm· 73,3 cm με θέσεις 3,5"')]]},
 'zeichnung': {
  'de': [('VORDERSEITE · VARIANTE 1', 24, '2.5', '24× 2,5"  ·  SAS/SATA/NVMe', None),
         ('VORDERSEITE · VARIANTE 2', 12, '3.5', '12× 3,5"  ·  SAS/SATA', None),
         ('VORDERSEITE · VARIANTE 3', 8, '3.5', '8× 3,5"  ·  SAS/SATA', None),
         ('RÜCKSEITE · ZUSÄTZLICH 1', 6, '2.5', '6× 2,5"  ·  SAS/SATA/NVMe', None),
         ('RÜCKSEITE · ZUSÄTZLICH 2', 4, '3.5', '4× 3,5"  ·  SAS/SATA  ·  nur mit Vorderseite 2 oder 3', None)],
  'en': [('FRONT · VARIANT 1', 24, '2.5', '24× 2.5"  ·  SAS/SATA/NVMe', None),
         ('FRONT · VARIANT 2', 12, '3.5', '12× 3.5"  ·  SAS/SATA', None),
         ('FRONT · VARIANT 3', 8, '3.5', '8× 3.5"  ·  SAS/SATA', None),
         ('REAR · ADDITIONAL 1', 6, '2.5', '6× 2.5"  ·  SAS/SATA/NVMe', None),
         ('REAR · ADDITIONAL 2', 4, '3.5', '4× 3.5"  ·  SAS/SATA  ·  only with front 2 or 3', None)],
  'el': [('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1', 24, '2.5', '24× 2,5"  ·  SAS/SATA/NVMe', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2', 12, '3.5', '12× 3,5"  ·  SAS/SATA', None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3', 8, '3.5', '8× 3,5"  ·  SAS/SATA', None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ 1', 6, '2.5', '6× 2,5"  ·  SAS/SATA/NVMe', None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ 2', 4, '3.5',
          '4× 3,5"  ·  SAS/SATA  ·  μόνο με εμπρός παραλλαγή 2 ή 3', None)]},
 'ueberblick_alt': {
  'de': 'Der HPE ProLiant DL360 Gen11 ist ein Server im Format 1U Rack aus der Generation Gen11.',
  'en': 'The HPE ProLiant DL360 Gen11 is a 1U Rack server from the Gen11 generation.',
  'el': 'Ο HPE ProLiant DL360 Gen11 είναι διακομιστής σε μορφή 1U Rack της γενιάς Gen11.'},
 'ueberblick': {
  'de': 'Der HPE ProLiant DL380 Gen11 ist ein Server im Format 2U Rack aus der Generation Gen11.',
  'en': 'The HPE ProLiant DL380 Gen11 is a 2U Rack server from the Gen11 generation.',
  'el': 'Ο HPE ProLiant DL380 Gen11 είναι διακομιστής σε μορφή 2U Rack της γενιάς Gen11.'},
 'verboten': ['DL360', '1U', 'A2 16GB', '75,3', '75.3'],
}
