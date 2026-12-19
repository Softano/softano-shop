"""Weisse Geraete auf rein weissem Grund (255) freistellen.
softano_bild3.geraetemaske frisst bei hellen Gehaeusen die Front an; hier ist
der Hintergrund exakt 255, also: Flutfuellung vom Rand ueber Pixel >= SCHWELLE,
alles andere ist Geraet, Loecher fuellen, groesste Flaeche."""
import sys; sys.path.insert(0,'/home/claude/softano-shop/werkzeug/bildbau')
import softano_bild3 as B
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import binary_fill_holes

def bauen(quelle, ziel, schwelle=252):
    p = B.auf_leinwand(quelle)
    rgb = np.array(Image.open(p).convert('RGB'))
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    hell = (g >= schwelle)
    # Kuenstlicher Schlagschatten mancher Cisco-Fotos: flaches Grau (166),
    # ungesaettigt, grosse zusammenhaengende Flaeche -> Hintergrund.
    chroma = rgb.max(2).astype(int) - rgb.min(2).astype(int)
    flach = (np.abs(g.astype(int) - 166) <= 4) & (chroma < 8)
    n, mark, stat, _ = cv2.connectedComponentsWithStats(flach.astype(np.uint8), 8)
    keil = np.zeros_like(flach)
    for i in range(1, n):
        if stat[i, cv2.CC_STAT_AREA] > 3000:
            keil |= mark == i
    if keil.any():
        saum = cv2.dilate(keil.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        hell |= keil | (saum & (g > 168))
    hell = hell.astype(np.uint8)
    h, w = g.shape
    ff = hell.copy(); m = np.zeros((h + 2, w + 2), np.uint8)
    for (x, y) in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if ff[y, x] == 1:
            cv2.floodFill(ff, m, (x, y), 2)
    geraet = ff != 2
    geraet = binary_fill_holes(geraet)
    geraet = B.groesste(geraet)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    fest = cv2.morphologyEx(geraet.astype(np.uint8), cv2.MORPH_OPEN, k) > 0
    a = cv2.GaussianBlur((fest * 255).astype(np.uint8), (3, 3), 0)
    im = Image.fromarray(np.dstack([rgb, a]))
    im = B.glow(im, maske=fest)
    im, info = B.wasserzeichen(im, fest)
    im.save(ziel)
    info['geraet_px'] = int(fest.sum())
    return info

if __name__ == '__main__':
    print(bauen(sys.argv[1], sys.argv[2]))
