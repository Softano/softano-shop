# -*- coding: utf-8 -*-
"""Datensaetze Lenovo ThinkSystem erste Generation (V1), Gruppe 4 (20.12.2026), alle abgekuendigt -> Refurbished.
Quelle: Lenovo Press lp1045, lp1046, lp1047, lp1048, lp1052, lp1053, lp1160, lp1161, lp1269, lp1051,
lp0963 + lp1272 (SR250 E-2100/E-2200), lp0961 + lp1275 (ST250), lp0960 + lp1274 (ST50).
Rack-Vorlage SR650 V3 (52105), Tower-Vorlage ST550 (52201), beide in der Fassung 'Refurbished'."""
import sys
sys.path.insert(0, '/home/claude/hw/lenovo_neu')
import specs_lv2 as V2
from specs_lv3 import spec3, L, d3, S3, VORL, netz1, G25, SSN, SS, KLEIN_DAUER, EIN_BUERO, FEST_NT, BOOT_SLOT
from specs_lv2 import nvme, DAUER_ST50

L.GEN_WORT['V1'] = d3('ersten', 'first', 'πρώτης')
XCC = d3('eigener Anschluss für XClarity Controller', 'dedicated XClarity Controller port', 'ξεχωριστή θύρα για XClarity Controller')
ASPEED = d3('eigener Anschluss für den Verwaltungscontroller (ASPEED AST2500)', 'dedicated management controller port (ASPEED AST2500)',
            'ξεχωριστή θύρα για τον ελεγκτή διαχείρισης (ASPEED AST2500)')
V1_VERB = ['DDR5', 'PCIe 5.0', '5600', 'Xeon 6', '4. und', '4th and', '4ης και', '3. Gen', '3rd Gen', '3ης γενιάς',
           'Controller 2', 'zweiten', 'second', 'δεύτερης', 'dritten', 'third', 'τρίτης']
INTEL_VERB = V1_VERB + ['PCIe 4.0', 'EPYC']
AMD_VERB = V1_VERB + ['Xeon']
KLEIN_VERB = V1_VERB + ['Scalable', 'RDIMM', 'OCP', 'PCIe 4.0', 'EPYC']
TOWER_ECHT = {'DDR4', 'ersten', 'first', 'πρώτης', 'PCIe 3.0 ', '550 W'}  # bei V1-Towern echte Angaben


def fmt(d, *a): return {s: d[s] % a for s in S3}


XSP12 = d3('Intel Xeon Scalable 1. und 2. Gen, bis %d Kerne je Prozessor', 'Intel Xeon Scalable 1st and 2nd Gen, up to %d cores per processor',
           'Intel Xeon Scalable 1ης και 2ης γενιάς, έως %d πυρήνες ανά επεξεργαστή')
XSP12GP = d3('Intel Xeon Scalable 1. und 2. Gen (Gold/Platinum), bis 28 Kerne je Prozessor',
             'Intel Xeon Scalable 1st and 2nd Gen (Gold/Platinum), up to 28 cores per processor',
             'Intel Xeon Scalable 1ης και 2ης γενιάς (Gold/Platinum), έως 28 πυρήνες ανά επεξεργαστή')
XSP2 = d3('Intel Xeon Scalable 2. Gen, bis 28 Kerne je Prozessor', 'Intel Xeon Scalable 2nd Gen, up to 28 cores per processor',
          'Intel Xeon Scalable 2ης γενιάς, έως 28 πυρήνες ανά επεξεργαστή')
EP1 = d3('AMD EPYC 7002 und 7003, bis 64 Kerne', 'AMD EPYC 7002 and 7003, up to 64 cores', 'AMD EPYC 7002 και 7003, έως 64 πυρήνες')
EP2 = d3('AMD EPYC 7002 und 7003, bis 64 Kerne je Prozessor', 'AMD EPYC 7002 and 7003, up to 64 cores per processor',
         'AMD EPYC 7002 και 7003, έως 64 πυρήνες ανά επεξεργαστή')
E_SR250 = d3('Intel Xeon E-2100 und E-2200, bis 8 Kerne; Intel Core i3, Pentium Gold und Celeron',
             'Intel Xeon E-2100 and E-2200, up to 8 cores; Intel Core i3, Pentium Gold and Celeron',
             'Intel Xeon E-2100 και E-2200, έως 8 πυρήνες· Intel Core i3, Pentium Gold και Celeron')
