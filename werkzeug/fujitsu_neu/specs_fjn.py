# -*- coding: utf-8 -*-
"""Datensaetze der vier neuen Fujitsu-Modelle (20.12.2026): RX1440 M2, RX8770 M7, GX2550 M8s, GX2580 M8s, alle Neu oder Refurbished.
Daten: claude/fujitsu-neue-vier-modelldaten.md. Vorlage RX2540 M5 (53106)."""
import sys
sys.path.insert(0, '/home/claude/hw/fujitsu_neu')
import specs_fj6 as F6
from specs_fj6 import fj, L, d3, S3, VORL, SS, SSN, LW, Z, F7, VERB_M5, IRMC6

L3 = F7.L3
L.SEO_ART['6U'] = ('6U Rack-Server', '6U Rack Server', 'Διακομιστής rack 6U')
VERB = VERB_M5 + ['RX2540 M5', 'DDR4', 'Scalable 1.', 'Scalable 2.', 'Optane', '2933 MT']
VIER_ACHT = (d3('4 oder 8', '4 or 8', '4 ή 8'), d3('vier oder acht Prozessoren', 'four or eight processors', 'τέσσερις ή οκτώ επεξεργαστές'))
BMC = d3('eigener Anschluss für die Fernverwaltung (BMC)', 'dedicated remote management port (BMC)', 'ξεχωριστή θύρα απομακρυσμένης διαχείρισης (BMC)')
M2P = d3('M.2 SSD (PCIe) zum Booten, nicht im Betrieb wechselbar', 'M.2 SSD (PCIe) for booting, not hot-plug', 'M.2 SSD (PCIe) για εκκίνηση, χωρίς αντικατάσταση εν λειτουργία')
B300 = d3('PDUAL CP300 mit 2 M.2 SSD als RAID 1, oder M.2 SSD; nicht im Betrieb wechselbar', 'PDUAL CP300 with 2 M.2 SSDs as RAID 1, or M.2 SSD; not hot-plug',
          'PDUAL CP300 με 2 M.2 SSD ως RAID 1, ή M.2 SSD· χωρίς αντικατάσταση εν λειτουργία')
C_TRI = d3('Fujitsu PRAID für SAS, SATA und NVMe (bis 24 Gbit/s), Fujitsu-PSAS-HBA', 'Fujitsu PRAID for SAS, SATA and NVMe (up to 24 Gbps), Fujitsu PSAS HBA',
           'Fujitsu PRAID για SAS, SATA και NVMe (έως 24 Gbit/s), HBA Fujitsu PSAS')
C_NVME = d3('NVMe direkt über PCIe 5.0', 'NVMe directly via PCIe 5.0', 'NVMe απευθείας μέσω PCIe 5.0')


def fj8(*a, **k):
    alt = L.SOCKEL_K[8], L.PROZ_ANZ[8]
    L.SOCKEL_K[8], L.PROZ_ANZ[8] = VIER_ACHT
    try:
        return fj(*a, **k)
    finally:
        L.SOCKEL_K[8], L.PROZ_ANZ[8] = alt


KI = lambda zahl_de, zahl_en, zahl_el: {
    'virt': d3('Training von KI-Modellen mit %s Grafikprozessoren' % zahl_de, 'Training AI models on %s GPUs' % zahl_en,
               'Εκπαίδευση μοντέλων τεχνητής νοημοσύνης σε %s GPU' % zahl_el),
    'db': L3.EIN_KI['db'], 'spei': L3.EIN_KI['spei'], 'gpu': L3.EIN_KI['gpu']}

