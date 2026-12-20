# -*- coding: utf-8 -*-
"""Datensaetze Fujitsu PRIMERGY, uebrige Modelle (Gruppe 7, 20.12.2026). Daten: claude/fujitsu-rest-modelldaten.md.
Neu oder Refurbished: RX2450 M2, TX1310 M5. Refurbished: alle anderen.
Vorlagen: RX2540 M5 (53106) Rack und GX2570, TX1330 M5 (53202) kleine Tower, TX2550 M5 (53204) TX2560 M2."""
import sys
sys.path.insert(0, '/home/claude/hw/fujitsu_neu')
import specs_fj6 as F6
from specs_fj6 import fj, L, d3, S3, VORL, SS, SSN, LW, Z, F7, VERB_M5, IRMC6, IRMC5, B_M6, C_M6, N_KLEIN, nt_klein, K_DAUER, EIN_KLEIN

L3 = F7.L3
VERB_2S = VERB_M5 + ['RX2540 M5', 'DDR5', '1. und 2.', '1st and 2nd', '1ης και 2ης']
VERB_AMD = VERB_M5 + ['RX2540 M5', 'Xeon', 'Intel Optane']
VERB_KL = VERB_M5 + ['TX1330 M5', 'DDR5', 'Scalable', 'OCP', 'Xeon 6300']
OHNE_M5 = lambda v: [w for w in v if w not in ('Reihe M5', 'M5 generation', 'γενιάς M5')]
VERB_T = VERB_M5 + ['TX2550 M5', 'DDR5', 'Scalable', 'OCP']
IRMC4 = d3('eigener Anschluss für iRMC S4', 'dedicated iRMC S4 port', 'ξεχωριστή θύρα για iRMC S4')
IPMI = d3('eigener Anschluss für die Fernverwaltung (BMC, IPMI 2.0)', 'dedicated remote management port (BMC, IPMI 2.0)',
          'ξεχωριστή θύρα απομακρυσμένης διαχείρισης (BMC, IPMI 2.0)')
N2 = lambda irmc: d3('2× 1GbE eingebaut<br>' + irmc['de'], '2× 1GbE built in<br>' + irmc['en'], '2× 1GbE ενσωματωμένες<br>' + irmc['el'])
P400 = 'NVIDIA Quadro P400 2GB'

# Prozessoren
EP9 = d3('AMD EPYC 9004 oder 9005, bis 160 Kerne je Prozessor', 'AMD EPYC 9004 or 9005, up to 160 cores per processor',
         'AMD EPYC 9004 ή 9005, έως 160 πυρήνες ανά επεξεργαστή')
EP7 = d3('AMD EPYC 7002 oder 7003, bis 64 Kerne je Prozessor', 'AMD EPYC 7002 or 7003, up to 64 cores per processor',
         'AMD EPYC 7002 ή 7003, έως 64 πυρήνες ανά επεξεργαστή')
X3G = d3('Intel Xeon Scalable 3. Gen (Gold und Platinum), bis 36 Kerne je Prozessor', 'Intel Xeon Scalable 3rd Gen (Gold and Platinum), up to 36 cores per processor',
         'Intel Xeon Scalable 3ης γενιάς (Gold και Platinum), έως 36 πυρήνες ανά επεξεργαστή')
X2B = d3('Intel Xeon Scalable 2. Gen (Bronze, Silver, Gold 5200), bis 20 Kerne je Prozessor',
         'Intel Xeon Scalable 2nd Gen (Bronze, Silver, Gold 5200), up to 20 cores per processor',
         'Intel Xeon Scalable 2ης γενιάς (Bronze, Silver, Gold 5200), έως 20 πυρήνες ανά επεξεργαστή')
X1B = d3('Intel Xeon Scalable 1. Gen (Bronze, Silver, Gold 5100), bis 14 Kerne je Prozessor',
         'Intel Xeon Scalable 1st Gen (Bronze, Silver, Gold 5100), up to 14 cores per processor',
         'Intel Xeon Scalable 1ης γενιάς (Bronze, Silver, Gold 5100), έως 14 πυρήνες ανά επεξεργαστή')
