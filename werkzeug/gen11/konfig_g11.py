"""Konfigurator-Eintraege der 9 HPE-Gen11-Modelle (51121-51127, 51207, 51208).
Werte aus den HPE-QuickSpecs (PDF-Fassungen Stand Dez. 2026): Kernzahlen aus den
bestellbaren Prozessor-Kits, Grafikkarten aus den Accelerator-Kits."""
import json, re, sys
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/gen11/neun.json'))
INTEL_SP = ['4th Generation Intel Xeon Scalable Processor Family', '5th Generation Intel Xeon Scalable Processor Family']
AMD = ['AMD EPYC 9004 Series', 'AMD EPYC 9005 Series']
KLEIN = ['Intel Xeon 6300 Series', 'Intel Xeon E-2400 Series', 'Intel Pentium']
AMD_K = [8, 16, 24, 32, 36, 48, 64, 72, 84, 96, 128, 144, 160]
NT_AMD1 = ['500 W Platinum', '800 W Platinum', '1000 W Titanium', '1600 W Platinum', '1600 W −48 V DC', '1800 W – 2200 W Titanium']
NT_2P = ['800 W Platinum', '1000 W Titanium', '1600 W Platinum', '1600 W −48 V DC', '1800 W – 2200 W Titanium']
C_AMD1 = ['HPE Smart Array E208e-p SR Gen10', 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11',
          'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE SR932i-p Gen11']
C_2P = ['HPE Smart Array E208e-p SR Gen10', 'HPE Smart Array E208i-p SR Gen10', 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11',
        'HPE MR408i-o Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE SR932i-p Gen11']
STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 4096]

def lw(pos, n, zoll, typ, alt=False, mit=None):
    return {'alternativ': alt, 'anzahl': n, 'pos': pos, 'typen': typ.split('/'), 'zoll': zoll, 'zusammen_mit': mit}
SSN, SS = 'SAS/SATA/NVMe', 'SAS/SATA'

def eintrag(sku, modell, bauform, sockel, cpu, kerne, sp_max, sp_bis, ctrl, nt, gpu, lwk):
    stufen = [s for s in ([16] if sp_max <= 128 else []) + STUFEN if s <= sp_bis]
    vorn = lwk[0]
    return {'bauform': bauform, 'beschleuniger': gpu, 'controller': ctrl, 'cpu_familien': cpu, 'hersteller': 'HPE',
            'kerne': kerne, 'laufwerke': lwk, 'modell': modell, 'name': NAMEN[sku]['name'], 'netzteile': nt,
            'schaechte_vorn': {'anzahl': vorn['anzahl'], 'toplader': False, 'zoll': vorn['zoll']},
            'sockel': sockel, 'speicher_gb': stufen, 'speicher_max_gb': sp_max}

