# -*- coding: utf-8 -*-
"""Datensaetze Fujitsu PRIMERGY M8/M7, Gruppe 5 (20.12.2026).
Quelle: Fsas-Datenblaetter ds-py-rx2530-m8-en, ds-py-rx2540-m8-en, ds-py-rx4770-m8-en, ds-py-rx2530M7,
ds-py-rx2540M7, ds-py-rx4770M7, ds-py-gx2560-m7, ds-py-tx2550-m7 und die System-Konfiguratoren cnfg<MODELL>.pdf.
Prozessorlisten der M7 nach den Konfiguratoren (die M7-Datenblaetter fuehren faelschlich Xeon-6-Typen).
Noch verkauft laut eu.fsastech.com (20.12.): RX2530 M8, RX2540 M8, RX4770 M8, TX2550 M7 -> 'Neu oder Refurbished';
RX2530 M7, RX2540 M7, RX4770 M7, GX2560 M7 -> Refurbished.
Vorlagen: Rack RX2540 M5 (53106), Tower TX2550 M5 (53204)."""
import sys, re, json
sys.path.insert(0, '/home/claude/hw/lenovo_neu')
import specs_lv4 as L
import specs_lv3 as L3
from specs_lv4 import d3, S3
from specs_lv3 import x45, SSN, SS

VORL = '/home/claude/hw/fujitsu_neu/vorlagen/vorlage_%s.json'
L.SEO_ART.update(L3.L.SEO_ART)
L.SEO_ART['4U'] = ('4U Rack-Server', '4U Rack Server', 'Διακομιστής rack 4U')
IRMC = d3('eigener Anschluss für iRMC S6', 'dedicated iRMC S6 port', 'ξεχωριστή θύρα για iRMC S6')
VERB_FJ = ['RX2540 M5', 'TX2550 M5', 'Reihe M5', 'M5 generation', 'γενιάς M5', 'DDR4', 'Optane', 'Persistent', 'Persistenter',
           '2933 MT', '2666 MT', '2933 MHz', '1. und 2.', '1st and 2nd', 'PCIe 3.0', 'DynamicLoM', 'Lenovo', 'ThinkSystem', 'XClarity',
           'HPE', 'Dell', 'ProLiant', 'PowerEdge', 'Gen10']
GEH_M = d3('Für die Laufwerke stehen mehrere Gehäusevarianten zur Wahl.', 'Several chassis variants are available for the drives.',
           'Για τους δίσκους διατίθενται περισσότερες παραλλαγές πλαισίου.')
DAUER = L3.DAUER


def ueberblick(k):
    a = {'de': 'Der Fujitsu PRIMERGY %s ist ein Server im Format %s aus der Reihe %s. ',
         'en': 'The Fujitsu PRIMERGY %s is a %s server from the %s generation. ',
         'el': 'Ο Fujitsu PRIMERGY %s είναι διακομιστής σε μορφή %s της γενιάς %s. '}
    b = {'de': 'Er nimmt %s auf und bietet %d Speicherbänke für bis zu %s.', 'en': 'It takes %s and offers %d memory slots for up to %s.',
         'el': 'Δέχεται %s και διαθέτει %d υποδοχές μνήμης για έως %s.'}
    return {s: a[s] % (k['modell'], k['bauform'], k['gen']) + b[s] % (L.PROZ_ANZ[k['sockel']][s], k['baenke'], k['max'][s]) for s in S3}


def ueb_alt(vorlage):
    d = json.load(open(VORL % vorlage))['descriptionTranslated']
    return {s: re.search(r'((?:Der|The|Ο) Fujitsu PRIMERGY [^.]*\.\s[^.]*\.)', d[s]).group(1) for s in S3}


L.ueb_alt = ueb_alt
L.ueberblick = ueberblick