E23 = d3('Intel Xeon E-2300 oder Pentium G6405, bis 8 Kerne', 'Intel Xeon E-2300 or Pentium G6405, up to 8 cores',
         'Intel Xeon E-2300 ή Pentium G6405, έως 8 πυρήνες')
E23_6 = d3('Intel Xeon E-2300 oder Pentium G6405, bis 6 Kerne', 'Intel Xeon E-2300 or Pentium G6405, up to 6 cores',
           'Intel Xeon E-2300 ή Pentium G6405, έως 6 πυρήνες')
E21 = d3('Intel Xeon E-2100 oder E-2200, Core i3, Pentium; bis 8 Kerne', 'Intel Xeon E-2100 or E-2200, Core i3, Pentium; up to 8 cores',
         'Intel Xeon E-2100 ή E-2200, Core i3, Pentium· έως 8 πυρήνες')
E5 = d3('Intel Xeon E5-2600 v4, bis 22 Kerne je Prozessor', 'Intel Xeon E5-2600 v4, up to 22 cores per processor',
        'Intel Xeon E5-2600 v4, έως 22 πυρήνες ανά επεξεργαστή')
# Speicher
R5 = d3('DDR5 RDIMM oder 3DS RDIMM, bis 6400 MT/s (EPYC 9005), ECC', 'DDR5 RDIMM or 3DS RDIMM, up to 6400 MT/s (EPYC 9005), ECC',
        'DDR5 RDIMM ή 3DS RDIMM, έως 6400 MT/s (EPYC 9005), ECC')
R4 = lambda mt, lr=True: d3('DDR4 RDIMM%s, bis %s MT/s, ECC' % (' oder LRDIMM' if lr else '', mt), 'DDR4 RDIMM%s, up to %s MT/s, ECC' % (' or LRDIMM' if lr else '', mt),
                            'DDR4 RDIMM%s, έως %s MT/s, ECC' % (' ή LRDIMM' if lr else '', mt))
U4 = lambda mt: d3('DDR4 UDIMM, bis %s MT/s, ECC' % mt, 'DDR4 UDIMM, up to %s MT/s, ECC' % mt, 'DDR4 UDIMM, έως %s MT/s, ECC' % mt)
# Controller und Boot
C_ALT = d3('Onboard-SATA, Fujitsu PRAID für SAS und SATA (12 Gbit/s), Fujitsu-PSAS-HBA', 'Onboard SATA, Fujitsu PRAID for SAS and SATA (12 Gbps), Fujitsu PSAS HBA',
           'Ενσωματωμένο SATA, Fujitsu PRAID για SAS και SATA (12 Gbit/s), HBA Fujitsu PSAS')
B300 = d3('PDUAL CP300 mit 2 M.2 SSD als RAID 1; nicht im Betrieb wechselbar', 'PDUAL CP300 with 2 M.2 SSDs as RAID 1; not hot-plug',
          'PDUAL CP300 με 2 M.2 SSD ως RAID 1· χωρίς αντικατάσταση εν λειτουργία')
B100 = d3('PDUAL CP100 mit 2 M.2 SSD als RAID 1, oder M.2 SSD; nicht im Betrieb wechselbar', 'PDUAL CP100 with 2 M.2 SSDs as RAID 1, or M.2 SSD; not hot-plug',
          'PDUAL CP100 με 2 M.2 SSD ως RAID 1, ή M.2 SSD· χωρίς αντικατάσταση εν λειτουργία')
B200 = d3('PDUAL CP200 mit 2 M.2 SSD, M.2 SSD oder Dual microSD (für VMware ESXi)', 'PDUAL CP200 with 2 M.2 SSDs, M.2 SSD or dual microSD (for VMware ESXi)',
          'PDUAL CP200 με 2 M.2 SSD, M.2 SSD ή διπλή microSD (για VMware ESXi)')
