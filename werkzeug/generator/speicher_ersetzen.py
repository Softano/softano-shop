# -*- coding: utf-8 -*-
"""Ersetzt die Speicherangabe auf den fuenf 32-Bank-Servern: statt nur 8 TB
   kuenftig beide Werte. Ruehrt Persistenten Speicher und Laufwerkskapazitaeten
   NICHT an."""
import json, glob, re, sys

ZIEL = ['50123', '51109', '51110', '51112', '51114']

# je Sprache: (alt, neu) - jedes Muster muss GENAU EINMAL passen
REGELN = {
 'de': [
   ('>bis 8 TB</div>', '>bis 2 TB (RDIMM)</div>'),
   ('Speicher maximal</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">8 TB</div>',
    'Speicher maximal</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">2 TB (RDIMM) · 8 TB (LRDIMM)</div>'),
   ('32 Speicherbänke für bis zu 8 TB.',
    '32 Speicherbänke für bis zu 2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.'),
 ],
 'en': [
   ('>up to 8 TB</div>', '>up to 2 TB (RDIMM)</div>'),
   ('Maximum memory</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">8 TB</div>',
    'Maximum memory</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">2 TB (RDIMM) · 8 TB (LRDIMM)</div>'),
   ('32 memory slots for up to 8 TB.',
    '32 memory slots for up to 2 TB with RDIMM modules and up to 8 TB with LRDIMM.'),
 ],
 'el': [
   ('>έως 8 TB</div>', '>έως 2 TB (RDIMM)</div>'),
   ('Μέγιστη μνήμη</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">8 TB</div>',
    'Μέγιστη μνήμη</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">2 TB (RDIMM) · 8 TB (LRDIMM)</div>'),
   ('32 υποδοχές μνήμης για έως 8 TB.',
    '32 υποδοχές μνήμης για έως 2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM.'),
 ],
}

MERKMAL = {'de': 'bis 2 TB (RDIMM) · 8 TB (LRDIMM)',
           'en': 'up to 2 TB (RDIMM) · 8 TB (LRDIMM)',
           'el': 'έως 2 TB (RDIMM) · 8 TB (LRDIMM)'}

prods = []
for f in sorted(glob.glob('all_*.json')):
    prods += json.load(open(f)).get('items', [])

ergebnis = {}
fehler = 0
for sku in ZIEL:
    p = [x for x in prods if x.get('sku') == sku][0]
    dt = dict(p['descriptionTranslated'])
    zeilen = []
    for spr, regeln in REGELN.items():
        t = dt[spr]
        for alt, neu in regeln:
            n = t.count(alt)
            zeilen.append('%s/%s: %d Treffer %s' % (sku, spr, n, 'OK' if n == 1 else '>>> FEHLER'))
            if n != 1:
                fehler += 1
            t = t.replace(alt, neu)
        # Kontrollen: diese duerfen sich NICHT geaendert haben
        dt[spr] = t
    ergebnis[sku] = dt
    for z in zeilen:
        print(z)

print()
print('Muster mit falscher Trefferzahl:', fehler)
json.dump(ergebnis, open('speicher_neu.json', 'w'), ensure_ascii=False)
