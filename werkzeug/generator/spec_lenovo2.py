# -*- coding: utf-8 -*-
"""Sechs weitere Lenovo-Modelle.
Quellen: lp1601 (SR650 V3), lp1280 (SR645), lp1607 (SR645 V3), lp1054 (SR950),
lp1055 (ST550), tips1250 (x3850 X6)."""

ADR_DELL = 'Dell GmbH · Main Airport Center · Unterschweinstiege 10 · 60549 Frankfurt am Main · Deutschland'
ADR_HPE  = ('Hewlett-Packard GmbH · Herrenberger Str. 140 · 71034 Böblingen · Deutschland · '
            'enterprise.kunden@hpe.com · +49 7031 6929793')
ADR_NEU  = 'Lenovo (Slovakia) · Landererova 12 · 811 09 Bratislava · Slovakia'
LINK_DELL = 'https://www.dell.com/de-de/lp/impressum'
LINK_HPE  = 'https://www.hpe.com/de/de/about/impressum.html'
LINK_NEU  = 'https://www.lenovo.com/de/de/legal/impressum/'

LAB5 = {'de':('Prozessorsockel','Prozessoren','Speicherbänke','Speichertyp','Speicher maximal'),
        'en':('Processor sockets','Processors','Memory slots','Memory type','Maximum memory'),
        'el':('Υποδοχές επεξεργαστή','Επεξεργαστές','Υποδοχές μνήμης','Τύπος μνήμης','Μέγιστη μνήμη')}
LAB6 = {s: LAB5[s]+({'de':('Persistenter Speicher',),'en':('Persistent memory',),
                     'el':('Μόνιμη μνήμη',)}[s]) for s in ('de','en','el')}
def paare(spr, labels, werte): return [(l,w) for l,w in zip(labels[spr], werte)]

_ZEILEN = {}
def zeilenzahl(vorlage, spr):
    """Zeilen der Prozessorgruppe dieser Vorlage.

    neubau.beschreibung erwartet bei GLEICHER Zeilenzahl nur den Wert, bei
    ABWEICHENDER das Paar. Wer immer Paare uebergibt, bekommt bei gleicher
    Zeilenzahl "('Prozessorsockel', '2')" in die Zelle. Darum zaehlen.
    """
    if vorlage not in _ZEILEN:
        import json as _j, generator as _G
        v=_j.load(open('/home/claude/hw/vorlage_%s.json'%vorlage))
        _ZEILEN[vorlage]={k: len(_G.beschreibung_zerlegen(t)['technik']['gruppen'][1]['zeilen'])
                          for k,t in v['descriptionTranslated'].items()}
    return _ZEILEN[vorlage][spr]

VERB = ['Dell','PowerEdge','HPE','ProLiant','Hewlett','Smart Array','R660','R760','T440',
        'DL580','Gen10','14G','16G','PERC','HBA355','BOSS','iDRAC','NVDIMM',
        'Unterschweinstiege','Herrenberger','Böblingen','Frankfurt am Main','hpe.com','dell.com']
ANFR = {'de':'auf Anfrage','en':'on request','el':'κατόπιν αιτήματος'}
BOOT_M2 = {'de':'M.2-Bootadapter, 1 oder 2 M.2 SSD','en':'M.2 boot adapter, 1 or 2 M.2 SSDs',
           'el':'Προσαρμογέας εκκίνησης M.2, 1 ή 2 M.2 SSD'}
SPR=('de','en','el')
SPECS={}

def kacheln(sockel, kerne, speicher, laufwerke, bauform):
    K={'de':[('Sockel',sockel['de']),('Kerne',kerne['de']),('Speicher',speicher['de']),
             ('Laufwerke',laufwerke['de']),('Bauform',bauform),('Garantie','bis 5 Jahre')],
       'en':[('Sockets',sockel['en']),('Cores',kerne['en']),('Memory',speicher['en']),
             ('Drives',laufwerke['en']),('Form factor',bauform),('Warranty','up to 5 years')],
       'el':[('Υποδοχές',sockel['el']),('Πυρήνες',kerne['el']),('Μνήμη',speicher['el']),
             ('Δίσκοι',laufwerke['el']),('Μορφή',bauform),('Εγγύηση','έως 5 έτη')]}
    return K

def d3(de,en,el): return {'de':de,'en':en,'el':el}

