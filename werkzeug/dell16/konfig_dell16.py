"""Konfigurator-Eintraege der 13 Dell-16G-Modelle (50137-50147, 50216, 50217).
Quellen: Dell-Spezifikationsblaetter (Sockel, Speicher, Laufwerke, Controller,
Netzteile) und Dell Technical Guides der Modelle (Grafikkarten; die Dell-GPU-Matrix
ist nicht mehr abrufbar). Wo ein Technical Guide keine Karte nennt: leere Liste.
Kernzahlen: bestellbare Prozessorstufen der Familien bis zur Hoechstzahl je Modell."""
import json, sys
sys.path.insert(0, '/home/claude/hw/dell16')
QUELLE = '/home/claude/hw/dell16/specs_dell16.py'
_src = open(QUELLE).read()
_a, _b = _src.split('MODELLE = [', 1)
S = type(sys)('specs_roh'); exec(_a, S.__dict__)
_orig = S.spec
S.spec = lambda *a, **k: {'roh': a, 'aus': _orig(*a, **k)}
exec('MODELLE = [' + _b, S.__dict__)
PFAD = 'lizenzen/modellfelder.json'
NAMEN = json.load(open('/home/claude/hw/dell16/dell16.json'))

SP = ['Intel Xeon Scalable 4. Gen', 'Intel Xeon Scalable 5. Gen']
SP4 = ['Intel Xeon Scalable 4. Gen']
AMD = ['AMD EPYC 9004']
KL = ['Intel Xeon E-2400', 'Intel Xeon 6300', 'Intel Pentium G7400']
K_SP = [8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56, 60, 64]
K_SP4H = [8, 16, 18, 24, 28, 32, 40, 48, 60]
K_AMD = [16, 24, 32, 48, 64, 84, 96, 112, 128]
K_KL = [2, 4, 6, 8]
STUFEN = [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192]
G = {'A2': 'NVIDIA A2 16GB', 'A10': 'NVIDIA A10 24GB', 'A16': 'NVIDIA A16 64GB', 'A30': 'NVIDIA A30 24GB',
     'A40': 'NVIDIA A40 48GB', 'A100': 'NVIDIA A100 80GB', 'H100': 'NVIDIA H100 80GB', 'L4': 'NVIDIA L4 24GB',
     'L40': 'NVIDIA L40 48GB', 'MI210': 'AMD MI210 64GB', 'FLEX140': 'Intel Data Center GPU Flex 140 12GB'}
GPU = {'50137': ['A2'], '50138': [], '50139': [], '50140': [],
       '50141': ['A2', 'A30', 'A100', 'FLEX140'], '50142': ['A2', 'A30'], '50143': ['A2'],
       '50144': ['A2', 'A10', 'A16', 'A30', 'A40', 'A100', 'H100', 'L4', 'L40', 'MI210'],
       '50145': ['A2', 'A16', 'A30', 'A40', 'A100', 'H100', 'MI210'], '50146': [], '50147': ['A16'],
       '50216': [], '50217': ['A2', 'L4', 'A30', 'A40', 'L40']}
# Laufwerke wie in der Zeichnung der Beschreibung: (art, nr, anzahl, zoll, schnittstellen, nur_mit_variante)
LW = {'50137': [('v', 1, 8, 2.5, 'SAS/SATA', None), ('v', 2, 4, 3.5, 'SAS/SATA', None)],
      '50138': [('v', 1, 10, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 8, 2.5, 'SAS/SATA/NVMe', None), ('v', 3, 4, 3.5, 'SAS/SATA', None), ('r', 1, 2, 2.5, 'SAS/SATA/NVMe', None)],
      '50139': [('v', 1, 10, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 8, 2.5, 'NVMe', None), ('v', 3, 4, 3.5, 'SAS/SATA', None), ('r', 1, 2, 2.5, 'SAS/SATA', None)],
      '50140': [('v', 1, 10, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 8, 2.5, 'NVMe', None), ('v', 3, 4, 3.5, 'SAS/SATA', None), ('r', 1, 2, 2.5, 'SAS/SATA', None)],
      '50141': [('v', 1, 8, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 6, 2.5, 'NVMe', None)],
      '50142': [('v', 1, 12, 3.5, 'SAS/SATA', None), ('m', 1, 12, 3.5, 'SAS/SATA', None), ('r', 1, 4, 3.5, 'SAS/SATA', None), ('r', 2, 2, 2.5, 'NVMe', None)],
      '50143': [('v', 1, 24, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 16, 2.5, 'SAS/SATA', None), ('v', 3, 8, 2.5, 'SAS/SATA/NVMe', None),
                ('v', 4, 12, 3.5, 'SAS/SATA', None), ('v', 5, 8, 3.5, 'SAS/SATA', None), ('r', 1, 2, 2.5, 'SAS/SATA/NVMe', 4)],
      '50144': [('v', 1, 24, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 16, 2.5, 'SAS/SATA/NVMe', None), ('v', 3, 8, 2.5, 'SAS/SATA/NVMe', None),
                ('v', 4, 12, 3.5, 'SAS/SATA', None), ('v', 5, 8, 3.5, 'SAS/SATA', None), ('r', 1, 4, 2.5, 'SAS/SATA/NVMe', None), ('r', 2, 2, 2.5, 'SAS/SATA/NVMe', None)],
      '50146': [('v', 1, 24, 2.5, 'SAS/SATA/NVMe', None), ('v', 2, 16, 2.5, 'SAS/SATA/NVMe', None), ('v', 3, 8, 2.5, 'SAS/SATA', None), ('r', 1, 2, 2.5, 'SAS/SATA', None)],
      '50147': [('v', 1, 32, 2.5, 'SAS/SATA', None), ('v', 2, 24, 2.5, 'NVMe', None), ('v', 3, 16, 2.5, 'SAS/SATA', None), ('v', 4, 8, 2.5, 'SAS/SATA', None)],
      '50216': [('v', 1, 3, 3.5, 'SAS/SATA', None), ('z', 1, 2, 2.5, 'SAS/SATA', None)],
      '50217': [('v', 1, 24, 2.5, 'SAS/SATA', None), ('v', 2, 16, 2.5, 'SAS/SATA', None), ('v', 3, 8, 2.5, 'SAS/SATA', None),
                ('v', 4, 12, 3.5, 'SAS/SATA', None), ('v', 5, 8, 3.5, 'SAS/SATA', None), ('z', 1, 8, 2.5, 'NVMe', 5)]}