BAP = d3('PDUAL AP200 mit 2 M.2 SSD oder Dual microSD (für VMware ESXi)', 'PDUAL AP200 with 2 M.2 SSDs or dual microSD (for VMware ESXi)',
         'PDUAL AP200 με 2 M.2 SSD ή διπλή microSD (για VMware ESXi)')
BM2SD = d3('M.2 SSD oder Dual microSD (für VMware ESXi)', 'M.2 SSD or dual microSD (for VMware ESXi)', 'M.2 SSD ή διπλή microSD (για VMware ESXi)')
BM2 = d3('M.2 SSD (SATA), nicht im Betrieb wechselbar', 'M.2 SSD (SATA), not hot-plug', 'M.2 SSD (SATA), χωρίς αντικατάσταση εν λειτουργία')
BDOM = d3('SATA DOM (SSD auf der Hauptplatine)', 'SATA DOM (SSD on the mainboard)', 'SATA DOM (SSD στη μητρική πλακέτα)')
NT_RX25 = d3('450 W Platinum fest eingebaut, oder 2× 800 W Platinum oder Titanium, im Betrieb wechselbar und redundant',
             '450 W Platinum fixed, or 2× 800 W Platinum or Titanium, hot-plug and redundant',
             '450 W Platinum σταθερό, ή 2× 800 W Platinum ή Titanium, αντικατάσταση εν λειτουργία και εφεδρικά')
FEST_FJ = d3('Netzteil und Laufwerke sind bei diesem kompakten Büroserver fest eingebaut – nicht redundant und nicht im Betrieb wechselbar. Eine eigene Fernverwaltung hat er nicht.',
             'In this compact office server the power supply and drives are fixed – not redundant and not hot-swappable. It has no dedicated remote management.',
             'Σε αυτόν τον συμπαγή διακομιστή γραφείου το τροφοδοτικό και οι δίσκοι είναι σταθερά τοποθετημένοι – χωρίς εφεδρεία και χωρίς αντικατάσταση εν λειτουργία. Δεν διαθέτει ξεχωριστή απομακρυσμένη διαχείριση.')
K5_DAUER = {s: K_DAUER[s].replace('iRMC S6', 'iRMC S5') for s in S3}
K6_DAUER = K_DAUER

