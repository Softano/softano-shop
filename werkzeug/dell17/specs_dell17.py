# -*- coding: utf-8 -*-
"""Datensaetze der 3 Dell-PowerEdge-17G-Modelle (20.12.2026): R470, R670, R7725.
   Quelle: Dell-Spezifikationsblaetter, siehe claude/dell-17g-modelldaten.md.
   Baut auf specs_dell16 auf; Vorlage ist der R770 (50134, Fassung vor der Umstellung),
   damit 17G-Eigenheiten (OCP statt LOM, EDSFF-Zeile, DC-MHS-Boot) mitkommen."""
import copy
_src = open('/home/claude/hw/dell16/specs_dell16.py').read().split('MODELLE = [', 1)[0]
exec(_src)
d3_ = d3
XEON6 = d3('Intel Xeon 6', 'Intel Xeon 6', 'Intel Xeon 6')
P_X6 = d3('Intel Xeon 6, bis 144 E-Kerne oder 86 P-Kerne je Prozessor', 'Intel Xeon 6, up to 144 E-cores or 86 P-cores per processor',
          'Intel Xeon 6, έως 144 E-πυρήνες ή 86 P-πυρήνες ανά επεξεργαστή')
P_A5 = d3('AMD EPYC 9005 (5. Gen), bis 192 Kerne je Prozessor', 'AMD EPYC 9005 (5th Gen), up to 192 cores per processor',
          'AMD EPYC 9005 (5ης γενιάς), έως 192 πυρήνες ανά επεξεργαστή')
NETZ17 = d3('OCP NIC 3.0, 2 Steckplätze vorn oder hinten<br>eigener Anschluss für iDRAC',
            'OCP NIC 3.0, 2 slots at the front or rear<br>dedicated iDRAC port',
            'OCP NIC 3.0, 2 θέσεις εμπρός ή πίσω<br>ξεχωριστή θύρα για iDRAC')
EDS = d3('EDSFF E3.S', 'EDSFF E3.S', 'EDSFF E3.S')
BOOT17 = 'BOSS-N1 (DC-MHS), 2x NVMe M.2 SSD'
DC48 = '−48 V DC'

def spec17(*a, prozzeile, edsff, mx_zeile=None, **k):
    sp = spec(*a, **k)
    for s in S3:
        z = sp['zeilen'][s]
        z[0] = [(GEN[s], '17G')]
        z[1][1] = (z[1][1][0], prozzeile[s])
        if mx_zeile: z[1][4] = (z[1][4][0], mx_zeile[s])
        z[1].append((EDS[s], edsff[s]))
        z[3][-1] = (z[3][-1][0], NETZ17[s])
        sp['ueberblick'][s] = sp['ueberblick'][s].replace('16G', '17G')
    sp['verboten'] = sp['verboten'] + ['16G', 'LOM', '1GbE']
    return sp

MODELLE = [
 spec17('50148', '50134', 'R470', '1U Rack', '1U', 1, XEON6, 144, 16, 'DDR5 RDIMM', '6400', TBR('4'), TBR('4'), TB('4'),
        LW(10, '2.5'), ['PERC H365i', 'PERC H965i'], ['HBA465e', 'PERC H965e'], False, BOOT17,
        erw('bis 4', ['PCIe 5.0']), [(4, 75)], True,
        [(800, 'Platinum'), (800, 'Titanium'), (1100, 'Platinum'), (1100, 'Titanium'), (1500, 'Titanium'), (1500, T277), (1400, DC48)],
        tiefe('81,5', '81,7'),
        [('v', 1, 10, '2.5', 'SATA/NVMe', None), ('v', 2, 8, '2.5', 'SATA/NVMe', None), ('v', 3, 4, '3.5', 'SATA', None)],
        ['R770', '2U', '3.200 W', '3,200 W', '8 TB'], seo(1, TB('4'), LWS(10, '2.5')),
        prozzeile=P_X6,
        mx_zeile=d3('4 TB (RDIMM); mit E-Kern-Prozessor 1 TB', '4 TB (RDIMM); 1 TB with an E-core processor', '4 TB (RDIMM)· με επεξεργαστή E-core 1 TB'),
        edsff=d3('bis 16 Laufwerke vorn und 2 hinten, PCIe 5.0 NVMe', 'up to 16 drives at the front and 2 at the rear, PCIe 5.0 NVMe',
                 'έως 16 δίσκοι εμπρός και 2 πίσω, PCIe 5.0 NVMe')),
 spec17('50149', '50134', 'R670', '1U Rack', '1U', 2, XEON6, 144, 32, 'DDR5 RDIMM', '6400', TBR('8'), TBR('8'), TB('8'),
        LW(10, '2.5'), ['PERC H365i', 'PERC H965i', 'PERC H975i'], [], False, BOOT17,
        erw('bis 5', ['PCIe 5.0']), [(3, 75)], True,
        [(800, 'Platinum'), (800, 'Titanium'), (1100, 'Platinum'), (1100, 'Titanium'), (1500, 'Titanium'), (1500, T277), (1800, 'Titanium'), (1400, DC)],
        tiefe('81,5', '81,7'),
        [('v', 1, 10, '2.5', 'SATA', None), ('v', 2, 8, '2.5', 'SATA/NVMe', None)],
        ['R770', '2U', '3.200 W', '3,200 W'], seo(2, TB('8'), LWS(10, '2.5')),
        prozzeile=P_X6,
        edsff=d3('bis 20 Laufwerke vorn und 2 hinten, PCIe 5.0 NVMe', 'up to 20 drives at the front and 2 at the rear, PCIe 5.0 NVMe',
                 'έως 20 δίσκοι εμπρός και 2 πίσω, PCIe 5.0 NVMe')),
 spec17('50150', '50134', 'R7725', '2U Rack', '2U', 2, d3('AMD EPYC 9005'), 192, 24, 'DDR5 RDIMM', '6400', TBR('6'), TBR('6'), TB('6'),
        LW(24, '2.5'), ['PERC H365i', 'PERC H965i', 'PERC H975i'], ['HBA465e'], False, BOOT17,
        erw('bis 8', ['PCIe 5.0']), [(6, 75), (2, 450)], True,
        [(800, 'Platinum'), (1100, 'Platinum'), (800, 'Titanium'), (1100, 'Titanium'), (1500, 'Titanium'), (1500, T277), (1800, 'Titanium'),
         (2400, 'Titanium'), (3200, 'Titanium'), (3200, T277), (1400, DC48)],
        tiefe('80,2'),
        [('v', 1, 24, '2.5', 'SAS/SATA', None), ('v', 2, 16, '2.5', 'SAS/SATA', None), ('z', 1, 8, '2.5', 'NVMe', '2'),
         ('v', 3, 12, '3.5', 'SAS/SATA', None), ('v', 4, 8, '2.5', 'SAS/SATA/NVMe', None)],
        ['R770', 'Xeon', 'E-Kern', 'P-Kern', 'E-core', 'P-core', '8 TB', '32 Speicher'], seo(2, TB('6'), LWS(24, '2.5')),
        prozzeile=P_A5,
        edsff=d3('bis 40 Laufwerke vorn, PCIe 5.0 NVMe', 'up to 40 drives at the front, PCIe 5.0 NVMe', 'έως 40 δίσκοι εμπρός, PCIe 5.0 NVMe')),
]
