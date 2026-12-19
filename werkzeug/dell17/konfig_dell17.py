"""Konfigurator-Eintraege der 3 Dell-17G-Modelle (50148 R470, 50149 R670, 50150 R7725).
Kernzahlen aus den Prozessortabellen der Dell Technical Guides (R470 Tab. 18/19,
R670 Tab. 16/17, R7725 Tab. 15), Grafikkarten aus den Technical Guides (R470/R670:
L4 in den Thermik-/Akustiktabellen; R7725: Tabelle 20 'Supported GPU Cards')."""
import json, sys
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/dell17/dell17.json'))
def lw(pos, n, zoll, typ, alt=False, mit=None):
    return {'alternativ': alt, 'anzahl': n, 'pos': pos, 'typen': typ.split('/'), 'zoll': zoll, 'zusammen_mit': mit}
STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192]
def stufen(mx): return [x for x in STUFEN if x < mx] + [mx]
def eintrag(sku, modell, bauform, sockel, cpu, kerne, mx, ctrl, nt, gpu, lwk):
    return {'bauform': bauform, 'beschleuniger': gpu, 'controller': ctrl, 'cpu_familien': cpu, 'hersteller': 'Dell',
            'kerne': kerne, 'laufwerke': lwk, 'modell': modell, 'name': NAMEN[sku]['name'], 'netzteile': nt,
            'schaechte_vorn': {'anzahl': lwk[0]['anzahl'], 'toplader': False, 'zoll': lwk[0]['zoll']},
            'sockel': sockel, 'speicher_gb': stufen(mx), 'speicher_max_gb': mx}
NEU = {
 '50148': eintrag('50148', 'R470', '1U Rack', 1, ['Intel Xeon 6'], [8, 12, 16, 24, 32, 48, 64, 80, 86, 96, 112, 128, 144], 4096,
          ['PERC H365i', 'PERC H965i', 'HBA465e', 'PERC H965e'],
          ['800 W Platinum', '800 W Titanium', '1100 W Platinum', '1100 W Titanium', '1500 W Titanium', '1500 W Titanium (277 V)', '1400 W −48 V DC'],
          ['NVIDIA L4 24GB'],
          [lw('front', 10, 2.5, 'SATA/NVMe'), lw('front', 8, 2.5, 'SATA/NVMe', True), lw('front', 4, 3.5, 'SATA', True)]),
 '50149': eintrag('50149', 'R670', '1U Rack', 2, ['Intel Xeon 6'], [8, 12, 16, 24, 32, 36, 48, 64, 86, 96, 112, 128, 144], 8192,
          ['PERC H365i', 'PERC H965i', 'PERC H975i'],
          ['800 W Platinum', '800 W Titanium', '1100 W Platinum', '1100 W Titanium', '1500 W Titanium', '1500 W Titanium (277 V)', '1800 W Titanium', '1400 W −48–60 V DC'],
          ['NVIDIA L4 24GB'],
          [lw('front', 10, 2.5, 'SATA'), lw('front', 8, 2.5, 'SATA/NVMe', True)]),
 '50150': eintrag('50150', 'R7725', '2U Rack', 2, ['AMD EPYC 9005'], [8, 16, 24, 32, 48, 64, 96, 128, 144, 160, 192], 6144,
          ['PERC H365i', 'PERC H965i', 'PERC H975i', 'HBA465e'],
          ['800 W Platinum', '1100 W Platinum', '800 W Titanium', '1100 W Titanium', '1500 W Titanium', '1500 W Titanium (277 V)', '1800 W Titanium',
           '2400 W Titanium', '3200 W Titanium', '3200 W Titanium (277 V)', '1400 W −48 V DC'],
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA A16 64GB', 'NVIDIA H100 NVL 94GB', 'NVIDIA H200 NVL 141GB',
           'NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB', 'AMD Instinct MI350P 144GB'],
          [lw('front', 24, 2.5, 'SAS/SATA'), lw('front', 16, 2.5, 'SAS/SATA', True), lw('front', 8, 2.5, 'NVMe', False, 1),
           lw('front', 12, 3.5, 'SAS/SATA', True), lw('front', 8, 2.5, 'SAS/SATA/NVMe', True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
