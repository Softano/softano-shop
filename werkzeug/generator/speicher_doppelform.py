# -*- coding: utf-8 -*-
"""Stellt 16 Artikel auf die Doppelform um: Kachel nennt den RDIMM-Wert,
Tabellenzeile und Merkmal nennen beide. Schreibweise wie bei R650 und R750xa."""
import sys; sys.path.insert(0, '/home/claude/hw')
import generator as G

KACHEL = {'de': 'Speicher', 'en': 'Memory', 'el': 'Μνήμη'}
ZEILE = {'de': 'Speicher maximal', 'en': 'Maximum memory',
         'el': 'Μέγιστη μνήμη'}
BIS = {'de': 'bis ', 'en': 'up to ', 'el': 'έως '}
MERKMAL_ID = 338995096

# (RDIMM de/el, RDIMM en, LRDIMM de/el, LRDIMM en)
WERTE = {
 '50116': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # R640
 '50117': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # R740
 '50118': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # R740xd
 '50127': ('1 TB',   '1 TB',   '2 TB', '2 TB'),   # R7515
 '50128': ('2 TB',   '2 TB',   '4 TB', '4 TB'),   # R7525
 '50211': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # T640
 '51103': ('768 GB', '768 GB', '3 TB', '3 TB'),   # DL360 Gen9
 '51104': ('768 GB', '768 GB', '3 TB', '3 TB'),   # DL380 Gen9
 '51106': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # DL360 Gen10
 '51107': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # DL380 Gen10
 '51111': ('1 TB',   '1 TB',   '4 TB', '4 TB'),   # DL345 Gen10 Plus
 '51113': ('1 TB',   '1 TB',   '4 TB', '4 TB'),   # DL325 Gen10 Plus v2
 '51115': ('3 TB',   '3 TB',   '6 TB', '6 TB'),   # DL560 Gen10
 '51117': ('3 TB',   '3 TB',   '6 TB', '6 TB'),   # DL580 Gen10
 '51202': ('768 GB', '768 GB', '3 TB', '3 TB'),   # ML350 Gen9
 '51203': ('1,5 TB', '1.5 TB', '3 TB', '3 TB'),   # ML350 Gen10
}


def teile(sku, spr):
    r_de, r_en, l_de, l_en = WERTE[sku]
    r = r_en if spr == 'en' else r_de
    l = l_en if spr == 'en' else l_de
    return r, '%s (RDIMM) · %s (LRDIMM)' % (r, l)


def umstellen(html, sku, spr):
    rdimm, zeile = teile(sku, spr)
    d = G.beschreibung_zerlegen(html)
    k = d['kopf']['kacheln']
    namen = [n for n, _ in k]
    if KACHEL[spr] not in namen:
        raise SystemExit('%s %s: Speicher-Kachel fehlt' % (sku, spr))
    i = namen.index(KACHEL[spr])
    if '(RDIMM)' in k[i][1]:
        raise SystemExit('%s %s: Kachel schon umgestellt' % (sku, spr))
    k[i] = (KACHEL[spr], BIS[spr] + rdimm + ' (RDIMM)')
    treffer = 0
    for g in d['technik']['gruppen']:
        if g['svg']:
            continue
        zl = g['zeilen']
        for j, (n, w) in enumerate(zl):
            if n == ZEILE[spr]:
                zl[j] = (n, zeile); treffer += 1
    if treffer != 1:
        raise SystemExit('%s %s: Zeile %dx gefunden' % (sku, spr, treffer))
    return G.beschreibung_bauen(d)
