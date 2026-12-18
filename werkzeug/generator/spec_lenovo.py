# -*- coding: utf-8 -*-
"""Vier Lenovo-Modelle. Quellen: Lenovo Press lp1049 (SR630), lp1050 (SR650),
lp0067 (x3550 M5, Typ 8869), lp0068 (x3650 M5, Typ 8871).
GPSR-Adresse: Lenovos eigener EU-Ansprechpartner fuer regulatorische Themen."""

ADR_ALT = 'Dell GmbH · Main Airport Center · Unterschweinstiege 10 · 60549 Frankfurt am Main · Deutschland'
ADR_NEU = 'Lenovo (Slovakia) · Landererova 12 · 811 09 Bratislava · Slovakia'
LINK_ALT = 'https://www.dell.com/de-de/lp/impressum'
LINK_NEU = 'https://www.lenovo.com/de/de/legal/impressum/'

L1 = ('Υποδοχές επεξεργαστή','Επεξεργαστές','Υποδοχές μνήμης','Τύπος μνήμης','Μέγιστη μνήμη','Μόνιμη μνήμη')
LD = ('Prozessorsockel','Prozessoren','Speicherbänke','Speichertyp','Speicher maximal','Persistenter Speicher')
LE = ('Processor sockets','Processors','Memory slots','Memory type','Maximum memory','Persistent memory')

def paare(labels, werte): return [(l, w) for l, w in zip(labels, werte)]

# gemeinsame Verbotsworte: nichts von Dell darf stehen bleiben
VERBOTEN = ['Dell','PowerEdge','R640','R740','HPE','ProLiant','14G',
            'Main Airport Center','Unterschweinstiege','Frankfurt am Main','dell.com','hpe.com',
            'PERC','HBA330','BOSS','iDRAC','NVDIMM']

SPECS = {}