NEU = {
 '51121': eintrag('51121', 'DL20 Gen11', '1U Rack', 1, KLEIN, [2, 4, 6, 8, 12], 128, 128,
          ['Intel VROC', 'HPE Smart Array E208e-p SR Gen10', 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11'],
          ['290 W', '500 W Platinum', '800 W Titanium', '1000 W Titanium', '800 W −48 V DC'],
          ['NVIDIA RTX A400 4GB', 'NVIDIA RTX A1000 8GB'],
          [lw('front', 6, 2.5, SS), lw('front', 2, 3.5, SS, True)]),
 '51122': eintrag('51122', 'DL320 Gen11', '1U Rack', 1, INTEL_SP, [8, 12, 16, 20, 24, 28, 32, 36, 60], 2048, 2048,
          ['Intel VROC', 'HPE Smart Array E208e-p SR Gen10', 'HPE Smart Array E208i-p SR Gen10', 'HPE MR216i-o Gen11',
           'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE SR932i-p Gen11'],
          ['500 W Platinum', '800 W Platinum', '1000 W Titanium', '1600 W Platinum', '1600 W −48 V DC', '1800 W – 2200 W Titanium'],
          ['NVIDIA L4 24GB', 'NVIDIA L40 48GB', 'NVIDIA L40S 48GB', 'NVIDIA A16 64GB'],
          [lw('front', 10, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('front', 4, 3.5, SS, True)]),
 '51123': eintrag('51123', 'DL325 Gen11', '1U Rack', 1, AMD, AMD_K, 3072, 2048, C_AMD1, NT_AMD1, ['NVIDIA L4 24GB'],
          [lw('front', 10, 2.5, SSN), lw('front', 4, 3.5, SS, True)]),
 '51124': eintrag('51124', 'DL345 Gen11', '2U Rack', 1, AMD, AMD_K, 3072, 2048, C_AMD1, NT_AMD1, ['NVIDIA L4 24GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('mid', 8, 2.5, SSN, False, 0),
           lw('mid', 4, 3.5, SS, False, 1), lw('rear', 2, 2.5, SSN), lw('rear', 4, 3.5, SS, False, 1)]),
 '51125': eintrag('51125', 'DL365 Gen11', '1U Rack', 2, AMD, AMD_K, 6144, 4096, C_2P, NT_2P,
          ['NVIDIA L4 24GB', 'NVIDIA A16 64GB', 'NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB'],
          [lw('front', 10, 2.5, SSN)]),
 '51126': eintrag('51126', 'DL380 Gen11', '2U Rack', 2, INTEL_SP, [8, 12, 16, 18, 20, 24, 28, 32, 36, 48, 56, 60, 64], 8192, 4096,
          ['Intel VROC', 'HPE Smart Array E208e-p SR Gen10', 'HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11',
           'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE SR932i-p Gen11'],
          NT_2P, ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA A16 64GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 12, 3.5, SS, True), lw('front', 8, 3.5, SS, True),
           lw('rear', 6, 2.5, SSN), lw('rear', 4, 3.5, SS, False, 1), lw('rear', 4, 3.5, SS, False, 2)]),
 '51127': eintrag('51127', 'DL385 Gen11', '2U Rack', 2, AMD, AMD_K, 6144, 4096, C_2P, NT_2P,
          ['NVIDIA L4 24GB', 'NVIDIA L40S 48GB', 'NVIDIA A16 64GB', 'NVIDIA H200 NVL 141GB',
           'NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB', 'NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB',
           'NVIDIA RTX PRO 6000D 84GB', 'AMD Instinct MI350P 144GB'],
          [lw('front', 24, 2.5, SSN), lw('front', 48, 2.5, SSN, True), lw('front', 12, 3.5, SS, True),
           lw('mid', 8, 2.5, SSN, False, 0), lw('mid', 4, 3.5, SS, False, 2), lw('rear', 2, 2.5, SSN, False, 0),
           lw('rear', 4, 3.5, SS, False, 2)]),
 '51207': eintrag('51207', 'ML110 Gen11', 'Tower', 1, INTEL_SP, [8, 12, 16, 24, 28, 32], 1536, 1024,
          ['Intel VROC', 'HPE Smart Array E208e-p SR Gen10', 'HPE Smart Array E208i-p SR Gen10', 'HPE MR216i-o Gen11',
           'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11', 'HPE MR408i-p Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11'],
          ['500 W Platinum', '800 W Platinum', '1000 W Titanium', '1600 W Platinum'],
          ['NVIDIA L4 24GB', 'NVIDIA RTX A1000 8GB'],
          [lw('front', 16, 2.5, SS), lw('front', 8, 3.5, SS, True)]),
 '51208': eintrag('51208', 'ML30 Gen11', 'Tower', 1, KLEIN, [2, 4, 6, 8, 12], 128, 128,
          ['Intel VROC', 'HPE Smart Array E208e-p SR Gen10', 'HPE MR216i-p Gen11', 'HPE MR408i-p Gen11', 'HPE MR416i-p Gen11'],
          ['350 W', '500 W Platinum', '800 W Titanium', '1000 W Titanium'],
          ['NVIDIA RTX A400 4GB', 'NVIDIA RTX A1000 8GB'],
          [lw('front', 8, 2.5, SS), lw('front', 4, 3.5, SS, True)]),
}
if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    d['modelle'].update(NEU)
    open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
    print(len(d['modelle']))