MODELLE = [
 fj(False, sku='53126', vorlage='53106', modell='RX1440 M2', bauform='1U Rack', art='1U', gen='M2', sockel=1,
    proz=d3('AMD EPYC 9004 oder 9005, bis 160 Kerne', 'AMD EPYC 9004 or 9005, up to 160 cores', 'AMD EPYC 9004 ή 9005, έως 160 πυρήνες'), kerne=160,
    baenke=24, typ=d3('DDR5 RDIMM, bis 6400 MT/s (EPYC 9005), ECC', 'DDR5 RDIMM, up to 6400 MT/s (EPYC 9005), ECC', 'DDR5 RDIMM, έως 6400 MT/s (EPYC 9005), ECC'),
    max=d3('6 TB'), lw_k=LW(12), ctrl=C_TRI, boot=B300,
    erw=d3('3 Steckplätze PCIe Low Profile (oder 2 voller Höhe), dazu 2 Steckplätze OCP 3.0', '3 low-profile PCIe slots (or 2 full-height), plus 2 OCP 3.0 slots',
           '3 θέσεις PCIe χαμηλού προφίλ (ή 2 πλήρους ύψους), και 2 θέσεις OCP 3.0'),
    gpu='NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA RTX A400 4GB, NVIDIA T400 4GB',
    netz=d3('1× 1GbE eingebaut<br>Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>' + IRMC6['de'],
            '1× 1GbE built in<br>Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>' + IRMC6['en'],
            '1× 1GbE ενσωματωμένη<br>Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>' + IRMC6['el']),
    nt=L.nt('900 W und 1.600 W Platinum oder Titanium, 2.200 W Platinum, 2.400 W Titanium', '900 W and 1,600 W Platinum or Titanium, 2,200 W Platinum, 2,400 W Titanium',
            '900 W και 1.600 W Platinum ή Titanium, 2.200 W Platinum, 2.400 W Titanium'),
    tiefe=d3('84,2 cm', '84.2 cm', '84,2 cm'),
    zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS), ('r', 1, 2, '2.5', SS)],
    geh=d3('Vorn sind je nach Ausführung 10× 2,5 Zoll für SAS und SATA oder für NVMe, 8× 2,5 Zoll oder 4× 3,5 Zoll eingebaut; hinten lassen sich 2× 2,5 Zoll nachrüsten. Er nimmt genau einen Prozessor auf.',
           'Depending on the version the front holds 10× 2.5-inch bays for SAS and SATA or for NVMe, 8× 2.5-inch or 4× 3.5-inch; 2× 2.5-inch can be added at the rear. It takes exactly one processor.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν 10× 2,5 ιντσών για SAS και SATA ή για NVMe, 8× 2,5 ιντσών ή 4× 3,5 ιντσών· πίσω μπορούν να προστεθούν 2× 2,5 ιντσών. Δέχεται ακριβώς έναν επεξεργαστή.'),
    seo=dict(lw=Z(12)), verboten=VERB + ['Xeon', 'iRMC S5']),
 fj8(False, sku='53127', vorlage='53106', modell='RX8770 M7', bauform='6U Rack', art='6U', gen='M7', sockel=8,
     proz=d3('Intel Xeon Platinum 8400H (Scalable 4. Gen), bis 60 Kerne je Prozessor', 'Intel Xeon Platinum 8400H (Scalable 4th Gen), up to 60 cores per processor',
             'Intel Xeon Platinum 8400H (Scalable 4ης γενιάς), έως 60 πυρήνες ανά επεξεργαστή'), kerne=60,
     baenke=128, typ=d3('DDR5 RDIMM, bis 4800 MT/s, ECC', 'DDR5 RDIMM, up to 4800 MT/s, ECC', 'DDR5 RDIMM, έως 4800 MT/s, ECC'),
     max=d3('32 TB'), lw_k=LW(24), ctrl=C_TRI, boot=B300,
     erw=d3('12 Steckplätze PCIe 5.0 x16 voller Höhe, mit PCI-Box bis 24', '12 full-height PCIe 5.0 x16 slots, up to 24 with a PCI box',
            '12 θέσεις PCIe 5.0 x16 πλήρους ύψους, έως 24 με κουτί PCI'),
     gpu=None, netz=d3('1× 1GbE eingebaut (Intel i210), weitere Netzwerkkarten nach Wahl<br>' + IRMC6['de'],
                       '1× 1GbE built in (Intel i210), further network adapters as required<br>' + IRMC6['en'],
                       '1× 1GbE ενσωματωμένη (Intel i210), επιπλέον κάρτες δικτύου κατ’ επιλογή<br>' + IRMC6['el']),
     nt=d3('4 bis 6 Netzteile, je 2.600 W Titanium<br>im Betrieb wechselbar, redundant', '4 to 6 power supplies, 2,600 W Titanium each<br>hot-plug, redundant',
           '4 έως 6 τροφοδοτικά, 2.600 W Titanium το καθένα<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
     tiefe=d3('83,1 cm', '83.1 cm', '83,1 cm'), zeichnung=[('v', 1, 24, '2.5', SSN)],
     geh=d3('Vorn sitzen 24 Schächte für 2,5 Zoll (SAS, SATA, NVMe); mit vier Prozessoren sind davon 8 für NVMe nutzbar. Er läuft mit vier oder acht Prozessoren.',
            'At the front there are 24 bays for 2.5-inch drives (SAS, SATA, NVMe); with four processors 8 of them can be used for NVMe. It runs with four or eight processors.',
            'Εμπρός υπάρχουν 24 θέσεις για δίσκους 2,5 ιντσών (SAS, SATA, NVMe)· με τέσσερις επεξεργαστές χρησιμοποιούνται 8 από αυτές για NVMe. Λειτουργεί με τέσσερις ή οκτώ επεξεργαστές.'),
     einsatz={'gpu': F7.OHNE_GPU}, seo=dict(lw=Z(24)), verboten=VERB + ['iRMC S5', 'MRDIMM']),
 fj(False, sku='53128', vorlage='53106', modell='GX2550 M8s', bauform='4U Rack', art='4U', gen='M8s', sockel=2,
    proz=d3('Intel Xeon 6900P (P-Core), bis 128 Kerne je Prozessor', 'Intel Xeon 6900P (P-Core), up to 128 cores per processor',
            'Intel Xeon 6900P (P-Core), έως 128 πυρήνες ανά επεξεργαστή'), kerne=128,
    baenke=24, typ=d3('DDR5 RDIMM bis 6400 MT/s oder MRDIMM bis 8800 MT/s, ECC', 'DDR5 RDIMM up to 6400 MT/s or MRDIMM up to 8800 MT/s, ECC',
                      'DDR5 RDIMM έως 6400 MT/s ή MRDIMM έως 8800 MT/s, ECC'),
    max=d3('6 TB'), lw_k=LW(8), ctrl=C_NVME, boot=M2P,
    erw=d3('13 Steckplätze PCIe 5.0 x16 voller Höhe, dazu OCP 3.0', '13 full-height PCIe 5.0 x16 slots, plus OCP 3.0', '13 θέσεις PCIe 5.0 x16 πλήρους ύψους, και OCP 3.0'),
    gpu=d3('bis 8 doppelbreite Grafikkarten: NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB oder NVIDIA H200 NVL 141GB',
           'up to 8 double-width GPUs: NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB or NVIDIA H200 NVL 141GB',
           'έως 8 κάρτες γραφικών διπλού πλάτους: NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB ή NVIDIA H200 NVL 141GB'),
    netz=d3('2× 1GbE eingebaut, OCP 3.0 nach Wahl<br>' + BMC['de'], '2× 1GbE built in, OCP 3.0 as required<br>' + BMC['en'],
            '2× 1GbE ενσωματωμένες, OCP 3.0 κατ’ επιλογή<br>' + BMC['el']),
    nt=d3('4× 3.200 W Titanium (3+1)<br>im Betrieb wechselbar, redundant', '4× 3,200 W Titanium (3+1)<br>hot-plug, redundant',
          '4× 3.200 W Titanium (3+1)<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
    tiefe=d3('73,7 cm', '73.7 cm', '73,7 cm'), zeichnung=[('v', 1, 8, '2.5', d3('NVMe', 'NVMe', 'NVMe'))],
    geh=d3('Er nimmt bis zu acht doppelbreite Grafikkarten auf, angebunden über PCIe-5.0-Switches; vorn sitzen acht Schächte für 2,5-Zoll-NVMe (wahlweise E3.S oder E3.L). Er läuft immer mit zwei Prozessoren.',
           'It takes up to eight double-width GPUs connected via PCIe 5.0 switches; at the front there are eight bays for 2.5-inch NVMe (optionally E3.S or E3.L). It always runs with two processors.',
           'Δέχεται έως οκτώ κάρτες γραφικών διπλού πλάτους, συνδεδεμένες μέσω διακοπτών PCIe 5.0· εμπρός υπάρχουν οκτώ θέσεις για NVMe 2,5 ιντσών (κατ’ επιλογή E3.S ή E3.L). Λειτουργεί πάντα με δύο επεξεργαστές.'),
    einsatz=KI('bis zu acht', 'up to eight', 'έως οκτώ'), seo=dict(lw=Z(8)), verboten=[w for w in VERB if w != 'MRDIMM'] + ['iRMC']),
 fj(False, sku='53129', vorlage='53106', modell='GX2580 M8s', bauform='8U Rack', art='8U', gen='M8s', sockel=2,
    proz=d3('Intel Xeon 6700P (P-Core), bis 86 Kerne je Prozessor', 'Intel Xeon 6700P (P-Core), up to 86 cores per processor',
            'Intel Xeon 6700P (P-Core), έως 86 πυρήνες ανά επεξεργαστή'), kerne=86,
    baenke=32, typ=d3('DDR5 RDIMM, bis 6400 MT/s (2 Module je Kanal: 6000 MT/s), ECC', 'DDR5 RDIMM, up to 6400 MT/s (2 modules per channel: 6000 MT/s), ECC',
                      'DDR5 RDIMM, έως 6400 MT/s (2 μονάδες ανά κανάλι: 6000 MT/s), ECC'),
    max=d3('8 TB'), lw_k=d3('8x E1.S', '8x E1.S', '8x E1.S'), ctrl=C_NVME, boot=M2P,
    erw=d3('2 Steckplätze PCIe 5.0 x16 voller Höhe', '2 full-height PCIe 5.0 x16 slots', '2 θέσεις PCIe 5.0 x16 πλήρους ύψους'),
    gpu=d3('8 fest verbaute Grafikprozessoren NVIDIA HGX B300 (NVLink 5, zusammen bis 2,3 TB HBM3e)',
           '8 built-in NVIDIA HGX B300 GPUs (NVLink 5, up to 2.3 TB HBM3e in total)',
           '8 ενσωματωμένοι επεξεργαστές γραφικών NVIDIA HGX B300 (NVLink 5, συνολικά έως 2,3 TB HBM3e)'),
    netz=d3('2× 10GbE eingebaut, 2× 25GbE SFP28, 8× 800 GbE OSFP (NVIDIA ConnectX-8)<br>' + BMC['de'],
            '2× 10GbE built in, 2× 25GbE SFP28, 8× 800 GbE OSFP (NVIDIA ConnectX-8)<br>' + BMC['en'],
            '2× 10GbE ενσωματωμένες, 2× 25GbE SFP28, 8× 800 GbE OSFP (NVIDIA ConnectX-8)<br>' + BMC['el']),
    nt=d3('6× 6.600 W Titanium (3+3)<br>im Betrieb wechselbar, redundant', '6× 6,600 W Titanium (3+3)<br>hot-plug, redundant',
          '6× 6.600 W Titanium (3+3)<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
    tiefe=d3('95,0 cm', '95.0 cm', '95,0 cm'), zeichnung=[('v', 1, 8, '2.5', d3('E1.S NVMe (schematisch)', 'E1.S NVMe (schematic)', 'E1.S NVMe (σχηματικά)'))],
    geh=d3('Er trägt acht fest verbaute Grafikprozessoren NVIDIA HGX B300, verbunden über NVLink der fünften Generation; vorn sitzen acht Schächte für E1.S-NVMe. Er läuft immer mit zwei Prozessoren.',
           'It carries eight built-in NVIDIA HGX B300 GPUs linked by fifth-generation NVLink; at the front there are eight bays for E1.S NVMe. It always runs with two processors.',
           'Φέρει οκτώ ενσωματωμένους επεξεργαστές γραφικών NVIDIA HGX B300, συνδεδεμένους με NVLink πέμπτης γενιάς· εμπρός υπάρχουν οκτώ θέσεις για E1.S NVMe. Λειτουργεί πάντα με δύο επεξεργαστές.'),
    einsatz=KI('acht eng gekoppelten', 'eight tightly coupled', 'οκτώ στενά συνδεδεμένες'),
    seo=dict(lw=d3('8× E1.S', '8× E1.S', '8× E1.S')), verboten=VERB + ['iRMC']),
]


# GX2580 M8s: das Schema schreibt automatisch '8× 2,5"' vor die Beschriftung - bei E1.S falsch, deshalb ersetzen
_gx = MODELLE[3]
for _s, _z in (('de', '2,5'), ('en', '2.5'), ('el', '2,5')):
    _gx['ersetzen'][_s].append(('8× %s"  ·  E1.S NVMe' % _z, '8× E1.S NVMe'))
