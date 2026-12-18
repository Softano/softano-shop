# -*- coding: utf-8 -*-
"""Stellt die Generationsangabe in Englisch und Griechisch um.
Deutsch bleibt '3. Gen'. Englisch wird '3rd Gen', Griechisch '3ης γενιάς'
(so wie es der R760 schon live macht)."""
import re

EN = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th'}
MUSTER = re.compile(r'(\d+)\.\s?Gen\b')


def nach_en(t):
    return MUSTER.sub(lambda m: EN[int(m.group(1))] + ' Gen', t)


def nach_el(t):
    return MUSTER.sub(lambda m: m.group(1) + 'ης γενιάς', t)


UM = {'en': nach_en, 'el': nach_el}


def pruefe_muster(t):
    """Nur die einfache Form 'n. Gen' ist vorgesehen. Alles andere meldet sich."""
    rest = MUSTER.sub('', t)
    uebrig = re.findall(r'\d+\.(?: und \d+\.)?\s?Gen\b', rest)
    return uebrig
