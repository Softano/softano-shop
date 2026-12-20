"""Konfigurator-Eintraege der 16 Lenovo-V3-Modelle (52118-52129, 52202-52205), 20.12.2026.
Kerne aus den Prozessortabellen (kerne_v3.json), Grafik, Laufwerke und Netzteile aus Lenovo Press
(claude/lenovo-v3-modelldaten.md)."""
import json, sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/lenovo_neu')
from konfig_lv4 import lw, SSN, SS, STUFEN
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/lenovo_neu/lv3.json'))
K = {int(k): v for k, v in json.load(open('/home/claude/hw/lenovo_neu/kerne_v3.json')).items()}
def e(sku, modell, bauform, sockel, cpu, kerne, sp_max, ctrl, nt, gpu, lwk, wahl=None):
    m = {'bauform': bauform, 'beschleuniger': gpu, 'controller': ctrl, 'cpu_familien': cpu, 'hersteller': 'Lenovo',
         'kerne': kerne, 'laufwerke': lwk, 'modell': modell, 'name': NAMEN[sku]['name'], 'netzteile': nt,
         'schaechte_vorn': {'anzahl': lwk[0]['anzahl'], 'toplader': False, 'zoll': lwk[0]['zoll']},
         'sockel': sockel, 'speicher_gb': [s for s in STUFEN if s <= sp_max] + ([32768] if sp_max == 32768 else []),
         'speicher_max_gb': sp_max}
    if wahl: m['prozessoren_wahl'] = wahl
    return m
X45 = ['Intel Xeon Scalable 4. Gen', 'Intel Xeon Scalable 5. Gen']; X4 = ['Intel Xeon Scalable 4. Gen']; X5 = ['Intel Xeon Scalable 5. Gen']
EP = ['AMD EPYC 9004', 'AMD EPYC 9005']; KL = ['Intel Xeon 6300', 'Intel Xeon E-2400', 'Intel Pentium G7400']
IC = ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA', 'Onboard SATA/NVMe (Intel VROC)', 'NVMe-Retimer']
AC = ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA', 'Onboard SATA/NVMe']
KC = ['Onboard SATA (Intel VROC)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA']
N1 = ['750 W', '1100 W', '1800 W', '1100 W -48 V DC']; N2 = ['750 W', '1100 W', '1800 W', '2400 W', '2600 W', '1100 W -48 V DC']
G655 = ['NVIDIA L4 24GB', 'NVIDIA L40 48GB', 'NVIDIA L40S 48GB', 'NVIDIA A2 16GB', 'NVIDIA A16 64GB', 'NVIDIA A30 24GB', 'NVIDIA A40 48GB',
        'NVIDIA A100 80GB', 'NVIDIA H100 80GB', 'NVIDIA H100 NVL 94GB', 'NVIDIA RTX A2000 12GB', 'NVIDIA RTX A4500 20GB',
        'NVIDIA RTX A6000 48GB', 'NVIDIA RTX 4500 Ada 24GB', 'NVIDIA RTX 6000 Ada 48GB']
GX4 = ['NVIDIA L4 24GB', 'NVIDIA L40 48GB', 'NVIDIA A2 16GB', 'NVIDIA A100 80GB', 'NVIDIA H100 80GB', 'NVIDIA RTX A4500 20GB', 'NVIDIA RTX A6000 48GB']
GKL = ['NVIDIA RTX A400 4GB', 'NVIDIA RTX A1000 8GB', 'NVIDIA T400 4GB', 'NVIDIA T1000 8GB']
V655 = [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('mid', 8, 2.5, SSN, False, 0), lw('mid', 4, 3.5, SS, False, 1),
        lw('rear', 8, 2.5, SSN, False, 0), lw('rear', 4, 3.5, SS, False, 1)]