def ueberblick(modell, bauform_de, bauform_en, gen_de, gen_en, gen_el):
    return (d3('Der Lenovo %s ist ein Server im Format %s aus %s.'%(modell,bauform_de,gen_de),
               'The Lenovo %s is a %s server from %s.'%(modell,bauform_en,gen_en),
               'Ο Lenovo %s είναι διακομιστής σε μορφή %s %s.'%(modell,bauform_en,gen_el)))

ALT = {
 '50129': d3('Der Dell PowerEdge R760 ist ein Server im Format 2U Rack aus der Generation 16G.',
             'The Dell PowerEdge R760 is a 2U Rack server from the 16G generation.',
             'Ο Dell PowerEdge R760 είναι διακομιστής σε μορφή 2U Rack της γενιάς 16G.'),
 '50130': d3('Der Dell PowerEdge R660 ist ein Server im Format 1U Rack aus der Generation 16G.',
             'The Dell PowerEdge R660 is a 1U Rack server from the 16G generation.',
             'Ο Dell PowerEdge R660 είναι διακομιστής σε μορφή 1U Rack της γενιάς 16G.'),
 '51117': d3('Der HPE ProLiant DL580 Gen10 ist ein Server im Format 4U Rack aus der Generation Gen10.',
             'The HPE ProLiant DL580 Gen10 is a 4U Rack server from the Gen10 generation.',
             'Ο HPE ProLiant DL580 Gen10 είναι διακομιστής σε μορφή 4U Rack της γενιάς Gen10.'),
 '50210': d3('Der Dell PowerEdge T440 ist ein Server im Format Tower aus der Generation 14G.',
             'The Dell PowerEdge T440 is a Tower server from the 14G generation.',
             'Ο Dell PowerEdge T440 είναι διακομιστής σε μορφή Tower της γενιάς 14G.'),
}

S2_ALT = {
 'rdimm3ds': d3('Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 4 TB mit '
                'RDIMM-Bausteinen und bis zu 8 TB mit 3DS-RDIMM.',
                'It takes two processors and offers 32 memory slots for up to 4 TB with RDIMM '
                'modules and up to 8 TB with 3DS RDIMM.',
                'Δέχεται δύο επεξεργαστές και διαθέτει 32 υποδοχές μνήμης για έως 4 TB με μονάδες '
                'RDIMM και έως 8 TB με 3DS RDIMM.'),
 'vier48':   d3('Er nimmt vier Prozessoren auf und bietet 48 Speicherbänke für bis zu 6 TB.',
                'It takes four processors and offers 48 memory slots for up to 6 TB.',
                'Δέχεται τέσσερις επεξεργαστές και διαθέτει 48 υποδοχές μνήμης για έως 6 TB.'),
 'zwei16':   d3('Er nimmt zwei Prozessoren auf und bietet 16 Speicherbänke für bis zu 1 TB.',
                'It takes two processors and offers 16 memory slots for up to 1 TB.',
                'Δέχεται δύο επεξεργαστές και διαθέτει 16 υποδοχές μνήμης για έως 1 TB.')}

def s2(anz_de, anz_en, anz_el, baenke, menge_de, menge_en, menge_el):
    return d3('Er nimmt %s Prozessoren auf und bietet %d Speicherbänke für bis zu %s.'%(anz_de,baenke,menge_de),
              'It takes %s processors and offers %d memory slots for up to %s.'%(anz_en,baenke,menge_en),
              'Δέχεται %s επεξεργαστές και διαθέτει %d υποδοχές μνήμης για έως %s.'%(anz_el,baenke,menge_el))

def ers(adr, alt_schluessel, neu_satz):
    a=S2_ALT[alt_schluessel]
    link = LINK_HPE if adr is ADR_HPE else LINK_DELL
    return {s: [(adr, ADR_NEU), (link, LINK_NEU), (a[s], neu_satz[s])] for s in SPR}

