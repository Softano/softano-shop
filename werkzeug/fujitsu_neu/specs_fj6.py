# -*- coding: utf-8 -*-
"""Datensaetze Fujitsu PRIMERGY M6, Gruppe 6 (20.12.2026).
Quelle: Fsas-Datenblaetter ds-py-rx1330-m6-en, ds-py-tx1330-m6-en, ds-py-tx1320-m6-en, ds-py-rx2530-m6, ds-py-rx2540-m6,
ds-py-rx4770-m6 und die System-Konfiguratoren cnfg<MODELL>M6.pdf. Daten: Projektdatei claude/fujitsu-m6-modelldaten.md.
Neu oder Refurbished: RX1330 M6, TX1330 M6, TX1320 M6. Refurbished: RX2530 M6, RX2540 M6, RX4770 M6.
Vorlagen: RX1330 M5 (53102), TX1330 M5 (53202), RX2540 M5 (53106), RX4770 M5 (53109)."""
import sys
sys.path.insert(0, '/home/claude/hw/fujitsu_neu')
import specs_fj7 as F7                      # patcht L.ueberblick / L.ueb_alt auf Fujitsu
from specs_fj7 import L, d3, S3, SS, SSN, LW, Z, VORL, GEH_M

DAUER = F7.DAUER
MARKEN = ['Lenovo', 'ThinkSystem', 'XClarity', 'HPE', 'Dell', 'ProLiant', 'PowerEdge', 'Gen10', 'DynamicLoM']
VERB_M5 = ['Reihe M5', 'M5 generation', 'γενιάς M5', '2933 MT', '2933 MHz', 'Optane DC', 'Xeon 6 ', 'MRDIMM'] + MARKEN
VERB_2S = VERB_M5 + ['RX2540 M5', '1. und 2.', '1st and 2nd', '1ης και 2ης', 'PCIe 3.0', 'DDR5']
VERB_4S = VERB_M5 + ['RX4770 M5', '1. und 2.', '1st and 2nd', '1ης και 2ης', 'DDR5']
VERB_E = VERB_M5 + ['RX1330 M5', 'TX1330 M5', 'E-2300', 'DDR4', '3200', 'PCIe 3.0', 'Scalable', 'OCP']


def fj(refurb, dauer=None, verboten=(), **k):
    sp = L.spec(**k)
    sp['augenbraue'] = {s: 'Fujitsu PRIMERGY · ' + k['bauform'] for s in S3}
    sp['ueberblick'] = F7.ueberblick(k)
    sp['ueberblick_alt'] = F7.ueb_alt(k['vorlage'])
    sp['verboten'] = list(verboten)
    if dauer:
        for s in S3:
            sp['ersetzen'][s].append((DAUER[s], dauer[s]))
    sp['refurb'] = refurb
    return sp


IRMC5 = d3('eigener Anschluss für iRMC S5', 'dedicated iRMC S5 port', 'ξεχωριστή θύρα για iRMC S5')
IRMC6 = d3('eigener Anschluss für iRMC S6', 'dedicated iRMC S6 port', 'ξεχωριστή θύρα για iRMC S6')

# ------------------------------------------------------------- Einstieg
KLEIN = d3('Intel Xeon 6300P oder E-2400, bis 12 Kerne; Intel Pentium G7400', 'Intel Xeon 6300P or E-2400, up to 12 cores; Intel Pentium G7400',
           'Intel Xeon 6300P ή E-2400, έως 12 πυρήνες· Intel Pentium G7400')
U4400 = d3('DDR5 UDIMM, bis 4400 MT/s, ECC', 'DDR5 UDIMM, up to 4400 MT/s, ECC', 'DDR5 UDIMM, έως 4400 MT/s, ECC')
C_KLEIN = d3('Onboard-SATA, Fujitsu PRAID für SAS und SATA, Fujitsu-PSAS-HBA', 'Onboard SATA, Fujitsu PRAID for SAS and SATA, Fujitsu PSAS HBA',
             'Ενσωματωμένο SATA, Fujitsu PRAID για SAS και SATA, HBA Fujitsu PSAS')
B_KLEIN = d3('M.2 SSD (SATA oder PCIe) auf der Hauptplatine, oder PDUAL CP300 mit 2 M.2 SSD als RAID 1; nicht im Betrieb wechselbar',
             'M.2 SSD (SATA or PCIe) on the mainboard, or PDUAL CP300 with 2 M.2 SSDs as RAID 1; not hot-plug',
             'M.2 SSD (SATA ή PCIe) στη μητρική πλακέτα, ή PDUAL CP300 με 2 M.2 SSD ως RAID 1· χωρίς αντικατάσταση εν λειτουργία')
