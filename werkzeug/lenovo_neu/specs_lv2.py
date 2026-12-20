# -*- coding: utf-8 -*-
"""Datensaetze Lenovo V2, Gruppe 3 (20.12.2026), alle abgekuendigt -> Refurbished.
Quelle: Lenovo Press lp1391, lp1392, lp1393, lp1301, lp1302, lp1549, lp1390, lp1548, lp1547
(Standard specifications, Processors, GPU adapters), siehe claude/lenovo-v2-modelldaten.md.
Rack-Vorlage SR650 V3 (52105), Tower-Vorlage ST550 (52201), beide in der Fassung 'Refurbished'."""
import sys
sys.path.insert(0, '/home/claude/hw/lenovo_neu')
import specs_lv3 as V3
from specs_lv3 import spec3, L, d3, S3, VORL, netz1, G25, XCC2, BOOT, BOOT_SLOT, NETZ_KLEIN, SSN, SS, \
    KLEIN_DAUER, EIN_KLEIN, EIN_BUERO, FEST_NT

L.GEN_WORT['V2'] = d3('zweiten', 'second', 'δεύτερης')
V2_VERB = ['DDR5', 'PCIe 5.0', '4. und', '4th and', '4ης και', '5600', 'Xeon 6']
X3 = lambda n: {s: {'de': 'Intel Xeon Scalable 3. Gen, bis %d Kerne je Prozessor', 'en': 'Intel Xeon Scalable 3rd Gen, up to %d cores per processor',
                    'el': 'Intel Xeon Scalable 3ης γενιάς, έως %d πυρήνες ανά επεξεργαστή'}[s] % n for s in S3}
X3CPX = d3('Intel Xeon Scalable 3. Gen (Gold/Platinum), bis 28 Kerne je Prozessor', 'Intel Xeon Scalable 3rd Gen (Gold/Platinum), up to 28 cores per processor',
           'Intel Xeon Scalable 3ης γενιάς (Gold/Platinum), έως 28 πυρήνες ανά επεξεργαστή')
E2300 = d3('Intel Xeon E-2300, bis 8 Kerne; Intel Pentium G6400', 'Intel Xeon E-2300, up to 8 cores; Intel Pentium G6400',
           'Intel Xeon E-2300, έως 8 πυρήνες· Intel Pentium G6400')
R3200 = d3('DDR4 RDIMM oder 3DS RDIMM, bis 3200 MT/s, ECC; Intel Optane Persistent Memory 200 möglich',
           'DDR4 RDIMM or 3DS RDIMM, up to 3200 MT/s, ECC; Intel Optane Persistent Memory 200 supported',
           'DDR4 RDIMM ή 3DS RDIMM, έως 3200 MT/s, ECC· υποστηρίζεται Intel Optane Persistent Memory 200')
U3200 = d3('DDR4 UDIMM, bis 3200 MT/s, ECC', 'DDR4 UDIMM, up to 3200 MT/s, ECC', 'DDR4 UDIMM, έως 3200 MT/s, ECC')
CTRL = d3('Onboard-SATA und Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA, NVMe-Retimer-Adapter',
          'Onboard SATA and onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA, NVMe retimer adapter',
          'Ενσωματωμένο SATA και NVMe με Intel VROC, RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s, προσαρμογέας NVMe retimer')
CTRL4 = d3('Onboard-SATA und Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID und -HBA',
           'Onboard SATA and onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID and HBA',
           'Ενσωματωμένο SATA και NVMe με Intel VROC, RAID και HBA SAS/SATA 12 Gbit/s')
CTRL_KL = d3('Onboard-SATA mit Intel RSTe (Software-RAID), 12-Gbit/s-SAS/SATA-RAID und -HBA',
             'Onboard SATA with Intel RSTe (software RAID), 12 Gbps SAS/SATA RAID and HBA',
             'Ενσωματωμένο SATA με Intel RSTe (RAID λογισμικού), RAID και HBA SAS/SATA 12 Gbit/s')
NT_V2 = L.nt('500 W, 750 W, 1.100 W und 1.800 W, Platinum oder Titanium; 1.100 W −48 V DC',
             '500 W, 750 W, 1,100 W and 1,800 W, Platinum or Titanium; 1,100 W −48 V DC',
             '500 W, 750 W, 1.100 W και 1.800 W, Platinum ή Titanium· 1.100 W −48 V DC')
BOOT_7MM = d3('2 Laufwerksschächte 7 mm hinten (SATA oder NVMe), im Betrieb wechselbar', '2 hot-swap 7 mm drive bays at the rear (SATA or NVMe)',
              '2 θέσεις δίσκων 7 mm πίσω (SATA ή NVMe), αντικατάσταση εν λειτουργία')
