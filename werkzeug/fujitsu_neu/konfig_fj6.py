"""Konfigurator-Eintraege der 6 Fujitsu-M6-Modelle (53117-53120, 53206, 53207), 20.12.2026.
Werte aus claude/fujitsu-m6-modelldaten.md (Fsas-Datenblaetter und System-Konfiguratoren).
Kerne: Einstieg Pentium 2 bis Xeon 6377P 12; Xeon Scalable 3. Gen (Ice Lake) 8-40; RX4770 M6 (Cooper Lake H/HL) 8-28."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS
import konfig_lv3 as K3
from konfig_lv3 import PFAD
K3.NAMEN = json.load(open('/home/claude/hw/fujitsu_neu/fj6.json'))
def e(*a, **k):
    m = K3.e(*a, **k); m['hersteller'] = 'Fujitsu'; return m
KL = ['Intel Xeon 6300', 'Intel Xeon E-2400', 'Intel Pentium G7400']; X3 = ['Intel Xeon Scalable 3. Gen']
K_KL = [2, 4, 6, 8, 12]; K_X3 = [8, 12, 16, 18, 20, 24, 26, 28, 32, 36, 38, 40]; K_4770 = [8, 16, 18, 20, 24, 28]
CK = ['Onboard SATA (Intel)', 'Fujitsu PRAID RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)', 'M.2-Adapter (PDUAL)']
C6 = ['Onboard SATA (Intel)', 'Fujitsu PRAID Tri-Mode RAID (SAS/SATA/NVMe)', 'HBA 12 Gbit/s SAS/SATA (Fujitsu PSAS)', 'M.2-Adapter (PDUAL)']
NT2530 = ['500 W Platinum', '500 W Titanium', '900 W Platinum', '900 W Titanium', '1600 W Platinum', '1600 W Titanium', '1300 W −48 V DC']
NT2540 = ['500 W Platinum', '500 W Titanium', '900 W Platinum', '900 W Titanium', '1600 W Platinum', '1600 W Titanium', '2200 W Platinum', '2400 W Titanium']
NEU = {
 '53117': e('53117', 'RX1330 M6', '1U Rack', 1, KL, K_KL, 128, CK, ['400 W Platinum (fest)', '500 W Titanium', '900 W Titanium'],
            ['NVIDIA L4 24GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 10, 2.5, SS), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '53118': e('53118', 'RX2530 M6', '1U Rack', 2, X3, K_X3, 4096, C6, NT2530, ['NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T400 4GB'],
            [lw('front', 10, 2.5, SS), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True), lw('rear', 2, 2.5, SS, False, 0)]),
 '53119': e('53119', 'RX2540 M6', '2U Rack', 2, X3, K_X3, 8192, C6, NT2540,
            ['NVIDIA A100 80GB', 'NVIDIA A40 48GB', 'NVIDIA RTX A6000 48GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB', 'NVIDIA RTX A4500 20GB',
             'NVIDIA L4 24GB', 'NVIDIA A2 16GB', 'NVIDIA T400 4GB'],
            [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('rear', 4, 2.5, SSN, False, 0)]),
 '53120': e('53120', 'RX4770 M6', '3U Rack', 4, X3, K_4770, 12288, C6, ['1600 W Platinum', '2200 W Platinum', '2400 W Titanium'],
            ['NVIDIA A100 80GB', 'NVIDIA A100 40GB', 'NVIDIA A40 48GB', 'NVIDIA RTX A6000 48GB', 'NVIDIA A30 24GB', 'NVIDIA A16 64GB',
             'NVIDIA A10 24GB', 'NVIDIA RTX A4500 20GB', 'NVIDIA A2 16GB', 'NVIDIA T400 4GB'],
            [lw('front', 24, 2.5, SSN)], [2, 4]),
 '53206': e('53206', 'TX1330 M6', 'Tower', 1, KL, K_KL, 128, CK, ['450 W Platinum (fest)', '500 W Titanium', '900 W Titanium'],
            ['NVIDIA L4 24GB', 'NVIDIA RTX PRO 4000 Blackwell 24GB', 'NVIDIA RTX A1000 8GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 24, 2.5, SS), lw('front', 12, 3.5, SS, True)]),
 '53207': e('53207', 'TX1320 M6', 'Tower', 1, KL, K_KL, 128, CK, ['280 W Platinum (fest)', '500 W Titanium'],
            ['NVIDIA L4 24GB', 'NVIDIA RTX A1000 8GB', 'NVIDIA RTX A400 4GB'],
            [lw('front', 8, 2.5, SS), lw('front', 2, 3.5, 'SATA', True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
