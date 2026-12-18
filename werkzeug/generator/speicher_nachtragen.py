# -*- coding: utf-8 -*-
"""Traegt bei vier Artikeln die fehlende Speicher-Kachel und die Zeile
'Speicher maximal' nach. Die Werte stehen schon im Ecwid-Merkmal und in
modellfelder.json; nur Kachel und Tabellenzeile fehlen."""
import sys; sys.path.insert(0, '/home/claude/hw')
import json, generator as G

KACHEL = {'de': 'Speicher', 'en': 'Memory', 'el': 'Μνήμη'}
ZEILE = {'de': 'Speicher maximal', 'en': 'Maximum memory',
         'el': 'Μέγιστη μνήμη'}
NACH = {'de': 'Speichertyp', 'en': 'Memory type',
        'el': 'Τύπος μνήμης'}
BIS = {'de': 'bis ', 'en': 'up to ', 'el': 'έως '}

WERTE = {
 '50108': {'kachel': '384 GB', 'zeile': '384 GB'},
 '50109': {'kachel': '384 GB', 'zeile': '384 GB'},
 '50124': {'kachel': '1 TB',   'zeile': '1 TB'},
 '50125': {'kachel': '2 TB (RDIMM)', 'zeile': '2 TB (RDIMM) · 8 TB (LRDIMM)'},
}


def nachtragen(html, spr, werte):
    d = G.beschreibung_zerlegen(html)
    k = d['kopf']['kacheln']
    if any(n == KACHEL[spr] for n, _ in k):
        raise SystemExit('Kachel schon da (%s)' % spr)
    if len(k) != 5:
        raise SystemExit('unerwartete Kachelzahl %d (%s)' % (len(k), spr))
    d['kopf']['kacheln'] = k[:2] + [(KACHEL[spr], BIS[spr] + werte['kachel'])] + k[2:]
    treffer = 0
    for g in d['technik']['gruppen']:
        if g['svg']:
            continue
        namen = [n for n, _ in g['zeilen']]
        if ZEILE[spr] in namen:
            raise SystemExit('Zeile schon da (%s)' % spr)
        if NACH[spr] in namen:
            i = namen.index(NACH[spr])
            g['zeilen'] = g['zeilen'][:i + 1] + [(ZEILE[spr], werte['zeile'])] + g['zeilen'][i + 1:]
            treffer += 1
    if treffer != 1:
        raise SystemExit('Ankerzeile %dx gefunden (%s)' % (treffer, spr))
    return G.beschreibung_bauen(d)
