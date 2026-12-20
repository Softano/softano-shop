"""Konfigurator-Eintraege der 8 Lenovo-V4/V5-Modelle (52110-52117), 20.12.2026.
Kerne aus den Prozessortabellen der Lenovo-Press-Product-Guides, Grafik aus 'GPU adapters',
Laufwerke/Netzteile aus 'Standard specifications' (claude/lenovo-v4-modelldaten.md)."""
import json
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/lenovo_neu/lv4.json'))
STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384]
def lw(pos, n, zoll, typ, alt=False, mit=None):
    return {'alternativ': alt, 'anzahl': n, 'pos': pos, 'typen': typ.split('/'), 'zoll': zoll, 'zusammen_mit': mit}
SSN, SS = 'SAS/SATA/NVMe', 'SAS/SATA'
def eintrag(sku, modell, bauform, sockel, cpu, kerne, sp_max, ctrl, nt, gpu, lwk):
    return {'bauform': bauform, 'beschleuniger': gpu, 'controller': ctrl, 'cpu_familien': cpu, 'hersteller': 'Lenovo',
            'kerne': kerne, 'laufwerke': lwk, 'modell': modell, 'name': NAMEN[sku]['name'], 'netzteile': nt,
            'schaechte_vorn': {'anzahl': lwk[0]['anzahl'], 'toplader': False, 'zoll': lwk[0]['zoll']},
            'sockel': sockel, 'speicher_gb': [s for s in STUFEN if s <= sp_max], 'speicher_max_gb': sp_max}
P6 = ['Intel Xeon 6700P/6500P (P-Core)']; P67 = ['Intel Xeon 6700P (P-Core)']
KP = [8, 12, 16, 24, 32, 36, 48, 64, 80, 86]; K4 = [8, 16, 24, 32, 48, 64, 86]
V4C = ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA', 'Onboard NVMe (Intel VROC)', 'Tri-Mode RAID (NVMe)']
NT2 = ['800 W', '1300 W', '2000 W', '2700 W', '3200 W']; NT4 = ['1300 W', '2000 W', '2700 W', '3200 W']
NEU = {
 '52110': eintrag('52110', 'SR630 V4', '1U Rack', 2, ['Intel Xeon 6 (P-Core)', 'Intel Xeon 6 (E-Core)'],
          [8, 12, 16, 24, 32, 36, 48, 64, 80, 86, 96, 112, 128, 144], 8192, V4C, ['800 W', '1300 W', '2000 W'],
          ['NVIDIA L4 24GB'],
          [lw('front', 10, 2.5, SSN), lw('front', 8, 2.5, SS, True), lw('rear', 2, 2.5, SSN, False, 0)]),
 '52111': eintrag('52111', 'SR650 V4', '2U Rack', 2, P6, KP, 8192, V4C, NT2,
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA H100 NVL 94GB', 'NVIDIA RTX 4000 Ada 20GB', 'NVIDIA RTX 4500 Ada 24GB',
           'NVIDIA RTX 6000 Ada 48GB', 'NVIDIA RTX PRO 6000 Blackwell Max-Q'],
          [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('mid', 8, 2.5, SSN, False, 0),
           lw('rear', 8, 2.5, SSN, False, 0), lw('rear', 4, 3.5, SS, False, 1)]),
 '52112': eintrag('52112', 'SR650a V4', '2U Rack', 2, P6, KP, 8192, V4C, NT2,
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA H100 NVL 94GB', 'NVIDIA H200 NVL 141GB',
           'NVIDIA RTX PRO 4500 Blackwell Server Edition', 'NVIDIA RTX PRO 6000 Blackwell Server Edition'],
          [lw('front', 8, 2.5, SSN)]),
 '52113': eintrag('52113', 'SR850 V4', '2U Rack', 4, P67, K4, 16384, V4C, NT4, ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 16, 2.5, SSN, True), lw('front', 8, 2.5, SSN, True)]),
 '52114': eintrag('52114', 'SR860 V4', '4U Rack', 4, P67, K4, 16384, V4C, NT4, ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB'],
          [lw('front', 48, 2.5, SS), lw('front', 24, 2.5, SSN, True)]),
 '52115': eintrag('52115', 'SR450 V4', '2U Rack', 1, P6, [8, 12, 16, 24, 32], 512,
          ['RAID 12 Gbit/s SAS/SATA', 'HBA 12 Gbit/s SAS/SATA', 'Onboard NVMe (Intel VROC)'], ['800 W Titanium', '1300 W Titanium'], [],
          [lw('front', 8, 2.5, SS), lw('front', 8, 2.5, 'NVMe', True), lw('front', 8, 3.5, SS, True)]),
 '52116': eintrag('52116', 'SR755 V5', '2U Rack', 1, ['AMD EPYC 9006'], [64, 96, 128, 168, 192, 256], 4096,
          ['Onboard NVMe (PCIe 6.0)', 'NVMe RAID'], ['1300 W', '2000 W', '3200 W'],
          ['AMD Instinct MI350P 144GB', 'NVIDIA RTX PRO 4500 Blackwell Server Edition', 'NVIDIA RTX PRO 6000 Blackwell Server Edition'],
          [lw('front', 16, None, 'E3.S NVMe')]),
 '52117': eintrag('52117', 'SR680a V4', '8U Rack', 2, P67, [48, 64, 86], 4096, ['Onboard NVMe'],
          ['3200 W (N+1)', '3800 W HVAC (N+N)'], ['NVIDIA HGX B300 NVL8 (8 GPUs)'], [lw('front', 8, 2.5, 'NVMe')]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
