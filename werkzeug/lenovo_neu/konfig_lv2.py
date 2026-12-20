"""Konfigurator-Eintraege der 9 Lenovo-V2-Modelle (52130-52135, 52206-52208), 20.12.2026.
Kerne aus den Prozessortabellen (kerne_v2.json), Grafik, Laufwerke und Netzteile aus Lenovo Press
(claude/lenovo-v2-modelldaten.md). Alle Refurbished."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/lenovo_neu/lv2.json'))
K = {int(k): v for k, v in json.load(open('/home/claude/hw/lenovo_neu/kerne_v2.json')).items()}
e = K3.e
X3 = ['Intel Xeon Scalable 3. Gen']; KL = ['Intel Xeon E-2300', 'Intel Pentium G']
IC = ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA', 'Onboard SATA/NVMe (Intel VROC)', 'NVMe-Retimer']
KC = ['Onboard SATA (Intel RSTe)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA']
N1 = ['500 W', '750 W', '1100 W', '1800 W', '1100 W -48 V DC']
G650 = ['NVIDIA H100 80GB', 'NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA L40 48GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB',
        'NVIDIA A10 24GB', 'NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T4 16GB', 'NVIDIA Tesla V100S 32GB', 'NVIDIA RTX A6000 48GB',
        'NVIDIA Quadro RTX 6000 24GB', 'NVIDIA Quadro P620 2GB']
GKL = ['NVIDIA T400 4GB', 'NVIDIA T1000 8GB']
NEU = {
 '52130': e('52130', 'SR630 V2', '1U Rack', 2, X3, K[1391], 8192, IC, N1,
            ['NVIDIA A2 16GB', 'NVIDIA L4 24GB', 'NVIDIA T4 16GB', 'NVIDIA Quadro P2200 5GB', 'NVIDIA Quadro P620 2GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SSN, True), lw('rear', 2, 2.5, SSN, False, 0)]),
 '52131': e('52131', 'SR650 V2', '2U Rack', 2, X3, K[1392], 8192, IC, N1, G650,
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('mid', 8, 2.5, SSN, False, 0), lw('mid', 4, 3.5, SS, False, 1),
             lw('rear', 8, 2.5, SSN, False, 0), lw('rear', 4, 3.5, SS, False, 1)]),
 '52132': e('52132', 'SR670 V2', '3U Rack', 2, X3, K[1393], 4096, IC[:3], ['1800 W', '2400 W'],
            ['NVIDIA HGX A100 40GB/80GB (4× SXM4)', 'NVIDIA H100 80GB', 'NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA L40S 48GB',
             'NVIDIA L40 48GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB', 'NVIDIA A10 24GB', 'NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T4 16GB'],
            [lw('front', 8, 2.5, SSN), lw('front', 4, 3.5, 'SATA', True)], [2]),
 '52133': e('52133', 'SR850 V2', '2U Rack', 4, X3, K[1301], 12288, IC[:3], ['750 W', '1100 W', '1800 W', '2400 W'],
            ['NVIDIA A2 16GB', 'NVIDIA T4 16GB'], [lw('front', 24, 2.5, SSN)], [2, 4]),
 '52134': e('52134', 'SR860 V2', '4U Rack', 4, X3, K[1302], 12288, IC[:3], ['750 W', '1100 W', '1800 W'],
            ['NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA A30 24GB', 'NVIDIA A2 16GB', 'NVIDIA T4 16GB', 'NVIDIA Tesla V100S 32GB'],
            [lw('front', 48, 2.5, SS), lw('front', 24, 2.5, SSN, True)], [2, 4]),
 '52135': e('52135', 'SR250 V2', '1U Rack', 1, KL, K[1549], 128, KC, ['300 W (fest)', '450 W (redundant)'], GKL,
            [lw('front', 10, 2.5, SS), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '52206': e('52206', 'ST650 V2', 'Tower', 2, X3, K[1390], 4096, IC, ['750 W', '1100 W', '1800 W', '2400 W'],
            ['NVIDIA A2 16GB', 'NVIDIA L4 24GB', 'NVIDIA T4 16GB', 'NVIDIA RTX A2000 12GB', 'NVIDIA RTX A6000 48GB',
             'NVIDIA Quadro RTX 4000 8GB', 'NVIDIA Quadro P620 2GB'],
            [lw('front', 32, 2.5, SS), lw('front', 16, 2.5, SSN, True), lw('front', 16, 3.5, SS, True)]),
 '52207': e('52207', 'ST250 V2', 'Tower', 1, KL, K[1548], 128, KC, ['250 W (fest)', '300 W (fest)', '550 W (redundant)'], GKL,
            [lw('front', 16, 2.5, SS), lw('front', 8, 3.5, SS, True)]),
 '52208': e('52208', 'ST50 V2', 'Tower', 1, KL, K[1547], 128, ['Onboard SATA (Intel RSTe)', 'RAID 5350-8i', 'HBA 4350-8i'],
            ['300 W (fest)', '500 W (fest)'], ['NVIDIA T1000 8GB'], [lw('front', 2, 3.5, 'SATA'), lw('front', 1, 2.5, 'SATA SSD', False, 0)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