# ------------------------------------------------------------ SR650 V3 52105
SPECS['52105']={
 'sku':'52105','vorlage':'50129','modellname':'SR650 V3',
 'augenbraue':{s:'Lenovo ThinkSystem · 2U Rack' for s in SPR},
 'kacheln':kacheln(d3('2','2','2'), d3('bis 64 je CPU','up to 64 per CPU','έως 64 ανά CPU'),
                   d3('bis 8 TB','up to 8 TB','έως 8 TB'),
                   d3('bis 24x 2,5"','up to 24x 2.5"','έως 24x 2,5"'), '2U Rack'),
 'zeilen':{s:[['V3'],
   paare(s, LAB5, ['2',
     {'de':'Intel Xeon Scalable 4. und 5. Gen, bis 64 Kerne je Prozessor',
      'en':'Intel Xeon Scalable 4th and 5th Gen, up to 64 cores per processor',
      'el':'Intel Xeon Scalable 4ης και 5ης γενιάς, έως 64 πυρήνες ανά επεξεργαστή'}[s], '32',
     {'de':'DDR5 RDIMM oder 3DS RDIMM, bis 5600 MT/s, ECC',
      'en':'DDR5 RDIMM or 3DS RDIMM, up to 5600 MT/s, ECC',
      'el':'DDR5 RDIMM ή 3DS RDIMM, έως 5600 MT/s, ECC'}[s], '8 TB']),
   [{'de':'Onboard-SATA und Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID, NVMe-Retimer-Adapter',
     'en':'Onboard SATA and onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID, NVMe retimer adapter',
     'el':'Ενσωματωμένο SATA και NVMe με Intel VROC, RAID SAS/SATA 12 Gbit/s, προσαρμογέας NVMe retimer'}[s],
    BOOT_M2[s]],
   [{'de':'PCIe 5.0 und PCIe 4.0','en':'PCIe 5.0 and PCIe 4.0','el':'PCIe 5.0 και PCIe 4.0'}[s],
    ANFR[s],
    {'de':'OCP 3.0 mit PCIe 5.0 x16<br>1, 10, 25 oder 100 GbE<br>eigener Anschluss für XClarity Controller 2',
     'en':'OCP 3.0 with PCIe 5.0 x16<br>1, 10, 25 or 100 GbE<br>dedicated XClarity Controller 2 port',
     'el':'OCP 3.0 με PCIe 5.0 x16<br>1, 10, 25 ή 100 GbE<br>ξεχωριστή θύρα για XClarity Controller 2'}[s]],
   [{'de':'750 W, 1.100 W, 1.800 W, 2.400 W und 2.600 W, Platinum oder Titanium<br>hot-plug, redundant',
     'en':'750 W, 1,100 W, 1,800 W, 2,400 W and 2,600 W, Platinum or Titanium<br>hot-plug, redundant',
     'el':'750 W, 1.100 W, 1.800 W, 2.400 W και 2.600 W, Platinum ή Titanium<br>hot-plug, redundant'}[s],
    {'de':'76,6 cm','en':'76.6 cm','el':'76,6 cm'}[s]]] for s in SPR},
 'zeichnung':{s:[
   ({'de':'VORDERSEITE · VARIANTE 1','en':'FRONT · VARIANT 1','el':'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 1'}[s],
    24,'2.5',{'de':'24× 2,5"  ·  SAS/SATA/NVMe','en':'24× 2.5"  ·  SAS/SATA/NVMe','el':'24× 2,5"  ·  SAS/SATA/NVMe'}[s],None),
   ({'de':'VORDERSEITE · VARIANTE 2','en':'FRONT · VARIANT 2','el':'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 2'}[s],
    16,'2.5',{'de':'16× 2,5"  ·  SAS/SATA/NVMe','en':'16× 2.5"  ·  SAS/SATA/NVMe','el':'16× 2,5"  ·  SAS/SATA/NVMe'}[s],None),
   ({'de':'VORDERSEITE · VARIANTE 3','en':'FRONT · VARIANT 3','el':'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ 3'}[s],
    12,'3.5',{'de':'12× 3,5"  ·  SAS/SATA','en':'12× 3.5"  ·  SAS/SATA','el':'12× 3,5"  ·  SAS/SATA'}[s],None),
   ({'de':'RÜCKSEITE · ZUSÄTZLICH','en':'REAR · ADDITIONAL','el':'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ'}[s],
    4,'2.5',{'de':'4× 2,5"  ·  SAS/SATA/NVMe  ·  zusätzlich zu 24× 2,5" SAS/SATA/NVMe',
             'en':'4× 2.5"  ·  SAS/SATA/NVMe  ·  in addition to 24× 2.5" SAS/SATA/NVMe',
             'el':'4× 2,5"  ·  SAS/SATA/NVMe  ·  επιπλέον σε 24× 2,5" SAS/SATA/NVMe'}[s],None)] for s in SPR},
 'ueberblick_alt':ALT['50129'],
 'ueberblick':ueberblick('ThinkSystem SR650 V3','2U Rack','2U Rack',
                         'der dritten ThinkSystem-Generation','the third ThinkSystem generation',
                         'της τρίτης γενιάς ThinkSystem'),
 'ersetzen':ers(ADR_DELL,'rdimm3ds', s2('zwei','two','δύο',32,'8 TB','8 TB','8 TB')),
 'verboten':VERB+['4 TB mit RDIMM','4 TB with RDIMM','4 TB με μονάδες'],
}

