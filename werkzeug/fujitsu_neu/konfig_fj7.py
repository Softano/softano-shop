"""Konfigurator-Eintraege der 8 Fujitsu-M8/M7-Modelle (53110-53116, 53205), 20.12.2026.
Kerne: M8 aus den Datenblaettern, M7 aus den Konfiguratoren (die M7-Datenblaetter fuehren faelschlich Xeon 6).
Grafik, Laufwerke, Netzteile wie in claude/fujitsu-m8-m7-modelldaten.md."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/fujitsu_neu/fj7.json'))
def e(*a, **k):
    m = K3.e(*a, **k); m['hersteller'] = 'Fujitsu'; return m
P6 = ['Intel Xeon 6 (P-Core)']; X45 = ['Intel Xeon Scalable 4. Gen', 'Intel Xeon Scalable 5. Gen']; X4 = ['Intel Xeon Scalable 4. Gen']
K_M8 = [8, 12, 16, 24, 32, 36, 48, 64, 80, 86]; K_4770M8 = [8, 16, 24, 32, 48, 64, 86]
K_M7 = [8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64]; K_4770M7 = [8, 16, 18, 24, 28, 32, 40, 48, 60]
K_GX = [24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64]; K_TX = [8, 10, 12, 16, 20, 24, 28, 32]
C8 = ['Fujitsu PRAID Tri-Mode RAID (SAS/SATA/NVMe)', 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)', 'M.2-Adapter (PDUAL)']
C7 = ['Onboard SATA (Intel)'] + C8
NT8 = ['900 W Platinum', '900 W Titanium', '1600 W Platinum', '1600 W Titanium', '2200 W Platinum', '2400 W Titanium', '1300 W −48 V DC', '1600 W −48 V DC']
NT2540 = ['900 W Titanium', '1600 W Titanium', '2400 W Titanium', '1300 W −48 V DC', '1600 W −48 V DC']
NT7 = ['500 W Titanium', '900 W Titanium', '1600 W Titanium', '2400 W Titanium']
NT4770 = ['1600 W Titanium', '2400 W Titanium']
NEU = {
 '53110': e('53110', 'RX2530 M8', '1U Rack', 2, P6, K_M8, 8192, C8, NT8, ['NVIDIA L4 24GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '53111': e('53111', 'RX2540 M8', '2U Rack', 2, P6, K_M8, 8192, C8, NT2540,
            ['NVIDIA H200 NVL 141GB', 'NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB', 'NVIDIA A16 64GB', 'NVIDIA L4 24GB',
             'NVIDIA RTX PRO 4000 Blackwell 24GB'],
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('rear', 6, 2.5, SSN, False, 0)]),
 '53112': e('53112', 'RX4770 M8', '3U Rack', 4, ['Intel Xeon 6700P'], K_4770M8, 16384, C8, NT4770, [], [lw('front', 24, 2.5, SSN)], [2, 4]),
 '53113': e('53113', 'RX2530 M7', '1U Rack', 2, X45, K_M7, 8192, C7, NT7, ['NVIDIA L4 24GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True), lw('rear', 2, 2.5, SS, False, 0)]),
 '53114': e('53114', 'RX2540 M7', '2U Rack', 2, X45, K_M7, 8192, C7, NT7,
            ['NVIDIA L40S 48GB', 'NVIDIA A16 64GB', 'NVIDIA L4 24GB', 'NVIDIA RTX 6000 Ada 48GB', 'NVIDIA RTX 4000 Ada 20GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('rear', 4, 2.5, SS, False, 0)]),
 '53115': e('53115', 'RX4770 M7', '3U Rack', 4, X4, K_4770M7, 16384, C7, NT4770,
            ['NVIDIA H100 80GB', 'NVIDIA A16 64GB', 'NVIDIA L4 24GB', 'NVIDIA RTX A400 4GB'], [lw('front', 24, 2.5, SSN)], [2, 4]),
 '53116': e('53116', 'GX2560 M7', '4U Rack', 2, X45, K_GX, 2048,
            ['Onboard SATA (Intel)', 'Fujitsu PRAID RAID (SAS/SATA/NVMe)', 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)'], ['3000 W (4×, redundant)'],
            ['NVIDIA HGX H100 80GB (4× SXM5)'], [lw('front', 6, 2.5, SS), lw('front', 2, 2.5, 'NVMe', False, 0)], [2]),
 '53205': e('53205', 'TX2550 M7', 'Tower', 2, X45, K_TX, 4096, C7, NT7,
            ['NVIDIA L40S 48GB', 'NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB', 'NVIDIA A16 64GB', 'NVIDIA L4 24GB',
             'NVIDIA RTX PRO 4000 Blackwell 24GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 32, 2.5, SSN), lw('front', 8, 3.5, SS, True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