# ---------------------------------------------------------------- SR630 52101
SPECS['52101'] = {
 'sku':'52101', 'vorlage':'50116', 'modellname':'SR630',
 'augenbraue':{'de':'Lenovo ThinkSystem · 1U Rack','en':'Lenovo ThinkSystem · 1U Rack',
               'el':'Lenovo ThinkSystem · 1U Rack'},
 'kacheln':{
   'de':[('Sockel','2'),('Kerne','bis 28 je CPU'),('Speicher','bis 1,5 TB (RDIMM)'),
         ('Laufwerke','bis 10x 2,5"'),('Bauform','1U Rack'),('Garantie','bis 5 Jahre')],
   'en':[('Sockets','2'),('Cores','up to 28 per CPU'),('Memory','up to 1.5 TB (RDIMM)'),
         ('Drives','up to 10x 2.5"'),('Form factor','1U Rack'),('Warranty','up to 5 years')],
   'el':[('Υποδοχές','2'),('Πυρήνες','έως 28 ανά CPU'),('Μνήμη','έως 1,5 TB (RDIMM)'),
         ('Δίσκοι','έως 10x 2,5"'),('Μορφή','1U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen':{
   'de':[['V1'],
         paare(LD, ['2','Intel Xeon Scalable 1. und 2. Gen, bis 28 Kerne je Prozessor','24',
                    'DDR4 RDIMM oder LRDIMM oder 3DS RDIMM, bis 2933 MT/s, ECC',
                    '1,5 TB (RDIMM) · 3 TB (3DS RDIMM)','bis 12 Bänke Intel Optane PMem']),
         ['12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA, '
          'Onboard-NVMe mit Intel VROC','M.2-Bootadapter, 1 oder 2 M.2 SSD'],
         ['bis 3 Steckplätze PCIe 3.0','auf Anfrage',
          '2x oder 4x 1GbE RJ-45 oder 2x oder 4x 10GbE RJ-45<br>LOM-Steckplatz<br>'
          'eigener Anschluss für XClarity Controller'],
         ['550 W Platinum, 750 W Platinum, 1.100 W Platinum, 750 W Titanium<br>hot-plug, redundant',
          '75,0 cm']],
   'en':[['V1'],
         paare(LE, ['2','Intel Xeon Scalable 1st and 2nd Gen, up to 28 cores per processor','24',
                    'DDR4 RDIMM or LRDIMM or 3DS RDIMM, up to 2933 MT/s, ECC',
                    '1.5 TB (RDIMM) · 3 TB (3DS RDIMM)','up to 12 slots Intel Optane PMem']),
         ['12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA, '
          'onboard NVMe with Intel VROC','M.2 boot adapter, 1 or 2 M.2 SSDs'],
         ['up to 3 PCIe 3.0 slots','on request',
          '2x or 4x 1GbE RJ-45 or 2x or 4x 10GbE RJ-45<br>LOM slot<br>'
          'dedicated XClarity Controller port'],
         ['550 W Platinum, 750 W Platinum, 1,100 W Platinum, 750 W Titanium<br>hot-plug, redundant',
          '75.0 cm']],
   'el':[['V1'],
         paare(L1, ['2','Intel Xeon Scalable 1ης και 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή','24',
                    'DDR4 RDIMM ή LRDIMM ή 3DS RDIMM, έως 2933 MT/s, ECC',
                    '1,5 TB (RDIMM) · 3 TB (3DS RDIMM)','έως 12 υποδοχές Intel Optane PMem']),
         ['RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s, '
          'ενσωματωμένο NVMe με Intel VROC','Προσαρμογέας εκκίνησης M.2, 1 ή 2 M.2 SSD'],
         ['έως 3 θέσεις PCIe 3.0','κατόπιν αιτήματος',
          '2x ή 4x 1GbE RJ-45 ή 2x ή 4x 10GbE RJ-45<br>θέση LOM<br>'
          'ξεχωριστή θύρα για XClarity Controller'],
         ['550 W Platinum, 750 W Platinum, 1.100 W Platinum, 750 W Titanium<br>hot-plug, redundant',
          '75,0 cm']]},
 'zeichnung':{
   'de':[('VORDERSEITE · VARIANTE 1',10,'2.5','10× 2,5"  ·  U.2 NVMe',None),
         ('VORDERSEITE · VARIANTE 2',8,'2.5','8× 2,5"  ·  SAS/SATA',None),
         ('RÜCKSEITE · ZUSÄTZLICH',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  zusätzlich zu 8× 2,5" SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 3',4,'3.5','4× 3,5"  ·  SAS/SATA',None)],
   'en':[('FRONT · VARIANT 1',10,'2.5','10× 2.5"  ·  U.2 NVMe',None),
         ('FRONT · VARIANT 2',8,'2.5','8× 2.5"  ·  SAS/SATA',None),
         ('REAR · ADDITIONAL',2,'2.5','2× 2.5"  ·  SAS/SATA  ·  in addition to 8× 2.5" SAS/SATA',None),
         ('FRONT · VARIANT 3',4,'3.5','4× 3.5"  ·  SAS/SATA',None)],
   'el':[('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',10,'2.5','10× 2,5"  ·  U.2 NVMe',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',8,'2.5','8× 2,5"  ·  SAS/SATA',None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  επιπλέον σε 8× 2,5" SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3',4,'3.5','4× 3,5"  ·  SAS/SATA',None)]},
 'ueberblick_alt':{
   'de':'Der Dell PowerEdge R640 ist ein Server im Format 1U Rack aus der Generation 14G.',
   'en':'The Dell PowerEdge R640 is a 1U Rack server from the 14G generation.',
   'el':'Ο Dell PowerEdge R640 είναι διακομιστής σε μορφή 1U Rack της γενιάς 14G.'},
 'ueberblick':{
   'de':'Der Lenovo ThinkSystem SR630 ist ein Server im Format 1U Rack aus der ersten ThinkSystem-Generation.',
   'en':'The Lenovo ThinkSystem SR630 is a 1U Rack server from the first ThinkSystem generation.',
   'el':'Ο Lenovo ThinkSystem SR630 είναι διακομιστής σε μορφή 1U Rack της πρώτης γενιάς ThinkSystem.'},
 'ersetzen':{s:[(ADR_ALT, ADR_NEU), (LINK_ALT, LINK_NEU)] for s in ('de','en','el')},
 'verboten': VERBOTEN,
}

# ---------------------------------------------------------------- SR650 52102
SPECS['52102'] = {
 'sku':'52102', 'vorlage':'50117', 'modellname':'SR650',
 'augenbraue':{s:'Lenovo ThinkSystem · 2U Rack' for s in ('de','en','el')},
 'kacheln':{
   'de':[('Sockel','2'),('Kerne','bis 28 je CPU'),('Speicher','bis 1,5 TB (RDIMM)'),
         ('Laufwerke','bis 24x 2,5"'),('Bauform','2U Rack'),('Garantie','bis 5 Jahre')],
   'en':[('Sockets','2'),('Cores','up to 28 per CPU'),('Memory','up to 1.5 TB (RDIMM)'),
         ('Drives','up to 24x 2.5"'),('Form factor','2U Rack'),('Warranty','up to 5 years')],
   'el':[('Υποδοχές','2'),('Πυρήνες','έως 28 ανά CPU'),('Μνήμη','έως 1,5 TB (RDIMM)'),
         ('Δίσκοι','έως 24x 2,5"'),('Μορφή','2U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen':{
   'de':[['V1'],
         paare(LD, ['2','Intel Xeon Scalable 1. und 2. Gen, bis 28 Kerne je Prozessor','24',
                    'DDR4 RDIMM oder LRDIMM oder 3DS RDIMM, bis 2933 MT/s, ECC',
                    '1,5 TB (RDIMM) · 3 TB (3DS RDIMM)','bis 12 Bänke Intel Optane PMem']),
         ['12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA, '
          'Onboard-NVMe mit Intel VROC','M.2-Bootadapter, 1 oder 2 M.2 SSD'],
         ['bis 6 Steckplätze PCIe 3.0',
          'bis 2 Karten mit doppelter Breite, alternativ bis 4 Karten mit einfacher Breite',
          '2x oder 4x 1GbE RJ-45 oder 2x oder 4x 10GbE RJ-45<br>LOM-Steckplatz<br>'
          'eigener Anschluss für XClarity Controller'],
         ['550 W Platinum, 750 W Platinum, 1.100 W Platinum, 1.600 W Platinum, '
          '750 W Titanium<br>hot-plug, redundant','76,4 cm']],
   'en':[['V1'],
         paare(LE, ['2','Intel Xeon Scalable 1st and 2nd Gen, up to 28 cores per processor','24',
                    'DDR4 RDIMM or LRDIMM or 3DS RDIMM, up to 2933 MT/s, ECC',
                    '1.5 TB (RDIMM) · 3 TB (3DS RDIMM)','up to 12 slots Intel Optane PMem']),
         ['12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA, '
          'onboard NVMe with Intel VROC','M.2 boot adapter, 1 or 2 M.2 SSDs'],
         ['up to 6 PCIe 3.0 slots',
          'up to 2 double-width cards, alternatively up to 4 single-width cards',
          '2x or 4x 1GbE RJ-45 or 2x or 4x 10GbE RJ-45<br>LOM slot<br>'
          'dedicated XClarity Controller port'],
         ['550 W Platinum, 750 W Platinum, 1,100 W Platinum, 1,600 W Platinum, '
          '750 W Titanium<br>hot-plug, redundant','76.4 cm']],
   'el':[['V1'],
         paare(L1, ['2','Intel Xeon Scalable 1ης και 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή','24',
                    'DDR4 RDIMM ή LRDIMM ή 3DS RDIMM, έως 2933 MT/s, ECC',
                    '1,5 TB (RDIMM) · 3 TB (3DS RDIMM)','έως 12 υποδοχές Intel Optane PMem']),
         ['RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s, '
          'ενσωματωμένο NVMe με Intel VROC','Προσαρμογέας εκκίνησης M.2, 1 ή 2 M.2 SSD'],
         ['έως 6 θέσεις PCIe 3.0',
          'έως 2 κάρτες διπλού πλάτους, εναλλακτικά έως 4 κάρτες μονού πλάτους',
          '2x ή 4x 1GbE RJ-45 ή 2x ή 4x 10GbE RJ-45<br>θέση LOM<br>'
          'ξεχωριστή θύρα για XClarity Controller'],
         ['550 W Platinum, 750 W Platinum, 1.100 W Platinum, 1.600 W Platinum, '
          '750 W Titanium<br>hot-plug, redundant','76,4 cm']]},
 'zeichnung':{
   'de':[('VORDERSEITE · VARIANTE 1',24,'2.5','24× 2,5"  ·  SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 2',24,'2.5','24× 2,5"  ·  U.2 NVMe',None),
         ('VORDERSEITE · VARIANTE 3',16,'2.5','16× 2,5"  ·  SAS/SATA',None),
         ('RÜCKSEITE · ZUSÄTZLICH',2,'3.5','2× 3,5"  ·  SAS/SATA  ·  zusätzlich zu 24× 2,5" SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 4',8,'3.5','8× 3,5"  ·  SAS/SATA',None)],
   'en':[('FRONT · VARIANT 1',24,'2.5','24× 2.5"  ·  SAS/SATA',None),
         ('FRONT · VARIANT 2',24,'2.5','24× 2.5"  ·  U.2 NVMe',None),
         ('FRONT · VARIANT 3',16,'2.5','16× 2.5"  ·  SAS/SATA',None),
         ('REAR · ADDITIONAL',2,'3.5','2× 3.5"  ·  SAS/SATA  ·  in addition to 24× 2.5" SAS/SATA',None),
         ('FRONT · VARIANT 4',8,'3.5','8× 3.5"  ·  SAS/SATA',None)],
   'el':[('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',24,'2.5','24× 2,5"  ·  SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',24,'2.5','24× 2,5"  ·  U.2 NVMe',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3',16,'2.5','16× 2,5"  ·  SAS/SATA',None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',2,'3.5','2× 3,5"  ·  SAS/SATA  ·  επιπλέον σε 24× 2,5" SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 4',8,'3.5','8× 3,5"  ·  SAS/SATA',None)]},
 'ueberblick_alt':{
   'de':'Der Dell PowerEdge R740 ist ein Server im Format 2U Rack aus der Generation 14G.',
   'en':'The Dell PowerEdge R740 is a 2U Rack server from the 14G generation.',
   'el':'Ο Dell PowerEdge R740 είναι διακομιστής σε μορφή 2U Rack της γενιάς 14G.'},
 'ueberblick':{
   'de':'Der Lenovo ThinkSystem SR650 ist ein Server im Format 2U Rack aus der ersten ThinkSystem-Generation.',
   'en':'The Lenovo ThinkSystem SR650 is a 2U Rack server from the first ThinkSystem generation.',
   'el':'Ο Lenovo ThinkSystem SR650 είναι διακομιστής σε μορφή 2U Rack της πρώτης γενιάς ThinkSystem.'},
 'ersetzen':{s:[(ADR_ALT, ADR_NEU), (LINK_ALT, LINK_NEU)] for s in ('de','en','el')},
 'verboten': VERBOTEN,
}

# -------------------------------------------------- System x M5 (ohne PMem)
M5D = ('Prozessorsockel','Prozessoren','Speicherbänke','Speichertyp','Speicher maximal')
M5E = ('Processor sockets','Processors','Memory slots','Memory type','Maximum memory')
M5L = ('Υποδοχές επεξεργαστή','Επεξεργαστές','Υποδοχές μνήμης','Τύπος μνήμης','Μέγιστη μνήμη')

SATZ = {
 'de':('Er nimmt zwei Prozessoren auf und bietet 24 Speicherbänke für bis zu 3 TB.',
       'Er nimmt zwei Prozessoren auf und bietet 24 Speicherbänke für bis zu 1,5 TB.'),
 'en':('It takes two processors and offers 24 memory slots for up to 3 TB.',
       'It takes two processors and offers 24 memory slots for up to 1.5 TB.'),
 'el':('Δέχεται δύο επεξεργαστές και διαθέτει 24 υποδοχές μνήμης για έως 3 TB.',
       'Δέχεται δύο επεξεργαστές και διαθέτει 24 υποδοχές μνήμης για έως 1,5 TB.')}

RAID_M5 = {
 'de':'ServeRAID M1215, ServeRAID M5210 (RAID 0/1/10, aufrüstbar auf 5/50/6/60), '
      'N2215 HBA, Onboard-SATA 6 Gbit/s',
 'en':'ServeRAID M1215, ServeRAID M5210 (RAID 0/1/10, upgradable to 5/50/6/60), '
      'N2215 HBA, onboard SATA 6 Gbps',
 'el':'ServeRAID M1215, ServeRAID M5210 (RAID 0/1/10, με αναβάθμιση σε 5/50/6/60), '
      'N2215 HBA, ενσωματωμένο SATA 6 Gbit/s'}
BOOT_M5 = {'de':'nicht vorhanden','en':'not available','el':'δεν διατίθεται'}
NETZ_M5 = {
 'de':'4x 1GbE RJ-45 (BCM5719)<br>ML2-Steckplatz für 10GbE<br>eigener Anschluss für IMM2',
 'en':'4x 1GbE RJ-45 (BCM5719)<br>ML2 slot for 10GbE<br>dedicated IMM2 port',
 'el':'4x 1GbE RJ-45 (BCM5719)<br>θέση ML2 για 10GbE<br>ξεχωριστή θύρα για IMM2'}
PROZ_M5 = {'de':'Intel Xeon E5-2600 v3 und v4, bis 22 Kerne je Prozessor',
           'en':'Intel Xeon E5-2600 v3 and v4, up to 22 cores per processor',
           'el':'Intel Xeon E5-2600 v3 και v4, έως 22 πυρήνες ανά επεξεργαστή'}
TYP_M5 = {'de':'DDR4 RDIMM oder LRDIMM, bis 2400 MT/s, ECC',
          'en':'DDR4 RDIMM or LRDIMM, up to 2400 MT/s, ECC',
          'el':'DDR4 RDIMM ή LRDIMM, έως 2400 MT/s, ECC'}
MAX_M5 = {'de':'768 GB (RDIMM) · 1,5 TB (LRDIMM)','en':'768 GB (RDIMM) · 1.5 TB (LRDIMM)',
          'el':'768 GB (RDIMM) · 1,5 TB (LRDIMM)'}
ANFR = {'de':'auf Anfrage','en':'on request','el':'κατόπιν αιτήματος'}
LAB = {'de':M5D,'en':M5E,'el':M5L}

def m5_zeilen(spr, steckplaetze, netzteile, tiefe):
    return [['M5'],
            paare(LAB[spr], ['2', PROZ_M5[spr], '24', TYP_M5[spr], MAX_M5[spr]]),
            [RAID_M5[spr], BOOT_M5[spr]],
            [steckplaetze[spr], ANFR[spr], NETZ_M5[spr]],
            [netzteile[spr], tiefe[spr]]]

PSU_3550 = {'de':'550 W Platinum, 750 W Platinum, 900 W Platinum, 1.500 W Platinum, '
                 '750 W Titanium, 900 W -48 V DC<br>hot-plug, redundant',
            'en':'550 W Platinum, 750 W Platinum, 900 W Platinum, 1,500 W Platinum, '
                 '750 W Titanium, 900 W -48 V DC<br>hot-plug, redundant',
            'el':'550 W Platinum, 750 W Platinum, 900 W Platinum, 1.500 W Platinum, '
                 '750 W Titanium, 900 W -48 V DC<br>hot-plug, redundant'}
PSU_3650 = {s: PSU_3550[s].replace('750 W Titanium','750 W Titanium, 1.300 W Titanium'
            if s!='en' else '750 W Titanium, 1,300 W Titanium') for s in ('de','en','el')}

SPECS['52103'] = {
 'sku':'52103','vorlage':'50116','modellname':'x3550 M5',
 'augenbraue':{s:'Lenovo System x · 1U Rack' for s in ('de','en','el')},
 'kacheln':{
   'de':[('Sockel','2'),('Kerne','bis 22 je CPU'),('Speicher','bis 768 GB (RDIMM)'),
         ('Laufwerke','bis 10x 2,5"'),('Bauform','1U Rack'),('Garantie','bis 5 Jahre')],
   'en':[('Sockets','2'),('Cores','up to 22 per CPU'),('Memory','up to 768 GB (RDIMM)'),
         ('Drives','up to 10x 2.5"'),('Form factor','1U Rack'),('Warranty','up to 5 years')],
   'el':[('Υποδοχές','2'),('Πυρήνες','έως 22 ανά CPU'),('Μνήμη','έως 768 GB (RDIMM)'),
         ('Δίσκοι','έως 10x 2,5"'),('Μορφή','1U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen':{s: m5_zeilen(s,
     {'de':'bis 4 Steckplätze PCIe 3.0','en':'up to 4 PCIe 3.0 slots','el':'έως 4 θέσεις PCIe 3.0'},
     PSU_3550, {'de':'73,4 cm','en':'73.4 cm','el':'73,4 cm'}) for s in ('de','en','el')},
 'zeichnung':{
   'de':[('VORDERSEITE · VARIANTE 1',10,'2.5','10× 2,5"  ·  SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 2',8,'2.5','8× 2,5"  ·  SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 3',4,'3.5','4× 3,5"  ·  SAS/SATA',None),
         ('RÜCKSEITE · ZUSÄTZLICH',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  zusätzlich zu 10× 2,5" SAS/SATA',None)],
   'en':[('FRONT · VARIANT 1',10,'2.5','10× 2.5"  ·  SAS/SATA',None),
         ('FRONT · VARIANT 2',8,'2.5','8× 2.5"  ·  SAS/SATA',None),
         ('FRONT · VARIANT 3',4,'3.5','4× 3.5"  ·  SAS/SATA',None),
         ('REAR · ADDITIONAL',2,'2.5','2× 2.5"  ·  SAS/SATA  ·  in addition to 10× 2.5" SAS/SATA',None)],
   'el':[('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',10,'2.5','10× 2,5"  ·  SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',8,'2.5','8× 2,5"  ·  SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3',4,'3.5','4× 3,5"  ·  SAS/SATA',None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',2,'2.5','2× 2,5"  ·  SAS/SATA  ·  επιπλέον σε 10× 2,5" SAS/SATA',None)]},
 'ueberblick_alt':{
   'de':'Der Dell PowerEdge R640 ist ein Server im Format 1U Rack aus der Generation 14G.',
   'en':'The Dell PowerEdge R640 is a 1U Rack server from the 14G generation.',
   'el':'Ο Dell PowerEdge R640 είναι διακομιστής σε μορφή 1U Rack της γενιάς 14G.'},
 'ueberblick':{
   'de':'Der Lenovo System x3550 M5 ist ein Server im Format 1U Rack aus der Reihe M5.',
   'en':'The Lenovo System x3550 M5 is a 1U Rack server from the M5 generation.',
   'el':'Ο Lenovo System x3550 M5 είναι διακομιστής σε μορφή 1U Rack της γενιάς M5.'},
 'ersetzen':{s:[(ADR_ALT, ADR_NEU), (LINK_ALT, LINK_NEU), SATZ[s]] for s in ('de','en','el')},
 'verboten': VERBOTEN + ['bis zu 3 TB','up to 3 TB','έως 3 TB'],
}

SPECS['52104'] = dict(SPECS['52103'])
SPECS['52104'].update({
 'sku':'52104','vorlage':'50117','modellname':'x3650 M5',
 'augenbraue':{s:'Lenovo System x · 2U Rack' for s in ('de','en','el')},
 'kacheln':{
   'de':[('Sockel','2'),('Kerne','bis 22 je CPU'),('Speicher','bis 768 GB (RDIMM)'),
         ('Laufwerke','bis 24x 2,5"'),('Bauform','2U Rack'),('Garantie','bis 5 Jahre')],
   'en':[('Sockets','2'),('Cores','up to 22 per CPU'),('Memory','up to 768 GB (RDIMM)'),
         ('Drives','up to 24x 2.5"'),('Form factor','2U Rack'),('Warranty','up to 5 years')],
   'el':[('Υποδοχές','2'),('Πυρήνες','έως 22 ανά CPU'),('Μνήμη','έως 768 GB (RDIMM)'),
         ('Δίσκοι','έως 24x 2,5"'),('Μορφή','2U Rack'),('Εγγύηση','έως 5 έτη')]},
 'zeilen':{s: m5_zeilen(s,
     {'de':'bis 9 Steckplätze PCIe 3.0','en':'up to 9 PCIe 3.0 slots','el':'έως 9 θέσεις PCIe 3.0'},
     PSU_3650, {'de':'75,5 cm','en':'75.5 cm','el':'75,5 cm'}) for s in ('de','en','el')},
 'zeichnung':{
   'de':[('VORDERSEITE · VARIANTE 1',24,'2.5','24× 2,5"  ·  SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 2',16,'2.5','16× 2,5"  ·  SAS/SATA',None),
         ('VORDERSEITE · VARIANTE 3',12,'3.5','12× 3,5"  ·  SAS/SATA',None),
         ('RÜCKSEITE · ZUSÄTZLICH',4,'2.5','4× 2,5"  ·  SAS/SATA  ·  zusätzlich zu 24× 2,5" SAS/SATA',None)],
   'en':[('FRONT · VARIANT 1',24,'2.5','24× 2.5"  ·  SAS/SATA',None),
         ('FRONT · VARIANT 2',16,'2.5','16× 2.5"  ·  SAS/SATA',None),
         ('FRONT · VARIANT 3',12,'3.5','12× 3.5"  ·  SAS/SATA',None),
         ('REAR · ADDITIONAL',4,'2.5','4× 2.5"  ·  SAS/SATA  ·  in addition to 24× 2.5" SAS/SATA',None)],
   'el':[('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1',24,'2.5','24× 2,5"  ·  SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2',16,'2.5','16× 2,5"  ·  SAS/SATA',None),
         ('ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3',12,'3.5','12× 3,5"  ·  SAS/SATA',None),
         ('ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ',4,'2.5','4× 2,5"  ·  SAS/SATA  ·  επιπλέον σε 24× 2,5" SAS/SATA',None)]},
 'ueberblick_alt':{
   'de':'Der Dell PowerEdge R740 ist ein Server im Format 2U Rack aus der Generation 14G.',
   'en':'The Dell PowerEdge R740 is a 2U Rack server from the 14G generation.',
   'el':'Ο Dell PowerEdge R740 είναι διακομιστής σε μορφή 2U Rack της γενιάς 14G.'},
 'ueberblick':{
   'de':'Der Lenovo System x3650 M5 ist ein Server im Format 2U Rack aus der Reihe M5.',
   'en':'The Lenovo System x3650 M5 is a 2U Rack server from the M5 generation.',
   'el':'Ο Lenovo System x3650 M5 είναι διακομιστής σε μορφή 2U Rack της γενιάς M5.'},
})
