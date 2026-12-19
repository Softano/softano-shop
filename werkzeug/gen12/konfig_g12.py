"""Konfigurator-Eintraege der 4 HPE-Gen12-Modelle (51128-51130, 51209).
Werte aus den HPE-QuickSpecs-PDFs (Stand Nov. 2026): Kernzahlen aus den Prozessortabellen,
Grafikkarten aus den Accelerator-Kits, Controller und Netzteile aus den Optionslisten."""
import json
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/gen12/gen12.json'))
STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192]
def lw(pos, n, zoll, typ, alt=False, mit=None):
    return {'alternativ': alt, 'anzahl': n, 'pos': pos, 'typen': typ.split('/'), 'zoll': zoll, 'zusammen_mit': mit}
SSN, SS = 'SAS/SATA/NVMe', 'SAS/SATA'
def eintrag(sku, modell, bauform, sockel, cpu, kerne, sp_max, ctrl, nt, gpu, lwk):
    return {'bauform': bauform, 'beschleuniger': gpu, 'controller': ctrl, 'cpu_familien': cpu, 'hersteller': 'HPE',
            'kerne': kerne, 'laufwerke': lwk, 'modell': modell, 'name': NAMEN[sku]['name'], 'netzteile': nt,
            'schaechte_vorn': {'anzahl': lwk[0]['anzahl'], 'toplader': False, 'zoll': lwk[0]['zoll']},
            'sockel': sockel, 'speicher_gb': [s for s in STUFEN if s <= sp_max], 'speicher_max_gb': sp_max}
X6 = ['Intel Xeon 6 (E-Core)', 'Intel Xeon 6 (P-Core)']
E = [64, 96, 112, 128, 144]; P = [8, 12, 16, 24, 32, 36, 48, 64, 86]
MR = ['HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE MR932i-p']
MRP = MR[:3] + ['HPE MR408i-p Gen11'] + MR[3:]
FLEX = ['800 W Platinum', '1000 W Titanium', '1600 W Platinum', '1600 W −48 V DC', '1800 W – 2200 W Titanium']
NEU = {
 '51128': eintrag('51128', 'DL320 Gen12', '1U Rack', 1, X6, sorted(set(E + P + [80])), 4096, ['Intel VROC'] + MR,
          ['1000 W Titanium (M-CRPS)', '1500 W Titanium (M-CRPS)', '2400 W Titanium (M-CRPS)'],
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB'],
          [lw('front', 10, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '51129': eintrag('51129', 'DL360 Gen12', '1U Rack', 2, X6, sorted(set(E + P)), 8192, ['Intel VROC'] + MRP, FLEX,
          ['NVIDIA L4 24GB'],
          [lw('front', 10, 2.5, SSN), lw('front', 4, 3.5, SSN, True)]),
 '51130': eintrag('51130', 'DL380 Gen12', '2U Rack', 2, X6, sorted(set(E + P)), 8192, MRP, FLEX,
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA RTX A1000 8GB', 'NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB',
           'NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB', 'NVIDIA RTX PRO 6000D 84GB', 'NVIDIA H200 NVL 141GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('front', 8, 3.5, SS, True),
           lw('mid', 4, 3.5, SS, False, 1), lw('rear', 6, 2.5, SSN, False, 0), lw('rear', 4, 3.5, SS, False, 1)]),
 '51209': eintrag('51209', 'ML350 Gen12', 'Tower', 2, ['Intel Xeon 6700P/6500P (P-Core)'], P, 8192, MRP, FLEX,
          ['NVIDIA L4 24GB', 'NVIDIA L40 48GB', 'NVIDIA L40S 48GB', 'NVIDIA RTX A1000 8GB', 'NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print('geschrieben', len(d['modelle']))
