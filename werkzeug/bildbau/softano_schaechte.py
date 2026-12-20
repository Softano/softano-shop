# -*- coding: utf-8 -*-
"""Zeichnet das zweite Produktbild: die Laufwerksschaechte.

Kein Foto, sondern eine Zeichnung aus den Daten (schaechte_vorn in
modellfelder.json). Alle Masse an Artikel 51106 (DL360 Gen10, 1 HE,
10 Schaechte) und 51107 (DL380 Gen10, 2 HE, 24 Schaechte) abgelesen.

Zwei Anordnungen, wie in den Vorlagen:
  liegend  - Schaechte in Reihen und Spalten (1 HE, wenige Schaechte)
  stehend  - schmale senkrechte Schlitze in einer Reihe (viele Schaechte)
"""
from PIL import Image, ImageDraw, ImageFont

ROBOTO = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
FLAECHE = (1000, 1000)
MITTE_Y = 441
RAHMEN_X = (103, 896)
HOEHE_JE_HE = 73
OHR_BREITE = 27
KOERPER_LUFT = 3
RECHTS_BREITE = 136
MAX_SCHACHT_H = 61        # zwei Reihen in 2 HE; deckelt hohe Gehaeuse

KOERPER = (50, 59, 64)
OHR = (50, 56, 64)
SCHACHT = (71, 81, 90)
SCHACHT_INNEN = (53, 60, 68)
KANTE = (71, 81, 88)
TUERKIS = (35, 184, 166)
GRAU_PUNKT = (120, 130, 138)
SCHRIFT_TON = (90, 98, 106)
SCHRIFT_FETT = (55, 63, 70)


def _schrift(groesse, stil):
    f = ImageFont.truetype(ROBOTO, groesse)
    f.set_variation_by_name(stil)
    return f


def _ohr(d, x0, x1, y0, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=5, fill=OHR)
    mitte = (x0 + x1) // 2
    for y in (y0 + (y1 - y0) * 0.27, y0 + (y1 - y0) * 0.73):
        d.ellipse([mitte - 5, y - 5, mitte + 5, y + 5], fill=(28, 34, 39))


def _rechtes_feld(d, x0, x1, y0, y1):
    """Einschaltknopf, zwei Anschlussbalken, drei Leuchten."""
    mx = x0 + 52
    my = y0 + (y1 - y0) * 0.36
    r = 12
    d.ellipse([mx - r, my - r, mx + r, my + r], outline=(150, 160, 168), width=2)
    d.line([mx, my - 7, mx, my - 1], fill=(150, 160, 168), width=2)
    bx = x0 + 88
    for dy in (-8, 4):
        d.rounded_rectangle([bx, my + dy, bx + 18, my + dy + 7], radius=2,
                            fill=(38, 45, 50), outline=(110, 120, 128))
    py = y0 + (y1 - y0) * 0.76
    for i, farbe in enumerate((TUERKIS, GRAU_PUNKT, GRAU_PUNKT)):
        d.ellipse([mx - 8 + i * 12, py - 4, mx - 2 + i * 12, py + 2], fill=farbe)


def _schacht(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=SCHACHT)
    ix0 = x0 + 21
    d.rounded_rectangle([ix0, y0 + 3, ix0 + 34, y1 - 3], radius=2,
                        fill=SCHACHT_INNEN)
    d.ellipse([x1 - 10, y1 - 10, x1 - 6, y1 - 6], fill=TUERKIS)


def _schlitz(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=3, fill=SCHACHT)
    d.rounded_rectangle([x0 + 2, y0 + 4, x1 - 2, y1 - 14], radius=2,
                        fill=SCHACHT_INNEN)
    mx = (x0 + x1) // 2
    d.ellipse([mx - 2, y1 - 9, mx + 2, y1 - 5], fill=TUERKIS)