MODELLE = [
 fj(False, sku='53121', vorlage='53106', modell='RX2450 M2', bauform='2U Rack', art='2U', gen='M2', sockel=2, proz=EP9, kerne=160,
    baenke=24, typ=R5, max=d3('6 TB'), lw_k=LW(28), ctrl=C_M6, boot=B300,
    erw=d3('bis 8 Steckplätze PCIe 5.0, dazu OCP 3.0', 'up to 8 PCIe 5.0 slots, plus OCP 3.0', 'έως 8 θέσεις PCIe 5.0, και OCP 3.0'),
    gpu='NVIDIA H100 80GB, NVIDIA A30 24GB, NVIDIA A16 64GB, NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA RTX A400 4GB, NVIDIA T400 4GB',
    netz=d3('1× 1GbE eingebaut<br>Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>' + IRMC6['de'],
            '1× 1GbE built in<br>Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>' + IRMC6['en'],
            '1× 1GbE ενσωματωμένη<br>Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>' + IRMC6['el']),
    nt=L.nt('900 W und 1.600 W Platinum oder Titanium, 2.200 W Platinum, 2.400 W Titanium', '900 W and 1,600 W Platinum or Titanium, 2,200 W Platinum, 2,400 W Titanium',
            '900 W και 1.600 W Platinum ή Titanium, 2.200 W Platinum, 2.400 W Titanium'),
    tiefe=d3('81,3 cm', '81.3 cm', '81,3 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('r', 1, 4, '2.5', SSN)],
    geh=d3('Vorn sind je nach Ausführung 8, 16 oder 24× 2,5 Zoll (SAS, SATA, NVMe) oder 8 oder 12× 3,5 Zoll eingebaut; hinten kommen 2 oder 4× 2,5 Zoll hinzu.',
           'Depending on the version the front holds 8, 16 or 24× 2.5-inch (SAS, SATA, NVMe) or 8 or 12× 3.5-inch bays; 2 or 4× 2.5-inch can be added at the rear.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν 8, 16 ή 24× 2,5 ιντσών (SAS, SATA, NVMe) ή 8 ή 12× 3,5 ιντσών θέσεις· πίσω προστίθενται 2 ή 4× 2,5 ιντσών.'),
    seo=dict(lw=Z(28)), verboten=VERB_AMD + ['iRMC S5']),
 fj(True, sku='53122', vorlage='53106', modell='RX2450 M1', bauform='2U Rack', art='2U', gen='M1', sockel=2, proz=EP7, kerne=64,
    baenke=32, typ=R4('3200'), max=d3('4 TB'), lw_k=LW(24), ctrl=C_M6, boot=B100,
    erw=d3('4 Steckplätze PCIe 4.0 x16 voller Höhe, 3 davon für doppelbreite Grafikkarten', '4 full-height PCIe 4.0 x16 slots, 3 of them for double-width GPUs',
           '4 θέσεις PCIe 4.0 x16 πλήρους ύψους, οι 3 για κάρτες γραφικών διπλού πλάτους'),
    gpu='NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA A40 48GB, NVIDIA RTX A6000 48GB, NVIDIA A30 24GB, NVIDIA A16 64GB, NVIDIA A10 24GB, NVIDIA RTX A4500 20GB, NVIDIA RTX A4000 16GB, NVIDIA A2 16GB',
    netz=d3('Netzwerkkarte nach Wahl (z. B. 2× 1GbE)<br>' + IPMI['de'], 'network adapter as required (e.g. 2× 1GbE)<br>' + IPMI['en'],
            'κάρτα δικτύου κατ’ επιλογή (π.χ. 2× 1GbE)<br>' + IPMI['el']),
    nt=d3('2 Netzteile (Standard), je 1.600 W Platinum oder Titanium<br>im Betrieb wechselbar, redundant',
          '2 power supplies (standard), 1,600 W Platinum or Titanium each<br>hot-plug, redundant',
          '2 τροφοδοτικά (βασικός εξοπλισμός), 1.600 W Platinum ή Titanium το καθένα<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
    tiefe=d3('70,5 cm', '70.5 cm', '70,5 cm'),
    zeichnung=[('v', 1, 24, '2.5', d3('16× SATA, 4× SAS/SATA, 4× NVMe', '16× SATA, 4× SAS/SATA, 4× NVMe', '16× SATA, 4× SAS/SATA, 4× NVMe'))],
    geh=d3('Vorn sitzen 24 Schächte für 2,5 Zoll: 16 für SATA, 4 für SAS oder SATA und 4 für NVMe. Er läuft immer mit zwei Prozessoren.',
           'At the front there are 24 bays for 2.5-inch drives: 16 for SATA, 4 for SAS or SATA and 4 for NVMe. It always runs with two processors.',
           'Εμπρός υπάρχουν 24 θέσεις για δίσκους 2,5 ιντσών: 16 για SATA, 4 για SAS ή SATA και 4 για NVMe. Λειτουργεί πάντα με δύο επεξεργαστές.'),
    seo=dict(lw=Z(24)), verboten=VERB_AMD + ['iRMC', 'DDR5']),
 fj(True, sku='53123', vorlage='53106', modell='GX2570 M6', bauform='4U Rack', art='4U', gen='M6', sockel=2, proz=X3G, kerne=36,
    baenke=32, typ=R4('3200', False), max=d3('2 TB'), lw_k=LW(10),
    ctrl=d3('Onboard-SATA, Fujitsu PRAID für SAS, SATA und NVMe', 'Onboard SATA, Fujitsu PRAID for SAS, SATA and NVMe', 'Ενσωματωμένο SATA, Fujitsu PRAID για SAS, SATA και NVMe'),
    boot=d3('M.2 SSD oder SATA DOM zum Booten', 'M.2 SSD or SATA DOM for booting', 'M.2 SSD ή SATA DOM για εκκίνηση'),
    erw=d3('10 Steckplätze PCIe 4.0 x16', '10 PCIe 4.0 x16 slots', '10 θέσεις PCIe 4.0 x16'),
    gpu=d3('8 fest verbaute Grafikprozessoren NVIDIA HGX A100 80GB (SXM4)', '8 built-in NVIDIA HGX A100 80GB GPUs (SXM4)',
           '8 ενσωματωμένοι επεξεργαστές γραφικών NVIDIA HGX A100 80GB (SXM4)'),
    netz=d3('Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>Fernverwaltung über IPMI 2.0', 'Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>remote management via IPMI 2.0',
            'Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>απομακρυσμένη διαχείριση μέσω IPMI 2.0'),
    nt=d3('4× 3.000 W Platinum (2+2)<br>im Betrieb wechselbar, redundant', '4× 3,000 W Platinum (2+2)<br>hot-plug, redundant',
          '4× 3.000 W Platinum (2+2)<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
    tiefe=d3('94,7 cm', '94.7 cm', '94,7 cm'),
    zeichnung=[('v', 1, 6, '2.5', SSN), ('r', 1, 4, '2.5', d3('NVMe', 'NVMe', 'NVMe'))],
    geh=d3('Er trägt acht fest verbaute Grafikprozessoren NVIDIA HGX A100 (SXM4); vorn sitzen sechs Schächte für SAS, SATA und NVMe, hinten vier weitere für NVMe. Er läuft immer mit zwei Prozessoren.',
           'It carries eight built-in NVIDIA HGX A100 GPUs (SXM4); at the front there are six bays for SAS, SATA and NVMe, at the rear four more for NVMe. It always runs with two processors.',
           'Φέρει οκτώ ενσωματωμένους επεξεργαστές γραφικών NVIDIA HGX A100 (SXM4)· εμπρός υπάρχουν έξι θέσεις για SAS, SATA και NVMe, πίσω τέσσερις ακόμη για NVMe. Λειτουργεί πάντα με δύο επεξεργαστές.'),
    einsatz={'virt': d3('Training von KI-Modellen mit acht eng gekoppelten Grafikprozessoren', 'Training AI models on eight tightly coupled GPUs',
                        'Εκπαίδευση μοντέλων τεχνητής νοημοσύνης σε οκτώ στενά συνδεδεμένες GPU'),
             'db': L3.EIN_KI['db'], 'spei': L3.EIN_KI['spei'], 'gpu': L3.EIN_KI['gpu']},
    seo=dict(lw=Z(10)), verboten=VERB_2S + ['iRMC', 'Optane']),
 fj(True, sku='53124', vorlage='53106', modell='RX2520 M5', bauform='2U Rack', art='2U', gen='M5', sockel=2, proz=X2B, kerne=20,
    baenke=12, typ=R4('2933', False), max=d3('768 GB'), lw_k=LW(24), ctrl=C_ALT, boot=B200,
    erw=d3('7 Steckplätze Low Profile', '7 low-profile slots', '7 θέσεις χαμηλού προφίλ'),
    gpu=P400, netz=N2(IRMC5), nt=NT_RX25, tiefe=d3('75,0 cm', '75.0 cm', '75,0 cm'),
    zeichnung=[('v', 1, 24, '2.5', SS), ('v', 2, 12, '3.5', SS)],
    geh=d3('Vorn sind je nach Ausführung bis zu 24× 2,5 Zoll oder 12× 3,5 Zoll für SAS und SATA eingebaut.',
           'Depending on the version the front holds up to 24× 2.5-inch or 12× 3.5-inch bays for SAS and SATA.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν έως 24× 2,5 ιντσών ή 12× 3,5 ιντσών θέσεις για SAS και SATA.'),
    seo=dict(lw=Z(24)), verboten=['RX2540 M5', 'Optane DC', 'DDR5', 'Xeon 6 ', 'MRDIMM', 'Platinum 8'] + F6.MARKEN),
 fj(True, sku='53125', vorlage='53106', modell='RX2520 M4', bauform='2U Rack', art='2U', gen='M4', sockel=2, proz=X1B, kerne=14,
    baenke=12, typ=R4('2666', False), max=d3('384 GB'), lw_k=LW(24), ctrl=C_ALT, boot=BAP,
    erw=d3('6 Steckplätze PCIe 3.0 Low Profile (3× x8, 3× x16)', '6 low-profile PCIe 3.0 slots (3× x8, 3× x16)', '6 θέσεις PCIe 3.0 χαμηλού προφίλ (3× x8, 3× x16)'),
    gpu=P400, netz=N2(IRMC5), nt=NT_RX25, tiefe=d3('77,0 cm', '77.0 cm', '77,0 cm'),
    zeichnung=[('v', 1, 24, '2.5', SS), ('v', 2, 12, '3.5', SS)],
    geh=d3('Vorn sind je nach Ausführung bis zu 24× 2,5 Zoll oder 12× 3,5 Zoll für SAS und SATA eingebaut.',
           'Depending on the version the front holds up to 24× 2.5-inch or 12× 3.5-inch bays for SAS and SATA.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν έως 24× 2,5 ιντσών ή 12× 3,5 ιντσών θέσεις για SAS και SATA.'),
    seo=dict(lw=Z(24)), verboten=['RX2540 M5', 'Reihe M5', 'M5 generation', 'γενιάς M5', '2933 MT', 'Optane DC', 'DDR5', 'Xeon 6 ', 'MRDIMM', 'Platinum 8'] + F6.MARKEN),
 fj(True, sku='53208', vorlage='53202', modell='TX1320 M5', bauform='Tower', art='Tower', gen='M5', sockel=1, proz=E23, kerne=8,
    baenke=4, typ=U4('3200'), max=d3('128 GB'), lw_k=LW(8), ctrl=F6.C_KLEIN, boot=B100,
    erw=d3('4 Steckplätze Low Profile: 2× PCIe 4.0 x8 (zusammen auch 1× x16), 2× PCIe 3.0 x4',
           '4 low-profile slots: 2× PCIe 4.0 x8 (can be combined into 1× x16), 2× PCIe 3.0 x4',
           '4 θέσεις χαμηλού προφίλ: 2× PCIe 4.0 x8 (συνδυαστικά και 1× x16), 2× PCIe 3.0 x4'),
    gpu='NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T400 4GB', netz=N_KLEIN,
    nt=d3('250 W Gold fest eingebaut, oder 1–2× 500 W Platinum oder Titanium, im Betrieb wechselbar und redundant',
          '250 W Gold fixed, or 1–2× 500 W Platinum or Titanium, hot-plug and redundant',
          '250 W Gold σταθερό, ή 1–2× 500 W Platinum ή Titanium, αντικατάσταση εν λειτουργία και εφεδρικά'),
    tiefe=d3('40,0 cm', '40.0 cm', '40,0 cm'),
    zeichnung=[('v', 1, 8, '2.5', SS), ('v', 2, 2, '3.5', d3('SATA, fest eingebaut', 'SATA, fixed', 'SATA, σταθεροί'))],
    geh=d3('Das besonders kompakte Gehäuse nimmt 8× 2,5 Zoll im Betrieb wechselbar oder 2× 3,5 Zoll fest eingebaut auf, dazu ein Bandlaufwerk und ein optisches Laufwerk.',
           'The particularly compact chassis takes 8× 2.5-inch hot-plug drives or 2× 3.5-inch fixed drives, plus a tape drive and an optical drive.',
           'Το ιδιαίτερα συμπαγές πλαίσιο δέχεται 8× 2,5 ιντσών με αντικατάσταση εν λειτουργία ή 2× 3,5 ιντσών σταθερούς, καθώς και μονάδα ταινίας και οπτική μονάδα.'),
    dauer=K6_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=Z(8)), verboten=OHNE_M5(VERB_KL)),
 fj(True, sku='53209', vorlage='53202', modell='TX1320 M4', bauform='Tower', art='Tower', gen='M4', sockel=1, proz=E21, kerne=8,
    baenke=4, typ=U4('2666'), max=d3('128 GB'), lw_k=LW(8), ctrl=C_ALT, boot=BM2SD,
    erw=d3('4 Steckplätze Low Profile: 2× PCIe 3.0 x8, 1× PCIe 3.0 x4, 1× PCIe 3.0 x1', '4 low-profile slots: 2× PCIe 3.0 x8, 1× PCIe 3.0 x4, 1× PCIe 3.0 x1',
           '4 θέσεις χαμηλού προφίλ: 2× PCIe 3.0 x8, 1× PCIe 3.0 x4, 1× PCIe 3.0 x1'),
    gpu=P400, netz=N2(IRMC5),
    nt=d3('250 W Gold fest eingebaut, oder 1–2× 450 W Platinum, im Betrieb wechselbar und redundant',
          '250 W Gold fixed, or 1–2× 450 W Platinum, hot-plug and redundant',
          '250 W Gold σταθερό, ή 1–2× 450 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
    tiefe=d3('39,9 cm', '39.9 cm', '39,9 cm'),
    zeichnung=[('v', 1, 8, '2.5', SS), ('v', 2, 2, '3.5', d3('SATA, fest eingebaut', 'SATA, fixed', 'SATA, σταθεροί'))],
    geh=d3('Das besonders kompakte Gehäuse nimmt 8× 2,5 Zoll im Betrieb wechselbar oder 2× 3,5 Zoll fest eingebaut auf, dazu ein Bandlaufwerk und ein optisches Laufwerk.',
           'The particularly compact chassis takes 8× 2.5-inch hot-plug drives or 2× 3.5-inch fixed drives, plus a tape drive and an optical drive.',
           'Το ιδιαίτερα συμπαγές πλαίσιο δέχεται 8× 2,5 ιντσών με αντικατάσταση εν λειτουργία ή 2× 3,5 ιντσών σταθερούς, καθώς και μονάδα ταινίας και οπτική μονάδα.'),
    dauer=K5_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=Z(8)), verboten=VERB_KL + ['3200']),
 fj(False, sku='53210', vorlage='53202', modell='TX1310 M5', bauform='Tower', art='Tower', gen='M5', sockel=1, proz=E23_6, kerne=6,
    baenke=4, typ=U4('3200'), max=d3('128 GB'), lw_k=LW(4, '3.5'),
    ctrl=d3('Onboard-SATA (RAID 0, 1, 10), Fujitsu PRAID für SATA, Fujitsu-PSAS-HBA', 'Onboard SATA (RAID 0, 1, 10), Fujitsu PRAID for SATA, Fujitsu PSAS HBA',
            'Ενσωματωμένο SATA (RAID 0, 1, 10), Fujitsu PRAID για SATA, HBA Fujitsu PSAS'),
    boot=BM2,
    erw=d3('4 Steckplätze voller Höhe: 1× PCIe 4.0 x16, 2× PCIe 3.0 x4, 1× PCIe 3.0 x1', '4 full-height slots: 1× PCIe 4.0 x16, 2× PCIe 3.0 x4, 1× PCIe 3.0 x1',
           '4 θέσεις πλήρους ύψους: 1× PCIe 4.0 x16, 2× PCIe 3.0 x4, 1× PCIe 3.0 x1'),
    gpu='NVIDIA RTX A400 4GB, NVIDIA T400 4GB',
    netz=d3('2× 1GbE eingebaut (Intel i210)', '2× 1GbE built in (Intel i210)', '2× 1GbE ενσωματωμένες (Intel i210)'),
    nt=d3('1 Netzteil fest eingebaut: 250 W Gold oder 450 W Platinum', '1 fixed power supply: 250 W Gold or 450 W Platinum',
          '1 σταθερό τροφοδοτικό: 250 W Gold ή 450 W Platinum'),
    tiefe=d3('31,3 cm', '31.3 cm', '31,3 cm'),
    zeichnung=[('v', 1, 4, '3.5', d3('SATA, fest eingebaut', 'SATA, fixed', 'SATA, σταθεροί'))],
    geh=d3('Platz ist für vier 3,5-Zoll-Laufwerke (SATA), die bei ausgeschaltetem Gerät gewechselt werden.',
           'There is room for four 3.5-inch SATA drives, which are changed with the server switched off.',
           'Υπάρχει χώρος για τέσσερις δίσκους SATA 3,5 ιντσών, που αλλάζουν με τον διακομιστή απενεργοποιημένο.'),
    dauer=FEST_FJ, einsatz=L3.EIN_BUERO, seo=dict(lw=d3('4× 3,5"', '4× 3.5"', '4× 3,5"')),
    verboten=OHNE_M5(VERB_KL) + ['iRMC', 'Grafikbeschleuniger auf Anfrage']),
 fj(True, sku='53211', vorlage='53204', modell='TX2560 M2', bauform='Tower', art='Tower', gen='M2', sockel=2, proz=E5, kerne=22,
    baenke=24, typ=R4('2400'), max=d3('1,5 TB', '1.5 TB', '1,5 TB'), lw_k=LW(32), ctrl=C_ALT, boot=BDOM,
    erw=d3('bis 12 Steckplätze PCIe 3.0 voller Höhe (4× x4, 5× x8, 3× x16)', 'up to 12 full-height PCIe 3.0 slots (4× x4, 5× x8, 3× x16)',
           'έως 12 θέσεις PCIe 3.0 πλήρους ύψους (4× x4, 5× x8, 3× x16)'),
    gpu=None,
    netz=d3('Dynamic LoM (2× 1GbE oder 10GbE)<br>' + IRMC4['de'], 'Dynamic LoM (2× 1GbE or 10GbE)<br>' + IRMC4['en'], 'Dynamic LoM (2× 1GbE ή 10GbE)<br>' + IRMC4['el']),
    nt=L.nt('450 W, 800 W und 1.200 W Platinum, 800 W Titanium', '450 W, 800 W and 1,200 W Platinum, 800 W Titanium', '450 W, 800 W και 1.200 W Platinum, 800 W Titanium'),
    tiefe=d3('77,7 cm', '77.7 cm', '77,7 cm'),
    zeichnung=[('v', 1, 32, '2.5', SS), ('v', 2, 12, '3.5', SS)],
    geh=d3('Vorn sind je nach Ausführung bis zu 32× 2,5 Zoll oder 12× 3,5 Zoll für SAS und SATA eingebaut, dazu bis zu acht fest eingebaute PCIe-SSD. Mit einem Umbausatz passt er als 4U-Gerät ins Rack.',
           'Depending on the version the front holds up to 32× 2.5-inch or 12× 3.5-inch bays for SAS and SATA, plus up to eight fixed PCIe SSDs. With a conversion kit it fits a rack as a 4U unit.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν έως 32× 2,5 ιντσών ή 12× 3,5 ιντσών θέσεις για SAS και SATA, καθώς και έως οκτώ σταθεροί PCIe SSD. Με κιτ μετατροπής τοποθετείται σε ικρίωμα ως μονάδα 4U.'),
    einsatz={'gpu': d3('Viele Erweiterungskarten, etwa für Speichernetze oder Bandlaufwerke', 'Many expansion cards, for example for storage networks or tape drives',
                       'Πολλές κάρτες επέκτασης, για παράδειγμα για δίκτυα αποθήκευσης ή μονάδες ταινίας')},
    seo=dict(lw=Z(32)), verboten=VERB_T + ['iRMC S5', 'Scalable']),
]