NETZ3 = netz1('3.0 x16', G25)
NETZ4 = netz1('4.0 x16', G25)
GPU_650 = ('NVIDIA H100 80GB, NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA L40 48GB, NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA A16 64GB, '
           'NVIDIA A10 24GB, NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T4 16GB, NVIDIA Tesla V100S 32GB, NVIDIA RTX A6000 48GB, '
           'NVIDIA Quadro RTX 6000 24GB, NVIDIA Quadro P620 2GB')
DAUER_ST50 = d3('Er ist ein kompakter Einstiegsserver: Netzteil und Laufwerke sind fest eingebaut, nicht redundant und nicht im Betrieb wechselbar; zur Fernverwaltung dient Intel AMT statt eines XClarity Controllers.',
                'It is a compact entry-level server: the power supply and drives are fixed, not redundant and not hot-swappable; remote management is provided by Intel AMT instead of an XClarity Controller.',
                'Είναι ένας συμπαγής διακομιστής εισαγωγικού επιπέδου: το τροφοδοτικό και οι δίσκοι είναι σταθερά τοποθετημένοι, χωρίς εφεδρεία και χωρίς αντικατάσταση εν λειτουργία· για την απομακρυσμένη διαχείριση χρησιμοποιείται το Intel AMT αντί για XClarity Controller.')
NAV = d3('SAS/SATA, davon bis %d auch NVMe', 'SAS/SATA, up to %d of them also NVMe', 'SAS/SATA, έως %d από αυτούς και NVMe')
def nvme(n): return {s: NAV[s] % n for s in S3}

