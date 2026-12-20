"""Konfigurator-Eintraege der 13 Lenovo-V1-Modelle (52136-52146, 52209, 52210), 20.12.2026.
Kerne aus den Prozessortabellen (kerne_v1_sku.json), Grafik, Laufwerke und Netzteile aus Lenovo Press
(claude/lenovo-v1-modelldaten.md). Alle Refurbished. CPU-Familien wie die vorhandenen V1-Eintraege."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/lenovo_neu/lv1.json'))
K = json.load(open('/home/claude/hw/lenovo_neu/kerne_v1_sku.json'))
e = K3.e
X12 = ['Intel Xeon Scalable 1. Gen', 'Intel Xeon Scalable 2. Gen']; X2 = ['Intel Xeon Scalable 2. Gen']
EP = ['AMD EPYC 7002', 'AMD EPYC 7003']; E21 = ['Intel Xeon E-2100', 'Intel Xeon E-2200', 'Intel Core i3', 'Intel Pentium G']
C5 = ['Onboard SATA (AHCI/Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA']
C57 = C5 + ['Onboard NVMe']
C4S = ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA']
CA = ['Onboard SATA/NVMe', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA']
N5 = ['550 W Platinum', '750 W Platinum', '750 W Titanium']
NA = ['550 W Platinum', '750 W Platinum', '1100 W Platinum', '1600 W Platinum', '1100 W -48 V DC']
G655 = ['NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB', 'NVIDIA A2 16GB', 'NVIDIA T4 16GB', 'NVIDIA Tesla V100S 32GB',
        'NVIDIA Tesla V100 32GB', 'NVIDIA Tesla V100 16GB', 'NVIDIA RTX A6000 48GB', 'NVIDIA RTX A4500 20GB', 'NVIDIA RTX A2000 12GB', 'NVIDIA Quadro P620 2GB']
G665 = ['NVIDIA H100 80GB', 'NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA L40 48GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB',
        'NVIDIA A10 24GB', 'NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T4 16GB', 'NVIDIA Tesla V100S 32GB', 'NVIDIA Tesla V100 16GB',
        'NVIDIA Quadro RTX 8000 48GB', 'NVIDIA Quadro RTX 6000 24GB', 'NVIDIA Quadro P620 2GB']
G670 = ['NVIDIA A100 40GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB', 'NVIDIA Tesla V100S 32GB', 'NVIDIA Tesla V100 32GB', 'NVIDIA Tesla V100 16GB',
        'NVIDIA Tesla P40 24GB', 'NVIDIA Tesla T4 16GB', 'NVIDIA Quadro RTX 8000 48GB', 'NVIDIA Quadro RTX 6000 24GB']
NEU = {
 '52136': e('52136', 'SR530', '1U Rack', 2, X12, K['52136'], 768, C5, N5, [], [lw('front', 8, 2.5, SS), lw('front', 4, 3.5, SS, True)]),
 '52137': e('52137', 'SR550', '2U Rack', 2, X12, K['52137'], 768, C5, N5, [], [lw('front', 16, 2.5, SS), lw('front', 12, 3.5, SS, True)]),
 '52138': e('52138', 'SR570', '1U Rack', 2, X12, K['52138'], 1024, C57, N5, [],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '52139': e('52139', 'SR590', '2U Rack', 2, X12, K['52139'], 1024, C57, N5, [],
            [lw('front', 16, 2.5, SSN), lw('front', 12, 3.5, SSN, True), lw('rear', 2, 3.5, SS, False, 1)]),
 '52140': e('52140', 'SR850', '2U Rack', 4, X12, K['52140'], 6144, C4S, ['750 W Platinum', '1100 W Platinum', '1600 W Platinum'], [],
            [lw('front', 16, 2.5, SSN)], [2, 4]),
 '52141': e('52141', 'SR860', '4U Rack', 4, X12, K['52141'], 6144, C4S, ['750 W Platinum', '1100 W Platinum', '1600 W Platinum', '2000 W Platinum'],
            ['NVIDIA Tesla V100 16GB', 'NVIDIA Tesla V100 32GB'], [lw('front', 16, 2.5, SSN)], [2, 4]),
 '52142': e('52142', 'SR635', '1U Rack', 1, EP, K['52142'], 2048, CA, NA, ['NVIDIA A2 16GB', 'NVIDIA T4 16GB', 'NVIDIA Quadro P620 2GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True), lw('mid', 4, 2.5, 'NVMe', False, 0),
             lw('rear', 2, 2.5, SSN, False, 0)]),
 '52143': e('52143', 'SR655', '2U Rack', 1, EP, K['52143'], 2048, CA, NA, G655,
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SSN, True), lw('mid', 8, 2.5, SSN, False, 0), lw('mid', 4, 3.5, SS, False, 1),
             lw('rear', 4, 2.5, SS, False, 0), lw('rear', 4, 3.5, SS, False, 1)]),
 '52144': e('52144', 'SR665', '2U Rack', 2, EP, K['52144'], 8192, CA,
            ['500 W Platinum', '750 W Platinum', '1100 W Platinum', '1800 W Platinum', '750 W Titanium', '1100 W -48 V DC'], G665,
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('mid', 8, 2.5, SSN, False, 0), lw('mid', 4, 3.5, SS, False, 1),
             lw('rear', 8, 2.5, SSN, False, 0), lw('rear', 4, 3.5, SS, False, 1)]),
 '52145': e('52145', 'SR670', '2U Rack', 2, X2, K['52145'], 1536, ['Onboard SATA (Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['2000 W Platinum'], G670, [lw('front', 8, 2.5, SS)], [2]),
 '52146': e('52146', 'SR250', '1U Rack', 1, E21 + ['Intel Celeron'], K['52146'], 128, ['Onboard SATA (Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['300 W (fest)', '450 W (redundant)'], ['NVIDIA Quadro P620 2GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '52209': e('52209', 'ST250', 'Tower', 1, E21, K['52209'], 128, ['Onboard SATA (Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['250 W (fest)', '550 W (redundant)'], ['NVIDIA Quadro P2200 5GB', 'NVIDIA Quadro P620 2GB'],
            [lw('front', 16, 2.5, SS), lw('front', 8, 3.5, SS, True)]),
 '52210': e('52210', 'ST50', 'Tower', 1, E21 + ['Intel Celeron'], K['52210'], 64, ['Onboard SATA (Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['250 W (fest)', '400 W (fest)'], ['NVIDIA Quadro P620 2GB'], [lw('front', 3, 3.5, 'SATA')]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
