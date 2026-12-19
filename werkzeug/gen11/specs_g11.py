# -*- coding: utf-8 -*-
"""Datensaetze der acht weiteren HPE-Gen11-Modelle (19.12.2026).
   Quelle: HPE QuickSpecs (HTML-Fassung auf hpe.com), siehe
   claude/hpe-gen11-modelldaten.md. Aufbau wie spec_dl380g11.py."""

S3 = ('de', 'en', 'el')
INTEL = '4th and 5th Generation Intel Xeon Scalable Processor Family'
AMD = 'AMD EPYC 9004 Series, AMD EPYC 9005 Series'
KLEIN = 'Intel Xeon 6300 Series, Intel Xeon E-2400 Series'

T = {  # Textbausteine je Sprache
 'kern': {'de': 'bis %d Kerne je Prozessor', 'en': 'up to %d cores per processor',
          'el': 'έως %d πυρήνες ανά επεξεργαστή'},
 'kern_k': {'de': 'bis %d je CPU', 'en': 'up to %d per CPU', 'el': 'έως %d ανά CPU'},
 'bis': {'de': 'bis %s', 'en': 'up to %s', 'el': 'έως %s'},
 'jahre': {'de': 'bis 5 Jahre', 'en': 'up to 5 years', 'el': 'έως 5 έτη'},
 'ecc_bis': {'de': '%s, bis %s MT/s, ECC', 'en': '%s, up to %s MT/s, ECC', 'el': '%s, έως %s MT/s, ECC'},
 'extern': {'de': ' (extern)', 'en': ' (external)', 'el': ' (εξωτερικό)'},
 'boot': {'de': 'NS204i-u, 2x NVMe M.2 SSD mit 480 GB', 'en': 'NS204i-u, 2x NVMe M.2 SSD with 480 GB',
          'el': 'NS204i-u, 2x NVMe M.2 SSD με 480 GB'},
 'ilo': {'de': 'eigener Anschluss für iLO', 'en': 'dedicated port for iLO', 'el': 'ξεχωριστή θύρα για iLO'},
 'ocp1': {'de': 'Träger OCP 3.0', 'en': 'OCP 3.0 carrier', 'el': 'φορέας OCP 3.0'},
 'ocp2': {'de': 'Träger OCP 3.0, bis zwei Karten', 'en': 'OCP 3.0 carrier, up to two cards',
          'el': 'φορέας OCP 3.0, έως δύο κάρτες'},
 'hotplug': {'de': 'im Betrieb wechselbar, redundant', 'en': 'hot-plug, redundant',
             'el': 'αντικατάσταση εν λειτουργία, εφεδρικά'},
}
LAB = {
 'de': ['Erweiterung', 'Grafikbeschleuniger', 'Netzwerk', 'Netzteile', 'Einbautiefe'],
 'en': ['Expansion', 'Accelerators', 'Networking', 'Power supplies', 'Chassis depth'],
 'el': ['Επέκταση', 'Επιταχυντές', 'Δίκτυο', 'Τροφοδοτικά', 'Βάθος πλαισίου'],
}
LAB2 = {
 'de': ['Prozessorsockel', 'Prozessoren', 'Speicherbänke', 'Speichertyp', 'Speicher maximal',
        'RAID und HBA', 'Bootmodul'],
 'en': ['Processor sockets', 'Processors', 'Memory slots', 'Memory type', 'Maximum memory',
        'RAID and HBA', 'Boot module'],
 'el': ['Υποδοχές επεξεργαστή', 'Επεξεργαστές', 'Υποδοχές μνήμης', 'Τύπος μνήμης', 'Μέγιστη μνήμη',
        'RAID και HBA', 'Μονάδα εκκίνησης'],
}
TITEL = {
 'v': {'de': 'VORDERSEITE · VARIANTE %d', 'en': 'FRONT · VARIANT %d', 'el': 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ %d'},
 'm': {'de': 'MITTE · ZUSÄTZLICH %d', 'en': 'MID-CHASSIS · ADDITIONAL %d', 'el': 'ΜΕΣΟ · ΕΠΙΠΛΕΟΝ %d'},
 'r': {'de': 'RÜCKSEITE · ZUSÄTZLICH %d', 'en': 'REAR · ADDITIONAL %d', 'el': 'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ %d'},
}
NUR = {'de': 'nur mit Vorderseite %s', 'en': 'only with front %s', 'el': 'μόνο με εμπρός παραλλαγή %s'}


def zoll(n, g, s):
    return '%d× %s"' % (n, g.replace('.', ',') if s != 'en' else g)


def zeichnung(reihen):
    """reihen: [(art, nr, anzahl, groesse, schnitt, nur)]"""
    out = {}
    for s in S3:
        z = []
        for art, nr, n, g, schnitt, nur in reihen:
            text = zoll(n, g, s) + '  ·  ' + schnitt
            if nur:
                text += '  ·  ' + NUR[s] % nur
            z.append((TITEL[art][s] % nr, n, g, text, None))
        out[s] = z
    return out


def ctrl(liste, s):
    return ', '.join(x + (T['extern'][s] if x.endswith('E208e-p SR Gen10') else '') for x in liste)


def spec(**k):
    z = {}
    for s in S3:
        g4 = [(LAB[s][0], k['erw'][s])]
        if k.get('gpu'):
            g4.append((LAB[s][1], k['gpu']))
        g4.append((LAB[s][2], k['netz'][s]))
        z[s] = [[k['gen']],
                list(zip(LAB2[s][:5], [str(k['sockel']), k['proz'] + ', ' + T['kern'][s] % k['kerne'],
                                       str(k['baenke']), T['ecc_bis'][s] % (k['typ'], k['mts']),
                                       k['max'][s]])),
                [(LAB2[s][5], ctrl(k['ctrl'], s)), (LAB2[s][6], T['boot'][s])],
                g4,
                [(LAB[s][3], k['nt'][s]), (LAB[s][4], k['tiefe'][s])]]
    sp = {
     'sku': k['sku'], 'vorlage': k['vorlage'], 'modellname': k['modell'],
     'augenbraue': {s: 'HPE ProLiant · ' + k['bauform'] for s in S3},
     'kacheln': {
       'de': [('Sockel', str(k['sockel'])), ('Kerne', T['kern_k']['de'] % k['kerne']),
              ('Speicher', T['bis']['de'] % k['max_k']['de']), ('Laufwerke', 'bis ' + k['lw_k']['de']),
              ('Bauform', k['bauform']), ('Garantie', T['jahre']['de'])],
       'en': [('Sockets', str(k['sockel'])), ('Cores', T['kern_k']['en'] % k['kerne']),
              ('Memory', T['bis']['en'] % k['max_k']['en']), ('Drives', 'up to ' + k['lw_k']['en']),
              ('Form factor', k['bauform']), ('Warranty', T['jahre']['en'])],
       'el': [('Υποδοχές', str(k['sockel'])), ('Πυρήνες', T['kern_k']['el'] % k['kerne']),
              ('Μνήμη', T['bis']['el'] % k['max_k']['el']), ('Δίσκοι', 'έως ' + k['lw_k']['el']),
              ('Μορφή', k['bauform']), ('Εγγύηση', T['jahre']['el'])]},
     'zeilen': z,
     'zeichnung': zeichnung(k['zeichnung']),
     'ueberblick_alt': k['ueb_alt'],
     'ueberblick': ueberblick(k),
     'verboten': k['verboten'] + ['DDR4', 'PCIe 4.0 ', 'PCIe 3.0', 'LRDIMM'],
     'art': k['art'], 'seo': k['seo'],
    }
    return sp


EIN = {'de': ('einen Prozessor', 'Er nimmt %s auf und bietet %d Speicherbänke für bis zu %s.'),
       'en': ('one processor', 'It takes %s and offers %d memory slots for up to %s.'),
       'el': ('έναν επεξεργαστή', 'Δέχεται %s και διαθέτει %d υποδοχές μνήμης για έως %s.')}
ZWEI = {'de': 'zwei Prozessoren', 'en': 'two processors', 'el': 'δύο επεξεργαστές'}


def ueberblick(k):
    o = {}
    for s in S3:
        proz = EIN[s][0] if k['sockel'] == 1 else ZWEI[s]
        a = {'de': 'Der HPE ProLiant %s ist ein Server im Format %s aus der Generation Gen11. ',
             'en': 'The HPE ProLiant %s is a %s server from the Gen11 generation. ',
             'el': 'Ο HPE ProLiant %s είναι διακομιστής σε μορφή %s της γενιάς Gen11. '}[s] % (k['modell'], k['bauform'])
        o[s] = a + EIN[s][1] % (proz, k['baenke'], k['ueb_max'][s])
    return o


def ueb_alt(modell, bauform, gen, sockel, baenke, mx):
    """Die beiden ersten Saetze der Vorlage, wie sie dort stehen."""
    return ueberblick_roh(modell, bauform, gen, sockel, baenke, mx)


def ueberblick_roh(modell, bauform, gen, sockel, baenke, mx):
    o = {}
    for s in S3:
        proz = EIN[s][0] if sockel == 1 else ZWEI[s]
        a = {'de': 'Der HPE ProLiant %s ist ein Server im Format %s aus der Generation %s. ',
             'en': 'The HPE ProLiant %s is a %s server from the %s generation. ',
             'el': 'Ο HPE ProLiant %s είναι διακομιστής σε μορφή %s της γενιάς %s. '}[s] % (modell, bauform, gen)
        o[s] = a + EIN[s][1] % (proz, baenke, mx[s])
    return o


def dreisp(de, en=None, el=None):
    return {'de': de, 'en': en if en is not None else de, 'el': el if el is not None else de}


NT_AMD = dreisp('500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
                '1.800–2.200 W Titanium<br>' + T['hotplug']['de'],
                '500 W Platinum, 800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, 1,600 W −48 V DC, '
                '1,800–2,200 W Titanium<br>' + T['hotplug']['en'],
                '500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
                '1.800–2.200 W Titanium<br>' + T['hotplug']['el'])
NT_2P = dreisp('800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
               '1.800–2.200 W Titanium<br>' + T['hotplug']['de'],
               '800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, 1,600 W −48 V DC, '
               '1,800–2,200 W Titanium<br>' + T['hotplug']['en'],
               '800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
               '1.800–2.200 W Titanium<br>' + T['hotplug']['el'])
MR = ['HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11', 'HPE MR416i-o Gen11',
      'HPE MR416i-p Gen11', 'HPE SR932i-p Gen11']
E8E = 'HPE Smart Array E208e-p SR Gen10'
E8I = 'HPE Smart Array E208i-p SR Gen10'


def netz(eingebaut, ocp, ilo=True, ilo_text=None):
    o = {}
    for s in S3:
        teile = []
        if eingebaut:
            teile.append(eingebaut)
        if ocp:
            teile.append(T['ocp2' if ocp == 2 else 'ocp1'][s])
        if ilo_text:
            teile.append(ilo_text[s])
        elif ilo:
            teile.append(T['ilo'][s])
        o[s] = '<br>'.join(teile)
    return o


TB = lambda x: dreisp(x + ' TB', x + ' TB', x + ' TB')
SEO_ART = {
 '1U': ('1U Rack-Server', '1U Rack Server', 'Διακομιστής rack 1U'),
 '2U': ('2U Rack-Server', '2U Rack Server', 'Διακομιστής rack 2U'),
 'Tower': ('Tower-Server', 'Tower Server', 'Διακομιστής tower'),
}

MODELLE = [
 spec(sku='51121', vorlage='51204', modell='DL20 Gen11', bauform='1U Rack', art=SEO_ART['1U'], gen='Gen11',
      sockel=1, proz=KLEIN + ', Intel Pentium', kerne=12, baenke=4, typ='DDR5 UDIMM', mts='4400',
      max=dreisp('128 GB'), max_k=dreisp('128 GB'), ueb_max=dreisp('128 GB'),
      lw_k=dreisp('6x 2,5"', '6x 2.5"', '6x 2,5"'),
      ctrl=['Intel VROC', E8E, 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11'],
      erw=dreisp('1 Steckplatz PCIe 5.0, dazu 1 Träger OCP 3.0 und 1 interner Träger für Controller',
                 '1 slot PCIe 5.0, plus 1 OCP 3.0 carrier and 1 internal carrier for a controller',
                 '1 υποδοχή PCIe 5.0, και 1 φορέας OCP 3.0 και 1 εσωτερικός φορέας για ελεγκτή'),
      gpu='NVIDIA RTX A400 4GB, NVIDIA RTX A1000 8GB',
      netz=netz('4x 1GbE', 1, ilo_text=dreisp('iLO über Anschluss 1 (gemeinsam genutzt)',
                                             'iLO via port 1 (shared)', 'iLO μέσω της θύρας 1 (κοινόχρηστη)')),
      nt=dreisp('290 W (fest eingebaut), 500 W Platinum, 800 W Titanium, 1.000 W Titanium, 800 W −48 V DC<br>'
                'Flex-Slot-Netzteile im Betrieb wechselbar, redundant',
                '290 W (fixed), 500 W Platinum, 800 W Titanium, 1,000 W Titanium, 800 W −48 V DC<br>'
                'Flex Slot supplies hot-plug, redundant',
                '290 W (σταθερό), 500 W Platinum, 800 W Titanium, 1.000 W Titanium, 800 W −48 V DC<br>'
                'τα τροφοδοτικά Flex Slot αντικαθίστανται εν λειτουργία, εφεδρικά'),
      tiefe=dreisp('37,8 cm; 38,2 cm mit 3,5"-Einschüben', '37.8 cm; 38.2 cm with 3.5" bays',
                   '37,8 cm· 38,2 cm με θέσεις 3,5"'),
      zeichnung=[('v', 1, 6, '2.5', 'SAS/SATA', None), ('v', 2, 2, '3.5', 'SAS/SATA', None)],
      ueb_alt=ueb_alt('ML30 Gen10', 'Tower', 'Gen10', 1, 4, dreisp('64 GB')),
      verboten=['ML30', 'Tower', 'DDR4 UDIMM', 'bis 6 je CPU', 'bis 8 je CPU'],
      seo=dict(sockel=1, max=dreisp('128 GB', '128 GB', '128 GB'), lw=dreisp('6× 2,5"', '6× 2.5"', '6× 2,5"'))),

 spec(sku='51122', vorlage='51113', modell='DL320 Gen11', bauform='1U Rack', art=SEO_ART['1U'], gen='Gen11',
      sockel=1, proz=INTEL, kerne=60, baenke=16, typ='DDR5 RDIMM', mts='5200',
      max=dreisp('2 TB (RDIMM)'), max_k=dreisp('2 TB (RDIMM)'), ueb_max=TB('2'),
      lw_k=dreisp('12x 3,5"', '12x 3.5"', '12x 3,5"'),
      ctrl=['Intel VROC', E8E, E8I] + MR,
      erw=dreisp('2 Steckplätze PCIe 5.0, dazu 1 Träger OCP 3.0', '2 slots PCIe 5.0, plus 1 OCP 3.0 carrier',
                 '2 υποδοχές PCIe 5.0, και 1 φορέας OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA A16 64GB',
      netz=netz('2x 1GbE', 1),
      nt=dreisp('500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
                '2.000 W Titanium, 1.800–2.200 W Titanium<br>' + T['hotplug']['de'],
                '500 W Platinum, 800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, 1,600 W −48 V DC, '
                '2,000 W Titanium, 1,800–2,200 W Titanium<br>' + T['hotplug']['en'],
                '500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, '
                '2.000 W Titanium, 1.800–2.200 W Titanium<br>' + T['hotplug']['el']),
      tiefe=dreisp('60,5 cm mit 2,5"-Einschüben', '60.5 cm with 2.5" bays', '60,5 cm με θέσεις 2,5"'),
      zeichnung=[('v', 1, 10, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 12, '3.5', 'SAS/SATA', None),
                 ('v', 3, 4, '3.5', 'SAS/SATA', None)],
      ueb_alt=ueb_alt('DL325 Gen10 Plus v2', '1U Rack', 'Gen10 Plus', 1, 16, TB('4')),
      verboten=['DL325', 'Gen10 Plus', 'AMD'],
      seo=dict(sockel=1, max=TB('2'), lw=dreisp('12× 3,5"', '12× 3.5"', '12× 3,5"'))),

 spec(sku='51123', vorlage='51113', modell='DL325 Gen11', bauform='1U Rack', art=SEO_ART['1U'], gen='Gen11',
      sockel=1, proz=AMD, kerne=160, baenke=12, typ='DDR5 RDIMM', mts='6400',
      max=dreisp('3 TB (RDIMM)'), max_k=dreisp('3 TB (RDIMM)'), ueb_max=TB('3'),
      lw_k=dreisp('10x 2,5"', '10x 2.5"', '10x 2,5"'),
      ctrl=[E8E] + MR,
      erw=dreisp('2 Steckplätze PCIe 5.0, im GPU-Gehäuse 2 weitere; dazu 2 Träger OCP 3.0',
                 '2 slots PCIe 5.0, 2 more in the GPU chassis; plus 2 OCP 3.0 carriers',
                 '2 υποδοχές PCIe 5.0, 2 επιπλέον στο πλαίσιο GPU· και 2 φορείς OCP 3.0'),
      gpu='NVIDIA L4 24GB',
      netz=netz(None, 2),
      nt=NT_AMD,
      tiefe=dreisp('64,9 cm', '64.9 cm', '64,9 cm'),
      zeichnung=[('v', 1, 10, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 4, '3.5', 'SAS/SATA', None)],
      ueb_alt=ueb_alt('DL325 Gen10 Plus v2', '1U Rack', 'Gen10 Plus', 1, 16, TB('4')),
      verboten=['Gen10 Plus', 'EPYC 7002', 'EPYC 7003'],
      seo=dict(sockel=1, max=TB('3'), lw=dreisp('10× 2,5"', '10× 2.5"', '10× 2,5"'))),

 spec(sku='51124', vorlage='51111', modell='DL345 Gen11', bauform='2U Rack', art=SEO_ART['2U'], gen='Gen11',
      sockel=1, proz=AMD, kerne=160, baenke=12, typ='DDR5 RDIMM', mts='6400',
      max=dreisp('3 TB (RDIMM)'), max_k=dreisp('3 TB (RDIMM)'), ueb_max=TB('3'),
      lw_k=dreisp('34x 2,5"', '34x 2.5"', '34x 2,5"'),
      ctrl=[E8E] + MR,
      erw=dreisp('bis 6 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0', 'up to 6 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
                 'έως 6 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0'),
      gpu='NVIDIA L4 24GB',
      netz=netz(None, 2),
      nt=NT_AMD,
      tiefe=dreisp('64,6 cm mit 2,5"- oder EDSFF-Einschüben', '64.6 cm with 2.5" or EDSFF bays',
                   '64,6 cm με θέσεις 2,5" ή EDSFF'),
      zeichnung=[('v', 1, 24, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 12, '3.5', 'SAS/SATA', None),
                 ('m', 1, 8, '2.5', 'SAS/SATA/NVMe', '1'), ('m', 2, 4, '3.5', 'SAS/SATA', '2'),
                 ('r', 1, 2, '2.5', 'SAS/SATA/NVMe', None), ('r', 2, 4, '3.5', 'SAS/SATA', '2')],
      ueb_alt=ueb_alt('DL345 Gen10 Plus', '2U Rack', 'Gen10 Plus', 1, 16, TB('4')),
      verboten=['Gen10 Plus', 'EPYC 7002', 'EPYC 7003', 'A10 24GB'],
      seo=dict(sockel=1, max=TB('3'), lw=dreisp('34× 2,5"', '34× 2.5"', '34× 2,5"'))),

 spec(sku='51125', vorlage='51112', modell='DL365 Gen11', bauform='1U Rack', art=SEO_ART['1U'], gen='Gen11',
      sockel=2, proz=AMD, kerne=160, baenke=24, typ='DDR5 RDIMM', mts='6400',
      max=dreisp('6 TB (RDIMM)'), max_k=dreisp('6 TB (RDIMM)'), ueb_max=TB('6'),
      lw_k=dreisp('10x 2,5"', '10x 2.5"', '10x 2,5"'),
      ctrl=[E8E, E8I] + MR,
      erw=dreisp('2 Steckplätze PCIe 5.0, im GPU-Gehäuse 2 weitere; dazu 2 Träger OCP 3.0',
                 '2 slots PCIe 5.0, 2 more in the GPU chassis; plus 2 OCP 3.0 carriers',
                 '2 υποδοχές PCIe 5.0, 2 επιπλέον στο πλαίσιο GPU· και 2 φορείς OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA A16 64GB',
      netz=netz(None, 2),
      nt=NT_2P,
      tiefe=dreisp('64,9 cm; 70,9 cm mit EDSFF-Einschüben', '64.9 cm; 70.9 cm with EDSFF bays',
                   '64,9 cm· 70,9 cm με θέσεις EDSFF'),
      zeichnung=[('v', 1, 10, '2.5', 'SAS/SATA/NVMe', None)],
      ueb_alt=dict((s, v) for s, v in {
          'de': 'Der HPE ProLiant DL365 Gen10 Plus ist ein Server im Format 1U Rack aus der Generation Gen10 Plus. Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.',
          'en': 'The HPE ProLiant DL365 Gen10 Plus is a 1U Rack server from the Gen10 Plus generation. It takes two processors and offers 32 memory slots for up to 2 TB with RDIMM modules and up to 8 TB with LRDIMM.',
          'el': 'Ο HPE ProLiant DL365 Gen10 Plus είναι διακομιστής σε μορφή 1U Rack της γενιάς Gen10 Plus. Δέχεται δύο επεξεργαστές και διαθέτει 32 υποδοχές μνήμης για έως 2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM.'}.items()),
      verboten=['Gen10 Plus', 'EPYC 7003'],
      seo=dict(sockel=2, max=TB('6'), lw=dreisp('10× 2,5"', '10× 2.5"', '10× 2,5"'))),

 spec(sku='51127', vorlage='51114', modell='DL385 Gen11', bauform='2U Rack', art=SEO_ART['2U'], gen='Gen11',
      sockel=2, proz=AMD, kerne=160, baenke=24, typ='DDR5 RDIMM', mts='6400',
      max=dreisp('6 TB (RDIMM)'), max_k=dreisp('6 TB (RDIMM)'), ueb_max=TB('6'),
      lw_k=dreisp('48x 2,5"', '48x 2.5"', '48x 2,5"'),
      ctrl=[E8E, E8I] + MR,
      erw=dreisp('bis 8 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0', 'up to 8 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
                 'έως 8 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0'),
      gpu=None,
      netz=netz(None, 2),
      nt=NT_2P,
      tiefe=dreisp('68,9 cm; 70,6 cm mit 3,5"-Einschüben; 87,5 cm beim Gehäuse für 48 Laufwerke',
                   '68.9 cm; 70.6 cm with 3.5" bays; 87.5 cm for the 48-drive chassis',
                   '68,9 cm· 70,6 cm με θέσεις 3,5"· 87,5 cm στο πλαίσιο 48 δίσκων'),
      zeichnung=[('v', 1, 24, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 48, '2.5', 'SAS/SATA/NVMe', None),
                 ('v', 3, 12, '3.5', 'SAS/SATA', None),
                 ('m', 1, 8, '2.5', 'SAS/SATA/NVMe', '1'), ('m', 2, 4, '3.5', 'SAS/SATA', '3'),
                 ('r', 1, 2, '2.5', 'SAS/SATA/NVMe', '1'), ('r', 2, 4, '3.5', 'SAS/SATA', '3')],
      ueb_alt=dict({
          'de': 'Der HPE ProLiant DL385 Gen10 Plus ist ein Server im Format 2U Rack aus der Generation Gen10 Plus. Er nimmt zwei Prozessoren auf und bietet 32 Speicherbänke für bis zu 2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.',
          'en': 'The HPE ProLiant DL385 Gen10 Plus is a 2U Rack server from the Gen10 Plus generation. It takes two processors and offers 32 memory slots for up to 2 TB with RDIMM modules and up to 8 TB with LRDIMM.',
          'el': 'Ο HPE ProLiant DL385 Gen10 Plus είναι διακομιστής σε μορφή 2U Rack της γενιάς Gen10 Plus. Δέχεται δύο επεξεργαστές και διαθέτει 32 υποδοχές μνήμης για έως 2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM.'}),
      verboten=['Gen10 Plus', 'EPYC 7001', 'EPYC 7002', 'Tesla', 'Quadro', 'Xilinx'],
      seo=dict(sockel=2, max=TB('6'), lw=dreisp('48× 2,5"', '48× 2.5"', '48× 2,5"'))),

 spec(sku='51207', vorlage='51204', modell='ML110 Gen11', bauform='Tower', art=SEO_ART['Tower'], gen='Gen11',
      sockel=1, proz=INTEL, kerne=32, baenke=16, typ='DDR5 RDIMM', mts='5600',
      max=dreisp('1,5 TB (Xeon 5. Gen) · 1 TB (Xeon 4. Gen)', '1.5 TB (5th Gen Xeon) · 1 TB (4th Gen Xeon)',
                 '1,5 TB (Xeon 5ης γενιάς) · 1 TB (Xeon 4ης γενιάς)'),
      max_k=dreisp('1,5 TB (RDIMM)', '1.5 TB (RDIMM)', '1,5 TB (RDIMM)'), ueb_max=dreisp('1,5 TB', '1.5 TB', '1,5 TB'),
      lw_k=dreisp('16x 2,5"', '16x 2.5"', '16x 2,5"'),
      ctrl=['Intel VROC', E8E, E8I, 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11',
            'HPE MR408i-p Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11'],
      erw=dreisp('2 Steckplätze PCIe 5.0, mit GPU-Riser 4; dazu 1 Träger OCP 3.0',
                 '2 slots PCIe 5.0, 4 with GPU riser; plus 1 OCP 3.0 carrier',
                 '2 υποδοχές PCIe 5.0, 4 με riser GPU· και 1 φορέας OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA RTX 4000 Ada, NVIDIA RTX A1000 8GB',
      netz=netz('2x 1GbE', 1),
      nt=dreisp('500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum<br>' + T['hotplug']['de'],
                '500 W Platinum, 800 W Platinum, 1,000 W Titanium, 1,600 W Platinum<br>' + T['hotplug']['en'],
                '500 W Platinum, 800 W Platinum, 1.000 W Titanium, 1.600 W Platinum<br>' + T['hotplug']['el']),
      tiefe=dreisp('58,7 cm', '58.7 cm', '58,7 cm'),
      zeichnung=[('v', 1, 16, '2.5', 'SAS/SATA', None), ('v', 2, 8, '3.5', 'SAS/SATA', None)],
      ueb_alt=ueb_alt('ML30 Gen10', 'Tower', 'Gen10', 1, 4, dreisp('64 GB')),
      verboten=['ML30', 'Core i3', 'Pentium G', 'bis 6 je CPU'],
      seo=dict(sockel=1, max=dreisp('1,5 TB', '1.5 TB', '1,5 TB'), lw=dreisp('16× 2,5"', '16× 2.5"', '16× 2,5"'))),

 spec(sku='51208', vorlage='51204', modell='ML30 Gen11', bauform='Tower', art=SEO_ART['Tower'], gen='Gen11',
      sockel=1, proz=KLEIN + ', Intel Pentium', kerne=12, baenke=4, typ='DDR5 UDIMM', mts='4800',
      max=dreisp('128 GB'), max_k=dreisp('128 GB'), ueb_max=dreisp('128 GB'),
      lw_k=dreisp('8x 2,5"', '8x 2.5"', '8x 2,5"'),
      ctrl=['Intel VROC', E8E, 'HPE MR216i-p Gen11', 'HPE MR408i-p Gen11', 'HPE MR416i-p Gen11'],
      erw=dreisp('4 Steckplätze: 1x PCIe 5.0 x16, 3x PCIe 4.0 x4', '4 slots: 1x PCIe 5.0 x16, 3x PCIe 4.0 x4',
                 '4 υποδοχές: 1x PCIe 5.0 x16, 3x PCIe 4.0 x4'),
      gpu='NVIDIA RTX A400 4GB, NVIDIA RTX A1000 8GB',
      netz=netz('4x 1GbE', 0, ilo_text=dreisp('eigener Anschluss für iLO (wahlweise)',
                                             'dedicated port for iLO (optional)',
                                             'ξεχωριστή θύρα για iLO (προαιρετικά)')),
      nt=dreisp('350 W Platinum (fest eingebaut), 500 W Platinum, 800 W Titanium, 1.000 W Titanium<br>'
                'Flex-Slot-Netzteile im Betrieb wechselbar, redundant',
                '350 W Platinum (fixed), 500 W Platinum, 800 W Titanium, 1,000 W Titanium<br>'
                'Flex Slot supplies hot-plug, redundant',
                '350 W Platinum (σταθερό), 500 W Platinum, 800 W Titanium, 1.000 W Titanium<br>'
                'τα τροφοδοτικά Flex Slot αντικαθίστανται εν λειτουργία, εφεδρικά'),
      tiefe=dreisp('47,5 cm', '47.5 cm', '47,5 cm'),
      zeichnung=[('v', 1, 8, '2.5', 'SAS/SATA', None), ('v', 2, 4, '3.5', 'SAS/SATA', None)],
      ueb_alt=ueb_alt('ML30 Gen10', 'Tower', 'Gen10', 1, 4, dreisp('64 GB')),
      verboten=['ML30 Gen10', 'Core i3', 'Pentium G', 'bis 6 je CPU', 'DDR4'],
      seo=dict(sockel=1, max=dreisp('128 GB', '128 GB', '128 GB'), lw=dreisp('8× 2,5"', '8× 2.5"', '8× 2,5"'))),
]

# DL385: Grafikbeschleuniger mit Hinweis auf die Kartenzahl
_GPU385 = {'de': 'bis 4 doppelt oder 8 einfach breite Karten<br>',
           'en': 'up to 4 double-width or 8 single-width cards<br>',
           'el': 'έως 4 κάρτες διπλού ή 8 μονού πλάτους<br>'}
_L385 = ('NVIDIA H200 NVL 141GB, NVIDIA H100 80GB, NVIDIA H100 NVL 94GB, NVIDIA L40S 48GB, '
         'NVIDIA L4 24GB, NVIDIA A16 64GB, NVIDIA RTX PRO 6000 Blackwell Server Edition, '
         'AMD Instinct MI350P 144GB')
for m in MODELLE:
    if m['sku'] == '51127':
        for s in S3:
            g4 = m['zeilen'][s][3]
            g4.insert(1, (LAB[s][1], _GPU385[s] + _L385))
