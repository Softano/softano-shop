# -*- coding: utf-8 -*-
"""Vier verwandte Modelle je Hardware-Artikel.

Bei den Softwareartikeln sind die vier Empfehlungen von Hand gesetzt (etwa
Windows Server -> Pre-Owned-Variante plus die drei CAL-Arten). Bei Servern
gibt es dieses Muster nicht: Die sinnvolle Frage ist "groesseres oder
neueres Modell derselben Reihe".

Die Artikelnummern bilden das schon ab: Innerhalb einer Produktlinie laufen
sie nach Generation und Leistungsklasse aufsteigend (50101 R320, 50102 R420,
50103 R520 ... 50107 R330 der naechsten Generation). Die vier Nachbarn in
derselben Produktlinie UND derselben Bauform-Gruppe sind damit genau die
Modelle, zwischen denen ein Kunde abwaegt.

Bevorzugt die vier folgenden Nummern; am Ende der Reihe wird nach vorn
aufgefuellt.
"""
import json, collections

a = json.load(open('/home/claude/durchsicht/stand.json'))


def gruppe(gehaeuse):
    """Rack, Tower und Storage mischen sich nicht: Wer einen Tower sucht,
    will keinen Rack-Server empfohlen bekommen."""
    g = gehaeuse or ''
    if 'Tower' in g:
        return 'tower'
    if 'Array' in g or 'Shelf' in g:
        return 'storage'
    return 'rack'


reihen = collections.defaultdict(list)
for sku in sorted(a):
    at = a[sku]['de']['attributes']
    reihen[(at.get('Produktlinie'), gruppe(at.get('Gehäusetyp')))].append(sku)

empf = {}
for schluessel, liste in reihen.items():
    liste = sorted(liste)
    for i, sku in enumerate(liste):
        nach = liste[i + 1:]
        vor = list(reversed(liste[:i]))
        wahl = (nach + vor)[:4]
        if wahl:
            empf[sku] = wahl

# Der einzige Lenovo-Tower (52201) hat keinen Nachbarn in seiner Gruppe.
# Statt ihn leer zu lassen oder einen fremden Hersteller zu empfehlen:
# die Racks derselben Marke -- gleiche Marke wiegt schwerer als gleiche
# Bauform, wenn eins von beidem weichen muss.
for sku in sorted(a):
    if sku in empf:
        continue
    at = a[sku]['de']['attributes']
    marke = at.get('Hersteller')
    gleich = [x for x in sorted(a)
              if x != sku and a[x]['de']['attributes'].get('Hersteller') == marke]
    if gleich:
        nach = [x for x in gleich if x > sku]
        vor = list(reversed([x for x in gleich if x < sku]))
        empf[sku] = (nach + vor)[:4]

print('Artikel mit Empfehlungen: %d von %d' % (len(empf), len(a)))
fehlt = [s for s in sorted(a) if s not in empf]
if fehlt:
    print('ohne Empfehlung:', fehlt)
weniger = {s: v for s, v in empf.items() if len(v) < 4}
print('mit weniger als vier: %d' % len(weniger))
for s, v in list(weniger.items())[:6]:
    print('   %s -> %s' % (s, v))

print('\nStichproben:')
for s in ['50101', '50123', '50201', '50301', '52101', '53109']:
    if s not in empf:
        continue
    def nm(x):
        at = a[x]['de']['attributes']
        return '%s %s' % (at.get('Variante'), (at.get('Gehäusetyp') or '')[:8])
    print('  %s %-22s -> %s' % (s, nm(s), ' · '.join('%s %s' % (x, nm(x)) for x in empf[s])))

json.dump(empf, open('empfehlungen.json', 'w'))