def fj(refurb, dauer=None, verboten=(), **k):
    k.setdefault('vorlage', '53204' if k['bauform'] == 'Tower' else '53106')
    sp = L.spec(**k)
    sp['augenbraue'] = {s: 'Fujitsu PRIMERGY · ' + k['bauform'] for s in S3}
    sp['ueberblick'] = ueberblick(k)
    sp['ueberblick_alt'] = ueb_alt(k['vorlage'])
    sp['verboten'] = VERB_FJ + list(verboten)
    if dauer:
        for s in S3:
            sp['ersetzen'][s].append((DAUER[s], dauer[s]))
    sp['refurb'] = refurb
    return sp


R5600 = d3('DDR5 RDIMM, bis 5600 MT/s, ECC', 'DDR5 RDIMM, up to 5600 MT/s, ECC', 'DDR5 RDIMM, έως 5600 MT/s, ECC')
R4800 = d3('DDR5 RDIMM, bis 4800 MT/s, ECC', 'DDR5 RDIMM, up to 4800 MT/s, ECC', 'DDR5 RDIMM, έως 4800 MT/s, ECC')
C_M8 = d3('Fujitsu PRAID für SAS, SATA und NVMe (bis 24 Gbit/s), Fujitsu-PSAS-HBA', 'Fujitsu PRAID for SAS, SATA and NVMe (up to 24 Gbps), Fujitsu PSAS HBA',
          'Fujitsu PRAID για SAS, SATA και NVMe (έως 24 Gbit/s), HBA Fujitsu PSAS')
C_M7 = d3('Onboard-SATA, Fujitsu PRAID für SAS, SATA und NVMe (bis 24 Gbit/s), Fujitsu-PSAS-HBA',
          'Onboard SATA, Fujitsu PRAID for SAS, SATA and NVMe (up to 24 Gbps), Fujitsu PSAS HBA',
          'Ενσωματωμένο SATA, Fujitsu PRAID για SAS, SATA και NVMe (έως 24 Gbit/s), HBA Fujitsu PSAS')
B_M8 = d3('2 im Betrieb wechselbare M.2 SSD (PCIe), auch als RAID 1', '2 hot-plug M.2 SSDs (PCIe), also as RAID 1',
          '2 M.2 SSD (PCIe) με αντικατάσταση εν λειτουργία, και ως RAID 1')
B_2540M8 = d3('M.2-Trägermodul, im Betrieb wechselbar, 2 M.2 SSD, auch als RAID 1', 'Hot-plug M.2 carrier module, 2 M.2 SSDs, also as RAID 1',
              'Μονάδα-φορέας M.2 με αντικατάσταση εν λειτουργία, 2 M.2 SSD, και ως RAID 1')
B_M7 = d3('M.2-Bootadapter (PDUAL), 1 oder 2 M.2 SSD', 'M.2 boot adapter (PDUAL), 1 or 2 M.2 SSDs', 'Προσαρμογέας εκκίνησης M.2 (PDUAL), 1 ή 2 M.2 SSD')
NETZ_RX = d3('1× 1GbE eingebaut<br>Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>' + IRMC['de'],
             '1× 1GbE built in<br>Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>' + IRMC['en'],
             '1× 1GbE ενσωματωμένη<br>Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>' + IRMC['el'])
NETZ_4770 = d3('kein eingebauter Anschluss, Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>' + IRMC['de'],
               'no embedded port, Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>' + IRMC['en'],
               'χωρίς ενσωματωμένη θύρα, Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>' + IRMC['el'])
NT_RX_M8 = L.nt('900 W, 1.600 W, 2.200 W und 2.400 W, Platinum oder Titanium; −48 V DC 1.300 W und 1.600 W',
                '900 W, 1,600 W, 2,200 W and 2,400 W, Platinum or Titanium; −48 V DC 1,300 W and 1,600 W',
                '900 W, 1.600 W, 2.200 W και 2.400 W, Platinum ή Titanium· −48 V DC 1.300 W και 1.600 W')