def zchn(eintraege):
    """eintraege: Liste von (art, anzahl, zoll, text_d3) mit art in V1..V9, ZUS, RUECK"""
    UEB={'V':{'de':'VORDERSEITE · VARIANTE %d','en':'FRONT · VARIANT %d','el':'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ %d'},
         'R':{'de':'RÜCKSEITE · ZUSÄTZLICH','en':'REAR · ADDITIONAL','el':'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ'}}
    aus={}
    for s in SPR:
        zeile=[]
        for art, anzahl, zoll, txt in eintraege:
            kopf = UEB['R'][s] if art=='R' else UEB['V'][s] % int(art[1:])
            zeile.append((kopf, anzahl, zoll, txt[s], None))
        aus[s]=zeile
    return aus

def bau(sku, vorlage, modell, augenbraue, gen, kach, g1, g3, g4, g5,
        zeichnung, ueberb, adr, s2key, s2neu, labels=LAB5, extra_verb=()):
    return {'sku':sku,'vorlage':vorlage,'modellname':modell,
      'augenbraue':{s:augenbraue for s in SPR},
      'kacheln':kach,
      'zeilen':{s:[[gen], (lambda w: w if len(w)==zeilenzahl(vorlage,s) else paare(s,labels,w))(
                         [x[s] if isinstance(x,dict) else x for x in g1]),
                   [x[s] if isinstance(x,dict) else x for x in g3],
                   [x[s] if isinstance(x,dict) else x for x in g4],
                   [x[s] if isinstance(x,dict) else x for x in g5]] for s in SPR},
      'zeichnung':zeichnung, 'ueberblick_alt':ALT[vorlage], 'ueberblick':ueberb,
      'ersetzen':ers(adr, s2key, s2neu), 'verboten':VERB+list(extra_verb)}

NETZ_OCP4 = d3('OCP 3.0 mit PCIe 4.0 x16<br>1, 10 oder 25 GbE<br>eigener Anschluss für XClarity Controller',
               'OCP 3.0 with PCIe 4.0 x16<br>1, 10 or 25 GbE<br>dedicated XClarity Controller port',
               'OCP 3.0 με PCIe 4.0 x16<br>1, 10 ή 25 GbE<br>ξεχωριστή θύρα για XClarity Controller')
NETZ_OCP5 = d3('OCP 3.0 mit PCIe 5.0 x16<br>1, 10 oder 25 GbE<br>eigener Anschluss für XClarity Controller',
               'OCP 3.0 with PCIe 5.0 x16<br>1, 10 or 25 GbE<br>dedicated XClarity Controller port',
               'OCP 3.0 με PCIe 5.0 x16<br>1, 10 ή 25 GbE<br>ξεχωριστή θύρα για XClarity Controller')
PSU_SR645 = d3('500 W, 750 W, 1.100 W und 1.800 W, Platinum oder Titanium<br>hot-plug, redundant',
               '500 W, 750 W, 1,100 W and 1,800 W, Platinum or Titanium<br>hot-plug, redundant',
               '500 W, 750 W, 1.100 W και 1.800 W, Platinum ή Titanium<br>hot-plug, redundant')

