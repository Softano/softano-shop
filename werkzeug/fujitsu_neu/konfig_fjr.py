"""Konfigurator-Eintraege Fujitsu Gruppe 7 (9 Modelle), 20.12.2026. Werte aus claude/fujitsu-rest-modelldaten.md.
Kerne aus den Prozessorlisten der Konfiguratoren; TX2560 M2 aus dem Datenblatt."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/fujitsu_neu/fjr.json'))
def e(*a, **k):
    m = K3.e(*a, **k); m['hersteller'] = 'Fujitsu'; return m
TRI = 'Fujitsu PRAID Tri-Mode RAID (SAS/SATA/NVMe)'; RAID = 'Fujitsu PRAID RAID 12 Gbit/s SAS/SATA'; HBA = 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)'
M2 = 'M.2-Adapter (PDUAL)'; ON = 'Onboard SATA (Intel)'
NEU = {
 '53121': e('53121', 'RX2450 M2', '2U Rack', 2, ['AMD EPYC 9004', 'AMD EPYC 9005'], [8, 16, 24, 32, 48, 64, 84, 96, 128, 160], 6144,
            ['Onboard SATA (AMD)', TRI, HBA, M2], ['900 W Platinum', '900 W Titanium', '1600 W Platinum', '1600 W Titanium', '2200 W Platinum', '2400 W Titanium'],
            ['NVIDIA H100 80GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB', 'NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA RTX A400 4GB', 'NVIDIA T400 4GB'],
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('rear', 4, 2.5, SSN, False, 0)]),
 '53122': e('53122', 'RX2450 M1', '2U Rack', 2, ['AMD EPYC 7002', 'AMD EPYC 7003'], [8, 16, 24, 28, 32, 48, 64], 4096,
            ['Onboard SATA (AMD)', TRI, HBA, M2], ['1600 W Platinum', '1600 W Titanium'],
            ['NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA A40 48GB', 'NVIDIA RTX A6000 48GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB', 'NVIDIA A10 24GB',
             'NVIDIA RTX A4500 20GB', 'NVIDIA RTX A4000 16GB', 'NVIDIA A2 16GB'],
            [lw('front', 16, 2.5, 'SATA'), lw('front', 4, 2.5, SS, False, 0), lw('front', 4, 2.5, 'NVMe', False, 0)], [2]),
 '53123': e('53123', 'GX2570 M6', '4U Rack', 2, ['Intel Xeon Scalable 3. Gen'], [16, 24, 28, 32, 36], 2048, [ON, TRI], ['3000 W (4×, redundant)'],
            ['NVIDIA HGX A100 80GB (8× SXM4)'], [lw('front', 6, 2.5, SSN), lw('rear', 4, 2.5, 'NVMe', False, 0)], [2]),
 '53124': e('53124', 'RX2520 M5', '2U Rack', 2, ['Intel Xeon Scalable 2. Gen'], [4, 6, 8, 10, 12, 16, 18, 20], 768, [ON, RAID, HBA, M2],
            ['450 W Platinum (fest)', '800 W Platinum', '800 W Titanium'], ['NVIDIA Quadro P400 2GB'],
            [lw('front', 24, 2.5, SS), lw('front', 12, 3.5, SS, True)]),
 '53125': e('53125', 'RX2520 M4', '2U Rack', 2, ['Intel Xeon Scalable 1. Gen'], [4, 6, 8, 10, 12, 14], 384, [ON, RAID, HBA, M2],
            ['450 W Platinum (fest)', '800 W Platinum', '800 W Titanium'], ['NVIDIA Quadro P400 2GB'],
            [lw('front', 24, 2.5, SS), lw('front', 12, 3.5, SS, True)]),
 '53208': e('53208', 'TX1320 M5', 'Tower', 1, ['Intel Xeon E-2300', 'Intel Pentium'], [2, 4, 6, 8], 128, [ON, RAID, HBA, M2],
            ['250 W Gold (fest)', '500 W Platinum', '500 W Titanium'], ['NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T400 4GB'],
            [lw('front', 8, 2.5, SS), lw('front', 2, 3.5, 'SATA', True)]),
 '53209': e('53209', 'TX1320 M4', 'Tower', 1, ['Intel Xeon E-2100', 'Intel Xeon E-2200', 'Intel Core i3', 'Intel Pentium'], [2, 4, 6, 8], 128,
            [ON, RAID, HBA], ['250 W Gold (fest)', '450 W Platinum'], ['NVIDIA Quadro P400 2GB'],
            [lw('front', 8, 2.5, SS), lw('front', 2, 3.5, 'SATA', True)]),
 '53210': e('53210', 'TX1310 M5', 'Tower', 1, ['Intel Xeon E-2300', 'Intel Pentium'], [2, 4, 6], 128, [ON, RAID, HBA],
            ['250 W Gold (fest)', '450 W Platinum (fest)'], ['NVIDIA RTX A400 4GB', 'NVIDIA T400 4GB'], [lw('front', 4, 3.5, 'SATA')]),
 '53211': e('53211', 'TX2560 M2', 'Tower', 2, ['Intel Xeon E5-2600 v4'], [4, 6, 8, 10, 12, 14, 16, 18, 20, 22], 1536, [RAID, HBA],
            ['450 W Platinum', '800 W Platinum', '800 W Titanium', '1200 W Platinum'], [],
            [lw('front', 32, 2.5, SS), lw('front', 12, 3.5, SS, True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