E_ST250 = d3('Intel Xeon E-2100 und E-2200, bis 8 Kerne; Intel Core i3 und Pentium', 'Intel Xeon E-2100 and E-2200, up to 8 cores; Intel Core i3 and Pentium',
             'Intel Xeon E-2100 και E-2200, έως 8 πυρήνες· Intel Core i3 και Pentium')
E_ST50 = d3('Intel Xeon E-2100 und E-2200, bis 6 Kerne; Intel Core i3, Pentium und Celeron', 'Intel Xeon E-2100 and E-2200, up to 6 cores; Intel Core i3, Pentium and Celeron',
            'Intel Xeon E-2100 και E-2200, έως 6 πυρήνες· Intel Core i3, Pentium και Celeron')

R2933 = d3('DDR4 RDIMM oder LRDIMM, bis 2933 MT/s, ECC', 'DDR4 RDIMM or LRDIMM, up to 2933 MT/s, ECC', 'DDR4 RDIMM ή LRDIMM, έως 2933 MT/s, ECC')
R2933P = d3('DDR4 RDIMM oder LRDIMM, bis 2933 MT/s, ECC; Intel Optane DC Persistent Memory möglich',
            'DDR4 RDIMM or LRDIMM, up to 2933 MT/s, ECC; Intel Optane DC Persistent Memory supported',
            'DDR4 RDIMM ή LRDIMM, έως 2933 MT/s, ECC· υποστηρίζεται Intel Optane DC Persistent Memory')
R2933_4S = d3('DDR4 RDIMM, LRDIMM oder 3DS RDIMM, bis 2933 MT/s, ECC; Intel Optane DC Persistent Memory möglich',
              'DDR4 RDIMM, LRDIMM or 3DS RDIMM, up to 2933 MT/s, ECC; Intel Optane DC Persistent Memory supported',
              'DDR4 RDIMM, LRDIMM ή 3DS RDIMM, έως 2933 MT/s, ECC· υποστηρίζεται Intel Optane DC Persistent Memory')
R2933R = d3('DDR4 RDIMM, bis 2933 MT/s, ECC', 'DDR4 RDIMM, up to 2933 MT/s, ECC', 'DDR4 RDIMM, έως 2933 MT/s, ECC')
R3200 = d3('DDR4 RDIMM oder 3DS RDIMM, bis 3200 MT/s, ECC', 'DDR4 RDIMM or 3DS RDIMM, up to 3200 MT/s, ECC', 'DDR4 RDIMM ή 3DS RDIMM, έως 3200 MT/s, ECC')
U2666 = d3('DDR4 UDIMM, bis 2666 MT/s, ECC', 'DDR4 UDIMM, up to 2666 MT/s, ECC', 'DDR4 UDIMM, έως 2666 MT/s, ECC')

C_SR5 = d3('Onboard-SATA (AHCI oder Intel RSTe), 12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA',
           'Onboard SATA (AHCI or Intel RSTe), 12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA',
           'Ενσωματωμένο SATA (AHCI ή Intel RSTe), RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s')
C_SR57 = d3('Onboard-SATA (AHCI oder Intel RSTe), Onboard-NVMe (ohne RAID), 12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA',
            'Onboard SATA (AHCI or Intel RSTe), onboard NVMe (no RAID), 12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA',
            'Ενσωματωμένο SATA (AHCI ή Intel RSTe), ενσωματωμένο NVMe (χωρίς RAID), RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s')
C_4S = d3('12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache und 12-Gbit/s-SAS/SATA-HBA; kein Onboard-RAID',
          '12 Gbps SAS/SATA RAID with up to 8 GB flash cache and 12 Gbps SAS/SATA HBA; no onboard RAID',
          'RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache και HBA SAS/SATA 12 Gbit/s· χωρίς ενσωματωμένο RAID')
C_AMD = d3('Onboard-SATA und Onboard-NVMe (ohne RAID), 12-Gbit/s-SAS/SATA-RAID und -HBA', 'Onboard SATA and onboard NVMe (no RAID), 12 Gbps SAS/SATA RAID and HBA',
           'Ενσωματωμένο SATA και NVMe (χωρίς RAID), RAID και HBA SAS/SATA 12 Gbit/s')
