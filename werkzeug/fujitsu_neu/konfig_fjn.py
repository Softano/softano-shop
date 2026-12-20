"""Konfigurator-Eintraege der vier neuen Fujitsu-Modelle (53126-53129), 20.12.2026. Werte aus claude/fujitsu-neue-vier-modelldaten.md.
GX2580 M8s: E1.S-Schaechte wie beim SR755 V5 (zoll None, Typ 'E1.S NVMe')."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/fujitsu_neu/fjn.json'))
def e(*a, **k):
    m = K3.e(*a, **k); m['hersteller'] = 'Fujitsu'; return m
TRI = 'Fujitsu PRAID Tri-Mode RAID (SAS/SATA/NVMe)'; HBA = 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)'; M2 = 'M.2-Adapter (PDUAL)'
NVD = 'NVMe direkt (PCIe 5.0)'
E1S = {'alternativ': False, 'anzahl': 8, 'pos': 'front', 'typen': ['E1.S NVMe'], 'zoll': None, 'zusammen_mit': None}
NEU = {
 '53126': e('53126', 'RX1440 M2', '1U Rack', 1, ['AMD EPYC 9004', 'AMD EPYC 9005'], [8, 16, 24, 32, 48, 64, 84, 96, 128, 144, 160], 6144,
            ['Onboard SATA (AMD)', TRI, HBA, M2], ['900 W Platinum', '900 W Titanium', '1600 W Platinum', '1600 W Titanium', '2200 W Platinum', '2400 W Titanium'],
            ['NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA RTX A400 4GB', 'NVIDIA T400 4GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True), lw('rear', 2, 2.5, SS, False, 0)]),
 '53127': e('53127', 'RX8770 M7', '6U Rack', 8, ['Intel Xeon Scalable 4. Gen'], [16, 28, 32, 40, 48, 60], 32768,
            ['Onboard SATA (Intel)', TRI, HBA, M2], ['2600 W Titanium'], [], [lw('front', 24, 2.5, SSN)], [4, 8]),
 '53128': e('53128', 'GX2550 M8s', '4U Rack', 2, ['Intel Xeon 6 (P-Core)'], [72, 96, 120, 128], 6144, [NVD], ['3200 W Titanium (4×, 3+1)'],
            ['NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB', 'NVIDIA H200 NVL 141GB'], [lw('front', 8, 2.5, 'NVMe')], [2]),
 '53129': e('53129', 'GX2580 M8s', '8U Rack', 2, ['Intel Xeon 6 (P-Core)'], [48, 64, 86], 8192, [NVD], ['6600 W Titanium (6×, 3+3)'],
            ['NVIDIA HGX B300 (8×)'], [E1S], [2]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
