# -*- coding: utf-8 -*-
"""Dreizehn Fujitsu-PRIMERGY-Modelle.

Quelle aller Werte: die oeffentlichen Datenblaetter unter
sp.ts.fujitsu.com/dmsp/Publications/public/ds-py-<modell>-<gen>.pdf,
ausgelesen mit fujitsu/lesen.py. Einzelheiten und die Fallen in
claude/fujitsu-modelldaten.md.

**Besonderheit gegenueber Lenovo:** Der Impressumsverweis im GPSR-Kasten wird
nicht ersetzt, sondern ENTFERNT. Fujitsu hat keine passende Impressumsseite
mehr: der von Fsas selbst verlinkte /eu/imprint/ ist tot, und das lebende
Fujitsu-Impressum gehoert der Fujitsu Germany GmbH -- einer anderen
Gesellschaft als dem Serverhersteller. Entscheidung von Stergios am 13.12.:
lieber eine Luecke als ein falscher Verweis.
"""

ADR_DELL = 'Dell GmbH · Main Airport Center · Unterschweinstiege 10 · 60549 Frankfurt am Main · Deutschland'
ADR_HPE  = ('Hewlett-Packard GmbH · Herrenberger Str. 140 · 71034 Böblingen · Deutschland · '
            'enterprise.kunden@hpe.com · +49 7031 6929793')
ADR_NEU  = ('Fsas Technologies GmbH (vormals Fujitsu Technology Solutions GmbH) · '
            'Mies-van-der-Rohe-Straße 8 · 80807 München · Deutschland')

_A = ('<a href="%s" rel="noopener noreferrer" style="color:#23B8A6;text-decoration:none;'
      'font-weight:500;" target="_blank">%s</a>')
_TXT = {'de': 'Herstellerhinweise anzeigen →', 'en': 'View manufacturer information →',
        'el': 'Προβολή πληροφοριών κατασκευαστή →'}
LINK_A = {'dell': {s: _A % ('https://www.dell.com/de-de/lp/impressum', _TXT[s]) for s in _TXT},
          'hpe':  {s: _A % ('https://www.hpe.com/de/de/about/impressum.html', _TXT[s]) for s in _TXT}}

SPR = ('de', 'en', 'el')
LAB5 = {'de': ('Prozessorsockel', 'Prozessoren', 'Speicherbänke', 'Speichertyp', 'Speicher maximal'),
        'en': ('Processor sockets', 'Processors', 'Memory slots', 'Memory type', 'Maximum memory'),
        'el': ('Υποδοχές επεξεργαστή', 'Επεξεργαστές', 'Υποδοχές μνήμης', 'Τύπος μνήμης', 'Μέγιστη μνήμη')}
LAB6 = {s: LAB5[s] + ({'de': ('Persistenter Speicher',), 'en': ('Persistent memory',),
                       'el': ('Μόνιμη μνήμη',)}[s]) for s in SPR}
def paare(spr, labels, werte): return [(l, w) for l, w in zip(labels[spr], werte)]

_ZEILEN = {}
def zeilenzahl(vorlage, spr):
    """Wie viele Zeilen hat die Prozessorgruppe dieser Vorlage?

    **Wichtig:** neubau.beschreibung erwartet bei GLEICHER Zeilenzahl nur den
    Wert, bei ABWEICHENDER das Paar (Beschriftung, Wert). Wer immer Paare
    uebergibt, bekommt bei gleicher Zeilenzahl das Paar als Text in die Zelle:
    "('Prozessorsockel', '1')". Deshalb wird hier gezaehlt statt geraten.
    """
    if vorlage not in _ZEILEN:
        import json as _j, generator as _G
        v = _j.load(open('/home/claude/hw/vorlage_%s.json' % vorlage))
        _ZEILEN[vorlage] = {k: len(_G.beschreibung_zerlegen(t)['technik']['gruppen'][1]['zeilen'])
                            for k, t in v['descriptionTranslated'].items()}
    return _ZEILEN[vorlage][spr]

VERB = ['Dell', 'PowerEdge', 'HPE', 'ProLiant', 'Hewlett', 'Smart Array', 'R640', 'R740',
        'R660', 'R760', 'T440', 'DL580', 'Gen10', '14G', '16G', 'PERC', 'HBA355', 'HBA330',
        'BOSS', 'iDRAC', 'NVDIMM', 'Unterschweinstiege', 'Herrenberger', 'Böblingen',
        'Frankfurt am Main', 'hpe.com', 'dell.com']

