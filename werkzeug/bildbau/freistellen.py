# -*- coding: utf-8 -*-
"""Weissen Studiohintergrund in Transparenz wandeln.

Fuellt von allen vier Ecken aus nur zusammenhaengendes Fast-Weiss (floodFill),
damit helle Stellen IM Geraet (Blenden, Reflexe) stehen bleiben. Die Kante
wird um ein Pixel weich gezogen, sonst bleibt ein weisser Saum.
"""
import cv2, numpy as np

def freistellen(quelle, ziel, toleranz=20, weich=True):
    bgr = cv2.imread(quelle, cv2.IMREAD_COLOR)
    if bgr is None:
        raise IOError('nicht lesbar: ' + quelle)
    h, w = bgr.shape[:2]
    maske = np.zeros((h + 2, w + 2), np.uint8)
    t = (toleranz,) * 3
    for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if maske[p[1] + 1, p[0] + 1] == 0:
            cv2.floodFill(bgr.copy(), maske, p, 0, t, t,
                          4 | cv2.FLOODFILL_MASK_ONLY
                          | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    hintergrund = maske[1:-1, 1:-1]
    alpha = np.where(hintergrund > 0, 0, 255).astype(np.uint8)
    if weich:
        # Kante ein Pixel einziehen und weich zeichnen -> kein weisser Saum
        kern = np.ones((3, 3), np.uint8)
        innen = cv2.erode(alpha, kern, iterations=1)
        alpha = cv2.GaussianBlur(np.maximum(innen, 0), (3, 3), 0)
        alpha = np.where(hintergrund > 0, np.minimum(alpha, 160), alpha).astype(np.uint8)
    cv2.imwrite(ziel, np.dstack([bgr, alpha]))
    deckend = int((alpha > 200).sum())
    return {'groesse': (w, h), 'deckend_prozent': round(100.0 * deckend / (w * h), 1)}

if __name__ == '__main__':
    import sys
    print(freistellen(sys.argv[1], sys.argv[2]))


def schatten_abziehen(pfad, dunkelschwelle=110, mindest_px=4):
    """Eingebackenen Bodenschatten entfernen.

    Studiobilder tragen oft einen weichen Schatten unter dem Geraet. Der
    Zuschnitt in softano_bild._zuschnitt() geht nach dem Alpha-Rahmen und
    nimmt ihn mit -- das Geraet sitzt dann zu hoch und es klafft eine Luecke
    zum Softano-Schein. Darum: alles unterhalb der letzten Zeile mit echtem
    Geraetedunkel durchsichtig setzen.
    """
    im = cv2.imread(pfad, cv2.IMREAD_UNCHANGED)
    if im is None or im.shape[2] != 4:
        raise IOError('kein RGBA-Bild: ' + pfad)
    a = im[:, :, 3]
    grau = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2GRAY)
    deckend = np.where((a > 200).any(1))[0]
    if not len(deckend):
        return {'abgezogen': 0}
    unten = deckend[-1]
    dunkel = np.where(((grau < dunkelschwelle) & (a > 200)).sum(1) > mindest_px)[0]
    if not len(dunkel) or dunkel[-1] >= unten:
        return {'abgezogen': 0}
    schnitt = int(dunkel[-1]) + 1
    im[schnitt:, :, 3] = 0
    cv2.imwrite(pfad, im)
    return {'abgezogen': int(unten - dunkel[-1]), 'neue_unterkante': schnitt - 1}