MODELLE = [
 spec3(sku='52130', vorlage='52105', modell='SR630 V2', bauform='1U Rack', art='1U', gen='V2', sockel=2, proz=X3(40), kerne=40,
       baenke=32, typ=R3200, max=d3('8 TB'), lw_k=d3('12x 2,5"', '12x 2.5"', '12x 2,5"'), ctrl=CTRL, boot=BOOT,
       erw=d3('bis 3 Steckplätze PCIe 4.0, dazu 1 Steckplatz OCP 3.0', 'up to 3 PCIe 4.0 slots, plus 1 OCP 3.0 slot', 'έως 3 θέσεις PCIe 4.0, και 1 θέση OCP 3.0'),
       gpu='NVIDIA A2 16GB, NVIDIA L4 24GB, NVIDIA T4 16GB, NVIDIA Quadro P2200 5GB, NVIDIA Quadro P620 2GB', netz=NETZ4, nt=NT_V2,
       tiefe=d3('77,3 cm', '77.3 cm', '77,3 cm'),
       zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SSN), ('r', 1, 2, '2.5', SSN)],
       seo=dict(lw=d3('12× 2,5"', '12× 2.5"', '12× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52131', vorlage='52105', modell='SR650 V2', bauform='2U Rack', art='2U', gen='V2', sockel=2, proz=X3(40), kerne=40,
       baenke=32, typ=R3200, max=d3('8 TB'), lw_k=d3('40x 2,5"', '40x 2.5"', '40x 2,5"'), ctrl=CTRL, boot=BOOT,
       erw=d3('bis 8 Steckplätze PCIe 4.0, dazu 1 Steckplatz OCP 3.0', 'up to 8 PCIe 4.0 slots, plus 1 OCP 3.0 slot', 'έως 8 θέσεις PCIe 4.0, και 1 θέση OCP 3.0'),
       gpu=GPU_650, netz=NETZ4, nt=NT_V2, tiefe=d3('76,4 cm', '76.4 cm', '76,4 cm'),
       zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('m', 1, 8, '2.5', SSN), ('m', 2, 4, '3.5', SS),
                  ('r', 1, 8, '2.5', SSN), ('r', 2, 4, '3.5', SS)],
       seo=dict(lw=d3('40× 2,5"', '40× 2.5"', '40× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52132', vorlage='52105', modell='SR670 V2', bauform='3U Rack', art='3U', gen='V2', sockel=2, proz=X3(40), kerne=40,
       baenke=32, typ=R3200, max=d3('4 TB'), lw_k=d3('8x 2,5"', '8x 2.5"', '8x 2,5"'), ctrl=CTRL4, boot=BOOT,
       erw=d3('bis 4 Steckplätze PCIe 4.0 je nach Ausführung, dazu 1 Steckplatz OCP 3.0', 'up to 4 PCIe 4.0 slots depending on the version, plus 1 OCP 3.0 slot',
              'έως 4 θέσεις PCIe 4.0 ανάλογα με την έκδοση, και 1 θέση OCP 3.0'),
       gpu='NVIDIA HGX A100 40GB/80GB (4× SXM4), NVIDIA H100 80GB, NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA L40S 48GB, NVIDIA L40 48GB, '
           'NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA A10 24GB, NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T4 16GB',
       netz=d3('kein eingebauter Anschluss, 1 Steckplatz OCP 3.0 mit PCIe 4.0 x8 oder x16 (je nach Ausführung)<br>1, 10 oder 25 GbE<br>' + XCC2['de'],
               'no embedded port, 1 OCP 3.0 slot with PCIe 4.0 x8 or x16 (depending on the version)<br>1, 10 or 25 GbE<br>' + XCC2['en'],
               'χωρίς ενσωματωμένη θύρα, 1 θέση OCP 3.0 με PCIe 4.0 x8 ή x16 (ανάλογα με την έκδοση)<br>1, 10 ή 25 GbE<br>' + XCC2['el']),
       nt=L.nt('bis 4× 1.800 W oder 2.400 W, Platinum', 'up to 4× 1,800 W or 2,400 W, Platinum', 'έως 4× 1.800 W ή 2.400 W, Platinum'),
       tiefe=d3('89,2 cm', '89.2 cm', '89,2 cm'),
       zeichnung=[('v', 1, 8, '2.5', SSN), ('v', 2, 4, '3.5', 'SATA')],
       geh=d3('Je nach Ausführung nimmt er vier SXM4-Grafikprozessoren (NVIDIA HGX A100) oder bis zu acht Grafikkarten doppelter Breite auf.',
              'Depending on the version it takes four SXM4 GPUs (NVIDIA HGX A100) or up to eight double-width GPUs.',
              'Ανάλογα με την έκδοση δέχεται τέσσερις GPU SXM4 (NVIDIA HGX A100) ή έως οκτώ κάρτες γραφικών διπλού πλάτους.'),
       einsatz={'spei': d3('KI-Training und Inferenz mit bis zu acht Grafikkarten', 'AI training and inference with up to eight GPUs',
                           'Εκπαίδευση και inference τεχνητής νοημοσύνης με έως οκτώ κάρτες γραφικών')},
       seo=dict(lw=d3('8× 2,5"', '8× 2.5"', '8× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52133', vorlage='52105', modell='SR850 V2', bauform='2U Rack', art='2U', gen='V2', sockel=4, proz=X3CPX, kerne=28,
       baenke=48, typ=R3200, max=d3('12 TB'), lw_k=d3('24x 2,5"', '24x 2.5"', '24x 2,5"'), ctrl=CTRL4, boot=BOOT_7MM,
       erw=d3('bis 7 Steckplätze PCIe 3.0, dazu 1 Steckplatz OCP 3.0', 'up to 7 PCIe 3.0 slots, plus 1 OCP 3.0 slot', 'έως 7 θέσεις PCIe 3.0, και 1 θέση OCP 3.0'),
       gpu='NVIDIA A2 16GB, NVIDIA T4 16GB', netz=NETZ3,
       nt=L.nt('750 W, 1.100 W, 1.800 W und 2.400 W, Platinum oder Titanium', '750 W, 1,100 W, 1,800 W and 2,400 W, Platinum or Titanium',
               '750 W, 1.100 W, 1.800 W και 2.400 W, Platinum ή Titanium'),
       tiefe=d3('82,5 cm', '82.5 cm', '82,5 cm'), zeichnung=[('v', 1, 24, '2.5', SSN)],
       seo=dict(lw=d3('24× 2,5"', '24× 2.5"', '24× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52134', vorlage='52105', modell='SR860 V2', bauform='4U Rack', art='4U', gen='V2', sockel=4, proz=X3CPX, kerne=28,
       baenke=48, typ=R3200, max=d3('12 TB'), lw_k=d3('48x 2,5"', '48x 2.5"', '48x 2,5"'), ctrl=CTRL4,
       boot=d3('M.2-Adapter, 1 oder 2 M.2 SSD; dazu 2 Laufwerksschächte 7 mm hinten', 'M.2 adapter, 1 or 2 M.2 SSDs; plus 2 7 mm drive bays at the rear',
               'Προσαρμογέας M.2, 1 ή 2 M.2 SSD· επιπλέον 2 θέσεις δίσκων 7 mm πίσω'),
       erw=d3('bis 14 Steckplätze PCIe 3.0, dazu 1 Steckplatz OCP 3.0', 'up to 14 PCIe 3.0 slots, plus 1 OCP 3.0 slot', 'έως 14 θέσεις PCIe 3.0, και 1 θέση OCP 3.0'),
       gpu='NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA A30 24GB, NVIDIA A2 16GB, NVIDIA T4 16GB, NVIDIA Tesla V100S 32GB', netz=NETZ3,
       nt=L.nt('bis 4 Netzteile, 750 W, 1.100 W und 1.800 W, Platinum oder Titanium', 'up to 4 power supplies, 750 W, 1,100 W and 1,800 W, Platinum or Titanium',
               'έως 4 τροφοδοτικά, 750 W, 1.100 W και 1.800 W, Platinum ή Titanium'),
       tiefe=d3('80,7 cm', '80.7 cm', '80,7 cm'), zeichnung=[('v', 1, 48, '2.5', nvme(24))],
       seo=dict(lw=d3('48× 2,5"', '48× 2.5"', '48× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52135', vorlage='52105', modell='SR250 V2', bauform='1U Rack', art='1U', gen='V2', sockel=1, proz=E2300, kerne=8,
       baenke=4, typ=U3200, max=d3('128 GB'), lw_k=d3('10x 2,5"', '10x 2.5"', '10x 2,5"'), ctrl=CTRL_KL, boot=BOOT_SLOT,
       erw=d3('2 oder 3 Steckplätze je nach Riser (PCIe 4.0 und 3.0)', '2 or 3 slots depending on the riser (PCIe 4.0 and 3.0)',
              '2 ή 3 θέσεις ανάλογα με τον riser (PCIe 4.0 και 3.0)'),
       gpu='NVIDIA T400 4GB, NVIDIA T1000 8GB', netz=NETZ_KLEIN,
       nt=d3('300 W Gold fest eingebaut oder 2× 450 W Platinum, im Betrieb wechselbar und redundant',
             '300 W Gold fixed, or 2× 450 W Platinum, hot-plug and redundant',
             '300 W Gold σταθερό ή 2× 450 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
       tiefe=d3('54,5 cm', '54.5 cm', '54,5 cm'),
       zeichnung=[('v', 1, 10, '2.5', SS), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
       dauer=KLEIN_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=d3('10× 2,5"', '10× 2.5"', '10× 2,5"')), refurb=True,
       verboten=V2_VERB + ['Scalable', 'RDIMM', 'OCP']),
 # ------------------------------------------------------------- Tower
 spec3(sku='52206', vorlage='52201', modell='ST650 V2', bauform='Tower', art='Tower', gen='V2', sockel=2, proz=X3(36), kerne=36,
       baenke=32, typ=R3200, max=d3('4 TB'), lw_k=d3('32x 2,5"', '32x 2.5"', '32x 2,5"'), ctrl=CTRL,
       boot=d3('M.2-Modul, 2 M.2 SSD', 'M.2 module, 2 M.2 SSDs', 'Μονάδα M.2, 2 M.2 SSD'),
       erw=d3('9 Steckplätze (8× PCIe 4.0, 1× PCIe 3.0)', '9 slots (8× PCIe 4.0, 1× PCIe 3.0)', '9 θέσεις (8× PCIe 4.0, 1× PCIe 3.0)'),
       gpu='NVIDIA A2 16GB, NVIDIA L4 24GB, NVIDIA T4 16GB, NVIDIA RTX A2000 12GB, NVIDIA RTX A6000 48GB, NVIDIA Quadro RTX 4000 8GB, NVIDIA Quadro P620 2GB',
       netz=d3('2× 10GBASE-T RJ-45 eingebaut (Broadcom BCM57416)<br>' + XCC2['de'], '2× 10GBASE-T RJ-45 built in (Broadcom BCM57416)<br>' + XCC2['en'],
               '2× 10GBASE-T RJ-45 ενσωματωμένες (Broadcom BCM57416)<br>' + XCC2['el']),
       nt=L.nt('750 W, 1.100 W, 1.800 W und 2.400 W, Platinum oder Titanium', '750 W, 1,100 W, 1,800 W and 2,400 W, Platinum or Titanium',
               '750 W, 1.100 W, 1.800 W και 2.400 W, Platinum ή Titanium'),
       tiefe=d3('73,4 cm', '73.4 cm', '73,4 cm'),
       zeichnung=[('v', 1, 32, '2.5', nvme(16)), ('v', 2, 16, '3.5', nvme(8))],
       seo=dict(lw=d3('32× 2,5"', '32× 2.5"', '32× 2,5"')), refurb=True, verboten=V2_VERB),
 spec3(sku='52207', vorlage='52201', modell='ST250 V2', bauform='Tower', art='Tower', gen='V2', sockel=1, proz=E2300, kerne=8,
       baenke=4, typ=U3200, max=d3('128 GB'), lw_k=d3('16x 2,5"', '16x 2.5"', '16x 2,5"'), ctrl=CTRL_KL, boot=BOOT_SLOT,
       erw=d3('4 Steckplätze (1× PCIe 4.0 x16, 3× PCIe 3.0)', '4 slots (1× PCIe 4.0 x16, 3× PCIe 3.0)', '4 θέσεις (1× PCIe 4.0 x16, 3× PCIe 3.0)'),
       gpu='NVIDIA T400 4GB, NVIDIA T1000 8GB', netz=NETZ_KLEIN,
       nt=d3('250 W Platinum oder 300 W Gold fest eingebaut, oder 2× 550 W Platinum, im Betrieb wechselbar und redundant',
             '250 W Platinum or 300 W Gold fixed, or 2× 550 W Platinum, hot-plug and redundant',
             '250 W Platinum ή 300 W Gold σταθερό, ή 2× 550 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
       tiefe=d3('57,8 cm', '57.8 cm', '57,8 cm'),
       zeichnung=[('v', 1, 16, '2.5', SS), ('v', 2, 8, '3.5', SS)],
       dauer=KLEIN_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=d3('16× 2,5"', '16× 2.5"', '16× 2,5"')), refurb=True,
       verboten=V2_VERB + ['Scalable', 'RDIMM', 'OCP']),
 spec3(sku='52208', vorlage='52201', modell='ST50 V2', bauform='Tower', art='Tower', gen='V2', sockel=1, proz=E2300, kerne=8,
       baenke=4, typ=U3200, max=d3('128 GB'), lw_k=d3('2x 3,5"', '2x 3.5"', '2x 3,5"'),
       ctrl=d3('Onboard-SATA (AHCI oder Intel RSTe, RAID 0, 1, 5), wahlweise RAID-Adapter 5350-8i oder HBA 4350-8i',
               'Onboard SATA (AHCI or Intel RSTe, RAID 0, 1, 5), optional RAID 5350-8i adapter or 4350-8i HBA',
               'Ενσωματωμένο SATA (AHCI ή Intel RSTe, RAID 0, 1, 5), προαιρετικά προσαρμογέας RAID 5350-8i ή HBA 4350-8i'),
       boot=d3('1 M.2 NVMe SSD auf der Hauptplatine', '1 M.2 NVMe SSD on the system board', '1 M.2 NVMe SSD στη μητρική πλακέτα'),
       erw=d3('3 Steckplätze (1× PCIe 4.0 x16, 2× PCIe 3.0)', '3 slots (1× PCIe 4.0 x16, 2× PCIe 3.0)', '3 θέσεις (1× PCIe 4.0 x16, 2× PCIe 3.0)'),
       gpu='NVIDIA T1000 8GB',
       netz=d3('1× 1GbE RJ-45 eingebaut (Intel I219-LM)<br>Fernverwaltung über Intel AMT, kein XClarity Controller',
               '1× 1GbE RJ-45 built in (Intel I219-LM)<br>remote management via Intel AMT, no XClarity Controller',
               '1× 1GbE RJ-45 ενσωματωμένη (Intel I219-LM)<br>απομακρυσμένη διαχείριση μέσω Intel AMT, χωρίς XClarity Controller'),
       nt=FEST_NT('300 W Gold oder 500 W Platinum', '300 W Gold or 500 W Platinum', '300 W Gold ή 500 W Platinum'),
       tiefe=d3('31,6 cm', '31.6 cm', '31,6 cm'),
       zeichnung=[('v', 1, 2, '3.5', d3('SATA, dazu 1× 2,5" SSD', 'SATA, plus 1× 2.5" SSD', 'SATA, και 1× 2,5" SSD'))],
       geh=d3('Platz ist für bis zu zwei 3,5-Zoll-Laufwerke und eine 2,5-Zoll-SSD.', 'There is room for up to two 3.5-inch drives and one 2.5-inch SSD.',
              'Υπάρχει χώρος για έως δύο δίσκους 3,5 ιντσών και έναν SSD 2,5 ιντσών.'),
       dauer=DAUER_ST50, einsatz=EIN_BUERO, seo=dict(lw=d3('2× 3,5"', '2× 3.5"', '2× 3,5"')), refurb=True,
       verboten=V2_VERB + ['Scalable', 'RDIMM', 'OCP']),
]