ANFR = {'de': 'auf Anfrage', 'en': 'on request', 'el': 'κατόπιν αιτήματος'}
BOOT = {'de': 'M.2-Bootadapter (PDUAL), 1 oder 2 M.2 SSD',
        'en': 'M.2 boot adapter (PDUAL), 1 or 2 M.2 SSDs',
        'el': 'Προσαρμογέας εκκίνησης M.2 (PDUAL), 1 ή 2 M.2 SSD'}
IRMC = {'de': 'eigener Anschluss für iRMC', 'en': 'dedicated iRMC port',
        'el': 'ξεχωριστή θύρα για iRMC'}
SPECS = {}

def d3(de, en, el): return {'de': de, 'en': en, 'el': el}

def kacheln(sockel, kerne, speicher, laufwerke, bauform):
    return {'de': [('Sockel', sockel['de']), ('Kerne', kerne['de']), ('Speicher', speicher['de']),
                   ('Laufwerke', laufwerke['de']), ('Bauform', bauform), ('Garantie', 'bis 5 Jahre')],
            'en': [('Sockets', sockel['en']), ('Cores', kerne['en']), ('Memory', speicher['en']),
                   ('Drives', laufwerke['en']), ('Form factor', bauform), ('Warranty', 'up to 5 years')],
            'el': [('Υποδοχές', sockel['el']), ('Πυρήνες', kerne['el']), ('Μνήμη', speicher['el']),
                   ('Δίσκοι', laufwerke['el']), ('Μορφή', bauform), ('Εγγύηση', 'έως 5 έτη')]}

def ueberblick(modell, bauform_de, bauform_en, gen):
    return d3('Der Fujitsu PRIMERGY %s ist ein Server im Format %s aus der Reihe %s.' % (modell, bauform_de, gen),
              'The Fujitsu PRIMERGY %s is a %s server from the %s generation.' % (modell, bauform_en, gen),
              'Ο Fujitsu PRIMERGY %s είναι διακομιστής σε μορφή %s της γενιάς %s.' % (modell, bauform_en, gen))

