# -*- coding: utf-8 -*-
"""Ordnet jeden Server einer groben Speicherklasse zu. Ecwid-Merkmalsfilter
sind Ankreuzfelder mit exakter Uebereinstimmung, deshalb braucht es Stufen
statt der genauen Zahl."""
import re

MERKMAL_ID = 339893507
STUFEN = [
 (128,  {'de': 'bis 128 GB', 'en': 'up to 128 GB', 'el': 'έως 128 GB'}),
 (512,  {'de': 'bis 512 GB', 'en': 'up to 512 GB', 'el': 'έως 512 GB'}),
 (1024, {'de': 'bis 1 TB',   'en': 'up to 1 TB',   'el': 'έως 1 TB'}),
 (2048, {'de': 'bis 2 TB',   'en': 'up to 2 TB',   'el': 'έως 2 TB'}),
]
UEBER = {'de': 'über 2 TB', 'en': 'over 2 TB',
         'el': 'άνω των 2 TB'}


def gigabyte(text):
    """Erste Zahl mit Einheit. 'bis 768 GB (RDIMM) · 3 TB (LRDIMM)' -> 768."""
    m = re.search(r'(\d+(?:[.,]\d+)?)\s*(GB|TB)', text or '')
    if not m:
        return None
    roh = m.group(1)
    if '.' in roh and len(roh.split('.')[1]) == 3:      # 1.536 = Tausenderpunkt
        zahl = float(roh.replace('.', ''))
    else:
        zahl = float(roh.replace(',', '.'))
    return zahl * 1024 if m.group(2) == 'TB' else zahl


def klasse(text):
    g = gigabyte(text)
    if g is None:
        return None
    for grenze, wort in STUFEN:
        if g <= grenze:
            return wort
    return UEBER
