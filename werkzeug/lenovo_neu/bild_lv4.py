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
LP = {'52118': 1600, '52119': 1609, '52120': 1610, '52121': 1608, '52122': 1611, '52123': 1605, '52124': 1606, '52125': 1729, '52126': 1802, '52127': 1909, '52128': 1910, '52129': 1980, '52202': 1604, '52203': 1803, '52204': 1907, '52205': 1994,
      '52110': 1971, '52111': 2127, '52112': 2128, '52113': 2230, '52114': 2231, '52115': 2494, '52116': 2539, '52117': 2264,
      '52130': 1391, '52131': 1392, '52132': 1393, '52133': 1301, '52134': 1302, '52135': 1549, '52206': 1390, '52207': 1548, '52208': 1547,
      '52136': 1045, '52137': 1046, '52138': 1047, '52139': 1048, '52140': 1052, '52141': 1053, '52142': 1160, '52143': 1161,
      '52144': 1269, '52145': 1051, '52146': 963, '52209': 961, '52210': 960}
SCH = {'52118': (10, 2.5, '1U Rack', 1), '52119': (10, 2.5, '1U Rack', 1), '52120': (24, 2.5, '2U Rack', 2), '52121': (24, 2.5, '2U Rack', 2),
       '52122': (8, 2.5, '3U Rack', 3), '52123': (24, 2.5, '2U Rack', 2), '52124': (48, 2.5, '4U Rack', 4), '52125': (16, 2.5, '8U Rack', 8),
       '52126': (10, 2.5, '1U Rack', 1), '52127': (16, 2.5, '8U Rack', 8), '52128': (16, 2.5, '8U Rack', 8), '52129': (8, 2.5, '5U Rack', 5),
       '52202': (32, 2.5, 'Tower', 0), '52203': (16, 2.5, 'Tower', 0), '52204': (3, 3.5, 'Tower', 0), '52205': (3, 3.5, 'Tower', 0),
       '52110': (10, 2.5, '1U Rack', 1), '52111': (24, 2.5, '2U Rack', 2), '52112': (8, 2.5, '2U Rack', 2),
       '52113': (24, 2.5, '2U Rack', 2), '52114': (48, 2.5, '4U Rack', 4), '52115': (8, 3.5, '2U Rack', 2),
       '52116': (16, 'E3.S', '2U Rack', 2), '52117': (8, 2.5, '8U Rack', 8),
       '52130': (10, 2.5, '1U Rack', 1), '52131': (24, 2.5, '2U Rack', 2), '52132': (8, 2.5, '3U Rack', 3), '52133': (24, 2.5, '2U Rack', 2),
       '52134': (48, 2.5, '4U Rack', 4), '52135': (10, 2.5, '1U Rack', 1), '52206': (32, 2.5, 'Tower', 0), '52207': (16, 2.5, 'Tower', 0), '52208': (2, 3.5, 'Tower', 0),
       '52136': (8, 2.5, '1U Rack', 1), '52137': (16, 2.5, '2U Rack', 2), '52138': (10, 2.5, '1U Rack', 1), '52139': (16, 2.5, '2U Rack', 2),
       '52140': (16, 2.5, '2U Rack', 2), '52141': (16, 2.5, '4U Rack', 4), '52142': (10, 2.5, '1U Rack', 1), '52143': (24, 2.5, '2U Rack', 2),
       '52144': (24, 2.5, '2U Rack', 2), '52145': (8, 2.5, '2U Rack', 2), '52146': (10, 2.5, '1U Rack', 1), '52209': (16, 2.5, 'Tower', 0), '52210': (3, 3.5, 'Tower', 0)}
import os; os.makedirs(AUS, exist_ok=True)
for sku in (sys.argv[1:] or LP):
    import glob; q = glob.glob(ROH + 'lp%04d.*' % LP[sku])[0]
    i1 = (B.bauen_foto if q.endswith('.png') else frei_weiss)(q, AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, i1, i2, flush=True)
