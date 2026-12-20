# -*- coding: utf-8 -*-
"""Datensaetze Lenovo V4/V5, Gruppe 1 (20.12.2026).
   Quelle: Lenovo Press Product Guides lp1971, lp2127, lp2128, lp2230, lp2231,
   lp2494, lp2539, lp2264 (Standard specifications, GPU adapters), siehe
   claude/lenovo-v4-modelldaten.md. Vorlage fuer alle: SR650 V3 (52105) in der
   Fassung 'Refurbished'; danach zustand_neu.anwenden."""
import json, re

S3 = ('de', 'en', 'el')
VORL = '/home/claude/hw/lenovo_neu/vorlagen/vorlage_%s.json'


def d3(de, en=None, el=None):
    return {'de': de, 'en': en if en is not None else de, 'el': el if el is not None else de}


LAB = {
 'de': ['Prozessorsockel', 'Prozessoren', 'Speicherbänke', 'Speichertyp', 'Speicher maximal',
        'RAID und HBA', 'Bootmodul', 'Erweiterung', 'Grafikbeschleuniger', 'Netzwerk', 'Netzteile', 'Einbautiefe'],
 'en': ['Processor sockets', 'Processors', 'Memory slots', 'Memory type', 'Maximum memory',
        'RAID and HBA', 'Boot module', 'Expansion', 'Accelerators', 'Networking', 'Power supplies', 'Chassis depth'],
 'el': ['Υποδοχές επεξεργαστή', 'Επεξεργαστές', 'Υποδοχές μνήμης', 'Τύπος μνήμης', 'Μέγιστη μνήμη',
        'RAID και HBA', 'Μονάδα εκκίνησης', 'Επέκταση', 'Επιταχυντές', 'Δίκτυο', 'Τροφοδοτικά', 'Βάθος πλαισίου'],
}
TITEL = {
 'v': {'de': 'VORDERSEITE · VARIANTE %d', 'en': 'FRONT · VARIANT %d', 'el': 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ %d'},
 'm': {'de': 'MITTE · ZUSÄTZLICH %d', 'en': 'MID-CHASSIS · ADDITIONAL %d', 'el': 'ΜΕΣΟ · ΕΠΙΠΛΕΟΝ %d'},
 'r': {'de': 'RÜCKSEITE · ZUSÄTZLICH %d', 'en': 'REAR · ADDITIONAL %d', 'el': 'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ %d'},
}
GEN_WORT = {'V4': d3('vierten', 'fourth', 'τέταρτης'), 'V5': d3('fünften', 'fifth', 'πέμπτης')}
PROZ_ANZ = {1: d3('einen Prozessor', 'one processor', 'έναν επεξεργαστή'),
            2: d3('zwei Prozessoren', 'two processors', 'δύο επεξεργαστές'),
            4: d3('zwei oder vier Prozessoren', 'two or four processors', 'δύο ή τέσσερις επεξεργαστές')}
SOCKEL_K = {1: d3('1'), 2: d3('2'), 4: d3('2 oder 4', '2 or 4', '2 ή 4')}
SEO_ART = {'1U': ('1U Rack-Server', '1U Rack Server', 'Διακομιστής rack 1U'),
           '2U': ('2U Rack-Server', '2U Rack Server', 'Διακομιστής rack 2U'),
           '4U': ('4U Rack-Server', '4U Rack Server', 'Διακομιστής rack 4U'),
           '8U': ('8U Rack-Server', '8U Rack Server', 'Διακομιστής rack 8U')}


def zoll(n, g, s):
    if g == 'E3.S':
        return '%d× E3.S' % n
    return '%d× %s"' % (n, g.replace('.', ',') if s != 'en' else g)


def zeichnung(reihen):
    """reihen: [(art, nr, anzahl, groesse, schnitt)]"""
    return {s: [(TITEL[a][s] % nr, n, g, zoll(n, g, s) + '  ·  ' + (schnitt[s] if isinstance(schnitt, dict) else schnitt), None)
                for a, nr, n, g, schnitt in reihen] for s in S3}


def ueb_alt(vorlage):
    d = json.load(open(VORL % vorlage))['descriptionTranslated']
    return {s: re.search(r'((?:Der|The|Ο) Lenovo ThinkSystem [^.]*\.\s[^.]*\.)', d[s]).group(1) for s in S3}


def ueberblick(k):
    o = {}
    for s in S3:
        a = {'de': 'Der Lenovo ThinkSystem %s ist ein Server im Format %s aus der %s ThinkSystem-Generation. ',
             'en': 'The Lenovo ThinkSystem %s is a %s server from the %s ThinkSystem generation. ',
             'el': 'Ο Lenovo ThinkSystem %s είναι διακομιστής σε μορφή %s της %s γενιάς ThinkSystem. '}[s]
        b = {'de': 'Er nimmt %s auf und bietet %d Speicherbänke für bis zu %s.',
             'en': 'It takes %s and offers %d memory slots for up to %s.',
             'el': 'Δέχεται %s και διαθέτει %d υποδοχές μνήμης για έως %s.'}[s]
        o[s] = a % (k['modell'], k['bauform'], GEN_WORT[k['gen']][s]) + \
               b % (PROZ_ANZ[k['sockel']][s], k['baenke'], k['max'][s])
    return o


GEH = d3('Für die Laufwerke stehen mehrere Gehäusevarianten zur Wahl.',
         'Several chassis variants are available for the drives.',
         'Για τους δίσκους διατίθενται περισσότερες παραλλαγές πλαισίου.')
EINSATZ = {  # Reihenfolge wie in der Vorlage 52105
 'virt': d3('Virtualisierung mit mehreren Dutzend Maschinen auf einem Wirt',
            'Virtualisation with several dozen machines on one host',
            'Εικονικοποίηση με αρκετές δεκάδες μηχανές σε έναν host'),
 'db': d3('Datenbanken, bei denen Arbeitsspeicher und Anbindung über die Leistung entscheiden',
          'Databases where memory and I/O decide performance',
          'Βάσεις δεδομένων όπου η μνήμη και η διασύνδεση καθορίζουν την απόδοση'),
 'spei': d3('Speicher- und Sicherungsserver mit großen Datenmengen',
            'Storage and backup servers holding large volumes of data',
            'Διακομιστές αποθήκευσης και αντιγράφων ασφαλείας με μεγάλο όγκο δεδομένων'),
 'gpu': d3('Rechenlasten mit Grafikbeschleunigern, etwa Bildverarbeitung oder Modelltraining',
           'Compute workloads with accelerators, such as image processing or model training',
           'Υπολογιστικά φορτία με επιταχυντές, όπως επεξεργασία εικόνας ή εκπαίδευση μοντέλων'),
}


def spec(**k):
    gpu = k.get('gpu')
    z = {}
    for s in S3:
        L = LAB[s]
        g4 = [(L[7], k['erw'][s])]
        if gpu:
            g4.append((L[8], gpu[s] if isinstance(gpu, dict) else gpu))
        g4.append((L[9], k['netz'][s]))
        z[s] = [[k['gen']],
                list(zip(L[:5], [SOCKEL_K[k['sockel']][s], k['proz'][s], str(k['baenke']),
                                 k['typ'][s], k['max'][s]])),
                [(L[5], k['ctrl'][s]), (L[6], k['boot'][s])],
                g4,
                [(L[10], k['nt'][s]), (L[11], k['tiefe'][s])]]
    kern = {'de': 'bis %d je CPU', 'en': 'up to %d per CPU', 'el': 'έως %d ανά CPU'}
    bis = {'de': 'bis %s', 'en': 'up to %s', 'el': 'έως %s'}
    jahre = {'de': 'bis 5 Jahre', 'en': 'up to 5 years', 'el': 'έως 5 έτη'}
    KL = {'de': ('Sockel', 'Kerne', 'Speicher', 'Laufwerke', 'Bauform', 'Garantie'),
          'en': ('Sockets', 'Cores', 'Memory', 'Drives', 'Form factor', 'Warranty'),
          'el': ('Υποδοχές', 'Πυρήνες', 'Μνήμη', 'Δίσκοι', 'Μορφή', 'Εγγύηση')}
    kach = {s: list(zip(KL[s], [SOCKEL_K[k['sockel']][s], kern[s] % k['kerne'], bis[s] % k['max'][s],
                                bis[s] % k['lw_k'][s], k['bauform'], jahre[s]])) for s in S3}
    # Ersetzungen im fertigen Text: Gehaeusesatz, Einsatzgebiete
    ers = {s: [] for s in S3}
    if k.get('geh'):
        for s in S3:
            ers[s].append((GEH[s], k['geh'][s]))
    for alt, neu in k.get('einsatz', {}).items():
        for s in S3:
            ers[s].append(('<span>%s</span>' % EINSATZ[alt][s], '<span>%s</span>' % neu[s]))
    return {
     'sku': k['sku'], 'vorlage': k['vorlage'], 'modellname': k['modell'],
     'augenbraue': {s: 'Lenovo ThinkSystem · ' + k['bauform'] for s in S3},
     'kacheln': kach, 'zeilen': z, 'zeichnung': zeichnung(k['zeichnung']),
     'ueberblick_alt': ueb_alt(k['vorlage']), 'ueberblick': ueberblick(k),
     'ersetzen': ers,
     'verboten': ['SR650 V3', 'Xeon Scalable', 'DDR4', 'PCIe 4.0 x16', 'XClarity Controller 2',
                  '5600 MT/s', '76,6 cm', '76.6 cm', '750 W', 'dritten', 'third', 'τρίτης',
                  'HPE', 'Dell', 'ProLiant', 'PowerEdge'] + k.get('verboten', []),
     'art': SEO_ART[k['art']], 'seo': k['seo'], 'gen': k['gen'],
    }


# ------------------------------------------------------------- Bausteine
RAID_V4 = d3('Onboard-NVMe mit Intel VROC, Tri-Mode-RAID für NVMe, 12-Gbit/s-SAS/SATA-RAID und -HBA',
             'Onboard NVMe with Intel VROC, tri-mode RAID for NVMe, 12 Gbps SAS/SATA RAID and HBA',
             'Ενσωματωμένο NVMe με Intel VROC, tri-mode RAID για NVMe, RAID και HBA SAS/SATA 12 Gbit/s')
BOOT_V4 = d3('M.2: 2 im Betrieb wechselbare Schächte vorn oder hinten, oder internes Modul für 2 M.2 SSD',
             'M.2: 2 hot-swap bays at the front or rear, or internal module for 2 M.2 SSDs',
             'M.2: 2 θέσεις hot-swap εμπρός ή πίσω, ή εσωτερική μονάδα για 2 M.2 SSD')
BOOT_4S = d3('M.2: 2 im Betrieb wechselbare Schächte hinten, oder internes Modul für 2 M.2 SSD',
             'M.2: 2 hot-swap bays at the rear, or internal module for 2 M.2 SSDs',
             'M.2: 2 θέσεις hot-swap πίσω, ή εσωτερική μονάδα για 2 M.2 SSD')
XCC3 = d3('eigener Anschluss für XClarity Controller 3', 'dedicated XClarity Controller 3 port',
          'ξεχωριστή θύρα για XClarity Controller 3')


def netz(n, x, gbe):
    return {s: {'de': 'kein eingebauter Anschluss, %d Steckplätze OCP 3.0 mit PCIe 5.0 %s<br>%s<br>%s',
                'en': 'no embedded port, %d OCP 3.0 slots with PCIe 5.0 %s<br>%s<br>%s',
                'el': 'χωρίς ενσωματωμένη θύρα, %d θέσεις OCP 3.0 με PCIe 5.0 %s<br>%s<br>%s'}[s]
            % (n, x, gbe[s], XCC3[s]) for s in S3}


def nt(de, en, el, n=2):
    hp = {'de': 'im Betrieb wechselbar, redundant', 'en': 'hot-plug, redundant',
          'el': 'αντικατάσταση εν λειτουργία, εφεδρικά'}
    return {'de': de + '<br>' + hp['de'], 'en': en + '<br>' + hp['en'], 'el': el + '<br>' + hp['el']}


P6 = d3('Intel Xeon 6700P/6500P (P-Core), bis 86 Kerne je Prozessor',
        'Intel Xeon 6700P/6500P (P-Core), up to 86 cores per processor',
        'Intel Xeon 6700P/6500P (P-Core), έως 86 πυρήνες ανά επεξεργαστή')
P67 = d3('Intel Xeon 6700P (P-Core), bis 86 Kerne je Prozessor',
         'Intel Xeon 6700P (P-Core), up to 86 cores per processor',
         'Intel Xeon 6700P (P-Core), έως 86 πυρήνες ανά επεξεργαστή')
MR8000 = d3('DDR5 RDIMM, 3DS RDIMM oder MRDIMM, bis 6400 MT/s (MRDIMM 8000 MT/s), ECC',
            'DDR5 RDIMM, 3DS RDIMM or MRDIMM, up to 6400 MT/s (MRDIMM 8000 MT/s), ECC',
            'DDR5 RDIMM, 3DS RDIMM ή MRDIMM, έως 6400 MT/s (MRDIMM 8000 MT/s), ECC')
R3DS = d3('DDR5 RDIMM oder 3DS RDIMM, bis 6400 MT/s, ECC', 'DDR5 RDIMM or 3DS RDIMM, up to 6400 MT/s, ECC',
          'DDR5 RDIMM ή 3DS RDIMM, έως 6400 MT/s, ECC')
GBE100 = d3('1, 10, 25 oder 100 GbE', '1, 10, 25 or 100 GbE', '1, 10, 25 ή 100 GbE')
GBE400 = d3('bis 400 GbE', 'up to 400 GbE', 'έως 400 GbE')
NT_2U = nt('800 W, 1.300 W, 2.000 W, 2.700 W und 3.200 W, Platinum oder Titanium',
           '800 W, 1,300 W, 2,000 W, 2,700 W and 3,200 W, Platinum or Titanium',
           '800 W, 1.300 W, 2.000 W, 2.700 W και 3.200 W, Platinum ή Titanium')
NT_4S = '1.300 W, 2.000 W, 2.700 W und 3.200 W, Platinum oder Titanium, nur 230 V'
SSN = 'SAS/SATA/NVMe'

MODELLE = [
 spec(sku='52110', vorlage='52105', modell='SR630 V4', bauform='1U Rack', art='1U', gen='V4', sockel=2,
      proz=d3('Intel Xeon 6700P/6500P (P-Core) oder 6700E (E-Core), bis 144 Kerne je Prozessor',
              'Intel Xeon 6700P/6500P (P-Core) or 6700E (E-Core), up to 144 cores per processor',
              'Intel Xeon 6700P/6500P (P-Core) ή 6700E (E-Core), έως 144 πυρήνες ανά επεξεργαστή'),
      kerne=144, baenke=32, typ=MR8000, max=d3('8 TB'), lw_k=d3('12x 2,5"', '12x 2.5"', '12x 2,5"'),
      ctrl=RAID_V4, boot=BOOT_V4,
      erw=d3('bis 3 Steckplätze PCIe 5.0, dazu 2 Steckplätze OCP 3.0',
             'up to 3 PCIe 5.0 slots, plus 2 OCP 3.0 slots', 'έως 3 θέσεις PCIe 5.0, και 2 θέσεις OCP 3.0'),
      gpu='NVIDIA L4 24GB', netz=netz(2, 'x8 / x16', GBE100),
      nt=nt('800 W, 1.300 W und 2.000 W, Platinum oder Titanium', '800 W, 1,300 W and 2,000 W, Platinum or Titanium',
            '800 W, 1.300 W και 2.000 W, Platinum ή Titanium'),
      tiefe=d3('78,8 cm', '78.8 cm', '78,8 cm'),
      zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', 'SAS/SATA'), ('r', 1, 2, '2.5', SSN)],
      seo=dict(lw=d3('12× 2,5"', '12× 2.5"', '12× 2,5"'))),
 spec(sku='52111', vorlage='52105', modell='SR650 V4', bauform='2U Rack', art='2U', gen='V4', sockel=2,
      proz=P6, kerne=86, baenke=32, typ=MR8000, max=d3('8 TB'), lw_k=d3('40x 2,5"', '40x 2.5"', '40x 2,5"'),
      ctrl=RAID_V4, boot=BOOT_V4,
      erw=d3('bis 10 Steckplätze PCIe 5.0, dazu 2 Steckplätze OCP 3.0',
             'up to 10 PCIe 5.0 slots, plus 2 OCP 3.0 slots', 'έως 10 θέσεις PCIe 5.0, και 2 θέσεις OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB, NVIDIA H100 NVL 94GB, NVIDIA RTX 4000 Ada 20GB, '
          'NVIDIA RTX 4500 Ada 24GB, NVIDIA RTX 6000 Ada 48GB, NVIDIA RTX PRO 6000 Blackwell Max-Q',
      netz=netz(2, 'x8 / x16', GBE400), nt=NT_2U, tiefe=d3('79,6 cm', '79.6 cm', '79,6 cm'),
      zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', 'SAS/SATA'),
                 ('m', 1, 8, '2.5', SSN), ('r', 1, 8, '2.5', SSN), ('r', 2, 4, '3.5', 'SAS/SATA')],
      seo=dict(lw=d3('40× 2,5"', '40× 2.5"', '40× 2,5"'))),
 spec(sku='52112', vorlage='52105', modell='SR650a V4', bauform='2U Rack', art='2U', gen='V4', sockel=2,
      proz=P6, kerne=86, baenke=32, typ=MR8000, max=d3('8 TB'), lw_k=d3('8x 2,5"', '8x 2.5"', '8x 2,5"'),
      ctrl=RAID_V4, boot=BOOT_V4,
      erw=d3('bis 8 Steckplätze vorn für Grafikkarten und bis 6 hinten, alle PCIe 5.0, dazu 2 Steckplätze OCP 3.0',
             'up to 8 front slots for GPUs and up to 6 at the rear, all PCIe 5.0, plus 2 OCP 3.0 slots',
             'έως 8 θέσεις εμπρός για κάρτες γραφικών και έως 6 πίσω, όλες PCIe 5.0, και 2 θέσεις OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB, NVIDIA H100 NVL 94GB, NVIDIA H200 NVL 141GB, '
          'NVIDIA RTX PRO 4500 Blackwell Server Edition, NVIDIA RTX PRO 6000 Blackwell Server Edition',
      netz=netz(2, 'x8 / x16', GBE400), nt=NT_2U, tiefe=d3('92,4 cm', '92.4 cm', '92,4 cm'),
      zeichnung=[('v', 1, 8, '2.5', SSN)],
      geh=d3('Vorn nimmt er bis zu vier Grafikkarten doppelter Breite oder acht einfacher Breite auf, daneben acht Laufwerke.',
             'At the front it takes up to four double-width or eight single-width GPUs, alongside eight drives.',
             'Εμπρός δέχεται έως τέσσερις κάρτες γραφικών διπλού πλάτους ή οκτώ μονού πλάτους, μαζί με οκτώ δίσκους.'),
      einsatz={'spei': d3('Inferenz und Feinabstimmung von KI-Modellen',
                          'AI inference and fine-tuning of models',
                          'Inference και fine-tuning μοντέλων τεχνητής νοημοσύνης')},
      seo=dict(lw=d3('8× 2,5"', '8× 2.5"', '8× 2,5"'))),
 spec(sku='52113', vorlage='52105', modell='SR850 V4', bauform='2U Rack', art='2U', gen='V4', sockel=4,
      proz=P67, kerne=86, baenke=64, typ=R3DS, max=d3('16 TB'), lw_k=d3('24x 2,5"', '24x 2.5"', '24x 2,5"'),
      ctrl=RAID_V4, boot=BOOT_4S,
      erw=d3('bis 12 Steckplätze PCIe (11× 5.0, 1× 4.0), dazu 2 Steckplätze OCP 3.0',
             'up to 12 PCIe slots (11× 5.0, 1× 4.0), plus 2 OCP 3.0 slots',
             'έως 12 θέσεις PCIe (11× 5.0, 1× 4.0), και 2 θέσεις OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB', netz=netz(2, 'x16', GBE400),
      nt=nt(NT_4S, '1,300 W, 2,000 W, 2,700 W and 3,200 W, Platinum or Titanium, 230 V only',
            '1.300 W, 2.000 W, 2.700 W και 3.200 W, Platinum ή Titanium, μόνο 230 V'),
      tiefe=d3('90,6 cm (mit E3.S 94,6 cm)', '90.6 cm (94.6 cm with E3.S)', '90,6 cm (94,6 cm με E3.S)'),
      zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 16, '2.5', SSN), ('v', 3, 8, '2.5', SSN)],
      seo=dict(lw=d3('24× 2,5"', '24× 2.5"', '24× 2,5"'))),
 spec(sku='52114', vorlage='52105', modell='SR860 V4', bauform='4U Rack', art='4U', gen='V4', sockel=4,
      proz=P67, kerne=86, baenke=64, typ=R3DS, max=d3('16 TB'), lw_k=d3('48x 2,5"', '48x 2.5"', '48x 2,5"'),
      ctrl=RAID_V4, boot=BOOT_4S,
      erw=d3('bis 18 Steckplätze PCIe (16× 5.0, 2× 4.0), dazu 2 Steckplätze OCP 3.0',
             'up to 18 PCIe slots (16× 5.0, 2× 4.0), plus 2 OCP 3.0 slots',
             'έως 18 θέσεις PCIe (16× 5.0, 2× 4.0), και 2 θέσεις OCP 3.0'),
      gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB', netz=netz(2, 'x16', GBE400),
      nt=nt(NT_4S.replace('Platinum', 'bis 4 Netzteile, Platinum', 1),
            '1,300 W, 2,000 W, 2,700 W and 3,200 W, up to 4 power supplies, Platinum or Titanium, 230 V only',
            '1.300 W, 2.000 W, 2.700 W και 3.200 W, έως 4 τροφοδοτικά, Platinum ή Titanium, μόνο 230 V'),
      tiefe=d3('90,6 cm (mit E3.S 94,6 cm)', '90.6 cm (94.6 cm with E3.S)', '90,6 cm (94,6 cm με E3.S)'),
      zeichnung=[('v', 1, 48, '2.5', d3('SAS/SATA, davon bis 24 auch NVMe', 'SAS/SATA, up to 24 of them also NVMe',
                                         'SAS/SATA, έως 24 από αυτούς και NVMe'))],
      seo=dict(lw=d3('48× 2,5"', '48× 2.5"', '48× 2,5"'))),
 spec(sku='52115', vorlage='52105', modell='SR450 V4', bauform='2U Rack', art='2U', gen='V4', sockel=1,
      proz=d3('Intel Xeon 6700P/6500P (P-Core), bis 32 Kerne', 'Intel Xeon 6700P/6500P (P-Core), up to 32 cores',
              'Intel Xeon 6700P/6500P (P-Core), έως 32 πυρήνες'),
      kerne=32, baenke=8, typ=d3('DDR5 RDIMM, 6400 MT/s, ECC', 'DDR5 RDIMM, 6400 MT/s, ECC', 'DDR5 RDIMM, 6400 MT/s, ECC'),
      max=d3('512 GB'), lw_k=d3('8x 3,5"', '8x 3.5"', '8x 3,5"'),
      ctrl=d3('Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID und -HBA',
              'Onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID and HBA',
              'Ενσωματωμένο NVMe με Intel VROC, RAID και HBA SAS/SATA 12 Gbit/s'),
      boot=d3('M.2: 2 im Betrieb wechselbare Schächte hinten', 'M.2: 2 hot-swap bays at the rear',
              'M.2: 2 θέσεις hot-swap πίσω'),
      erw=d3('3 Steckplätze PCIe 5.0 (niedrige Bauhöhe), dazu 1 Steckplatz OCP 3.0',
             '3 PCIe 5.0 slots (low profile), plus 1 OCP 3.0 slot',
             '3 θέσεις PCIe 5.0 (χαμηλού προφίλ), και 1 θέση OCP 3.0'),
      gpu=None,
      netz={s: {'de': 'kein eingebauter Anschluss, 1 Steckplatz OCP 3.0 mit PCIe 5.0 x8<br>bis 25 GbE<br>%s',
                'en': 'no embedded port, 1 OCP 3.0 slot with PCIe 5.0 x8<br>up to 25 GbE<br>%s',
                'el': 'χωρίς ενσωματωμένη θύρα, 1 θέση OCP 3.0 με PCIe 5.0 x8<br>έως 25 GbE<br>%s'}[s] % XCC3[s]
            for s in S3},
      nt=nt('800 W und 1.300 W Titanium', '800 W and 1,300 W Titanium', '800 W και 1.300 W Titanium'),
      tiefe=d3('79,7 cm', '79.7 cm', '79,7 cm'),
      zeichnung=[('v', 1, 8, '2.5', 'SAS/SATA'), ('v', 2, 8, '2.5', 'NVMe'), ('v', 3, 8, '3.5', 'SAS/SATA')],
      einsatz={'virt': d3('Virtualisierung mit einer überschaubaren Zahl von Maschinen',
                          'Virtualisation with a moderate number of machines',
                          'Εικονικοποίηση με περιορισμένο αριθμό μηχανών'),
               'gpu': d3('Datei- und Anwendungsdienste für das ganze Unternehmen',
                         'File and application services for the whole company',
                         'Υπηρεσίες αρχείων και εφαρμογών για όλη την επιχείρηση')},
      seo=dict(lw=d3('8× 3,5"', '8× 3.5"', '8× 3,5"')), verboten=['Grafikbeschleuniger', 'Accelerators', 'Επιταχυντές']),
 spec(sku='52116', vorlage='52105', modell='SR755 V5', bauform='2U Rack', art='2U', gen='V5', sockel=1,
      proz=d3('AMD EPYC 9006, bis 256 Kerne', 'AMD EPYC 9006, up to 256 cores', 'AMD EPYC 9006, έως 256 πυρήνες'),
      kerne=256, baenke=16,
      typ=d3('DDR5 RDIMM oder MRDIMM, bis 8000 MT/s (MRDIMM 12.800 MT/s), ECC',
             'DDR5 RDIMM or MRDIMM, up to 8000 MT/s (MRDIMM 12,800 MT/s), ECC',
             'DDR5 RDIMM ή MRDIMM, έως 8000 MT/s (MRDIMM 12.800 MT/s), ECC'),
      max=d3('4 TB'), lw_k=d3('16x E3.S'),
      ctrl=d3('Onboard-NVMe mit PCIe 6.0 (ohne RAID), NVMe-RAID über RAID-Adapter',
              'Onboard NVMe with PCIe 6.0 (no RAID), NVMe RAID via RAID adapter',
              'Ενσωματωμένο NVMe με PCIe 6.0 (χωρίς RAID), NVMe RAID μέσω προσαρμογέα RAID'),
      boot=d3('M.2: 2 im Betrieb wechselbare Schächte vorn', 'M.2: 2 hot-swap bays at the front',
              'M.2: 2 θέσεις hot-swap εμπρός'),
      erw=d3('bis 6 Steckplätze PCIe 6.0, davon bis 2 OCP 3.0', 'up to 6 PCIe 6.0 slots, of which up to 2 are OCP 3.0',
             'έως 6 θέσεις PCIe 6.0, από τις οποίες έως 2 OCP 3.0'),
      gpu='AMD Instinct MI350P 144GB, NVIDIA RTX PRO 4500 Blackwell Server Edition, NVIDIA RTX PRO 6000 Blackwell Server Edition',
      netz={s: {'de': 'kein eingebauter Anschluss, bis 2 Steckplätze OCP 3.0 mit PCIe 5.0 x8<br>%s',
                'en': 'no embedded port, up to 2 OCP 3.0 slots with PCIe 5.0 x8<br>%s',
                'el': 'χωρίς ενσωματωμένη θύρα, έως 2 θέσεις OCP 3.0 με PCIe 5.0 x8<br>%s'}[s] % XCC3[s] for s in S3},
      nt=nt('1.300 W, 2.000 W und 3.200 W, Platinum oder Titanium', '1,300 W, 2,000 W and 3,200 W, Platinum or Titanium',
            '1.300 W, 2.000 W και 3.200 W, Platinum ή Titanium'),
      tiefe=d3('79,6 cm', '79.6 cm', '79,6 cm'),
      zeichnung=[('v', 1, 16, 'E3.S', 'NVMe')],
      geh=d3('Vorn sitzen bis zu 16 NVMe-Laufwerke im EDSFF-Format E3.S.',
             'At the front it holds up to 16 NVMe drives in the EDSFF E3.S form factor.',
             'Εμπρός φιλοξενεί έως 16 δίσκους NVMe σε μορφή EDSFF E3.S.'),
      seo=dict(lw=d3('16× E3.S')), verboten=['Intel', 'Xeon', 'VROC']),
 spec(sku='52117', vorlage='52105', modell='SR680a V4', bauform='8U Rack', art='8U', gen='V4', sockel=2,
      proz=P67, kerne=86, baenke=32, typ=d3('DDR5 RDIMM, bis 6400 MT/s, ECC', 'DDR5 RDIMM, up to 6400 MT/s, ECC',
                                            'DDR5 RDIMM, έως 6400 MT/s, ECC'),
      max=d3('4 TB'), lw_k=d3('8x 2,5"', '8x 2.5"', '8x 2,5"'),
      ctrl=d3('Onboard-NVMe (ohne RAID)', 'Onboard NVMe (no RAID)', 'Ενσωματωμένο NVMe (χωρίς RAID)'),
      boot=d3('M.2: 2 im Betrieb wechselbare Schächte vorn, mit RAID', 'M.2: 2 hot-swap bays at the front, with RAID',
              'M.2: 2 θέσεις hot-swap εμπρός, με RAID'),
      erw=d3('4 Steckplätze PCIe 5.0 x16 vorn, dazu 1 Steckplatz OCP 3.0', '4 PCIe 5.0 x16 slots at the front, plus 1 OCP 3.0 slot',
             '4 θέσεις PCIe 5.0 x16 εμπρός, και 1 θέση OCP 3.0'),
      gpu=d3('NVIDIA HGX B300 NVL8, 8 Grafikprozessoren fest verbaut', 'NVIDIA HGX B300 NVL8, 8 GPUs built in',
             'NVIDIA HGX B300 NVL8, 8 GPU ενσωματωμένες'),
      netz=d3('8× OSFP 800 Gbit/s vorn, dazu 1 Steckplatz OCP 3.0<br>' + XCC3['de'],
              '8× OSFP 800 Gb/s at the front, plus 1 OCP 3.0 slot<br>' + XCC3['en'],
              '8× OSFP 800 Gbit/s εμπρός, και 1 θέση OCP 3.0<br>' + XCC3['el']),
      nt=nt('8× 3.200 W (N+1) oder 8× 3.800 W HVAC (N+N), Titanium', '8× 3,200 W (N+1) or 8× 3,800 W HVAC (N+N), Titanium',
            '8× 3.200 W (N+1) ή 8× 3.800 W HVAC (N+N), Titanium'),
      tiefe=d3('92,4 cm', '92.4 cm', '92,4 cm'),
      zeichnung=[('v', 1, 8, '2.5', 'NVMe')],
      geh=d3('Fest verbaut ist eine NVIDIA HGX B300 NVL8 mit acht Grafikprozessoren; vorn sitzen acht NVMe-Laufwerke.',
             'An NVIDIA HGX B300 NVL8 with eight GPUs is built in; eight NVMe drives sit at the front.',
             'Διαθέτει ενσωματωμένο NVIDIA HGX B300 NVL8 με οκτώ GPU· εμπρός βρίσκονται οκτώ δίσκοι NVMe.'),
      einsatz={'virt': d3('Training großer KI-Modelle mit acht eng gekoppelten Grafikprozessoren',
                          'Training large AI models on eight tightly coupled GPUs',
                          'Εκπαίδευση μεγάλων μοντέλων τεχνητής νοημοσύνης σε οκτώ στενά συνδεδεμένες GPU'),
               'db': d3('Inferenz mit großen Sprachmodellen bei hohem Durchsatz',
                        'High-throughput inference with large language models',
                        'Inference μεγάλων γλωσσικών μοντέλων με υψηλή απόδοση'),
               'spei': d3('Feinabstimmung von Modellen mit eigenen Unternehmensdaten',
                          'Fine-tuning models on your own company data',
                          'Fine-tuning μοντέλων με τα δικά σας εταιρικά δεδομένα'),
               'gpu': d3('Wissenschaftliche Simulationen und Hochleistungsrechnen (HPC)',
                         'Scientific simulation and high-performance computing (HPC)',
                         'Επιστημονικές προσομοιώσεις και υπολογιστική υψηλών επιδόσεων (HPC)')},
      seo=dict(lw=d3('8× 2,5" NVMe', '8× 2.5" NVMe', '8× 2,5" NVMe'))),
]
