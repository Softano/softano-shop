"""Regel A (Stergios, 19.12.): neueste Generation zuerst, innerhalb der
Generation von klein nach groß. Grafikkarten neueste zuerst, Switches nach
Hersteller.

Die Generation wird als Zeitstufe 1 bis 6 gerechnet, damit Marken auf
gemischten Seiten vergleichbar sind:
1 = 2012 (12G, Gen8, Xeon E5 v1/v2) ... 6 = 2025 (17G, Gen12, V4/V5, Xeon 6).
Dell, HPE, Lenovo: aus dem Merkmal Generation. Fujitsu und alles ohne
Generation: aus der Prozessorfamilie (Fujitsus M-Nummern zählen je Modell).
"""
import re

GEN = 338995087
CPU = 338995095
FORM = 338995092

STUFE_GEN = {
    '12G': 1, '13G': 2, '14G': 3, '15G': 4, '16G': 5, '17G': 6,
    'Gen8': 1, 'Gen9': 2, 'Gen10': 3, 'Gen10 Plus': 4, 'Gen11': 5, 'Gen12': 6,
    'M5@52': 2, 'X6@52': 2, 'V1': 3, 'V2': 4, 'V3': 5, 'V4': 6, 'V5': 6,
}

STUFE_CPU = [
    (('E5-2400', 'E5-2600 / v2'), 1),
    (('E5-2600 v3', 'E5-2600 v4', 'E7 v4', 'E3-1200'), 2),
    (('Scalable 1st', 'Scalable 2nd', 'EPYC 7001', 'E-2100'), 3),
    (('Scalable 3rd', 'EPYC 7002 / 7003', 'EPYC 7003', 'E-2300'), 4),
    (('Scalable 4th', 'Scalable 5th', 'EPYC 9004', 'E-2400'), 5),
    (('Xeon 6', 'EPYC 9005', 'EPYC 9006', 'EPYC 4005'), 6),
]
# Reihenfolge der Prüfung: spätere Stufen zuerst, damit „9004 / 9005“ → 5
# (enthält 9004) und „Xeon 6“ nicht an „E-2400 / 6300“ hängt.

MARKE = {'50': 0, '51': 1, '52': 2, '53': 3}


def merkmale(p):
    return {a['id']: a.get('value') or '' for a in p.get('attributes', [])}


def stufe(p):
    m = merkmale(p)
    g = m.get(GEN, '')
    marke = p['sku'][:2]
    if marke in ('50', '51') or (marke == '52' and g):
        s = STUFE_GEN.get(g) or STUFE_GEN.get('%s@%s' % (g, marke))
        if s:
            return s
    c = m.get(CPU, '')
    if c == 'Intel Xeon E5-2600':
        return 1
    for teile, s in STUFE_CPU:
        if any(t in c for t in teile):
            return s
    return 0  # ohne Prozessor: Speichersysteme


def modell(p):
    n = p['nameTranslated']['de'].split(' – ')[0]
    for v in ('Dell PowerEdge ', 'Dell PowerVault ', 'HPE ProLiant ', 'HPE ',
              'Lenovo ThinkSystem ', 'Lenovo System ', 'Fujitsu PRIMERGY ',
              'Lenovo ', 'Dell ', 'Fujitsu '):
        if n.startswith(v):
            return n[len(v):]
    return n


def groesse(p):
    """Schlüssel klein → groß innerhalb einer Zeitstufe und Marke."""
    m = merkmale(p)
    mod = modell(p)
    tower = 'Tower' in m.get(FORM, '') or 'tower' in m.get(FORM, '').lower()
    mm = re.match(r'([A-Za-z]*)\s*(\d+)(\S*)', mod)
    vor, zahl, nach = (mm.group(1), mm.group(2), mm.group(3)) if mm else (mod, '0', '')
    gpu = vor.upper() in ('GX',)
    if p['sku'][:2] == '50':
        # Dell: R6615 gehört neben R660 → Ziffern als Text vergleichen
        z = zahl
    else:
        z = '%06d' % int(zahl)
    return (1 if tower else 0, 1 if gpu else 0, vor.upper(), z, nach)


# Speichersysteme haben keine Generation: Erscheinungsjahr der Reihe.
JAHR_SPEICHER = {
    'MD1200': 2010, 'MD1220': 2010, 'MD3200': 2010, 'MD1400': 2014,
    'MD1420': 2014, 'MD3400': 2014, 'ME4012': 2018, 'ME4024': 2018,
    'ME4084': 2018, 'ME5012': 2022, 'ME5024': 2022, 'ME5084': 2022,
    'MSA 2040': 2013, 'MSA 2050': 2016, 'MSA 2052': 2016, 'MSA 1060': 2020,
    'MSA 2060': 2020, 'MSA 2062': 2020, 'D3600': 2014, 'D3700': 2014,
    'D6020': 2017,
}

# Grafikkarten: neueste zuerst (Erscheinen laut NVIDIA), gleiche Reihe klein
# nach groß.
GPU = ['59109', '59105', '59104', '59107', '59102', '59101', '59106',
       '59103', '59108']

# Switches: nach Hersteller (A–Z), je Hersteller neuere Reihe zuerst, dann
# wenige nach viele Ports.
SWITCH = ['55115',                    # Arista
          '55112',                    # Aruba
          '55103', '55113', '55104', '55110', '55111',
          '55106', '55108', '55107', '55109',   # Cisco
          '55114',                    # Dell
          '55105',                    # Fortinet
          '55101', '55102',           # Juniper
          '55116']                    # Ubiquiti


def m_nummer(p):
    mm = re.search(r'\b[MVG](?:en)?(\d+)', modell(p).split(' ', 1)[-1])
    return int(mm.group(1)) if mm else 0


def schluessel(p):
    sku = p['sku']
    if sku in GPU:
        return (0, GPU.index(sku))
    if sku in SWITCH:
        return (1, SWITCH.index(sku))
    s = stufe(p)
    if s == 0:
        mod = modell(p)
        return (3, -JAHR_SPEICHER.get(mod, 0), MARKE.get(sku[:2], 9), mod)
    return (2, -s, MARKE.get(sku[:2], 9), groesse(p), -m_nummer(p), sku)