# ------------------------------------------------------------- SR645 52106
SPECS['52106']=bau('52106','50130','SR645','Lenovo ThinkSystem · 1U Rack','V1',
 kacheln(d3('2','2','2'), d3('bis 64 je CPU','up to 64 per CPU','έως 64 ανά CPU'),
         d3('bis 8 TB','up to 8 TB','έως 8 TB'), d3('bis 10x 2,5"','up to 10x 2.5"','έως 10x 2,5"'),'1U Rack'),
 ['2', d3('AMD EPYC 7002 und 7003, bis 64 Kerne je Prozessor',
          'AMD EPYC 7002 and 7003, up to 64 cores per processor',
          'AMD EPYC 7002 και 7003, έως 64 πυρήνες ανά επεξεργαστή'), '32',
  d3('DDR4 RDIMM oder 3DS RDIMM, bis 3200 MT/s, ECC','DDR4 RDIMM or 3DS RDIMM, up to 3200 MT/s, ECC',
     'DDR4 RDIMM ή 3DS RDIMM, έως 3200 MT/s, ECC'), '8 TB'],
 [d3('RAID 530-8i und 530-16i (ohne Cache), 12-Gbit/s-SAS/SATA-RAID, Onboard-NVMe, Onboard-SATA',
     'RAID 530-8i and 530-16i (cacheless), 12 Gbps SAS/SATA RAID, onboard NVMe, onboard SATA',
     'RAID 530-8i και 530-16i (χωρίς cache), RAID SAS/SATA 12 Gbit/s, ενσωματωμένο NVMe και SATA'), BOOT_M2],
 [d3('bis 3 Steckplätze PCIe 4.0 plus OCP-Steckplatz','up to 3 PCIe 4.0 slots plus OCP slot',
     'έως 3 θέσεις PCIe 4.0 και θέση OCP'), ANFR, NETZ_OCP4],
 [PSU_SR645, d3('77,3 cm','77.3 cm','77,3 cm')],
 zchn([('V1',10,'2.5',d3('10× 2,5"  ·  SAS/SATA/NVMe','10× 2.5"  ·  SAS/SATA/NVMe','10× 2,5"  ·  SAS/SATA/NVMe')),
       ('V2',8,'2.5',d3('8× 2,5"  ·  SAS/SATA','8× 2.5"  ·  SAS/SATA','8× 2,5"  ·  SAS/SATA')),
       ('V3',4,'3.5',d3('4× 3,5"  ·  SAS/SATA','4× 3.5"  ·  SAS/SATA','4× 3,5"  ·  SAS/SATA'))]),
 ueberblick('ThinkSystem SR645','1U Rack','1U Rack','der ersten ThinkSystem-Generation',
            'the first ThinkSystem generation','της πρώτης γενιάς ThinkSystem'),
 ADR_DELL,'rdimm3ds', s2('zwei','two','δύο',32,'8 TB','8 TB','8 TB'),
 extra_verb=['4 TB mit RDIMM','4 TB with RDIMM','4 TB με μονάδες'])

# ---------------------------------------------------------- SR645 V3 52107
SPECS['52107']=bau('52107','50130','SR645 V3','Lenovo ThinkSystem · 1U Rack','V3',
 kacheln(d3('2','2','2'), d3('bis 160 je CPU','up to 160 per CPU','έως 160 ανά CPU'),
         d3('bis 6 TB','up to 6 TB','έως 6 TB'), d3('bis 10x 2,5"','up to 10x 2.5"','έως 10x 2,5"'),'1U Rack'),
 ['2', d3('AMD EPYC 9004 und 9005, bis 160 Kerne je Prozessor',
          'AMD EPYC 9004 and 9005, up to 160 cores per processor',
          'AMD EPYC 9004 και 9005, έως 160 πυρήνες ανά επεξεργαστή'), '24',
  d3('DDR5 RDIMM oder 3DS RDIMM, bis 6400 MT/s, ECC','DDR5 RDIMM or 3DS RDIMM, up to 6400 MT/s, ECC',
     'DDR5 RDIMM ή 3DS RDIMM, έως 6400 MT/s, ECC'), '6 TB'],
 [d3('12-Gbit/s-SAS/SATA-RAID mit 8, 16 oder 32 Anschlüssen, NVMe-Retimer-Adapter, Onboard-NVMe, Onboard-SATA',
     '12 Gbps SAS/SATA RAID with 8, 16 or 32 ports, NVMe retimer adapter, onboard NVMe, onboard SATA',
     'RAID SAS/SATA 12 Gbit/s με 8, 16 ή 32 θύρες, προσαρμογέας NVMe retimer, ενσωματωμένο NVMe και SATA'), BOOT_M2],
 [d3('bis 5 Steckplätze, 3 hinten und 2 vorn, plus OCP 3.0','up to 5 slots, 3 at the rear and 2 at the front, plus OCP 3.0',
     'έως 5 θέσεις, 3 πίσω και 2 εμπρός, και OCP 3.0'), ANFR, NETZ_OCP5],
 [PSU_SR645, d3('77,3 cm','77.3 cm','77,3 cm')],
 zchn([('V1',10,'2.5',d3('10× 2,5"  ·  SAS/SATA/NVMe','10× 2.5"  ·  SAS/SATA/NVMe','10× 2,5"  ·  SAS/SATA/NVMe')),
       ('V2',8,'2.5',d3('8× 2,5"  ·  SAS/SATA','8× 2.5"  ·  SAS/SATA','8× 2,5"  ·  SAS/SATA')),
       ('V3',4,'2.5',d3('4× 2,5"  ·  SAS/SATA/NVMe','4× 2.5"  ·  SAS/SATA/NVMe','4× 2,5"  ·  SAS/SATA/NVMe')),
       ('V4',4,'3.5',d3('4× 3,5"  ·  SAS/SATA','4× 3.5"  ·  SAS/SATA','4× 3,5"  ·  SAS/SATA'))]),
 ueberblick('ThinkSystem SR645 V3','1U Rack','1U Rack','der dritten ThinkSystem-Generation',
            'the third ThinkSystem generation','της τρίτης γενιάς ThinkSystem'),
 ADR_DELL,'rdimm3ds', s2('zwei','two','δύο',24,'6 TB','6 TB','6 TB'),
 extra_verb=['4 TB mit RDIMM','4 TB with RDIMM','4 TB με μονάδες','32 Speicherbänke','32 memory slots'])

