# -*- coding: utf-8 -*-
"""Traegt fehlende Kopfkacheln nach:
  sechs Einsteiger-Server ohne 'Kerne', vier Gehaeuse ohne 'Hoehe'.
Die Kachel wird an derselben Stelle eingesetzt wie bei den Artikeln,
die es richtig machen: 'Kerne' hinter 'Sockel', 'Hoehe' hinter 'Art'."""
import sys; sys.path.insert(0, '/home/claude/hw')
import generator as G

KERNE = {'de': ('Kerne', 'Sockel', 'bis %d je CPU'),
         'en': ('Cores', 'Sockets', 'up to %d per CPU'),
         'el': ('Πυρήνες', 'Υποδοχές',
                'έως %d ανά CPU')}
HOEHE = {'de': ('Höhe', 'Art', '%d HE'),
         'en': ('Height', 'Type', '%dU'),
         'el': ('Ύψος', 'Είδος', '%dU')}


def nachtragen(html, spr, art, zahl):
    beschriftung, hinter, form = (KERNE if art == 'kerne' else HOEHE)[spr]
    d = G.beschreibung_zerlegen(html)
    k = d['kopf']['kacheln']
    namen = [n for n, _ in k]
    if beschriftung in namen:
        raise SystemExit('Kachel "%s" schon da (%s)' % (beschriftung, spr))
    if len(k) != 5:
        raise SystemExit('unerwartete Kachelzahl %d (%s)' % (len(k), spr))
    if hinter not in namen:
        raise SystemExit('Ankerkachel "%s" fehlt (%s)' % (hinter, spr))
    i = namen.index(hinter)
    d['kopf']['kacheln'] = k[:i + 1] + [(beschriftung, form % zahl)] + k[i + 1:]
    return G.beschreibung_bauen(d)