LW['50145'] = LW['50144']
POS = {'v': 'front', 'z': 'front', 'm': 'mid', 'r': 'rear'}

def laufwerke(sku):
    out, vor = [], {}
    for art, nr, n, zoll, typ, nur in LW[sku]:
        if art == 'v': vor[nr] = len(out)
        out.append({'alternativ': art == 'v' and nr > 1, 'anzahl': n, 'pos': POS[art], 'typen': typ.split('/'),
                    'zoll': zoll, 'zusammen_mit': vor[nur] if nur else None})
    return out

def nt(liste):
    o = []
    for w, rest in liste:
        rest = rest.replace(S.DC, '−48–60 V DC')
        o.append('%d W %s' % (w, rest))
    return o

RAW = {m['roh'][0]: m['roh'] for m in S.MODELLE}
ROH = {  # aus specs_dell16.MODELLE (Controller/Netzteile) nachgezogen
 '50137': (KL, K_KL, 128), '50138': (SP, K_SP, 1536), '50139': (AMD, K_AMD, 3072), '50140': (AMD, K_AMD, 6144),
 '50141': (SP, K_SP, 8192), '50142': (SP, K_SP, 1536), '50143': (SP, K_SP, 1536), '50144': (AMD, K_AMD, 3072),
 '50145': (AMD, K_AMD, 6144), '50146': (SP4, K_SP4H, 16384), '50147': (SP4, K_SP4H, 16384),
 '50216': (KL, K_KL, 128), '50217': (SP, K_SP, 1536)}

def controller(r):
    c_int, c_ext, c_sw = r[15], r[16], r[17]
    o = list(c_int) + [x for x in c_ext if x not in c_int]
    if c_sw: o.append('S160')
    return o

def stufen(mx):
    o = [x for x in STUFEN if x < mx]
    return o + [mx]

def eintrag(sku):
    r = RAW[sku]; cpu, kerne, mx = ROH[sku]
    lw = laufwerke(sku)
    return {'bauform': r[3], 'beschleuniger': [G[g] for g in GPU[sku]], 'controller': controller(r), 'cpu_familien': cpu,
            'hersteller': 'Dell', 'kerne': [k for k in kerne if k <= r[7]], 'laufwerke': lw, 'modell': r[2],
            'name': NAMEN[sku]['name'], 'netzteile': nt(r[22]),
            'schaechte_vorn': {'anzahl': lw[0]['anzahl'], 'toplader': False, 'zoll': lw[0]['zoll']},
            'sockel': r[5], 'speicher_gb': stufen(mx), 'speicher_max_gb': mx}

NEU = {sku: eintrag(sku) for sku in RAW}

if __name__ == '__main__':
    d = json.load(open(PFAD))
    for k in NEU: assert k not in d['modelle'], k
    if '--schreiben' in sys.argv:
        d['modelle'].update(NEU)
        open(PFAD, 'w').write(json.dumps(d, indent=0, ensure_ascii=False, sort_keys=True))
        print('geschrieben', len(d['modelle']))
    else:
        for k, v in NEU.items():
            print(k, v['modell'], v['bauform'], v['sockel'], v['kerne'][-1], v['speicher_gb'], v['beschleuniger'])
            print('   ', v['controller']); print('   ', v['netzteile'])
            print('   ', [(x['pos'], x['anzahl'], x['zoll'], '/'.join(x['typen']), x['alternativ'], x['zusammen_mit']) for x in v['laufwerke']])
