# -*- coding: utf-8 -*-
"""Kategoriekacheln Hardware-Stil A, nachgebaut am 19.12.2026 nach den Massen in
claude/hardware-kategorien-umbau.md (Original kat_umbau/kacheln.py verloren).
1024 x 1536, Radius 56, radialer Verlauf #24333f -> #17222b -> #0b1116,
Symbol tuerkis oben rechts, Kicker Roboto Regular 59 #C9D3D8, Titel Roboto Bold
115 weiss unten verankert (Grundlinie 1283), Strich x 96, 174 x 8, y 1392."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, R = 1024, 1536, 56
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
TUERKIS = (35, 184, 166)
LINKS = 96
GRUND_LINIE = 1283


def schrift(g, s):
    f = ImageFont.truetype(FONT, g); f.set_variation_by_name(s); return f


def grund():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = W * 0.5, H * 0.33
    r = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / np.sqrt(cx ** 2 + (H - cy) ** 2)
    stops = [(0.0, (0x24, 0x33, 0x3f)), (0.5, (0x17, 0x22, 0x2b)), (1.0, (0x0b, 0x11, 0x16))]
    img = np.zeros((H, W, 3), np.float32)
    for i in range(3):
        xs = [s[0] for s in stops]; ys = [s[1][i] for s in stops]
        img[..., i] = np.interp(r, xs, ys)
    return Image.fromarray(img.round().astype(np.uint8))


def balken(d, k=1.024):
    # aus der ProLiant-Kachel abgemessen (1000er Massstab), hochgerechnet
    for j in range(3):
        y0 = (93 + j * 73) * k; x0 = 654 * k; x1 = 901 * k; h = 44 * k
        d.rounded_rectangle([x0, y0, x1, y0 + h], radius=h / 2, fill=TUERKIS)
        ym = y0 + h / 2
        d.line([677 * k, ym, 706 * k, ym], fill=(23, 34, 43), width=round(4 * k))
        d.line([735 * k, ym, 875 * k, ym], fill=(23, 34, 43), width=round(4 * k))


def chip(d, k=1.024):
    # Chip: Quadrat mit Beinchen, oben rechts im Feld der Balken (654..901 x 93..283)
    x0, y0, s = 700 * k, 110 * k, 156 * k
    for i in range(4):
        o = (x0 + 26 * k + i * 36 * k)
        for (a, b) in ((o, y0 - 26 * k), (o, y0 + s + 6 * k)):
            d.rounded_rectangle([a, b, a + 14 * k, b + 20 * k], radius=4 * k, fill=TUERKIS)
        o = (y0 + 26 * k + i * 36 * k)
        for a in (x0 - 26 * k, x0 + s + 6 * k):
            d.rounded_rectangle([a, o, a + 20 * k, o + 14 * k], radius=4 * k, fill=TUERKIS)
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=18 * k, fill=TUERKIS)
    d.rounded_rectangle([x0 + 44 * k, y0 + 44 * k, x0 + s - 44 * k, y0 + s - 44 * k], radius=8 * k, fill=(23, 34, 43))


def karte(d, k=1.024):
    # Grafikkarte: flacher Koerper mit zwei Luefterkreisen, Slotblech links, Kontaktleiste unten
    x0, y0, x1, y1 = 654 * k, 120 * k, 901 * k, 236 * k
    d.rectangle([x0 - 14 * k, y0 - 10 * k, x0 - 4 * k, y1 + 34 * k], fill=TUERKIS)
    d.rounded_rectangle([x0, y0, x1, y1], radius=16 * k, fill=TUERKIS)
    for cx in (x0 + 66 * k, x0 + 181 * k):
        cy = (y0 + y1) / 2; r = 40 * k
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(23, 34, 43))
        d.ellipse([cx - 12 * k, cy - 12 * k, cx + 12 * k, cy + 12 * k], fill=TUERKIS)
    d.rectangle([x0 + 40 * k, y1, x0 + 170 * k, y1 + 18 * k], fill=TUERKIS)
    for i in range(10):
        xx = x0 + 48 * k + i * 12 * k
        d.rectangle([xx, y1 + 6 * k, xx + 5 * k, y1 + 18 * k], fill=(23, 34, 43))


SYMBOLE = {'balken': None, 'chip': chip, 'karte': karte}


def kachel(kicker, titel, ziel, breite_max=W - 2 * LINKS, symbol='balken'):
    img = grund().convert('RGBA')
    d = ImageDraw.Draw(img)
    (balken if symbol == 'balken' else SYMBOLE[symbol])(d)
    ft, fk = schrift(115, 'Bold'), schrift(59, 'Regular')
    # Titel umbrechen, unten verankert
    woerter, zeilen, z = titel.split(), [], ''
    if '|' in titel:                       # Umbruch von Hand
        woerter = []; zeilen = [t.strip() for t in titel.split('|')][:-1]
        z = titel.split('|')[-1].strip()
    for w in woerter:
        t = (z + ' ' + w).strip()
        if d.textlength(t, font=ft) <= breite_max: z = t
        else: zeilen.append(z); z = w
    zeilen.append(z)
    zab = 138
    for i, zl in enumerate(reversed(zeilen)):
        d.text((LINKS, GRUND_LINIE - i * zab), zl, font=ft, fill='white', anchor='ls')
    oben = GRUND_LINIE - (len(zeilen) - 1) * zab
    d.text((LINKS, oben - 166), kicker, font=fk, fill=(0xC9, 0xD3, 0xD8), anchor='ls')
    d.rectangle([LINKS, 1392, LINKS + 174, 1400], fill=TUERKIS)
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], radius=R, fill=255)
    img.putalpha(m)
    img.save(ziel)
    return zeilen

if __name__ == '__main__':
    import sys
    print(kachel(sys.argv[1], sys.argv[2], sys.argv[3]))


def switch(d, k=1.024):
    # Switch: flaches Gehaeuse, zwei Reihen Ports, rechts zwei SFP-Schaechte
    x0, y0, x1, y1 = 640 * k, 128 * k, 910 * k, 240 * k
    d.rounded_rectangle([x0, y0, x1, y1], radius=14 * k, fill=TUERKIS)
    dunkel = (23, 34, 43)
    for r in range(2):
        for i in range(6):
            px = x0 + 22 * k + i * 30 * k; py = y0 + 20 * k + r * 40 * k
            d.rectangle([px, py, px + 22 * k, py + 30 * k], fill=dunkel)
    for i in range(2):
        px = x0 + 210 * k + i * 26 * k
        d.rectangle([px, y0 + 32 * k, px + 18 * k, y0 + 80 * k], fill=dunkel)


SYMBOLE['switch'] = switch