# -------------------------------------------------------------- SR950 52108
SPECS['52108']=bau('52108','51117','SR950','Lenovo ThinkSystem · 4U Rack','V1',
 kacheln(d3('bis 8','up to 8','έως 8'), d3('bis 28 je CPU','up to 28 per CPU','έως 28 ανά CPU'),
         d3('bis 24 TB','up to 24 TB','έως 24 TB'), d3('bis 24x 2,5"','up to 24x 2.5"','έως 24x 2,5"'),'4U Rack'),
 [d3('bis 8','up to 8','έως 8'),
  d3('Intel Xeon Scalable 2. Gen, bis 28 Kerne je Prozessor','Intel Xeon Scalable 2nd Gen, up to 28 cores per processor',
     'Intel Xeon Scalable 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή'), '96',
  d3('DDR4 RDIMM oder LRDIMM oder 3DS RDIMM, bis 2933 MT/s, ECC',
     'DDR4 RDIMM or LRDIMM or 3DS RDIMM, up to 2933 MT/s, ECC',
     'DDR4 RDIMM ή LRDIMM ή 3DS RDIMM, έως 2933 MT/s, ECC'),
  d3('24 TB (96× 256 GB 3DS RDIMM)','24 TB (96× 256 GB 3DS RDIMM)','24 TB (96× 256 GB 3DS RDIMM)'),
  d3('bis 48 Bänke Intel Optane PMem','up to 48 slots Intel Optane PMem','έως 48 υποδοχές Intel Optane PMem')],
 [d3('RAID 530i (ohne Cache), RAID 730-8i mit 1 GB Cache, RAID 730-8i mit 2 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA',
     'RAID 530i (cacheless), RAID 730-8i with 1 GB cache, RAID 730-8i with 2 GB flash cache, 12 Gbps SAS/SATA HBA',
     'RAID 530i (χωρίς cache), RAID 730-8i με 1 GB cache, RAID 730-8i με 2 GB flash cache, HBA SAS/SATA 12 Gbit/s')],
 [d3('bis 17 Steckplätze PCIe 3.0','up to 17 PCIe 3.0 slots','έως 17 θέσεις PCIe 3.0'), ANFR,
  d3('2x oder 4x 1GbE oder 2x oder 4x 10GbE (Intel X722)<br>LOM-Adapter<br>eigener Anschluss für XClarity Controller',
     '2x or 4x 1GbE or 2x or 4x 10GbE (Intel X722)<br>LOM adapter<br>dedicated XClarity Controller port',
     '2x ή 4x 1GbE ή 2x ή 4x 10GbE (Intel X722)<br>προσαρμογέας LOM<br>ξεχωριστή θύρα για XClarity Controller')],
 [d3('1.100 W Platinum, 1.600 W Platinum<br>bis vier, hot-plug, redundant',
     '1,100 W Platinum, 1,600 W Platinum<br>up to four, hot-plug, redundant',
     '1.100 W Platinum, 1.600 W Platinum<br>έως τέσσερα, hot-plug, redundant'),
  d3('85,1 cm','85.1 cm','85,1 cm')],
 zchn([('V1',24,'2.5',d3('24× 2,5"  ·  SAS/SATA  ·  bis 12 davon NVMe','24× 2.5"  ·  SAS/SATA  ·  up to 12 of them NVMe',
                         '24× 2,5"  ·  SAS/SATA  ·  έως 12 εξ αυτών NVMe'))]),
 ueberblick('ThinkSystem SR950','4U Rack','4U Rack','der ersten ThinkSystem-Generation',
            'the first ThinkSystem generation','της πρώτης γενιάς ThinkSystem'),
 ADR_HPE,'vier48', s2('bis zu acht','up to eight','έως οκτώ',96,'24 TB','24 TB','24 TB'),
 labels=LAB6, extra_verb=['48 Speicherbänke','48 memory slots','vier Prozessoren','four processors'])