C_RSTE = d3('Onboard-SATA mit Intel RSTe (Software-RAID), 12-Gbit/s-SAS/SATA-RAID und -HBA', 'Onboard SATA with Intel RSTe (software RAID), 12 Gbps SAS/SATA RAID and HBA',
            'Ενσωματωμένο SATA με Intel RSTe (RAID λογισμικού), RAID και HBA SAS/SATA 12 Gbit/s')

B_M2 = d3('M.2-Modul, 1 oder 2 M.2 SATA SSD', 'M.2 module, 1 or 2 M.2 SATA SSDs', 'Μονάδα M.2, 1 ή 2 M.2 SATA SSD')
B_M2A = d3('M.2-Adapter, 1 oder 2 M.2 SSD (2 auch als RAID 1)', 'M.2 adapter, 1 or 2 M.2 SSDs (2 also as RAID 1)', 'Προσαρμογέας M.2, 1 ή 2 M.2 SSD (2 και ως RAID 1)')
B_665 = d3('M.2-Modul, 1 oder 2 M.2 SSD; dazu 2 Laufwerksschächte 7 mm hinten', 'M.2 module, 1 or 2 M.2 SSDs; plus 2 7 mm drive bays at the rear',
           'Μονάδα M.2, 1 ή 2 M.2 SSD· επιπλέον 2 θέσεις δίσκων 7 mm πίσω')
B_SR250 = d3('M.2-Adapter für M.2 SATA SSD', 'M.2 adapter for M.2 SATA SSDs', 'Προσαρμογέας M.2 για M.2 SATA SSD')
B_ST250 = d3('1 M.2 SSD am Anschluss auf der Hauptplatine', '1 M.2 SSD on the system board connector', '1 M.2 SSD στη θύρα της μητρικής πλακέτας')
B_ST50 = d3('2 SD-Karten auf dem SD-Adapter (wahlweise, ohne RAID)', '2 SD cards on the SD adapter (optional, no RAID)',
            '2 κάρτες SD στον προσαρμογέα SD (προαιρετικά, χωρίς RAID)')

NETZ_SR5 = d3('2× 1GbE RJ-45 eingebaut<br>LOM-Steckplatz für 2 weitere Anschlüsse, 1 oder 10 GbE (RJ-45 oder SFP+); wahlweise ML2-Steckplatz für 10 GbE<br>' + XCC['de'],
              '2× 1GbE RJ-45 built in<br>LOM slot for 2 more ports, 1 or 10 GbE (RJ-45 or SFP+); optional ML2 slot for 10 GbE<br>' + XCC['en'],
              '2× 1GbE RJ-45 ενσωματωμένες<br>θέση LOM για 2 επιπλέον θύρες, 1 ή 10 GbE (RJ-45 ή SFP+)· προαιρετικά θέση ML2 για 10 GbE<br>' + XCC['el'])
NETZ_4S = d3('Intel X722 eingebaut, mit LOM-Adapter 2 oder 4 Anschlüsse, 1 oder 10 GbE (RJ-45 oder SFP+)<br>' + XCC['de'],
             'Intel X722 built in, with LOM adapter 2 or 4 ports, 1 or 10 GbE (RJ-45 or SFP+)<br>' + XCC['en'],
             'Intel X722 ενσωματωμένο, με προσαρμογέα LOM 2 ή 4 θύρες, 1 ή 10 GbE (RJ-45 ή SFP+)<br>' + XCC['el'])
NETZ_670 = d3('kein eingebauter Anschluss, Netzwerkkarten in den PCIe-Steckplätzen<br>' + XCC['de'],
              'no embedded port, network adapters in the PCIe slots<br>' + XCC['en'],
              'χωρίς ενσωματωμένη θύρα, κάρτες δικτύου στις θέσεις PCIe<br>' + XCC['el'])
NETZ_KL = d3('2× 1GbE RJ-45 eingebaut (Broadcom BCM5720)<br>' + XCC['de'], '2× 1GbE RJ-45 built in (Broadcom BCM5720)<br>' + XCC['en'],
             '2× 1GbE RJ-45 ενσωματωμένες (Broadcom BCM5720)<br>' + XCC['el'])
