"""Filtermerkmal Prozessorfamilie (338995095) vereinheitlichen, 20.12.2026.
Leitet aus den cpu_familien der Konfigurator-Daten einen einheitlichen, uebersetzten Wert ab.
Schreibweise: Baureihen mit ' / ' (sprachneutral), Scalable-Generationen mit Ordnungszahl je Sprache."""
import json, re
ORD = {'de': lambda n: '%d.' % n, 'en': lambda n: {1: '1st', 2: '2nd', 3: '3rd'}.get(n, '%dth' % n), 'el': lambda n: '%dης' % n}
UND = {'de': 'und', 'en': 'and', 'el': 'και'}
GEN = {'de': 'Gen', 'en': 'Gen', 'el': 'γενιάς'}


def token(f):
    f = f.strip()
    m = re.search(r'(\d)(?:st|nd|rd|th) Generation Intel Xeon Scalable', f) or re.search(r'Xeon Scalable (\d)\. Gen', f)
    if m: return ('SC', int(m.group(1)))
    if f == 'Intel Xeon Scalable Processors': return ('SC', 1)      # HPE-Name der 1. Generation
    if f == 'Intel Xeon Scalable': return ('SC', 12)                # Dell R740xd: 1. und 2. Generation
    if re.search(r'Xeon 6300|E-2400|Pentium G7400', f): return ('E24',)
    if re.search(r'Xeon 6\b|6700P|6500P|6900P', f): return ('X6',)
    if re.search(r'E-2300|Pentium G6', f): return ('E23',)
    if re.search(r'E-2100|E-2200', f): return ('E21',)
    if re.search(r'Xeon E Processor', f): return ('E?',)
    if re.search(r'E3-1200 v(\d)', f): return ('E3', int(re.search(r'E3-1200 v(\d)', f).group(1)))
    if re.search(r'E5-2600', f):
        v = re.search(r'E5-2600 v(\d)', f); return ('E5', int(v.group(1)) if v else 1)
    if re.search(r'E5-2400', f): return ('E524',)
    if re.search(r'E7-[48]800 v4', f): return ('E7',)
    m = re.search(r'EPYC (\d{4})', f)
    if m: return ('EP', int(m.group(1)))
    m = re.search(r'EPYC (\d)\. Gen', f)
    if m: return ('EP', {1: 7001, 2: 7002, 3: 7003}[int(m.group(1))])
    return None   # Pentium/Celeron/Core i3/E5-1400 allein: Beiwerk, kein eigener Filterwert


def wert(fams):
    t = {token(f) for f in fams} - {None}
    k = {x[0] for x in t}
    if not t: return None
    if k - {'SC'} and 'SC' in k or len(k) > 1 and not k <= {'E21', 'E?'}:
        raise ValueError('gemischt: %s' % sorted(map(str, t)))
    a = next(iter(k))
    neutral = lambda s: {'de': s, 'en': s, 'el': s}
    if a == 'SC':
        g = sorted({n for x in t for n in ((1, 2) if x[1] == 12 else (x[1],))})
        if not g: raise ValueError('Scalable ohne Generation')
        return {s: 'Intel Xeon Scalable %s %s' % ((' %s ' % UND[s]).join(ORD[s](n) for n in g), GEN[s]) for s in ORD}
    if a == 'X6': return neutral('Intel Xeon 6')
    if a == 'E24': return neutral('Intel Xeon E-2400 / 6300')
    if a == 'E23': return neutral('Intel Xeon E-2300')
    if a in ('E21', 'E?'): return neutral('Intel Xeon E-2100 / E-2200')
    if a == 'E3': return neutral('Intel Xeon E3-1200 ' + ' / '.join('v%d' % x[1] for x in sorted(t)))
    if a == 'E5':
        v = sorted(x[1] for x in t)
        return neutral('Intel Xeon E5-2600 ' + ' / '.join(('v%d' % n) for n in v).replace('v1 / ', '/ ').replace('E5-2600 / ', 'E5-2600 / ') if v != [1] else 'Intel Xeon E5-2600')
    if a == 'E524': return neutral('Intel Xeon E5-2400')
    if a == 'E7': return neutral('Intel Xeon E7 v4')
    if a == 'EP': return neutral('AMD EPYC ' + ' / '.join(str(x[1]) for x in sorted(t)))
