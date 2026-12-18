# -*- coding: utf-8 -*-
"""Den graugruenen Scheinrand fertiger Bilder durch reines Tuerkis ersetzen.

Warum er entsteht: PIL zeichnet bei einer RGBA-Lage auch die FARBkanaele weich.
Die leere Lage ist durchsichtiges SCHWARZ; am Scheinrand mischt es sich in die
Farbe. Jeder Bildpunkt des Scheins hat damit die Form

    ist_c = T_c * f * k + grund_c * (1 - k)          (T = Softano-Tuerkis)

mit f = Anteil der Umgebung innerhalb der Ellipse und k = wirksame Deckkraft.
Richtig waere ohne das f. Aus zwei Farbkanaelen lassen sich f und k je
Bildpunkt zurueckrechnen, der dritte dient als Gegenprobe.

Der Untergrund wird nicht geraten: das Wasserzeichen ist in jedem Bild
dasselbe und wird neu erzeugt.

**Die Staerke bleibt unveraendert** -- k wird uebernommen, nur das f faellt
weg. Bearbeitet wird derselbe Bereich wie beim Schatten-Durchgang vom 13.12.
(unterhalb der Geraeteunterkante bis Zeile 870), damit kein Bild einen anderen
Zuschnitt bekommt als damals.
"""
import numpy as np
import cv2
from PIL import Image

TUERKIS = np.array([35.0, 184.0, 166.0])
BIS_ZEILE = 870
NUR_NOCH_SCHRIFT = 830        # darunter steht nur noch Schrift
MINDEST_HELLIGKEIT = 150      # darunter ist es Geraet, nicht Schein

_GRUND = None


def grundbild():
    """Weiss mit dem Softano-Wasserzeichen -- in jedem Bild derselbe Untergrund."""
    global _GRUND
    if _GRUND is None:
        import softano_bild as B
        b = Image.new('RGBA', B.FLAECHE, (255, 255, 255, 255))
        B._wasserzeichen(b)
        _GRUND = np.array(b.convert('RGB')).astype(np.float64)
    return _GRUND


def _unterkante_schaetzen(rgb):
    """Unterste Zeile mit Geraetedunkel; der Schein sitzt darunter.

    Die Grenze MUSS oberhalb der Bildunterschrift liegen. Mit 900 statt 830
    zaehlte die Unterschrift der Zeichnung als Geraet, die Unterkante kam auf
    899 heraus, und die Reparatur griff 300 Zeilen zu tief.
    """
    dunkel = (rgb.min(2) < 120)
    dunkel[:, :60] = False
    dunkel[:, 940:] = False
    dunkel[NUR_NOCH_SCHRIFT:, :] = False
    z = np.where(dunkel.sum(1) > 3)[0]
    return int(z[-1]) if len(z) else 600


def reparieren(quelle, ziel, unterkante=None):
    bgr = cv2.imread(quelle, cv2.IMREAD_COLOR)
    if bgr is None:
        raise IOError('nicht lesbar: ' + quelle)
    ist = bgr[:, :, ::-1].astype(np.float64)
    u = _unterkante_schaetzen(ist) if unterkante is None else unterkante
    grund = grundbild()
    w = grund.mean(2)

    bereich = np.zeros(ist.shape[:2], bool)
    bereich[u + 1:BIS_ZEILE, :] = True
    bereich &= ist.min(2) > MINDEST_HELLIGKEIT
    bereich &= (ist[:, :, 1] - ist[:, :, 0]) >= 1          # tuerkis getoent

    d = grund - ist
    dr, dg, db = d[:, :, 0], d[:, :, 1], d[:, :, 2]
    nenner = 184.0 * dr - 35.0 * dg
    sicher = np.abs(nenner) > 1e-6
    f = np.zeros_like(dr)
    np.divide(w * (dr - dg), np.where(sicher, nenner, 1.0), out=f, where=sicher)
    rest_nenner = w - 184.0 * f
    k = np.zeros_like(dr)
    np.divide(dg, rest_nenner, out=k, where=np.abs(rest_nenner) > 1e-6)

    probe = np.abs(db - k * (w - 166.0 * f))
    passt = (f >= -0.02) & (f <= 1.05) & (k >= 0.002) & (k <= 0.65) & (probe < 1.5)
    maske = bereich & passt & sicher

    kk = np.clip(k, 0.0, 0.65)[:, :, None]
    neu = TUERKIS * kk + grund * (1.0 - kk)
    aus = np.where(maske[:, :, None], neu, ist)
    cv2.imwrite(ziel, np.clip(aus, 0, 255).astype(np.uint8)[:, :, ::-1])
    return {'unterkante': u, 'ersetzte_bildpunkte': int(maske.sum())}
