# -*- coding: utf-8 -*-
"""Produktbilder der 9 HPE-Gen11-Modelle aus den freigestellten HPE-Fotos
   (assets.ext.hpe.com, fmt=png-alpha). Der weiche Bodenschatten im
   Alphakanal wird entfernt, damit kein grauer Saum unter dem Geraet bleibt;
   danach die uebliche Pipeline: Glow + Wasserzeichen (softano_bild3)."""
import sys, os
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau')
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import binary_fill_holes
import softano_bild3 as B

WAHL = {'51121': 'dl20/s00012734', '51122': 'dl320/s00011807', '51123': 'dl325/s00011722',
        '51124': 'dl345/s00011726', '51125': 'dl365/s00011730', '51126': 'dl380/s00011809',
        '51127': 'dl385/s00011734', '51207': 'ml110/s00011798', '51208': 'ml30/s00012744'}
ROH = '/home/claude/hw/gen11/roh/'
AUS = '/home/claude/hw/gen11/bilder/'


def ohne_schatten(pfad, ziel):
    im = Image.open(pfad).convert('RGBA')
    A = np.array(im)
    a = A[:, :, 3]
    kern = a >= 250
    kern = binary_fill_holes(kern)
    n, lab, st, _ = cv2.connectedComponentsWithStats(kern.astype(np.uint8), 8)
    groesst = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    kern = lab == groesst
    # Kanten bis 2 px um den Kern behalten (Kantenglaettung), alles weitere weg
    zone = cv2.dilate(kern.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    neu = np.where(zone, a, 0).astype(np.uint8)
    # Halbdurchsichtige Kantenpunkte duerfen nicht heller als das Geraet sein:
    # helle, nur teilweise deckende Punkte am Rand sind Schatten-/Hintergrundreste.
    rand = zone & ~kern & (neu < 250)
    neu[rand & (A[:, :, :3].mean(axis=2) > 235)] = 0
    A[:, :, 3] = neu
    Image.fromarray(A).save(ziel)
    return int(kern.sum()), int((a > 8).sum() - (neu > 8).sum())


if __name__ == '__main__':
    for sku, q in WAHL.items():
        tmp = AUS + sku + '_frei.png'
        k, weg = ohne_schatten(ROH + q + '.png', tmp)
        info = B.bauen_foto(tmp, AUS + sku + '_bild1.png')
        print(sku, q, 'Kern', k, 'Schattenpunkte entfernt', weg, info)