# ----------------------------------------------------------- x3850 X6 52109
SPECS['52109']=bau('52109','51117','x3850 X6','Lenovo System x · 4U Rack','X6',
 kacheln(d3('bis 4','up to 4','έως 4'), d3('4 bis 24 je CPU','4 to 24 per CPU','4 έως 24 ανά CPU'),
         d3('bis 3 TB (RDIMM)','up to 3 TB (RDIMM)','έως 3 TB (RDIMM)'),
         d3('bis 8x 2,5"','up to 8x 2.5"','έως 8x 2,5"'),'4U Rack'),
 [d3('bis 4','up to 4','έως 4'),
  d3('Intel Xeon E7-4800 v4 und E7-8800 v4, 4 bis 24 Kerne je Prozessor',
     'Intel Xeon E7-4800 v4 and E7-8800 v4, 4 to 24 cores per processor',
     'Intel Xeon E7-4800 v4 και E7-8800 v4, 4 έως 24 πυρήνες ανά επεξεργαστή'), '96',
  d3('DDR4 RDIMM oder LRDIMM oder 3DS RDIMM, bis 1866 MT/s, ECC',
     'DDR4 RDIMM or LRDIMM or 3DS RDIMM, up to 1866 MT/s, ECC',
     'DDR4 RDIMM ή LRDIMM ή 3DS RDIMM, έως 1866 MT/s, ECC'),
  d3('3 TB (RDIMM) · 6 TB (LRDIMM) · 12 TB (3DS RDIMM)','3 TB (RDIMM) · 6 TB (LRDIMM) · 12 TB (3DS RDIMM)',
     '3 TB (RDIMM) · 6 TB (LRDIMM) · 12 TB (3DS RDIMM)')],
 [d3('ServeRAID im Storage Book, 12-Gbit/s-SAS/SATA-RAID, 12-Gbit/s-SAS/SATA-HBA',
     'ServeRAID in the Storage Book, 12 Gbps SAS/SATA RAID, 12 Gbps SAS/SATA HBA',
     'ServeRAID στο Storage Book, RAID SAS/SATA 12 Gbit/s, HBA SAS/SATA 12 Gbit/s')],
 [d3('bis 11 Steckplätze PCIe 3.0 plus ML2-Steckplatz','up to 11 PCIe 3.0 slots plus ML2 slot',
     'έως 11 θέσεις PCIe 3.0 και θέση ML2'), ANFR,
  d3('ML2-Steckplatz für 2x 10GbE oder 4x 1GbE<br>eigener Anschluss für IMM2',
     'ML2 slot for 2x 10GbE or 4x 1GbE<br>dedicated IMM2 port',
     'Θέση ML2 για 2x 10GbE ή 4x 1GbE<br>ξεχωριστή θύρα για IMM2')],
 [d3('900 W Platinum, 1.400 W Platinum<br>bis vier, hot-plug, redundant; 750 W -48 V DC',
     '900 W Platinum, 1,400 W Platinum<br>up to four, hot-plug, redundant; 750 W -48 V DC',
     '900 W Platinum, 1.400 W Platinum<br>έως τέσσερα, hot-plug, redundant· 750 W -48 V DC'),
  d3('80,4 cm','80.4 cm','80,4 cm')],
 zchn([('V1',8,'2.5',d3('8× 2,5"  ·  SAS/SATA','8× 2.5"  ·  SAS/SATA','8× 2,5"  ·  SAS/SATA')),
       ('V2',16,'1.8',d3('16× 1,8"  ·  SSD','16× 1.8"  ·  SSD','16× 1,8"  ·  SSD')),
       ('V3',4,'2.5',d3('4× 2,5"  ·  NVMe','4× 2.5"  ·  NVMe','4× 2,5"  ·  NVMe'))]),
 ueberblick('System x3850 X6','4U Rack','4U Rack','der Reihe X6','the X6 generation','της γενιάς X6'),
 ADR_HPE,'vier48', s2('vier','four','τέσσερις',96,'3 TB mit RDIMM-Bausteinen und bis zu 12 TB mit 3DS-RDIMM',
                      '3 TB with RDIMM modules and up to 12 TB with 3DS RDIMM',
                      '3 TB με μονάδες RDIMM και έως 12 TB με 3DS RDIMM'),
 extra_verb=['48 Speicherbänke','48 memory slots'])