NETZ_ST50 = d3('1× 1GbE RJ-45 eingebaut (Intel I219-LM)<br>Fernverwaltung über Intel AMT, kein XClarity Controller',
               '1× 1GbE RJ-45 built in (Intel I219-LM)<br>remote management via Intel AMT, no XClarity Controller',
               '1× 1GbE RJ-45 ενσωματωμένη (Intel I219-LM)<br>απομακρυσμένη διαχείριση μέσω Intel AMT, χωρίς XClarity Controller')

NT_SR5 = L.nt('550 W oder 750 W Platinum, 750 W Titanium', '550 W or 750 W Platinum, 750 W Titanium', '550 W ή 750 W Platinum, 750 W Titanium')
NT_AMD1 = L.nt('550 W, 750 W, 1.100 W und 1.600 W, Platinum; 1.100 W −48 V DC', '550 W, 750 W, 1,100 W and 1,600 W, Platinum; 1,100 W −48 V DC',
               '550 W, 750 W, 1.100 W και 1.600 W, Platinum· 1.100 W −48 V DC')

ERW_SR5_1U = d3('bis 3 Steckplätze PCIe 3.0', 'up to 3 PCIe 3.0 slots', 'έως 3 θέσεις PCIe 3.0')
ERW_SR5_2U = d3('bis 6 Steckplätze PCIe 3.0', 'up to 6 PCIe 3.0 slots', 'έως 6 θέσεις PCIe 3.0')
OHNE_GPU = d3('Anwendungs- und Webserver mit vielen gleichzeitigen Nutzern', 'Application and web servers with many concurrent users',
              'Διακομιστές εφαρμογών και web με πολλούς ταυτόχρονους χρήστες')
ANYBAY_4S = d3('Bis zu acht der 16 Schächte lassen sich als AnyBay für SAS, SATA oder NVMe ausführen.',
               'Up to eight of the 16 bays can be configured as AnyBay for SAS, SATA or NVMe.',
               'Έως οκτώ από τις 16 θέσεις μπορούν να διαμορφωθούν ως AnyBay για SAS, SATA ή NVMe.')
Z = lambda n: d3('%d× 2,5"' % n, '%d× 2.5"' % n, '%d× 2,5"' % n)
LW = lambda n, g='2.5': d3('%dx %s"' % (n, g.replace('.', ',')), '%dx %s"' % (n, g), '%dx %s"' % (n, g.replace('.', ',')))


def R(**k):
    k.setdefault('vorlage', '52105'); k.setdefault('gen', 'V1')
    return spec3(refurb=True, **k)


def T(**k):
    k.setdefault('vorlage', '52201'); k.setdefault('gen', 'V1')
    sp = spec3(refurb=True, **k)
    sp['verboten'] = [w for w in sp['verboten'] if w not in TOWER_ECHT]
    return sp