def zeichne(d, anzahl, hoeheneinheiten):
    hoehe = HOEHE_JE_HE * hoeheneinheiten
    y0 = MITTE_Y - hoehe // 2
    y1 = y0 + hoehe
    x0, x1 = RAHMEN_X
    _ohr(d, x0, x0 + OHR_BREITE, y0, y1)
    _ohr(d, x1 - OHR_BREITE, x1, y0, y1)
    kx0 = x0 + OHR_BREITE + KOERPER_LUFT
    kx1 = x1 - OHR_BREITE - KOERPER_LUFT
    d.rounded_rectangle([kx0, y0, kx1, y1], radius=4, fill=KOERPER)
    d.line([kx0 + 4, y0 + 1, kx1 - 4, y0 + 1], fill=KANTE, width=2)

    feld_x0, feld_x1 = kx0 + 14, kx1 - RECHTS_BREITE
    _rechtes_feld(d, feld_x1, kx1, y0, y1)

    stehend = anzahl > 12
    if stehend:
        luft = 4
        # Ab 25 stehenden Schaechten zwei Reihen (z. B. 48x 2,5" in 4 HE), 20.12.2026
        reihen_s = 2 if anzahl > 24 else 1
        je = -(-anzahl // reihen_s)
        breite = (feld_x1 - feld_x0 - luft * (je - 1)) / je
        rh = (y1 - y0 - 18 - 6 * (reihen_s - 1)) / reihen_s
        for i in range(anzahl):
            r, c = divmod(i, je)
            sx = feld_x0 + c * (breite + luft)
            sy = y0 + 9 + r * (rh + 6)
            _schlitz(d, round(sx), round(sy), round(sx + breite), round(sy + rh))
    else:
        reihen = 2 if anzahl > 4 else 1
        spalten = -(-anzahl // reihen)
        luft_x, luft_y = 7, 6
        breite = (feld_x1 - feld_x0 - luft_x * (spalten - 1)) / spalten
        hoehe_s = (hoehe - 18 - luft_y * (reihen - 1)) / reihen
        # Wenige Schaechte in einem hohen Gehaeuse (etwa 8 Stueck auf 4 HE)
        # wuerden zu riesigen Quadraten gedehnt, die nicht mehr wie Laufwerke
        # aussehen. Darum die Schachthoehe deckeln -- der Wert entspricht zwei
        # Reihen in 2 HE -- und den Rest als Lueftungsgitter zeichnen.
        if hoehe_s > MAX_SCHACHT_H:
            hoehe_s = MAX_SCHACHT_H
            block = hoehe_s * reihen + luft_y * (reihen - 1)
            gy0 = y0 + 9 + block + 12
            gy1 = y1 - 9
            if gy1 - gy0 > 20:
                d.rounded_rectangle([feld_x0, gy0, feld_x1, gy1], radius=5,
                                    fill=(40, 47, 52))
                gy = gy0 + 8
                while gy < gy1 - 6:
                    d.line([feld_x0 + 8, gy, feld_x1 - 8, gy],
                           fill=(58, 67, 74), width=3)
                    gy += 9
        gezeichnet = 0
        for r in range(reihen):
            for c in range(spalten):
                if gezeichnet >= anzahl:
                    break
                sx = feld_x0 + c * (breite + luft_x)
                sy = y0 + 9 + r * (hoehe_s + luft_y)
                _schacht(d, round(sx), round(sy), round(sx + breite),
                         round(sy + hoehe_s))
                gezeichnet += 1


def unterschrift(d, anzahl, zoll, bauform, sprache='de'):
    wort = {'de': 'Laufwerksschächte vorn: ', 'en': 'Front drive bays: ',
            'el': 'Θέσεις δίσκων εμπρός: '}[sprache]
    if isinstance(zoll, str) and zoll.upper().startswith('E'):   # EDSFF (E1.S, E3.S ...), keine Zollgroesse (20.12.2026)
        stark = '%d × %s' % (anzahl, zoll)
    else:
        zahl = ('%g' % zoll).replace('.', ',') if sprache == 'de' else '%g' % zoll
        stark = '%d × %s Zoll' % (anzahl, zahl) if sprache == 'de' else \
                ('%d × %s"' % (anzahl, zahl))
    rest = ' · ' + bauform
    # Groesse an der Vorlage geeicht: Tinte 24 px hoch, 596 px breit
    f1 = _schrift(28, 'Regular')
    f2 = _schrift(28, 'Bold')
    b1 = d.textlength(wort, font=f1)
    b2 = d.textlength(stark, font=f2)
    b3 = d.textlength(rest, font=f1)
    x = (FLAECHE[0] - (b1 + b2 + b3)) / 2
    y = 882
    d.text((x, y), wort, font=f1, fill=SCHRIFT_TON)
    d.text((x + b1, y), stark, font=f2, fill=SCHRIFT_FETT)
    d.text((x + b1 + b2, y), rest, font=f1, fill=SCHRIFT_TON)


# ---------------------------------------------------------------- Tower
# Alle Masse an der vorhandenen Zeichnung des Artikels 50210 (T440, Tower,
# 16 Schaechte) abgelesen: Gehaeuse x 332..668, y 109..790; Schachtfeld
# x 393..606, erste Reihe y 138, Reihenhoehe 21, Teilung 26; Lueftungsgitter
# ab y 401. Bei mehr als 16 Schaechten ruecken die Reihen enger zusammen,
# statt das Feld nach unten zu verlaengern.
T_RAHMEN_X = (332, 668)
T_RAHMEN_Y = (109, 790)
T_FELD_X = (393, 606)
T_FELD_Y = (138, 339)
T_REIHE_H = 21
T_TEILUNG = 26
T_SPALTEN = 2
T_SPALT_LUFT = 6
T_GITTER_Y = (401, 789)


def tower(d, anzahl):
    x0, x1 = T_RAHMEN_X
    y0, y1 = T_RAHMEN_Y
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=KOERPER)
    d.line([x0 + 8, y0 + 1, x1 - 8, y0 + 1], fill=KANTE, width=2)

    reihen = -(-anzahl // T_SPALTEN)          # aufgerundet
    fy0, fy1 = T_FELD_Y
    teilung = min(T_TEILUNG, (fy1 - fy0) / max(reihen - 1, 1)) if reihen > 1 else T_TEILUNG
    hoehe = max(11, min(T_REIHE_H, int(round(teilung - (T_TEILUNG - T_REIHE_H)))))
    block = teilung * (reihen - 1) + hoehe
    oben = fy0 + ((fy1 - fy0 + T_REIHE_H) - block) / 2

    sx0, sx1 = T_FELD_X
    breite = (sx1 - sx0 - T_SPALT_LUFT * (T_SPALTEN - 1)) / T_SPALTEN
    gezeichnet = 0
    for r in range(reihen):
        for s in range(T_SPALTEN):
            if gezeichnet >= anzahl:
                break
            bx = sx0 + s * (breite + T_SPALT_LUFT)
            by = oben + r * teilung
            _schacht(d, round(bx), round(by), round(bx + breite), round(by + hoehe))
            gezeichnet += 1

    # Bedienleiste unter den Schaechten, Lage wie bei 50210:
    # Einschaltknopf links, zwei Anschlussbalken mittig, drei Leuchten rechts
    by = fy1 + 30
    d.ellipse([sx0 + 4, by - 13, sx0 + 30, by + 13], outline=(150, 160, 168), width=2)
    d.line([sx0 + 17, by - 8, sx0 + 17, by - 1], fill=(150, 160, 168), width=2)
    bx = (sx0 + sx1) // 2 - 22
    for i in range(2):
        d.rounded_rectangle([bx + i * 24, by - 4, bx + i * 24 + 18, by + 4],
                            radius=2, fill=(38, 45, 50), outline=(110, 120, 128))
    for i, farbe in enumerate((TUERKIS, GRAU_PUNKT, GRAU_PUNKT)):
        px = sx1 - 32 + i * 12
        d.ellipse([px, by - 3, px + 6, by + 3], fill=farbe)

    # Lueftungsgitter, beidseitig gleich eingerueckt
    gx0, gx1 = x0 + 21, x1 - 21
    gy0, gy1 = T_GITTER_Y
    d.rounded_rectangle([gx0, gy0, gx1, gy1], radius=6, fill=(40, 47, 52))
    y = gy0 + 8
    while y < gy1 - 6:
        d.line([gx0 + 8, y, gx1 - 8, y], fill=(58, 67, 74), width=3)
        y += 9
    # Sockelleiste
    d.rounded_rectangle([x0 + 8, y1 - 1, x1 - 8, y1 + 9], radius=3,
                        fill=(38, 45, 50))