# -------------------------------------------------------------- ST550 52201
SPECS['52201']=bau('52201','50210','ST550','Lenovo ThinkSystem · Tower','V1',
 kacheln(d3('2','2','2'), d3('bis 28 je CPU','up to 28 per CPU','έως 28 ανά CPU'),
         d3('bis 768 GB','up to 768 GB','έως 768 GB'), d3('bis 20x 2,5"','up to 20x 2.5"','έως 20x 2,5"'),'Tower'),
 ['2', d3('Intel Xeon Scalable 1. und 2. Gen, bis 28 Kerne je Prozessor',
          'Intel Xeon Scalable 1st and 2nd Gen, up to 28 cores per processor',
          'Intel Xeon Scalable 1ης και 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή'), '12',
  d3('DDR4 RDIMM oder LRDIMM, bis 2933 MT/s, ECC','DDR4 RDIMM or LRDIMM, up to 2933 MT/s, ECC',
     'DDR4 RDIMM ή LRDIMM, έως 2933 MT/s, ECC'), '768 GB'],
 [d3('Onboard-SATA 6 Gbit/s (AHCI und Intel RSTe), 12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA',
     'Onboard SATA 6 Gbps (AHCI and Intel RSTe), 12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA',
     'Ενσωματωμένο SATA 6 Gbit/s (AHCI και Intel RSTe), RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s'),
  d3('M.2-Adapter','M.2 adapter','Προσαρμογέας M.2')],
 [d3('bis 6 Steckplätze PCIe 3.0','up to 6 PCIe 3.0 slots','έως 6 θέσεις PCIe 3.0'), ANFR,
  d3('2x 1GbE RJ-45 (Intel X722)<br>eigener Anschluss für XClarity Controller',
     '2x 1GbE RJ-45 (Intel X722)<br>dedicated XClarity Controller port',
     '2x 1GbE RJ-45 (Intel X722)<br>ξεχωριστή θύρα για XClarity Controller')],
 [d3('550 W, 750 W und 1.100 W Platinum, 750 W Titanium, 450 W fest<br>hot-plug, redundant',
     '550 W, 750 W and 1,100 W Platinum, 750 W Titanium, 450 W fixed<br>hot-plug, redundant',
     '550 W, 750 W και 1.100 W Platinum, 750 W Titanium, 450 W σταθερό<br>hot-plug, redundant'),
  d3('66,0 cm','66.0 cm','66,0 cm')],
 zchn([('V1',20,'2.5',d3('20× 2,5"  ·  SAS/SATA','20× 2.5"  ·  SAS/SATA','20× 2,5"  ·  SAS/SATA')),
       ('V2',16,'2.5',d3('16× 2,5"  ·  SAS/SATA','16× 2.5"  ·  SAS/SATA','16× 2,5"  ·  SAS/SATA')),
       ('V3',8,'2.5',d3('8× 2,5"  ·  SAS/SATA','8× 2.5"  ·  SAS/SATA','8× 2,5"  ·  SAS/SATA')),
       ('V4',8,'3.5',d3('8× 3,5"  ·  SAS/SATA','8× 3.5"  ·  SAS/SATA','8× 3,5"  ·  SAS/SATA')),
       ('V5',4,'3.5',d3('4× 3,5"  ·  SAS/SATA','4× 3.5"  ·  SAS/SATA','4× 3,5"  ·  SAS/SATA'))]),
 ueberblick('ThinkSystem ST550','Tower','Tower','der ersten ThinkSystem-Generation',
            'the first ThinkSystem generation','της πρώτης γενιάς ThinkSystem'),
 ADR_DELL,'zwei16', s2('zwei','two','δύο',12,'768 GB','768 GB','768 GB'),
 extra_verb=['16 Speicherbänke','16 memory slots','16 υποδοχές μνήμης'])