NT_2540M8 = L.nt('900 W, 1.600 W und 2.400 W, Titanium; −48 V DC 1.300 W und 1.600 W', '900 W, 1,600 W and 2,400 W, Titanium; −48 V DC 1,300 W and 1,600 W',
                 '900 W, 1.600 W και 2.400 W, Titanium· −48 V DC 1.300 W και 1.600 W')
NT_M7 = L.nt('500 W, 900 W, 1.600 W und 2.400 W, Titanium', '500 W, 900 W, 1,600 W and 2,400 W, Titanium', '500 W, 900 W, 1.600 W και 2.400 W, Titanium')
NT_4770 = d3('3 Netzteile (Standard), je 1.600 W oder 2.400 W Titanium<br>im Betrieb wechselbar, redundant',
             '3 power supplies (standard), 1,600 W or 2,400 W Titanium each<br>hot-plug, redundant',
             '3 τροφοδοτικά (βασικός εξοπλισμός), 1.600 W ή 2.400 W Titanium το καθένα<br>αντικατάσταση εν λειτουργία, εφεδρικά')
OHNE_GPU = d3('Große Datenbanken und Analysen mit sehr viel Arbeitsspeicher', 'Large databases and analytics with very large memory',
              'Μεγάλες βάσεις δεδομένων και αναλύσεις με πολύ μεγάλη μνήμη')
LW = lambda n, g='2.5': d3('%dx %s"' % (n, g.replace('.', ',')), '%dx %s"' % (n, g), '%dx %s"' % (n, g.replace('.', ',')))
Z = lambda n: d3('%d× 2,5"' % n, '%d× 2.5"' % n, '%d× 2,5"' % n)
X4H = d3('Intel Xeon Scalable 4. Gen (Gold/Platinum), bis 60 Kerne je Prozessor', 'Intel Xeon Scalable 4th Gen (Gold/Platinum), up to 60 cores per processor',
         'Intel Xeon Scalable 4ης γενιάς (Gold/Platinum), έως 60 πυρήνες ανά επεξεργαστή')
M8_VERB = ['Scalable', '5600', '4800']
M7_VERB = ['Xeon 6', '6400', 'MRDIMM']