MODELLE = [
 R(sku='52136', modell='SR530', bauform='1U Rack', art='1U', sockel=2, proz=fmt(XSP12, 22), kerne=22,
   baenke=12, typ=R2933, max=d3('768 GB'), lw_k=LW(8), ctrl=C_SR5, boot=B_M2, erw=ERW_SR5_1U, gpu=None, netz=NETZ_SR5, nt=NT_SR5,
   tiefe=d3('75,0 cm', '75.0 cm', '75,0 cm'), zeichnung=[('v', 1, 8, '2.5', SS), ('v', 2, 4, '3.5', SS)],
   einsatz={'gpu': OHNE_GPU}, seo=dict(lw=Z(8)), verboten=INTEL_VERB),
 R(sku='52137', modell='SR550', bauform='2U Rack', art='2U', sockel=2, proz=fmt(XSP12, 22), kerne=22,
   baenke=12, typ=R2933, max=d3('768 GB'), lw_k=LW(16), ctrl=C_SR5, boot=B_M2, erw=ERW_SR5_2U, gpu=None, netz=NETZ_SR5, nt=NT_SR5,
   tiefe=d3('76,4 cm', '76.4 cm', '76,4 cm'), zeichnung=[('v', 1, 16, '2.5', SS), ('v', 2, 12, '3.5', SS)],
   einsatz={'gpu': OHNE_GPU}, seo=dict(lw=Z(16)), verboten=INTEL_VERB),
 R(sku='52138', modell='SR570', bauform='1U Rack', art='1U', sockel=2, proz=fmt(XSP12, 26), kerne=26,
   baenke=16, typ=R2933P, max=d3('1 TB'), lw_k=LW(10), ctrl=C_SR57, boot=B_M2, erw=ERW_SR5_1U, gpu=None, netz=NETZ_SR5, nt=NT_SR5,
   tiefe=d3('75,0 cm', '75.0 cm', '75,0 cm'),
   zeichnung=[('v', 1, 10, '2.5', nvme(4)), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
   einsatz={'gpu': OHNE_GPU}, seo=dict(lw=Z(10)), verboten=INTEL_VERB),
 R(sku='52139', modell='SR590', bauform='2U Rack', art='2U', sockel=2, proz=fmt(XSP12, 26), kerne=26,
   baenke=16, typ=R2933P, max=d3('1 TB'), lw_k=LW(16), ctrl=C_SR57, boot=B_M2, erw=ERW_SR5_2U, gpu=None, netz=NETZ_SR5, nt=NT_SR5,
   tiefe=d3('76,4 cm', '76.4 cm', '76,4 cm'),
   zeichnung=[('v', 1, 16, '2.5', nvme(4)), ('v', 2, 12, '3.5', nvme(4)), ('r', 1, 2, '3.5', SS)],
   einsatz={'gpu': OHNE_GPU}, seo=dict(lw=Z(16)), verboten=INTEL_VERB),
 R(sku='52140', modell='SR850', bauform='2U Rack', art='2U', sockel=4, proz=XSP12GP, kerne=28,
   baenke=48, typ=R2933_4S, max=d3('6 TB'), lw_k=LW(16), ctrl=C_4S, boot=B_M2A,
   erw=d3('bis 9 Steckplätze PCIe 3.0, dazu 1 Steckplatz für den LOM-Netzwerkadapter', 'up to 9 PCIe 3.0 slots, plus 1 slot for the LOM network adapter',
          'έως 9 θέσεις PCIe 3.0, και 1 θέση για τον προσαρμογέα δικτύου LOM'),
   gpu=None, netz=NETZ_4S,
   nt=L.nt('750 W, 1.100 W und 1.600 W, Platinum', '750 W, 1,100 W and 1,600 W, Platinum', '750 W, 1.100 W και 1.600 W, Platinum'),
   tiefe=d3('76,5 cm', '76.5 cm', '76,5 cm'), zeichnung=[('v', 1, 16, '2.5', nvme(8))], geh=ANYBAY_4S,
   einsatz={'gpu': OHNE_GPU}, seo=dict(lw=Z(16)), verboten=INTEL_VERB),
 R(sku='52141', modell='SR860', bauform='4U Rack', art='4U', sockel=4, proz=XSP12GP, kerne=28,
   baenke=48, typ=R2933_4S, max=d3('6 TB'), lw_k=LW(16), ctrl=C_4S, boot=B_M2A,
   erw=d3('bis 11 Steckplätze PCIe 3.0, dazu 1 Steckplatz für den LOM-Netzwerkadapter', 'up to 11 PCIe 3.0 slots, plus 1 slot for the LOM network adapter',
          'έως 11 θέσεις PCIe 3.0, και 1 θέση για τον προσαρμογέα δικτύου LOM'),
   gpu='NVIDIA Tesla V100 16GB, NVIDIA Tesla V100 32GB', netz=NETZ_4S,
   nt=L.nt('750 W, 1.100 W, 1.600 W und 2.000 W, Platinum', '750 W, 1,100 W, 1,600 W and 2,000 W, Platinum', '750 W, 1.100 W, 1.600 W και 2.000 W, Platinum'),
   tiefe=d3('76,6 cm', '76.6 cm', '76,6 cm'), zeichnung=[('v', 1, 16, '2.5', nvme(8))], geh=ANYBAY_4S,
   seo=dict(lw=Z(16)), verboten=INTEL_VERB),
 R(sku='52142', modell='SR635', bauform='1U Rack', art='1U', sockel=1, proz=EP1, kerne=64,
   baenke=16, typ=R3200, max=d3('2 TB'), lw_k=LW(16), ctrl=C_AMD, boot=B_M2,
   erw=d3('bis 3 Steckplätze PCIe 4.0, dazu 1 interner Steckplatz für den Laufwerkscontroller und 1 Steckplatz OCP 3.0',
          'up to 3 PCIe 4.0 slots, plus 1 internal slot for the drive controller and 1 OCP 3.0 slot',
          'έως 3 θέσεις PCIe 4.0, και 1 εσωτερική θέση για τον ελεγκτή δίσκων και 1 θέση OCP 3.0'),
   gpu='NVIDIA A2 16GB, NVIDIA T4 16GB, NVIDIA Quadro P620 2GB', netz=netz1('4.0 x16', G25, xcc=ASPEED), nt=NT_AMD1,
   tiefe=d3('75,5 cm', '75.5 cm', '75,5 cm'),
   zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS), ('m', 1, 4, '2.5', 'NVMe'), ('r', 1, 2, '2.5', SSN)],
   seo=dict(lw=Z(16)), verboten=AMD_VERB + ['XClarity']),
 R(sku='52143', modell='SR655', bauform='2U Rack', art='2U', sockel=1, proz=EP1, kerne=64,
   baenke=16, typ=R3200, max=d3('2 TB'), lw_k=LW(32), ctrl=C_AMD, boot=B_M2,
   erw=d3('bis 8 Steckplätze PCIe 4.0, dazu 1 interner Steckplatz für den Laufwerkscontroller und 1 Steckplatz OCP 3.0',
          'up to 8 PCIe 4.0 slots, plus 1 internal slot for the drive controller and 1 OCP 3.0 slot',
          'έως 8 θέσεις PCIe 4.0, και 1 εσωτερική θέση για τον ελεγκτή δίσκων και 1 θέση OCP 3.0'),
   gpu='NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA A2 16GB, NVIDIA T4 16GB, NVIDIA Tesla V100S 32GB, '
       'NVIDIA Tesla V100 32GB, NVIDIA Tesla V100 16GB, NVIDIA RTX A6000 48GB, NVIDIA RTX A4500 20GB, NVIDIA RTX A2000 12GB, NVIDIA Quadro P620 2GB',
   netz=netz1('4.0 x16', G25, xcc=ASPEED), nt=NT_AMD1, tiefe=d3('76,4 cm', '76.4 cm', '76,4 cm'),
   zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', nvme(4)), ('m', 1, 8, '2.5', SSN), ('m', 2, 4, '3.5', SS),
              ('r', 1, 4, '2.5', SS), ('r', 2, 4, '3.5', SS)],
   seo=dict(lw=Z(32)), verboten=AMD_VERB + ['XClarity']),
 R(sku='52144', modell='SR665', bauform='2U Rack', art='2U', sockel=2, proz=EP2, kerne=64,
   baenke=32, typ=R3200, max=d3('8 TB'), lw_k=LW(40), ctrl=C_AMD, boot=B_665,
   erw=d3('bis 8 Steckplätze PCIe 4.0, dazu 1 Steckplatz OCP 3.0', 'up to 8 PCIe 4.0 slots, plus 1 OCP 3.0 slot', 'έως 8 θέσεις PCIe 4.0, και 1 θέση OCP 3.0'),
   gpu='NVIDIA H100 80GB, NVIDIA A100 80GB, NVIDIA A100 40GB, NVIDIA L40 48GB, NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA A16 64GB, '
       'NVIDIA A10 24GB, NVIDIA L4 24GB, NVIDIA A2 16GB, NVIDIA T4 16GB, NVIDIA Tesla V100S 32GB, NVIDIA Tesla V100 16GB, '
       'NVIDIA Quadro RTX 8000 48GB, NVIDIA Quadro RTX 6000 24GB, NVIDIA Quadro P620 2GB',
   netz=netz1('4.0 x16', G25, xcc=XCC),
   nt=L.nt('500 W, 750 W, 1.100 W und 1.800 W, Platinum oder Titanium; 1.100 W −48 V DC', '500 W, 750 W, 1,100 W and 1,800 W, Platinum or Titanium; 1,100 W −48 V DC',
           '500 W, 750 W, 1.100 W και 1.800 W, Platinum ή Titanium· 1.100 W −48 V DC'),
   tiefe=d3('76,4 cm', '76.4 cm', '76,4 cm'),
   zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('m', 1, 8, '2.5', SSN), ('m', 2, 4, '3.5', SS),
              ('r', 1, 8, '2.5', SSN), ('r', 2, 4, '3.5', SS)],
   seo=dict(lw=Z(40)), verboten=AMD_VERB),
 R(sku='52145', modell='SR670', bauform='2U Rack', art='2U', sockel=2, proz=XSP2, kerne=28,
   baenke=24, typ=R2933R, max=d3('1,5 TB', '1.5 TB', '1,5 TB'), lw_k=LW(8), ctrl=C_RSTE, boot=B_M2A,
   erw=d3('7 Steckplätze PCIe 3.0 vorn (Ausführung mit 4 Grafikkarten) oder 11 (Ausführung mit 8 Grafikkarten)',
          '7 front PCIe 3.0 slots (version with 4 GPUs) or 11 (version with 8 GPUs)',
          '7 θέσεις PCIe 3.0 εμπρός (έκδοση με 4 κάρτες γραφικών) ή 11 (έκδοση με 8 κάρτες γραφικών)'),
   gpu='NVIDIA A100 40GB, NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA Tesla V100S 32GB, NVIDIA Tesla V100 32GB, NVIDIA Tesla V100 16GB, '
       'NVIDIA Tesla P40 24GB, NVIDIA Tesla T4 16GB, NVIDIA Quadro RTX 8000 48GB, NVIDIA Quadro RTX 6000 24GB',
   netz=NETZ_670,
   nt=d3('2× 2.000 W Platinum, nur 200–240 V<br>im Betrieb wechselbar, in den meisten Ausführungen redundant',
         '2× 2,000 W Platinum, 200–240 V only<br>hot-plug, redundant in most configurations',
         '2× 2.000 W Platinum, μόνο 200–240 V<br>αντικατάσταση εν λειτουργία, εφεδρικά στις περισσότερες διαμορφώσεις'),
   tiefe=d3('90,6 cm', '90.6 cm', '90,6 cm'), zeichnung=[('v', 1, 8, '2.5', SS)],
   geh=d3('Er nimmt bis zu vier Grafikkarten doppelter Breite oder bis zu acht NVIDIA T4 einfacher Breite auf.',
          'It takes up to four double-width GPUs or up to eight single-width NVIDIA T4.',
          'Δέχεται έως τέσσερις κάρτες γραφικών διπλού πλάτους ή έως οκτώ NVIDIA T4 μονού πλάτους.'),
   einsatz={'spei': d3('KI-Training und Inferenz mit bis zu acht Grafikkarten', 'AI training and inference with up to eight GPUs',
                       'Εκπαίδευση και inference τεχνητής νοημοσύνης με έως οκτώ κάρτες γραφικών')},
   seo=dict(lw=Z(8)), verboten=INTEL_VERB),
 R(sku='52146', modell='SR250', bauform='1U Rack', art='1U', sockel=1, proz=E_SR250, kerne=8,
   baenke=4, typ=U2666, max=d3('128 GB'), lw_k=LW(10), ctrl=C_RSTE, boot=B_SR250,
   erw=d3('bis 3 Steckplätze PCIe 3.0, davon 1 für den Laufwerkscontroller', 'up to 3 PCIe 3.0 slots, 1 of them for the drive controller',
          'έως 3 θέσεις PCIe 3.0, η 1 για τον ελεγκτή δίσκων'),
   gpu='NVIDIA Quadro P620 2GB', netz=NETZ_KL,
   nt=d3('300 W Gold fest eingebaut oder 2× 450 W Platinum, im Betrieb wechselbar und redundant',
         '300 W Gold fixed, or 2× 450 W Platinum, hot-plug and redundant',
         '300 W Gold σταθερό ή 2× 450 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
   tiefe=d3('54,5 cm', '54.5 cm', '54,5 cm'),
   zeichnung=[('v', 1, 10, '2.5', nvme(2)), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
   dauer=KLEIN_DAUER, einsatz=V2.EIN_KLEIN, seo=dict(lw=Z(10)), verboten=KLEIN_VERB),
 # ------------------------------------------------------------- Tower
 T(sku='52209', modell='ST250', bauform='Tower', art='Tower', sockel=1, proz=E_ST250, kerne=8,
   baenke=4, typ=U2666, max=d3('128 GB'), lw_k=LW(16), ctrl=C_RSTE, boot=B_ST250,
   erw=d3('4 Steckplätze PCIe 3.0 (1× x16, 1× x1, 2× x4)', '4 PCIe 3.0 slots (1× x16, 1× x1, 2× x4)', '4 θέσεις PCIe 3.0 (1× x16, 1× x1, 2× x4)'),
   gpu='NVIDIA Quadro P2200 5GB, NVIDIA Quadro P620 2GB', netz=NETZ_KL,
   nt=d3('250 W Platinum fest eingebaut, oder 2× 550 W Platinum, im Betrieb wechselbar und redundant',
         '250 W Platinum fixed, or 2× 550 W Platinum, hot-plug and redundant',
         '250 W Platinum σταθερό, ή 2× 550 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
   tiefe=d3('57,8 cm', '57.8 cm', '57,8 cm'), zeichnung=[('v', 1, 16, '2.5', SS), ('v', 2, 8, '3.5', SS)],
   dauer=KLEIN_DAUER, einsatz=V2.EIN_KLEIN, seo=dict(lw=Z(16)), verboten=KLEIN_VERB),
 T(sku='52210', modell='ST50', bauform='Tower', art='Tower', sockel=1, proz=E_ST50, kerne=6,
   baenke=4, typ=U2666, max=d3('64 GB'), lw_k=LW(4, '3.5'),
   ctrl=d3('Onboard-SATA (AHCI oder Intel RSTe, RAID 0, 1, 10, 5), wahlweise RAID-Adapter oder HBA',
           'Onboard SATA (AHCI or Intel RSTe, RAID 0, 1, 10, 5), optional RAID adapter or HBA',
           'Ενσωματωμένο SATA (AHCI ή Intel RSTe, RAID 0, 1, 10, 5), προαιρετικά προσαρμογέας RAID ή HBA'),
   boot=B_ST50,
   erw=d3('3 Steckplätze PCIe 3.0 (1× x16, 1× x1, 1× x4)', '3 PCIe 3.0 slots (1× x16, 1× x1, 1× x4)', '3 θέσεις PCIe 3.0 (1× x16, 1× x1, 1× x4)'),
   gpu='NVIDIA Quadro P620 2GB', netz=NETZ_ST50,
   nt=FEST_NT('250 W oder 400 W Platinum', '250 W or 400 W Platinum', '250 W ή 400 W Platinum'),
   tiefe=d3('42,4 cm', '42.4 cm', '42,4 cm'),
   zeichnung=[('v', 1, 3, '3.5', d3('SATA, dazu 1 Schacht 5,25"', 'SATA, plus 1× 5.25" bay', 'SATA, και 1 θέση 5,25"'))],
   geh=d3('Platz ist für drei 3,5-Zoll-Laufwerke, dazu ein 5,25-Zoll-Schacht für ein viertes Laufwerk, ein optisches Laufwerk oder ein Bandlaufwerk.',
          'There is room for three 3.5-inch drives, plus a 5.25-inch bay for a fourth drive, an optical drive or a tape drive.',
          'Υπάρχει χώρος για τρεις δίσκους 3,5 ιντσών και μια θέση 5,25 ιντσών για τέταρτο δίσκο, οπτική μονάδα ή μονάδα ταινίας.'),
   dauer=DAUER_ST50, einsatz=EIN_BUERO, seo=dict(lw=d3('4× 3,5"', '4× 3.5"', '4× 3,5"')), verboten=KLEIN_VERB),
]
KERNE = {'52136': '1045', '52137': '1046', '52138': '1047', '52139': '1048', '52140': '1052', '52141': '1053', '52142': '1160',
         '52143': '1161', '52144': '1269', '52145': '1051', '52146': ('0963', '1272'), '52209': ('0961', '1275'), '52210': ('0960', '1274')}