N_KLEIN = d3('2× 1GbE eingebaut (Intel i210)<br>' + IRMC6['de'], '2× 1GbE built in (Intel i210)<br>' + IRMC6['en'],
             '2× 1GbE ενσωματωμένες (Intel i210)<br>' + IRMC6['el'])


def nt_klein(fest, hp_de, hp_en, hp_el):
    return d3('%s Platinum fest eingebaut, oder 1–2× %s Titanium, im Betrieb wechselbar und redundant' % (fest, hp_de),
              '%s Platinum fixed, or 1–2× %s Titanium, hot-plug and redundant' % (fest, hp_en),
              '%s Platinum σταθερό, ή 1–2× %s Titanium, αντικατάσταση εν λειτουργία και εφεδρικά' % (fest, hp_el))


K_DAUER = d3('Als Unternehmenshardware bringt er eine eigene Fernverwaltung (iRMC S6) mit. Je nach Ausführung hat er ein fest eingebautes Netzteil oder zwei redundante, im Betrieb wechselbare Netzteile.',
             'As enterprise hardware it comes with dedicated remote management (iRMC S6). Depending on the version it has one fixed power supply or two redundant, hot-swappable ones.',
             'Ως επαγγελματικός εξοπλισμός διαθέτει ξεχωριστή απομακρυσμένη διαχείριση (iRMC S6). Ανάλογα με την έκδοση έχει ένα σταθερό τροφοδοτικό ή δύο εφεδρικά, αντικαταστάσιμα εν λειτουργία.')
EIN_KLEIN = F7.L3.EIN_KLEIN

# ------------------------------------------------------------- Xeon Scalable 3. Gen
X3 = d3('Intel Xeon Scalable 3. Gen (Silver, Gold, Platinum), bis 40 Kerne je Prozessor',
        'Intel Xeon Scalable 3rd Gen (Silver, Gold, Platinum), up to 40 cores per processor',
        'Intel Xeon Scalable 3ης γενιάς (Silver, Gold, Platinum), έως 40 πυρήνες ανά επεξεργαστή')
X3H = d3('Intel Xeon Scalable 3. Gen (Gold und Platinum, Reihe H/HL), bis 28 Kerne je Prozessor',
         'Intel Xeon Scalable 3rd Gen (Gold and Platinum, H/HL series), up to 28 cores per processor',
         'Intel Xeon Scalable 3ης γενιάς (Gold και Platinum, σειρά H/HL), έως 28 πυρήνες ανά επεξεργαστή')
PM = {'de': '; zusätzlich Intel Optane PMem 200', 'en': '; plus Intel Optane PMem 200', 'el': '· επιπλέον Intel Optane PMem 200'}
D4 = {s: {'de': 'DDR4 RDIMM oder LRDIMM, bis 3200 MT/s, ECC', 'en': 'DDR4 RDIMM or LRDIMM, up to 3200 MT/s, ECC',
          'el': 'DDR4 RDIMM ή LRDIMM, έως 3200 MT/s, ECC'}[s] + PM[s] for s in S3}
D4_3DS = {s: {'de': 'DDR4 RDIMM, LRDIMM oder 3DS RDIMM, bis 3200 MT/s, ECC', 'en': 'DDR4 RDIMM, LRDIMM or 3DS RDIMM, up to 3200 MT/s, ECC',
              'el': 'DDR4 RDIMM, LRDIMM ή 3DS RDIMM, έως 3200 MT/s, ECC'}[s] + PM[s] for s in S3}
C_M6 = d3('Onboard-SATA, Fujitsu PRAID für SAS, SATA und NVMe, Fujitsu-PSAS-HBA', 'Onboard SATA, Fujitsu PRAID for SAS, SATA and NVMe, Fujitsu PSAS HBA',
          'Ενσωματωμένο SATA, Fujitsu PRAID για SAS, SATA και NVMe, HBA Fujitsu PSAS')
B_M6 = d3('PDUAL CP100 mit 2 M.2 SSD als RAID 1, oder M.2 SSD auf der Hauptplatine; nicht im Betrieb wechselbar',
          'PDUAL CP100 with 2 M.2 SSDs as RAID 1, or M.2 SSD on the mainboard; not hot-plug',
          'PDUAL CP100 με 2 M.2 SSD ως RAID 1, ή M.2 SSD στη μητρική πλακέτα· χωρίς αντικατάσταση εν λειτουργία')