MODELLE = [
 fj(False, sku='53110', modell='RX2530 M8', bauform='1U Rack', art='1U', gen='M8', sockel=2, proz=L.P6, kerne=86, baenke=32,
    typ=L.MR8000, max=d3('8 TB'), lw_k=LW(10), ctrl=C_M8, boot=B_M8,
    erw=d3('bis 3 Steckplätze PCIe 5.0, dazu 1 interner für den RAID-Controller und 2 Steckplätze OCP 3.0',
           'up to 3 PCIe 5.0 slots, plus 1 internal slot for the RAID controller and 2 OCP 3.0 slots',
           'έως 3 θέσεις PCIe 5.0, και 1 εσωτερική για τον ελεγκτή RAID και 2 θέσεις OCP 3.0'),
    gpu='NVIDIA L4 24GB', netz=NETZ_RX, nt=NT_RX_M8, tiefe=d3('78,0 cm', '78.0 cm', '78,0 cm'),
    zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
    seo=dict(lw=Z(10)), verboten=M8_VERB),
 fj(False, sku='53111', modell='RX2540 M8', bauform='2U Rack', art='2U', gen='M8', sockel=2, proz=L.P6, kerne=86, baenke=32,
    typ=L.MR8000, max=d3('8 TB'), lw_k=LW(30), ctrl=C_M8, boot=B_2540M8,
    erw=d3('bis 8 Steckplätze PCIe 5.0 je nach Riser, dazu 1 interner für den RAID-Controller und OCP 3.0',
           'up to 8 PCIe 5.0 slots depending on the riser, plus 1 internal slot for the RAID controller and OCP 3.0',
           'έως 8 θέσεις PCIe 5.0 ανάλογα με τον riser, και 1 εσωτερική για τον ελεγκτή RAID και OCP 3.0'),
    gpu='NVIDIA H200 NVL 141GB, NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB, NVIDIA A16 64GB, NVIDIA L4 24GB, NVIDIA RTX PRO 4000 Blackwell 24GB',
    netz=NETZ_RX, nt=NT_2540M8, tiefe=d3('77,9 cm', '77.9 cm', '77,9 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('r', 1, 6, '2.5', SSN)],
    seo=dict(lw=Z(30)), verboten=M8_VERB),
 fj(False, sku='53112', modell='RX4770 M8', bauform='3U Rack', art='3U', gen='M8', sockel=4, proz=L.P67, kerne=86, baenke=64,
    typ=L.R3DS, max=d3('16 TB'), lw_k=LW(24), ctrl=C_M8, boot=B_M8,
    erw=d3('10 Steckplätze PCIe 5.0 (6 mit zwei, 10 mit vier Prozessoren), dazu OCP 3.0',
           '10 PCIe 5.0 slots (6 with two, 10 with four processors), plus OCP 3.0',
           '10 θέσεις PCIe 5.0 (6 με δύο, 10 με τέσσερις επεξεργαστές), και OCP 3.0'),
    gpu=None, netz=NETZ_4770, nt=NT_4770, tiefe=d3('82,9 cm', '82.9 cm', '82,9 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN)], einsatz={'gpu': OHNE_GPU},
    geh=d3('Vorn sind je nach Ausführung 8, 16 oder 24 Schächte für SAS, SATA und NVMe eingebaut.',
           'Depending on the version there are 8, 16 or 24 front bays for SAS, SATA and NVMe.',
           'Ανάλογα με την έκδοση υπάρχουν εμπρός 8, 16 ή 24 θέσεις για SAS, SATA και NVMe.'),
    seo=dict(lw=Z(24)), verboten=M8_VERB + ['MRDIMM']),
 fj(True, sku='53113', modell='RX2530 M7', bauform='1U Rack', art='1U', gen='M7', sockel=2, proz=x45(64), kerne=64, baenke=32,
    typ=R5600, max=d3('8 TB'), lw_k=LW(12), ctrl=C_M7, boot=B_M7,
    erw=d3('3 Steckplätze PCIe 5.0 und 1 Steckplatz PCIe 4.0 (für den RAID-Controller), dazu OCP 3.0',
           '3 PCIe 5.0 slots and 1 PCIe 4.0 slot (for the RAID controller), plus OCP 3.0',
           '3 θέσεις PCIe 5.0 και 1 θέση PCIe 4.0 (για τον ελεγκτή RAID), και OCP 3.0'),
    gpu='NVIDIA L4 24GB, NVIDIA RTX A400 4GB', netz=NETZ_RX, nt=NT_M7, tiefe=d3('83,7 cm', '83.7 cm', '83,7 cm'),
    zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS), ('r', 1, 2, '2.5', SS)],
    seo=dict(lw=Z(12)), verboten=M7_VERB),
 fj(True, sku='53114', modell='RX2540 M7', bauform='2U Rack', art='2U', gen='M7', sockel=2, proz=x45(64), kerne=64, baenke=32,
    typ=R5600, max=d3('8 TB'), lw_k=LW(28), ctrl=C_M7, boot=B_M7,
    erw=d3('bis 8 Steckplätze PCIe 5.0 und 4.0 je nach Riser, davon 1 für den RAID-Controller, dazu OCP 3.0',
           'up to 8 PCIe 5.0 and 4.0 slots depending on the riser, 1 of them for the RAID controller, plus OCP 3.0',
           'έως 8 θέσεις PCIe 5.0 και 4.0 ανάλογα με τον riser, η 1 για τον ελεγκτή RAID, και OCP 3.0'),
    gpu='NVIDIA L40S 48GB, NVIDIA A16 64GB, NVIDIA L4 24GB, NVIDIA RTX 6000 Ada 48GB, NVIDIA RTX 4000 Ada 20GB, NVIDIA RTX A400 4GB',
    netz=NETZ_RX, nt=NT_M7, tiefe=d3('87,3 cm', '87.3 cm', '87,3 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('r', 1, 4, '2.5', SS)],
    seo=dict(lw=Z(28)), verboten=M7_VERB),
 fj(True, sku='53115', modell='RX4770 M7', bauform='3U Rack', art='3U', gen='M7', sockel=4, proz=X4H, kerne=60, baenke=64,
    typ=R4800, max=d3('16 TB'), lw_k=LW(24), ctrl=C_M7, boot=B_M7,
    erw=d3('10 Steckplätze PCIe 5.0 und 4.0 (6 mit zwei, 10 mit vier Prozessoren), dazu OCP 3.0',
           '10 PCIe 5.0 and 4.0 slots (6 with two, 10 with four processors), plus OCP 3.0',
           '10 θέσεις PCIe 5.0 και 4.0 (6 με δύο, 10 με τέσσερις επεξεργαστές), και OCP 3.0'),
    gpu='NVIDIA H100 80GB, NVIDIA A16 64GB, NVIDIA L4 24GB, NVIDIA RTX A400 4GB', netz=NETZ_4770, nt=NT_4770,
    tiefe=d3('83,1 cm', '83.1 cm', '83,1 cm'), zeichnung=[('v', 1, 24, '2.5', SSN)],
    geh=d3('Vorn sind je nach Ausführung 8 oder 24 Schächte für SAS, SATA und NVMe eingebaut.',
           'Depending on the version there are 8 or 24 front bays for SAS, SATA and NVMe.',
           'Ανάλογα με την έκδοση υπάρχουν εμπρός 8 ή 24 θέσεις για SAS, SATA και NVMe.'),
    seo=dict(lw=Z(24)), verboten=M7_VERB + ['5600']),
 fj(True, sku='53116', modell='GX2560 M7', bauform='4U Rack', art='4U', gen='M7', sockel=2, proz=x45(64), kerne=64, baenke=32,
    typ=R5600, max=d3('2 TB'), lw_k=LW(8),
    ctrl=d3('Onboard-SATA, Fujitsu PRAID für SAS, SATA und NVMe, Fujitsu-PSAS-HBA', 'Onboard SATA, Fujitsu PRAID for SAS, SATA and NVMe, Fujitsu PSAS HBA',
            'Ενσωματωμένο SATA, Fujitsu PRAID για SAS, SATA και NVMe, HBA Fujitsu PSAS'),
    boot=d3('M.2-PCIe-SSD zum Booten (nicht im Betrieb wechselbar)', 'M.2 PCIe SSD for booting (not hot-plug)',
            'M.2 PCIe SSD για εκκίνηση (χωρίς αντικατάσταση εν λειτουργία)'),
    erw=d3('6 Steckplätze PCIe 5.0 x16', '6 PCIe 5.0 x16 slots', '6 θέσεις PCIe 5.0 x16'),
    gpu=d3('4 fest verbaute Grafikprozessoren NVIDIA HGX H100 80GB (SXM5)', '4 built-in NVIDIA HGX H100 80GB GPUs (SXM5)',
           '4 ενσωματωμένοι επεξεργαστές γραφικών NVIDIA HGX H100 80GB (SXM5)'),
    netz=d3('Netzwerkkarten wahlweise: 1, 10, 25 oder 100 GbE<br>Fernverwaltung über IPMI 2.0', 'Network adapters as required: 1, 10, 25 or 100 GbE<br>remote management via IPMI 2.0',
            'Κάρτες δικτύου κατ’ επιλογή: 1, 10, 25 ή 100 GbE<br>απομακρυσμένη διαχείριση μέσω IPMI 2.0'),
    nt=L.nt('4× 3.000 W', '4× 3,000 W', '4× 3.000 W'), tiefe=d3('86,9 cm', '86.9 cm', '86,9 cm'),
    zeichnung=[('v', 1, 8, '2.5', d3('6× SAS/SATA, 2× NVMe', '6× SAS/SATA, 2× NVMe', '6× SAS/SATA, 2× NVMe'))],
    geh=d3('Er trägt vier fest verbaute Grafikprozessoren NVIDIA HGX H100 (SXM5); vorn sitzen sechs Schächte für SAS/SATA und zwei für NVMe.',
           'It carries four built-in NVIDIA HGX H100 GPUs (SXM5); at the front there are six bays for SAS/SATA and two for NVMe.',
           'Φέρει τέσσερις ενσωματωμένους επεξεργαστές γραφικών NVIDIA HGX H100 (SXM5)· εμπρός υπάρχουν έξι θέσεις για SAS/SATA και δύο για NVMe.'),
    einsatz={'virt': d3('Training von KI-Modellen mit vier eng gekoppelten Grafikprozessoren', 'Training AI models on four tightly coupled GPUs',
                        'Εκπαίδευση μοντέλων τεχνητής νοημοσύνης σε τέσσερις στενά συνδεδεμένες GPU'),
             'db': L3.EIN_KI['db'], 'spei': L3.EIN_KI['spei'], 'gpu': L3.EIN_KI['gpu']},
    seo=dict(lw=Z(8)), verboten=M7_VERB + ['iRMC']),
 fj(False, sku='53205', modell='TX2550 M7', bauform='Tower', art='Tower', gen='M7', sockel=2, proz=x45(32), kerne=32, baenke=16,
    typ=R5600, max=d3('4 TB'), lw_k=LW(32), ctrl=C_M7, boot=B_M7,
    erw=d3('6 Steckplätze PCIe 5.0 und 4.0, mit Riser-Karte bis 10; bis zu 4 Grafikkarten doppelter Breite',
           '6 PCIe 5.0 and 4.0 slots, up to 10 with a riser card; up to 4 double-width GPUs',
           '6 θέσεις PCIe 5.0 και 4.0, με κάρτα riser έως 10· έως 4 κάρτες γραφικών διπλού πλάτους'),
    gpu='NVIDIA L40S 48GB, NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB, NVIDIA A16 64GB, NVIDIA L4 24GB, NVIDIA RTX PRO 4000 Blackwell 24GB, NVIDIA RTX A400 4GB',
    netz=d3('2× 1GbE eingebaut<br>' + IRMC['de'], '2× 1GbE built in<br>' + IRMC['en'], '2× 1GbE ενσωματωμένες<br>' + IRMC['el']),
    nt=d3('500 W, 900 W, 1.600 W und 2.400 W, Titanium<br>je nach Ausführung fest eingebaut oder im Betrieb wechselbar',
          '500 W, 900 W, 1,600 W and 2,400 W, Titanium<br>fixed or hot-plug depending on the version',
          '500 W, 900 W, 1.600 W και 2.400 W, Titanium<br>σταθερά ή με αντικατάσταση εν λειτουργία, ανάλογα με την έκδοση'),
    tiefe=d3('77,6 cm', '77.6 cm', '77,6 cm'),
    zeichnung=[('v', 1, 32, '2.5', SSN), ('v', 2, 8, '3.5', SS)],
    dauer=d3('Als Unternehmenshardware bringt er eine eigene Fernverwaltung (iRMC S6) mit. Je nach Ausführung hat er ein fest eingebautes Netzteil oder zwei im Betrieb wechselbare Netzteile.',
             'As enterprise hardware it comes with dedicated remote management (iRMC S6). Depending on the version it has one fixed power supply or two hot-swappable ones.',
             'Ως επαγγελματικός εξοπλισμός διαθέτει ξεχωριστή απομακρυσμένη διαχείριση (iRMC S6). Ανάλογα με την έκδοση έχει ένα σταθερό τροφοδοτικό ή δύο με αντικατάσταση εν λειτουργία.'),
    seo=dict(lw=Z(32)), verboten=M7_VERB),
]