ALT = {
 '50116': d3('Der Dell PowerEdge R640 ist ein Server im Format 1U Rack aus der Generation 14G.',
             'The Dell PowerEdge R640 is a 1U Rack server from the 14G generation.',
             'Ο Dell PowerEdge R640 είναι διακομιστής σε μορφή 1U Rack της γενιάς 14G.'),
 '50117': d3('Der Dell PowerEdge R740 ist ein Server im Format 2U Rack aus der Generation 14G.',
             'The Dell PowerEdge R740 is a 2U Rack server from the 14G generation.',
             'Ο Dell PowerEdge R740 είναι διακομιστής σε μορφή 2U Rack της γενιάς 14G.'),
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
 'zwei24':   d3('Er nimmt zwei Prozessoren auf und bietet 24 Speicherbänke für bis zu 3 TB.',
                'It takes two processors and offers 24 memory slots for up to 3 TB.',
                'Δέχεται δύο επεξεργαστές και διαθέτει 24 υποδοχές μνήμης για έως 3 TB.'),
 'zwei32':   d3('Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 4 TB mit '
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

def s2(anz_de, anz_en, anz_el, baenke, menge_de, menge_en, menge_el, einzahl=False):
    """einzahl=True bei Ein-Sockel-Servern: 'einen Prozessor', nicht 'einen Prozessoren'."""
    n = ({'de': 'Prozessor', 'en': 'processor', 'el': 'επεξεργαστή'} if einzahl else
         {'de': 'Prozessoren', 'en': 'processors', 'el': 'επεξεργαστές'})
    return d3('Er nimmt %s %s auf und bietet %d Speicherbänke für bis zu %s.' % (anz_de, n['de'], baenke, menge_de),
              'It takes %s %s and offers %d memory slots for up to %s.' % (anz_en, n['en'], baenke, menge_en),
              'Δέχεται %s %s και διαθέτει %d υποδοχές μνήμης για έως %s.' % (anz_el, n['el'], baenke, menge_el))

def ers(vorlage, alt_schluessel, neu_satz):
    """Adresse tauschen, Impressumsverweis ENTFERNEN, Zweitsatz tauschen.

    Der Ueberblickssatz laeuft nicht hierueber: neubau.beschreibung verlangt
    ihn als eigene Felder ueberblick_alt/ueberblick.
    """
    adr = ADR_HPE if vorlage == '51117' else ADR_DELL
    marke = 'hpe' if vorlage == '51117' else 'dell'
    a = S2_ALT[alt_schluessel]
    return {s: [(adr, ADR_NEU), (LINK_A[marke][s], ''), (a[s], neu_satz[s])] for s in SPR}


def zchn(liste):
    """liste: (kennung, anzahl, zoll, beschriftung-dict) -> Zeichnungsgruppen je Sprache."""
    K = {'de': 'VORDERSEITE · VARIANTE %d', 'en': 'FRONT · VARIANT %d', 'el': 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ %d'}
    E = {'de': 'RÜCKSEITE · ZUSÄTZLICH', 'en': 'REAR · ADDITIONAL', 'el': 'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ'}
    aus = {}
    for s in SPR:
        z = []
        n = 0
        for kennung, anzahl, zoll, besch in liste:
            if kennung == 'rear':
                titel = E[s]
            else:
                n += 1
                titel = K[s] % n if len(liste) > 1 else {'de': 'VORDERSEITE', 'en': 'FRONT',
                                                         'el': 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ'}[s]
            z.append((titel, anzahl, zoll, besch[s], None))
        aus[s] = z
    return aus


def bau(sku, vorlage, modell, augen, gen, kach, g1, g2, g3, g4, g5, zeich,
        bauform_de, bauform_en, alt_key, s2neu, labels=None):
    labels = labels or LAB5
    def proz(s):
        werte = [x[s] if isinstance(x, dict) else x for x in g2]
        # gleiche Zeilenzahl -> nur die Werte; sonst Paare (siehe zeilenzahl())
        return werte if len(werte) == zeilenzahl(vorlage, s) else paare(s, labels, werte)
    return {'sku': sku, 'vorlage': vorlage, 'modellname': modell,
            'augenbraue': {s: augen for s in SPR},
            'kacheln': kach,
            'zeilen': {s: [[gen], proz(s),
                           [x[s] if isinstance(x, dict) else x for x in g3],
                           [x[s] if isinstance(x, dict) else x for x in g4],
                           [x[s] if isinstance(x, dict) else x for x in g5]] for s in SPR},
            'zeichnung': zeich,
            'ueberblick_alt': ALT[vorlage],
            'ueberblick': ueberblick(modell, bauform_de, bauform_en, gen),
            'ersetzen': ers(vorlage, alt_key, s2neu),
            'verboten': VERB}


# ---- gemeinsame Bausteine ------------------------------------------------
RAID_PRAID = d3('Fujitsu PRAID 12-Gbit/s-SAS/SATA-RAID, 12-Gbit/s-SAS/SATA-HBA, Onboard-SATA',
                'Fujitsu PRAID 12 Gbps SAS/SATA RAID, 12 Gbps SAS/SATA HBA, onboard SATA',
                'Fujitsu PRAID RAID SAS/SATA 12 Gbit/s, HBA SAS/SATA 12 Gbit/s, ενσωματωμένο SATA')
NETZ_1G = d3('2x 1GbE onboard<br>DynamicLoM-Adapter optional<br>' + IRMC['de'],
             '2x 1GbE onboard<br>optional DynamicLoM adapter<br>' + IRMC['en'],
             '2x 1GbE ενσωματωμένο<br>προαιρετικός προσαρμογέας DynamicLoM<br>' + IRMC['el'])
PMEM = d3('bis 12 Bänke Intel Optane DC Persistent Memory',
          'up to 12 slots Intel Optane DC Persistent Memory',
          'έως 12 υποδοχές Intel Optane DC Persistent Memory')

# ---------------------------------------------------------- RX1330 M4 53101
for _sku, _gen, _proz, _takt, _netz, _tiefe, _vorl in (
    ('53101', 'M4', d3('Intel Xeon E-2100 und E-2200, Pentium und Core i3, bis 8 Kerne',
                       'Intel Xeon E-2100 and E-2200, Pentium and Core i3, up to 8 cores',
                       'Intel Xeon E-2100 και E-2200, Pentium και Core i3, έως 8 πυρήνες'),
     '2666 MT/s', '300 W Gold fest, 450 W Platinum hot-plug<br>1 oder 2, redundant möglich',
     d3('57,2 cm', '57.2 cm', '57,2 cm'), '50130'),
    ('53102', 'M5', d3('Intel Xeon E-2300 und Pentium, 4, 6 oder 8 Kerne',
                       'Intel Xeon E-2300 and Pentium, 4, 6 or 8 cores',
                       'Intel Xeon E-2300 και Pentium, 4, 6 ή 8 πυρήνες'),
     '3200 MT/s', '300 W Gold fest, 500 W Platinum hot-plug<br>1 oder 2, redundant möglich',
     d3('61,2 cm', '61.2 cm', '61,2 cm'), '50130')):
    _m = 'RX1330 ' + _gen
    SPECS[_sku] = bau(_sku, _vorl, _m, 'Fujitsu PRIMERGY · 1U Rack', _gen,
        kacheln(d3('1', '1', '1'),
                d3('bis 8', 'up to 8', 'έως 8') if _gen == 'M4' else d3('4, 6 oder 8', '4, 6 or 8', '4, 6 ή 8'),
                d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'),
                d3('bis 10x 2,5"', 'up to 10x 2.5"', 'έως 10x 2,5"'), '1U Rack'),
        [_gen],
        ['1', _proz, '4',
         d3('DDR4 UDIMM, bis %s, ECC' % _takt, 'DDR4 UDIMM, up to %s, ECC' % _takt,
            'DDR4 UDIMM, έως %s, ECC' % _takt),
         d3('128 GB', '128 GB', '128 GB')],
        [RAID_PRAID, BOOT],
        [d3('bis 2 Steckplätze PCIe', 'up to 2 PCIe slots', 'έως 2 θέσεις PCIe'), ANFR, NETZ_1G],
        [d3(_netz, _netz.replace('fest', 'fixed').replace('oder', 'or').replace('redundant möglich', 'redundancy possible'),
            _netz.replace('fest', 'σταθερό').replace('oder', 'ή').replace('redundant möglich', 'δυνατότητα redundant')),
         _tiefe],
        zchn([('v', 10, '2.5', d3('10× 2,5"  ·  SAS/SATA', '10× 2.5"  ·  SAS/SATA', '10× 2,5"  ·  SAS/SATA')),
              ('v', 8, '2.5', d3('8× 2,5"  ·  SAS/SATA', '8× 2.5"  ·  SAS/SATA', '8× 2,5"  ·  SAS/SATA')),
              ('v', 4, '3.5', d3('4× 3,5"  ·  SAS/SATA', '4× 3.5"  ·  SAS/SATA', '4× 3,5"  ·  SAS/SATA'))]),
        '1U Rack', '1U Rack', 'zwei32',
        s2('einen', 'one', 'έναν', 4, '128 GB', '128 GB', '128 GB', einzahl=True))


NETZ_SCAL = d3('2x 1GbE onboard (Intel)<br>DynamicLoM-Adapter: 4x 1GbE, 2x 10GbE oder 2x 25GbE<br>' + IRMC['de'],
               '2x 1GbE onboard (Intel)<br>DynamicLoM adapter: 4x 1GbE, 2x 10GbE or 2x 25GbE<br>' + IRMC['en'],
               '2x 1GbE ενσωματωμένο (Intel)<br>προσαρμογέας DynamicLoM: 4x 1GbE, 2x 10GbE ή 2x 25GbE<br>' + IRMC['el'])
PSU_450_800 = d3('450 W und 800 W Platinum<br>1 oder 2, hot-plug, redundant',
                 '450 W and 800 W Platinum<br>1 or 2, hot-plug, redundant',
                 '450 W και 800 W Platinum<br>1 ή 2, hot-plug, redundant')
PROZ_SCAL1 = d3('Intel Xeon Scalable 1. Gen, bis 28 Kerne je Prozessor',
                'Intel Xeon Scalable 1st Gen, up to 28 cores per processor',
                'Intel Xeon Scalable 1ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή')
PROZ_SCAL12 = d3('Intel Xeon Scalable 1. und 2. Gen, bis 28 Kerne je Prozessor',
                 'Intel Xeon Scalable 1st and 2nd Gen, up to 28 cores per processor',
                 'Intel Xeon Scalable 1ης και 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή')
DDR4_2666 = d3('DDR4 RDIMM oder LRDIMM, bis 2666 MT/s, ECC', 'DDR4 RDIMM or LRDIMM, up to 2666 MT/s, ECC',
               'DDR4 RDIMM ή LRDIMM, έως 2666 MT/s, ECC')
DDR4_2933 = d3('DDR4 RDIMM oder LRDIMM, bis 2933 MT/s, ECC', 'DDR4 RDIMM or LRDIMM, up to 2933 MT/s, ECC',
               'DDR4 RDIMM ή LRDIMM, έως 2933 MT/s, ECC')
TB3 = d3('3.072 GB', '3,072 GB', '3.072 GB')

# ------------------------------------------------- RX2530 M4 / M5  53103/53104
SPECS['53103'] = bau('53103', '50130', 'RX2530 M4', 'Fujitsu PRIMERGY · 1U Rack', 'M4',
    kacheln(d3('2', '2', '2'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 3 TB', 'up to 3 TB', 'έως 3 TB'), d3('bis 10x 2,5"', 'up to 10x 2.5"', 'έως 10x 2,5"'), '1U Rack'),
    ['M4'], ['2', PROZ_SCAL1, '24', DDR4_2666, TB3], [RAID_PRAID, BOOT],
    [d3('bis 4 Steckplätze PCIe 3.0', 'up to 4 PCIe 3.0 slots', 'έως 4 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('77,1 cm', '77.1 cm', '77,1 cm')],
    zchn([('v', 10, '2.5', d3('10× 2,5"  ·  SAS/SATA', '10× 2.5"  ·  SAS/SATA', '10× 2,5"  ·  SAS/SATA')),
          ('v', 8, '2.5', d3('8× 2,5"  ·  SAS/SATA', '8× 2.5"  ·  SAS/SATA', '8× 2,5"  ·  SAS/SATA')),
          ('v', 4, '3.5', d3('4× 3,5"  ·  SAS/SATA', '4× 3.5"  ·  SAS/SATA', '4× 3,5"  ·  SAS/SATA'))]),
    '1U Rack', '1U Rack', 'zwei32', s2('zwei', 'two', 'δύο', 24, '3 TB', '3 TB', '3 TB'))

SPECS['53104'] = bau('53104', '50116', 'RX2530 M5', 'Fujitsu PRIMERGY · 1U Rack', 'M5',
    kacheln(d3('2', '2', '2'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 3 TB', 'up to 3 TB', 'έως 3 TB'), d3('bis 10x 2,5"', 'up to 10x 2.5"', 'έως 10x 2,5"'), '1U Rack'),
    ['M5'], ['2', PROZ_SCAL12, '24', DDR4_2933, TB3, PMEM], [RAID_PRAID, BOOT],
    [d3('bis 4 Steckplätze PCIe 3.0', 'up to 4 PCIe 3.0 slots', 'έως 4 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('77,1 cm', '77.1 cm', '77,1 cm')],
    zchn([('v', 10, '2.5', d3('10× 2,5"  ·  SAS/SATA', '10× 2.5"  ·  SAS/SATA', '10× 2,5"  ·  SAS/SATA')),
          ('v', 8, '2.5', d3('8× 2,5"  ·  SAS/SATA', '8× 2.5"  ·  SAS/SATA', '8× 2,5"  ·  SAS/SATA')),
          ('v', 4, '3.5', d3('4× 3,5"  ·  SAS/SATA', '4× 3.5"  ·  SAS/SATA', '4× 3,5"  ·  SAS/SATA'))]),
    '1U Rack', '1U Rack', 'zwei24', s2('zwei', 'two', 'δύο', 24, '3 TB', '3 TB', '3 TB'),
    labels=LAB6)

# ------------------------------------------------- RX2540 M4 / M5  53105/53106
_LW2540 = [('v', 24, '2.5', d3('24× 2,5"  ·  SAS/SATA', '24× 2.5"  ·  SAS/SATA', '24× 2,5"  ·  SAS/SATA')),
           ('v', 12, '3.5', d3('12× 3,5"  ·  SAS/SATA', '12× 3.5"  ·  SAS/SATA', '12× 3,5"  ·  SAS/SATA')),
           ('rear', 4, '2.5', d3('4× 2,5"  ·  SAS/SATA  ·  zusätzlich zur Vorderseite',
                                 '4× 2.5"  ·  SAS/SATA  ·  in addition to the front',
                                 '4× 2,5"  ·  SAS/SATA  ·  επιπλέον της εμπρός πλευράς'))]
SPECS['53105'] = bau('53105', '50129', 'RX2540 M4', 'Fujitsu PRIMERGY · 2U Rack', 'M4',
    kacheln(d3('2', '2', '2'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 3 TB', 'up to 3 TB', 'έως 3 TB'), d3('bis 24x 2,5"', 'up to 24x 2.5"', 'έως 24x 2,5"'), '2U Rack'),
    ['M4'], ['2', PROZ_SCAL1, '24', DDR4_2666, TB3], [RAID_PRAID, BOOT],
    [d3('bis 8 Steckplätze PCIe 3.0', 'up to 8 PCIe 3.0 slots', 'έως 8 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('77,0 cm', '77.0 cm', '77,0 cm')], zchn(_LW2540),
    '2U Rack', '2U Rack', 'zwei32', s2('zwei', 'two', 'δύο', 24, '3 TB', '3 TB', '3 TB'))

SPECS['53106'] = bau('53106', '50117', 'RX2540 M5', 'Fujitsu PRIMERGY · 2U Rack', 'M5',
    kacheln(d3('2', '2', '2'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 3 TB', 'up to 3 TB', 'έως 3 TB'), d3('bis 24x 2,5"', 'up to 24x 2.5"', 'έως 24x 2,5"'), '2U Rack'),
    ['M5'], ['2', PROZ_SCAL12, '24', DDR4_2933, TB3, PMEM], [RAID_PRAID, BOOT],
    [d3('bis 8 Steckplätze PCIe 3.0', 'up to 8 PCIe 3.0 slots', 'έως 8 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('77,0 cm', '77.0 cm', '77,0 cm')], zchn(_LW2540),
    '2U Rack', '2U Rack', 'zwei24', s2('zwei', 'two', 'δύο', 24, '3 TB', '3 TB', '3 TB'),
    labels=LAB6)

# ----------------------------------------------------------- RX2560 M2 53107
SPECS['53107'] = bau('53107', '51117', 'RX2560 M2', 'Fujitsu PRIMERGY · 4U Rack', 'M2',
    kacheln(d3('2', '2', '2'), d3('bis 22 je CPU', 'up to 22 per CPU', 'έως 22 ανά CPU'),
            d3('bis 1,5 TB', 'up to 1.5 TB', 'έως 1,5 TB'), d3('bis 32x 2,5"', 'up to 32x 2.5"', 'έως 32x 2,5"'), '4U Rack'),
    ['M2'], ['2',
     d3('Intel Xeon E5-2600 v4, bis 22 Kerne je Prozessor', 'Intel Xeon E5-2600 v4, up to 22 cores per processor',
        'Intel Xeon E5-2600 v4, έως 22 πυρήνες ανά επεξεργαστή'), '24',
     d3('DDR4 RDIMM oder LRDIMM, bis 2400 MT/s, ECC', 'DDR4 RDIMM or LRDIMM, up to 2400 MT/s, ECC',
        'DDR4 RDIMM ή LRDIMM, έως 2400 MT/s, ECC'),
     d3('1.536 GB', '1,536 GB', '1.536 GB')],
    [RAID_PRAID],
    [d3('bis 9 Steckplätze PCIe 3.0', 'up to 9 PCIe 3.0 slots', 'έως 9 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('73,6 cm', '73.6 cm', '73,6 cm')],
    zchn([('v', 32, '2.5', d3('32× 2,5"  ·  SAS/SATA', '32× 2.5"  ·  SAS/SATA', '32× 2,5"  ·  SAS/SATA')),
          ('v', 12, '3.5', d3('12× 3,5"  ·  SAS/SATA', '12× 3.5"  ·  SAS/SATA', '12× 3,5"  ·  SAS/SATA'))]),
    '4U Rack', '4U Rack', 'vier48', s2('zwei', 'two', 'δύο', 24, '1,5 TB', '1.5 TB', '1,5 TB'))

# ------------------------------------------------- RX4770 M4 / M5  53108/53109
_LW4770 = [('v', 16, '2.5', d3('16× 2,5"  ·  SAS/SATA/NVMe', '16× 2.5"  ·  SAS/SATA/NVMe', '16× 2,5"  ·  SAS/SATA/NVMe'))]
_PSU4770 = d3('1.600 W Platinum<br>2 hot-plug (Standard), einzelnes Netzteil möglich',
              '1,600 W Platinum<br>2 hot-plug (standard), single power supply possible',
              '1.600 W Platinum<br>2 hot-plug (βασικό), δυνατό και ένα τροφοδοτικό')
SPECS['53108'] = bau('53108', '50129', 'RX4770 M4', 'Fujitsu PRIMERGY · 2U Rack', 'M4',
    kacheln(d3('4', '4', '4'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 6 TB', 'up to 6 TB', 'έως 6 TB'), d3('bis 16x 2,5"', 'up to 16x 2.5"', 'έως 16x 2,5"'), '2U Rack'),
    ['M4'], ['4', PROZ_SCAL1, '48', DDR4_2666, d3('6 TB', '6 TB', '6 TB')], [RAID_PRAID, BOOT],
    [d3('bis 11 Steckplätze PCIe 3.0', 'up to 11 PCIe 3.0 slots', 'έως 11 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [_PSU4770, d3('72,5 cm', '72.5 cm', '72,5 cm')], zchn(_LW4770),
    '2U Rack', '2U Rack', 'zwei32', s2('vier', 'four', 'τέσσερις', 48, '6 TB', '6 TB', '6 TB'))

SPECS['53109'] = bau('53109', '50117', 'RX4770 M5', 'Fujitsu PRIMERGY · 2U Rack', 'M5',
    kacheln(d3('4', '4', '4'), d3('bis 28 je CPU', 'up to 28 per CPU', 'έως 28 ανά CPU'),
            d3('bis 6 TB', 'up to 6 TB', 'έως 6 TB'), d3('bis 16x 2,5"', 'up to 16x 2.5"', 'έως 16x 2,5"'), '2U Rack'),
    ['M5'], ['4',
     d3('Intel Xeon Scalable Gold und Platinum, bis 28 Kerne je Prozessor',
        'Intel Xeon Scalable Gold and Platinum, up to 28 cores per processor',
        'Intel Xeon Scalable Gold και Platinum, έως 28 πυρήνες ανά επεξεργαστή'),
     '48', DDR4_2933, d3('6 TB', '6 TB', '6 TB'),
     d3('bis 24 Bänke Intel Optane DC Persistent Memory', 'up to 24 slots Intel Optane DC Persistent Memory',
        'έως 24 υποδοχές Intel Optane DC Persistent Memory')],
    [RAID_PRAID, BOOT],
    [d3('bis 11 Steckplätze PCIe 3.0', 'up to 11 PCIe 3.0 slots', 'έως 11 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [_PSU4770, d3('72,5 cm', '72.5 cm', '72,5 cm')], zchn(_LW4770),
    '2U Rack', '2U Rack', 'zwei24', s2('vier', 'four', 'τέσσερις', 48, '6 TB', '6 TB', '6 TB'),
    labels=LAB6)

# ------------------------------------------------- TX1330 M4 / M5  53201/53202
_LW1330T = [('v', 24, '2.5', d3('24× 2,5"  ·  SAS/SATA', '24× 2.5"  ·  SAS/SATA', '24× 2,5"  ·  SAS/SATA')),
            ('v', 12, '3.5', d3('12× 3,5"  ·  SAS/SATA', '12× 3.5"  ·  SAS/SATA', '12× 3,5"  ·  SAS/SATA'))]
for _sku, _gen, _proz, _kerne, _takt, _psu in (
    ('53201', 'M4', d3('Intel Xeon E-2100 und E-2200, Pentium und Core i3',
                       'Intel Xeon E-2100 and E-2200, Pentium and Core i3',
                       'Intel Xeon E-2100 και E-2200, Pentium και Core i3'),
     ANFR, '2666 MT/s',
     d3('300 W Gold, 450 W Platinum<br>fest oder hot-plug, redundant möglich',
        '300 W Gold, 450 W Platinum<br>fixed or hot-plug, redundancy possible',
        '300 W Gold, 450 W Platinum<br>σταθερό ή hot-plug, δυνατότητα redundant')),
    ('53202', 'M5', d3('Intel Xeon E-2300 und Pentium', 'Intel Xeon E-2300 and Pentium',
                       'Intel Xeon E-2300 και Pentium'),
     d3('4, 6 oder 8', '4, 6 or 8', '4, 6 ή 8'), '3200 MT/s',
     d3('300 W Gold, 450 W Platinum<br>fest oder hot-plug, redundant möglich',
        '300 W Gold, 450 W Platinum<br>fixed or hot-plug, redundancy possible',
        '300 W Gold, 450 W Platinum<br>σταθερό ή hot-plug, δυνατότητα redundant'))):
    _m = 'TX1330 ' + _gen
    SPECS[_sku] = bau(_sku, '50210', _m, 'Fujitsu PRIMERGY · Tower', _gen,
        kacheln(d3('1', '1', '1'), _kerne, d3('bis 128 GB', 'up to 128 GB', 'έως 128 GB'),
                d3('bis 24x 2,5"', 'up to 24x 2.5"', 'έως 24x 2,5"'), 'Tower'),
        [_gen],
        ['1', _proz, '4',
         d3('DDR4 UDIMM, bis %s, ECC' % _takt, 'DDR4 UDIMM, up to %s, ECC' % _takt,
            'DDR4 UDIMM, έως %s, ECC' % _takt), d3('128 GB', '128 GB', '128 GB')],
        [RAID_PRAID, BOOT],
        [d3('bis 4 Steckplätze PCIe', 'up to 4 PCIe slots', 'έως 4 θέσεις PCIe'), ANFR, NETZ_1G],
        [_psu, d3('49,5 cm', '49.5 cm', '49,5 cm')], zchn(_LW1330T),
        'Tower', 'Tower', 'zwei16',
        s2('einen', 'one', 'έναν', 4, '128 GB', '128 GB', '128 GB', einzahl=True))

# ------------------------------------------------- TX2550 M4 / M5  53203/53204
_LW2550 = [('v', 32, '2.5', d3('32× 2,5"  ·  SAS/SATA', '32× 2.5"  ·  SAS/SATA', '32× 2,5"  ·  SAS/SATA')),
           ('v', 12, '3.5', d3('12× 3,5"  ·  SAS/SATA', '12× 3.5"  ·  SAS/SATA', '12× 3,5"  ·  SAS/SATA'))]
SPECS['53203'] = bau('53203', '50210', 'TX2550 M4', 'Fujitsu PRIMERGY · Tower', 'M4',
    kacheln(d3('2', '2', '2'), d3('bis 26 je CPU', 'up to 26 per CPU', 'έως 26 ανά CPU'),
            d3('bis 768 GB', 'up to 768 GB', 'έως 768 GB'), d3('bis 32x 2,5"', 'up to 32x 2.5"', 'έως 32x 2,5"'), 'Tower'),
    ['M4'], ['2',
     d3('Intel Xeon Scalable 1. Gen, bis 26 Kerne je Prozessor', 'Intel Xeon Scalable 1st Gen, up to 26 cores per processor',
        'Intel Xeon Scalable 1ης γενιάς, έως 26 πυρήνες ανά επεξεργαστή'),
     '12', DDR4_2666, d3('768 GB', '768 GB', '768 GB')], [RAID_PRAID, BOOT],
    [d3('bis 9 Steckplätze PCIe 3.0', 'up to 9 PCIe 3.0 slots', 'έως 9 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('73,6 cm', '73.6 cm', '73,6 cm')], zchn(_LW2550),
    'Tower', 'Tower', 'zwei16', s2('zwei', 'two', 'δύο', 12, '768 GB', '768 GB', '768 GB'))

SPECS['53204'] = bau('53204', '50210', 'TX2550 M5', 'Fujitsu PRIMERGY · Tower', 'M5',
    kacheln(d3('2', '2', '2'), d3('bis 26 je CPU', 'up to 26 per CPU', 'έως 26 ανά CPU'),
            d3('bis 1,5 TB', 'up to 1.5 TB', 'έως 1,5 TB'), d3('bis 32x 2,5"', 'up to 32x 2.5"', 'έως 32x 2,5"'), 'Tower'),
    ['M5'], ['2',
     d3('Intel Xeon Scalable 1. und 2. Gen, bis 26 Kerne je Prozessor',
        'Intel Xeon Scalable 1st and 2nd Gen, up to 26 cores per processor',
        'Intel Xeon Scalable 1ης και 2ης γενιάς, έως 26 πυρήνες ανά επεξεργαστή'),
     '12', DDR4_2933, d3('1.536 GB', '1,536 GB', '1.536 GB')], [RAID_PRAID, BOOT],
    [d3('bis 9 Steckplätze PCIe 3.0', 'up to 9 PCIe 3.0 slots', 'έως 9 θέσεις PCIe 3.0'), ANFR, NETZ_SCAL],
    [PSU_450_800, d3('73,6 cm', '73.6 cm', '73,6 cm')], zchn(_LW2550),
    'Tower', 'Tower', 'zwei16', s2('zwei', 'two', 'δύο', 12, '1,5 TB', '1.5 TB', '1,5 TB'))