NEU = {
 '52118': e('52118', 'SR630 V3', '1U Rack', 2, X45, K[1600], 8192, IC, N1, ['NVIDIA A2 16GB', 'NVIDIA L4 24GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SSN, True), lw('rear', 2, 2.5, SSN, False, 0)]),
 '52119': e('52119', 'SR635 V3', '1U Rack', 1, EP, K[1609], 3072, AC, N1, ['NVIDIA A2 16GB', 'NVIDIA L4 24GB'],
            [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('front', 4, 2.5, SSN, True), lw('rear', 2, 2.5, SSN, False, 0)]),
 '52120': e('52120', 'SR655 V3', '2U Rack', 1, EP, K[1610], 3072, AC, N2, G655, V655),
 '52121': e('52121', 'SR665 V3', '2U Rack', 2, EP, K[1608], 6144, AC, N2, G655 + ['NVIDIA RTX PRO 4500 Blackwell Server Edition'], V655),
 '52122': e('52122', 'SR675 V3', '3U Rack', 2, EP, K[1611], 3072, ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['1800 W', '2400 W', '2600 W'],
            ['NVIDIA HGX H200 141GB (4× SXM5)', 'NVIDIA H200 NVL 141GB', 'NVIDIA H100 NVL 94GB', 'NVIDIA H100 80GB', 'NVIDIA L40S 48GB',
             'NVIDIA L40 48GB', 'NVIDIA L4 24GB', 'NVIDIA A100 80GB', 'NVIDIA A40 48GB', 'NVIDIA A30 24GB',
             'NVIDIA RTX PRO 6000 Blackwell Server Edition'],
            [lw('front', 8, 2.5, SSN), lw('front', 4, 2.5, 'NVMe', True)]),
 '52123': e('52123', 'SR850 V3', '2U Rack', 4, X4, K[1605], 16384, IC[:3], ['1100 W', '1800 W', '2400 W', '2600 W'], GX4,
            [lw('front', 24, 2.5, SSN)], [2, 4]),
 '52124': e('52124', 'SR860 V3', '4U Rack', 4, X4, K[1606], 16384, IC[:3], ['1100 W', '1800 W', '2400 W', '2600 W'], GX4,
            [lw('front', 48, 2.5, SS), lw('front', 24, 2.5, SSN, True)], [2, 4]),
 '52125': e('52125', 'SR950 V3', '8U Rack', 8, X4, K[1729], 32768, IC[:3], ['1800 W Titanium'], [], [lw('front', 16, 2.5, SS)], [8]),
 '52126': e('52126', 'SR250 V3', '1U Rack', 1, KL, K[1802], 128, KC, ['300 W (fest)', '800 W (redundant)'], GKL,
            [lw('front', 10, 2.5, SS), lw('front', 8, 2.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '52127': e('52127', 'SR680a V3', '8U Rack', 2, X5, K[1909], 4096, ['Onboard NVMe'], ['2600 W', '3200 W (B200)'],
            ['NVIDIA HGX H100 (8 GPUs)', 'NVIDIA HGX H200 (8 GPUs)', 'NVIDIA HGX B200 (8 GPUs)'], [lw('front', 16, 2.5, 'NVMe')]),
 '52128': e('52128', 'SR685a V3', '8U Rack', 2, EP, K[1910], 3072, ['Onboard NVMe'], ['2600 W'],
            ['AMD Instinct MI300X (8 GPUs)', 'NVIDIA HGX H100 (8 GPUs)', 'NVIDIA HGX H200 (8 GPUs)'], [lw('front', 16, 2.5, 'NVMe')]),
 '52129': e('52129', 'SR780a V3', '5U Rack', 2, X5, K[1980], 4096, ['Onboard NVMe'], ['2600 W'],
            ['NVIDIA HGX H100 (8 GPUs)', 'NVIDIA HGX H200 (8 GPUs)', 'NVIDIA HGX B200 (8 GPUs)'],
            [lw('front', 8, 2.5, 'NVMe'), lw('rear', 4, 2.5, 'NVMe', False, 0)]),
 '52202': e('52202', 'ST650 V3', 'Tower', 2, X45, K[1604], 4096, IC, ['750 W', '1100 W', '1800 W', '2600 W'],
            ['NVIDIA A2 16GB', 'NVIDIA L4 24GB', 'NVIDIA RTX A2000 12GB', 'NVIDIA RTX A4500 20GB', 'NVIDIA RTX A6000 48GB'],
            [lw('front', 32, 2.5, SS), lw('front', 24, 2.5, SSN, True), lw('front', 16, 3.5, SSN, True)]),
 '52203': e('52203', 'ST250 V3', 'Tower', 1, KL, K[1803], 128, KC, ['300 W (fest)', '500 W (fest)', '800 W (redundant)'], GKL,
            [lw('front', 16, 2.5, SS), lw('front', 8, 3.5, SS, True)]),
 '52204': e('52204', 'ST50 V3', 'Tower', 1, KL, K[1907], 128, ['Onboard SATA (Intel VROC)', 'RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA'],
            ['300 W (fest)', '500 W (fest)'], [], [lw('front', 3, 3.5, 'SATA'), lw('front', 1, 2.5, 'SATA SSD', False, 0)]),
 '52205': e('52205', 'ST45 V3', 'Tower', 1, ['AMD EPYC 4005'], K[1994], 64, ['Onboard SATA (Software-RAID)', 'RAID 5350-8i', 'HBA 4350-8i'],
            ['300 W (fest)', '500 W (fest)'], [], [lw('front', 3, 3.5, 'SATA'), lw('front', 1, 2.5, 'SATA SSD', False, 0)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