N_M6 = d3('kein eingebauter Anschluss, Dynamic LoM über OCP 3.0: 1, 10, 25 oder 100 GbE<br>' + IRMC5['de'],
          'no embedded port, Dynamic LoM via OCP 3.0: 1, 10, 25 or 100 GbE<br>' + IRMC5['en'],
          'χωρίς ενσωματωμένη θύρα, Dynamic LoM μέσω OCP 3.0: 1, 10, 25 ή 100 GbE<br>' + IRMC5['el'])
N_4770 = d3('kein eingebauter Anschluss, Dynamic LoM über OCP 3.0: 10, 25 oder 100 GbE<br>' + IRMC5['de'],
            'no embedded port, Dynamic LoM via OCP 3.0: 10, 25 or 100 GbE<br>' + IRMC5['en'],
            'χωρίς ενσωματωμένη θύρα, Dynamic LoM μέσω OCP 3.0: 10, 25 ή 100 GbE<br>' + IRMC5['el'])
T = lambda de, en=None: d3(de, en or de.replace(',', '.'), de)

MODELLE = [
 fj(False, sku='53117', vorlage='53102', modell='RX1330 M6', bauform='1U Rack', art='1U', gen='M6', sockel=1, proz=KLEIN, kerne=12,
    baenke=4, typ=U4400, max=d3('128 GB'), lw_k=LW(10), ctrl=C_KLEIN, boot=B_KLEIN,
    erw=d3('3 Steckplätze Low Profile: 2× PCIe 5.0 x8, 1× PCIe 4.0 x4', '3 low-profile slots: 2× PCIe 5.0 x8, 1× PCIe 4.0 x4',
           '3 θέσεις χαμηλού προφίλ: 2× PCIe 5.0 x8, 1× PCIe 4.0 x4'),
    gpu='NVIDIA L4 24GB, NVIDIA RTX A400 4GB', netz=N_KLEIN,
    nt=nt_klein('400 W', '500 W oder 900 W', '500 W or 900 W', '500 W ή 900 W'),
    tiefe=d3('55,6 cm (Kurzbauform 44,8 cm)', '55.6 cm (short-depth version 44.8 cm)', '55,6 cm (έκδοση μικρού βάθους 44,8 cm)'),
    zeichnung=[('v', 1, 10, '2.5', SS), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
    geh=d3('Vorn sind je nach Ausführung 4× 3,5 Zoll, 4 oder 8× 2,5 Zoll oder 10× 2,5 Zoll eingebaut, alle für SAS und SATA.',
           'Depending on the version the front holds 4× 3.5-inch, 4 or 8× 2.5-inch or 10× 2.5-inch bays, all for SAS and SATA.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν 4× 3,5 ιντσών, 4 ή 8× 2,5 ιντσών ή 10× 2,5 ιντσών θέσεις, όλες για SAS και SATA.'),
    dauer=K_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=Z(10)), verboten=VERB_E),
 fj(True, sku='53118', vorlage='53106', modell='RX2530 M6', bauform='1U Rack', art='1U', gen='M6', sockel=2, proz=X3, kerne=40,
    baenke=32, typ=D4, max=d3('4 TB'), lw_k=LW(12), ctrl=C_M6, boot=B_M6,
    erw=d3('4 Steckplätze PCIe 4.0 Low Profile (1× x8, 3× x16), dazu OCP 3.0', '4 low-profile PCIe 4.0 slots (1× x8, 3× x16), plus OCP 3.0',
           '4 θέσεις PCIe 4.0 χαμηλού προφίλ (1× x8, 3× x16), και OCP 3.0'),
    gpu='NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T400 4GB', netz=N_M6,
    nt=L.nt('500 W, 900 W und 1.600 W, Platinum oder Titanium; −48 V DC', '500 W, 900 W and 1,600 W, Platinum or Titanium; −48 V DC',
            '500 W, 900 W και 1.600 W, Platinum ή Titanium· −48 V DC'),
    tiefe=d3('80,7 cm (Kurzbauform 72,7 cm)', '80.7 cm (short-depth version 72.7 cm)', '80,7 cm (έκδοση μικρού βάθους 72,7 cm)'),
    zeichnung=[('v', 1, 10, '2.5', SS), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS), ('r', 1, 2, '2.5', SS)],
    geh=d3('Vorn sind je nach Ausführung 4× 3,5 Zoll, 8 oder 10× 2,5 Zoll oder 32 EDSFF-Schächte für NVMe eingebaut; hinten lassen sich 2× 2,5 Zoll nachrüsten.',
           'Depending on the version the front holds 4× 3.5-inch, 8 or 10× 2.5-inch or 32 EDSFF bays for NVMe; 2× 2.5-inch can be added at the rear.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν 4× 3,5 ιντσών, 8 ή 10× 2,5 ιντσών ή 32 θέσεις EDSFF για NVMe· πίσω μπορούν να προστεθούν 2× 2,5 ιντσών.'),
    seo=dict(lw=Z(12)), verboten=VERB_2S),
 fj(True, sku='53119', vorlage='53106', modell='RX2540 M6', bauform='2U Rack', art='2U', gen='M6', sockel=2, proz=X3, kerne=40,
    baenke=32, typ=D4_3DS, max=d3('8 TB'), lw_k=LW(28), ctrl=C_M6, boot=B_M6,
    erw=d3('7 Steckplätze PCIe 4.0 Low Profile (3× x8, 4× x16), dazu OCP 3.0', '7 low-profile PCIe 4.0 slots (3× x8, 4× x16), plus OCP 3.0',
           '7 θέσεις PCIe 4.0 χαμηλού προφίλ (3× x8, 4× x16), και OCP 3.0'),
    gpu='NVIDIA A100 80GB, NVIDIA A40 48GB, NVIDIA RTX A6000 48GB, NVIDIA A30 24GB, NVIDIA A16 64GB, NVIDIA RTX A4500 20GB, NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T400 4GB',
    netz=N_M6,
    nt=L.nt('500 W, 900 W, 1.600 W, 2.200 W und 2.400 W, Platinum oder Titanium', '500 W, 900 W, 1,600 W, 2,200 W and 2,400 W, Platinum or Titanium',
            '500 W, 900 W, 1.600 W, 2.200 W και 2.400 W, Platinum ή Titanium'),
    tiefe=d3('80,0 cm', '80.0 cm', '80,0 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('r', 1, 4, '2.5', SSN)],
    geh=d3('Vorn sind je nach Ausführung 10 oder 12× 3,5 Zoll, 16 oder 24× 2,5 Zoll (auch als reine NVMe-Ausführung) oder 64 EDSFF-Schächte für NVMe eingebaut; hinten kommen bis zu 4× 2,5 Zoll hinzu.',
           'Depending on the version the front holds 10 or 12× 3.5-inch, 16 or 24× 2.5-inch (also as an all-NVMe version) or 64 EDSFF bays for NVMe; up to 4× 2.5-inch can be added at the rear.',
           'Ανάλογα με την έκδοση εμπρός υπάρχουν 10 ή 12× 3,5 ιντσών, 16 ή 24× 2,5 ιντσών (και ως έκδοση μόνο NVMe) ή 64 θέσεις EDSFF για NVMe· πίσω προστίθενται έως 4× 2,5 ιντσών.'),
    seo=dict(lw=Z(28)), verboten=VERB_2S),
 fj(True, sku='53120', vorlage='53109', modell='RX4770 M6', bauform='3U Rack', art='3U', gen='M6', sockel=4, proz=X3H, kerne=28,
    baenke=48, typ=D4_3DS, max=d3('12 TB'), lw_k=LW(24), ctrl=C_M6, boot=B_M6,
    erw=d3('11 Steckplätze PCIe 3.0 (4× x8, 7× x16), dazu OCP 3.0', '11 PCIe 3.0 slots (4× x8, 7× x16), plus OCP 3.0',
           '11 θέσεις PCIe 3.0 (4× x8, 7× x16), και OCP 3.0'),
    gpu='NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA A40 48GB, NVIDIA RTX A6000 48GB, NVIDIA A30 24GB, NVIDIA A16 64GB, NVIDIA A10 24GB, NVIDIA RTX A4500 20GB, NVIDIA A2 16GB, NVIDIA T400 4GB',
    netz=N_4770,
    nt=d3('2 Netzteile (Standard), je 1.600 W oder 2.200 W Platinum oder 2.400 W Titanium<br>im Betrieb wechselbar, redundant',
          '2 power supplies (standard), 1,600 W or 2,200 W Platinum or 2,400 W Titanium each<br>hot-plug, redundant',
          '2 τροφοδοτικά (βασικός εξοπλισμός), 1.600 W ή 2.200 W Platinum ή 2.400 W Titanium το καθένα<br>αντικατάσταση εν λειτουργία, εφεδρικά'),
    tiefe=d3('80,0 cm', '80.0 cm', '80,0 cm'),
    zeichnung=[('v', 1, 24, '2.5', SSN)],
    geh=d3('Vorn sind je nach Ausführung 8, 16 oder 24 Schächte für SAS, SATA und NVMe eingebaut.',
           'Depending on the version there are 8, 16 or 24 front bays for SAS, SATA and NVMe.',
           'Ανάλογα με την έκδοση υπάρχουν εμπρός 8, 16 ή 24 θέσεις για SAS, SATA και NVMe.'),
    seo=dict(lw=Z(24)), verboten=VERB_4S),
 fj(False, sku='53206', vorlage='53202', modell='TX1330 M6', bauform='Tower', art='Tower', gen='M6', sockel=1, proz=KLEIN, kerne=12,
    baenke=4, typ=U4400, max=d3('128 GB'), lw_k=LW(24), ctrl=C_KLEIN, boot=B_KLEIN,
    erw=d3('4 Steckplätze voller Höhe: 2× PCIe 5.0 x8 (zusammen auch 1× x16), 2× PCIe 4.0 x4',
           '4 full-height slots: 2× PCIe 5.0 x8 (can be combined into 1× x16), 2× PCIe 4.0 x4',
           '4 θέσεις πλήρους ύψους: 2× PCIe 5.0 x8 (συνδυαστικά και 1× x16), 2× PCIe 4.0 x4'),
    gpu='NVIDIA L4 24GB, NVIDIA RTX PRO 4000 Blackwell 24GB, NVIDIA RTX A1000 8GB, NVIDIA RTX A400 4GB', netz=N_KLEIN,
    nt=nt_klein('450 W', '500 W oder 900 W', '500 W or 900 W', '500 W ή 900 W'),
    tiefe=d3('53,4 cm', '53.4 cm', '53,4 cm'),
    zeichnung=[('v', 1, 24, '2.5', SS), ('v', 2, 12, '3.5', SS)],
    geh=d3('In der Grundausstattung nimmt er 4× 3,5 Zoll oder 8× 2,5 Zoll auf, dazu Bandlaufwerk und optisches Laufwerk; im Vollausbau sind es bis zu 12× 3,5 Zoll oder 24× 2,5 Zoll.',
           'In its basic version it takes 4× 3.5-inch or 8× 2.5-inch drives plus a tape drive and an optical drive; fully expanded it holds up to 12× 3.5-inch or 24× 2.5-inch.',
           'Στη βασική έκδοση δέχεται 4× 3,5 ιντσών ή 8× 2,5 ιντσών, καθώς και μονάδα ταινίας και οπτική μονάδα· σε πλήρη επέκταση έως 12× 3,5 ιντσών ή 24× 2,5 ιντσών.'),
    dauer=K_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=Z(24)), verboten=VERB_E),
 fj(False, sku='53207', vorlage='53202', modell='TX1320 M6', bauform='Tower', art='Tower', gen='M6', sockel=1, proz=KLEIN, kerne=12,
    baenke=4, typ=U4400, max=d3('128 GB'), lw_k=LW(8), ctrl=C_KLEIN, boot=B_KLEIN,
    erw=d3('4 Steckplätze Low Profile: 2× PCIe 5.0 x8 (zusammen auch 1× x16), 2× PCIe 4.0 x4',
           '4 low-profile slots: 2× PCIe 5.0 x8 (can be combined into 1× x16), 2× PCIe 4.0 x4',
           '4 θέσεις χαμηλού προφίλ: 2× PCIe 5.0 x8 (συνδυαστικά και 1× x16), 2× PCIe 4.0 x4'),
    gpu='NVIDIA L4 24GB, NVIDIA RTX A1000 8GB, NVIDIA RTX A400 4GB', netz=N_KLEIN,
    nt=nt_klein('280 W', '500 W', '500 W', '500 W'),
    tiefe=d3('40,0 cm', '40.0 cm', '40,0 cm'),
    zeichnung=[('v', 1, 8, '2.5', SS), ('v', 2, 2, '3.5', d3('SATA, fest eingebaut', 'SATA, fixed', 'SATA, σταθεροί'))],
    geh=d3('Das besonders kompakte Gehäuse nimmt 8× 2,5 Zoll im Betrieb wechselbar oder 2× 3,5 Zoll fest eingebaut auf, dazu ein Bandlaufwerk und ein optisches Laufwerk.',
           'The particularly compact chassis takes 8× 2.5-inch hot-plug drives or 2× 3.5-inch fixed drives, plus a tape drive and an optical drive.',
           'Το ιδιαίτερα συμπαγές πλαίσιο δέχεται 8× 2,5 ιντσών με αντικατάσταση εν λειτουργία ή 2× 3,5 ιντσών σταθερούς, καθώς και μονάδα ταινίας και οπτική μονάδα.'),
    dauer=K_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=Z(8)), verboten=VERB_E),
]
