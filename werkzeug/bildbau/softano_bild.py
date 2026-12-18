# -*- coding: utf-8 -*-
"""Erzeugt die Softano-Produktbilder fuer Hardware.

Nachgebaut am 13.12.2026 aus den 83 vorhandenen Bildern, weil die
urspruengliche Bildstrecke in cards/hardware/bild verschwunden ist.
Alle Masse sind an Artikel 51107 (DL380 Gen10) gemessen, nicht geschaetzt:

  Flaeche        1000 x 1000, reinweiss
  Wasserzeichen  "softano.eu", Roboto Regular 20 px, um 18,7 Grad gedreht,
                 Ton #F4F4F4, Raster 260 px waagerecht / 160 px senkrecht,
                 erste Spalte x=0, erste Zeile y=66
  Schein         Ellipse in #23B8A6, weich, Mitte unter dem Geraet.
                 Entscheidung 13.12.: dezenter als im Altbestand - Staerke 31
                 statt 61 bei etwa gleicher Breite (815 statt 841 px).
                 Der Altbestand wird nachtraeglich auf dieselbe Stufe gebracht.
  Geraet         817 px breit, Mitte senkrecht bei y=462
  Schriftzug     "softano.eu", Roboto Medium 26 px, #23B8A6, x=48,
                 Grundlinie y=953
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROBOTO = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
FLAECHE = (1000, 1000)
WM_TON = (244, 244, 244)
TUERKIS = (35, 184, 166)
WM_WINKEL = 18.7
WM_RASTER = (260, 160)
WM_START = (0, 66)
GERAET_BREITE = 817
GERAET_MITTE_Y = 462
# Stehende Geraete (Tower) passen nicht auf 817 px Breite: sie werden ueber
# die Hoehe eingepasst, auf dasselbe Mass wie der Koerper der Tower-Zeichnung
# (softano_schaechte.T_RAHMEN_Y: 109..790, also 682 px).
GERAET_HOEHE_STEHEND = 682


def _schrift(groesse, stil):
    f = ImageFont.truetype(ROBOTO, groesse)
    f.set_variation_by_name(stil)
    return f


def _wasserzeichen(bild):
    """Gedrehtes, gekacheltes softano.eu. Jede Kachel einzeln gedreht,
    das Raster selbst bleibt achsparallel - so steht es im Original."""
    f = _schrift(20, 'Regular')
    kasten = f.getbbox('softano.eu')
    br, ho = kasten[2] - kasten[0], kasten[3] - kasten[1]
    kachel = Image.new('RGBA', (br + 8, ho + 8), (0, 0, 0, 0))
    ImageDraw.Draw(kachel).text((4 - kasten[0], 4 - kasten[1]), 'softano.eu',
                                font=f, fill=WM_TON + (255,))
    gedreht = kachel.rotate(WM_WINKEL, expand=True, resample=Image.BICUBIC)
    # Nach dem Drehen liegt die Schrift nicht mehr in der Ecke der Kachel.
    # Ohne diese Verschiebung sitzt das Raster 8 bzw. 9 Pixel daneben.
    rand = gedreht.split()[3].getbbox()
    x0, y0 = WM_START
    y = y0
    while y < FLAECHE[1]:
        x = x0
        while x < FLAECHE[0]:
            bild.alpha_composite(gedreht, (x - rand[0], y - rand[1]))
            x += WM_RASTER[0]
        y += WM_RASTER[1]


def _schein(bild, mitte_x, unterkante, halb_b=420, halb_h=30, unschaerfe=34,
            deckkraft=140):
    """Weicher tuerkiser Hauch unter dem Geraet, reines Tuerkis.

    Staerke wie am 13.12. festgelegt (Deckkraft 140, Weichzeichnung 34);
    der Bestand wurde am 13.12. auf diesen Weg nachgezogen.

    halb_b/halb_h/unschaerfe sind auf die Fotos geeicht (Geraet 817 px breit).
    Fuer schmalere Zeichnungen, etwa einen Tower, mitgeben: der Schein soll
    knapp schmaler als das Geraet sein (im Vorbild 50210: 0,93 x Breite).
    """
    # Nur die Deckkraft weichzeichnen, nicht die Farbe: PIL zeichnet bei
    # RGBA auch die Farbkanaele weich, und das durchsichtige Schwarz der
    # leeren Lage faerbt den Scheinrand dunkel-graugruen ein.
    maske = Image.new('L', FLAECHE, 0)
    ImageDraw.Draw(maske).ellipse(
        [mitte_x - halb_b, unterkante + 4 - halb_h,
         mitte_x + halb_b, unterkante + 4 + halb_h], fill=deckkraft)
    maske = maske.filter(ImageFilter.GaussianBlur(unschaerfe))
    lage = Image.new('RGBA', FLAECHE, TUERKIS + (0,))
    lage.putalpha(maske)
    bild.alpha_composite(lage)

_schein_rein = _schein   # alter Name, noch benutzt


def _schriftzug(bild):
    f = _schrift(26, 'Medium')
    d = ImageDraw.Draw(bild)
    k = f.getbbox('softano.eu')
    d.text((48 - k[0], 953 - k[3]), 'softano.eu', font=f, fill=TUERKIS + (255,))


def _zuschnitt(foto):
    """Auf die sichtbaren Teile beschneiden - Herstellerbilder haben Rand."""
    if foto.mode != 'RGBA':
        foto = foto.convert('RGBA')
    k = foto.split()[3].getbbox()
    return foto.crop(k) if k else foto


def produktbild(fotopfad, zielpfad):
    bild = Image.new('RGBA', FLAECHE, (255, 255, 255, 255))
    _wasserzeichen(bild)
    g = _zuschnitt(Image.open(fotopfad))
    if g.height > g.width:                       # stehendes Geraet: ueber die Hoehe
        hoehe = GERAET_HOEHE_STEHEND
        breite = max(1, round(g.width * hoehe / g.height))
    else:
        breite = GERAET_BREITE
        hoehe = max(1, round(g.height * breite / g.width))
    g = g.resize((breite, hoehe), Image.LANCZOS)
    x = (FLAECHE[0] - breite) // 2
    y = GERAET_MITTE_Y - hoehe // 2
    if breite < GERAET_BREITE:               # schmales Geraet: schmalerer Schein
        _schein_rein(bild, FLAECHE[0] // 2, y + hoehe,
                     round(breite * 0.465), 11, 22, 145)
    else:
        _schein(bild, FLAECHE[0] // 2, y + hoehe)
    bild.alpha_composite(g, (x, y))
    _schriftzug(bild)
    bild.convert('RGB').save(zielpfad)
    return {'geraet_breite': breite, 'geraet_hoehe': hoehe,
            'oben': y, 'unten': y + hoehe}


def schaechtebild(anzahl, zoll, bauform, hoeheneinheiten, zielpfad,
                  sprache='de'):
    """Bild 2: die gezeichneten Laufwerksschaechte mit Bildunterschrift."""
    import softano_schaechte as S
    bild = Image.new('RGBA', FLAECHE, (255, 255, 255, 255))
    _wasserzeichen(bild)
    turm = str(bauform).lower().startswith('tower')
    lage = Image.new('RGBA', FLAECHE, (0, 0, 0, 0))
    d = ImageDraw.Draw(lage)
    if turm:
        # Schein schmaler als beim liegenden Geraet: der Tower ist nur
        # 337 statt 817 px breit (Vorbild 50210: Schein 0,93 x Breite)
        unten = S.T_RAHMEN_Y[1] + 9
        hoehe = S.T_RAHMEN_Y[1] - S.T_RAHMEN_Y[0] + 1
        _schein_rein(bild, FLAECHE[0] // 2, unten, 145, 11, 22, 145)
        S.tower(d, anzahl)
    else:
        hoehe = S.HOEHE_JE_HE * hoeheneinheiten
        unten = S.MITTE_Y - hoehe // 2 + hoehe
        _schein(bild, FLAECHE[0] // 2, unten)
        S.zeichne(d, anzahl, hoeheneinheiten)
    bild.alpha_composite(lage)
    S.unterschrift(ImageDraw.Draw(bild), anzahl, zoll, bauform, sprache)
    _schriftzug(bild)
    bild.convert('RGB').save(zielpfad)
    return {'anzahl': anzahl, 'hoehe': hoehe, 'unten': unten}
