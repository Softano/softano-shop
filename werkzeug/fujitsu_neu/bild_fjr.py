# -*- coding: utf-8 -*-
"""Bild 1 und Bild 2 der Fujitsu-Gruppe 7 (uebrige Fujitsu) (20.12.2026).
Quellen: eu.fsastech.com/media (freigestellte PNG, M8 und TX2550 M7);
Titelbilder der Fsas-System-Konfiguratoren cnfg*.pdf (weisser Grund, M7 und GX2560 M7)."""
import sys
src = open('/home/claude/hw/lenovo_neu/bild_lv4.py').read().split("ROH = ")[0]
exec(src)
ROH = '/home/claude/hw/fujitsu_neu/roh7/'; AUS = '/home/claude/hw/fujitsu_neu/bilder/'
SCH = {'53121': (24, 2.5, '2U Rack', 2), '53122': (24, 2.5, '2U Rack', 2), '53123': (6, 2.5, '4U Rack', 4),
       '53124': (24, 2.5, '2U Rack', 2), '53125': (24, 2.5, '2U Rack', 2), '53208': (8, 2.5, 'Tower', 0),
       '53209': (8, 2.5, 'Tower', 0), '53210': (4, 3.5, 'Tower', 0), '53211': (32, 2.5, 'Tower', 0)}
import glob
sys.path.insert(0, '/home/claude/hw/fujitsu_neu/werkzeug')
import spiegel


sys.path.insert(0, '/home/claude/softano-shop/werkzeug/gen11')
from bild_g11 import ohne_schatten


def frei_weiss_glatt(quelle, ziel, schwelle=252):
    """wie frei_weiss, aber ohne taeler_fuellen: der schraege Deckel der Konfigurator-Titelbilder
    bildet sonst mit dem Rackohr ein 'Tal', das samt Hintergrund aufgefuellt wird (RX2540 M6)."""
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
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    fest = cv2.morphologyEx(geraet.astype(np.uint8), cv2.MORPH_OPEN, k) > 0
    a = cv2.GaussianBlur((fest * 255).astype(np.uint8), (3, 3), 0)
    im = B.glow(Image.fromarray(np.dstack([rgb, a])), maske=fest)
    im, info = B.wasserzeichen(im, fest)
    im.save(ziel); info['geraet_px'] = int(fest.sum())
    return info


SCHWELLE = {'53122': 240, '53209': 200}   # heller Saum an der Deckelkante   # heller Saum 237-251 neben dem Deckel (Deckel 205-220)


def weiss_ohne_spiegel(q, z):
    t = '/tmp/fj6_ohne_spiegel.png'; spiegel.weg(q, t)
    return frei_weiss_glatt(t, z, SCHWELLE.get(z.split('/')[-1][:5], 252))


def foto_ohne_schatten(q, z):
    t = '/tmp/fj6_ohne_schatten.png'; print('  Schatten', ohne_schatten(q, t)); return B.bauen_foto(t, z)


for sku in (sys.argv[1:] or SCH):
    q = glob.glob(ROH + sku + '.*')[0]
    i1 = (weiss_ohne_spiegel if q.endswith('.jpg.png') else foto_ohne_schatten)(q, AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, i1, i2, flush=True)
