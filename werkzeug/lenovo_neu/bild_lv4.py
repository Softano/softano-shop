# -*- coding: utf-8 -*-
"""Bild 1 (Lenovo-Press-Foto, weisser Grund) und Bild 2 (Schaechte) der Lenovo-V4/V5-Gruppe (20.12.2026)."""
import sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau')
import softano_bild3 as B, softano_bild as SB
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import binary_fill_holes


def frei_weiss(quelle, ziel, schwelle=252):
    """Lenovo Press: reinweisser Grund (255). Wie weiss_auf_weiss.bauen, dazu
    taeler_fuellen gegen Kerben durch weisse Lichtreflexe im Deckel (SR860 V4)."""
    pf = B.auf_leinwand(quelle)
    rgb = np.array(Image.open(pf).convert('RGB'))
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    hell = (g >= schwelle).astype(np.uint8)
    h, w = g.shape
    ff = hell.copy(); m = np.zeros((h + 2, w + 2), np.uint8)
    for (x, y) in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if ff[y, x] == 1:
            cv2.floodFill(ff, m, (x, y), 2)
    geraet = B.groesste(binary_fill_holes(ff != 2))
    geraet = B.taeler_fuellen(geraet)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    fest = cv2.morphologyEx(geraet.astype(np.uint8), cv2.MORPH_OPEN, k) > 0
    a = cv2.GaussianBlur((fest * 255).astype(np.uint8), (3, 3), 0)
    im = B.glow(Image.fromarray(np.dstack([rgb, a])), maske=fest)
    im, info = B.wasserzeichen(im, fest)
    im.save(ziel); info['geraet_px'] = int(fest.sum())
    return info
ROH = '/home/claude/hw/lenovo_neu/roh/'; AUS = '/home/claude/hw/lenovo_neu/bilder/'
LP = {'52110': 1971, '52111': 2127, '52112': 2128, '52113': 2230, '52114': 2231, '52115': 2494, '52116': 2539, '52117': 2264}
SCH = {'52110': (10, 2.5, '1U Rack', 1), '52111': (24, 2.5, '2U Rack', 2), '52112': (8, 2.5, '2U Rack', 2),
       '52113': (24, 2.5, '2U Rack', 2), '52114': (48, 2.5, '4U Rack', 4), '52115': (8, 3.5, '2U Rack', 2),
       '52116': (16, 'E3.S', '2U Rack', 2), '52117': (8, 2.5, '8U Rack', 8)}
import os; os.makedirs(AUS, exist_ok=True)
for sku in (sys.argv[1:] or LP):
    i1 = frei_weiss(ROH + 'lp%d.jpg' % LP[sku], AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, i1, i2, flush=True)
