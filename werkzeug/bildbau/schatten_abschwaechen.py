# -*- coding: utf-8 -*-
"""Schwaecht den tuerkisen Schatten in vorhandenen Produktbildern ab.

Entscheidung von Stergios am 13.12.2026: dezenter. Die Fotos selbst werden
nicht angefasst - bearbeitet wird nur der Bereich UNTER der Geraeteunterkante,
und dort nur Bildpunkte, die tatsaechlich tuerkis getoent sind (Gruen ueber
Rot). Das graue Wasserzeichen ist neutral und bleibt deshalb unberuehrt,
ebenso der Schriftzug unten links, der ausserhalb des Bereichs liegt.
"""
from PIL import Image
import numpy as np

FAKTOR = 0.5          # halbe Staerke
UNTERKANTE_SUCHE = 820  # darunter steht in Bild 2 die Bildunterschrift
BIS_ZEILE = 870         # darunter steht der Schriftzug


def unterkante(grau):
    dunkel = np.where(grau[:UNTERKANTE_SUCHE] < 120)
    return int(dunkel[0].max()) if len(dunkel[0]) else 0


def abschwaechen(quelle, ziel, faktor=FAKTOR):
    bild = Image.open(quelle).convert('RGB')
    rgb = np.array(bild).astype(np.int16)
    grau = np.array(bild.convert('L')).astype(np.int16)
    u = unterkante(grau)
    if u == 0 or u + 2 >= BIS_ZEILE:
        return {'bearbeitet': 0, 'unterkante': u}
    bereich = slice(u + 1, BIS_ZEILE)
    aus = rgb[bereich]
    tint = aus[:, :, 1] - aus[:, :, 0]
    # Der Kern des Schattens ist dunkler als zunaechst angenommen (Grauwert
    # um 191). Die Schwelle trennt nur noch gegen das Geraet selbst ab.
    maske = (tint >= 1) & (grau[bereich] > 130)
    vorher = int(tint.max())
    for k in range(3):
        kanal = aus[:, :, k]
        kanal[maske] = np.rint(255 - (255 - kanal[maske]) * faktor).astype(np.int16)
    rgb[bereich] = aus
    nachher = int((aus[:, :, 1] - aus[:, :, 0]).max())
    Image.fromarray(rgb.astype(np.uint8)).save(ziel)
    return {'bearbeitet': int(maske.sum()), 'unterkante': u,
            'staerke_vorher': vorher, 'staerke_nachher': nachher}
