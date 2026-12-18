# -*- coding: utf-8 -*-
"""Hardware-Produktfotos freistellen, Schatten und grosses Wasserzeichen.

Stergios am 16.12.2026: "die Produktbilder freistellen und dann den tuerkisen
softano Schatten platzieren. Dann sehen die Server immer aus als wuerden sie
schweben ... Das Wasserzeichen setzt du dann einmal gross auf den server."

Drei Schritte je Bild:
  1. freistellen  -- weisser Grund wird durchsichtig. Das gekachelte
     Wasserzeichen liegt NUR auf dem weissen Grund und faellt dabei von
     selbst weg; es muss nicht weggerechnet werden.
  2. Schatten     -- die alte aufgesetzte Ellipse wird entfernt und durch die
     flachgedrueckte Silhouette des Geraets ersetzt (Stufe "mittel").
  3. Wasserzeichen -- "softano.eu" einmal gross auf dem Geraet. Der Winkel
     wird je Bild gemessen, nicht nach Bauform geraten: es gewinnt der Winkel,
     der die groessere Schrift unterbringt, ohne ueber das Geraet zu ragen.
     Hohe Tower bekommen so die Diagonale, flache Rack-Geraete die Waagerechte.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, cv2

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
TUERKIS = (35, 184, 166)
SCHATTEN = dict(stauch=0.22, breite=1.30, blur=50, staerke=0.40)   # Stufe "mittel"
WZ_DECK, WZ_ANTEIL, WZ_HOEHE = 140, 0.80, 0.34

# Artikel mit eingebackener Spiegelung im Herstellerfoto, je Bild die Zeile,
# ab der nur noch Spiegelung steht. Von Hand am Bild geprueft -- nicht raten.
SPIEGELUNG = {
    '50305': 494,   # Dell PowerVault MD3200  -- Glasplatte, gespiegeltes Abbild
    '50102': 567,   # Dell PowerEdge R420
    '51101': 523,   # HPE ProLiant DL360p Gen8 -- Kante 3px tiefer: bei 520 lagen
                    #                             noch 69 Geraetepunkte darunter
    '50306': 578,   # Dell PowerVault MD3400
    '50101': 568,   # Dell PowerEdge R320
}


def schrift(groesse, schnitt='Bold'):
    """PIL nimmt bei einer variablen Schriftdatei sonst den duennsten Schnitt."""
    f = ImageFont.truetype(FONT, groesse)
    f.set_variation_by_name(schnitt)
    return f


def _scheinmaske(im):
    A = np.array(im); a = A[:, :, 3]; rgb = A[:, :, :3].astype(int)
    return (rgb[:, :, 1] > rgb[:, :, 0] + 8) & (a > 0) & (rgb.mean(2) > 150)


def geraetemaske(im):
    """Nur die groesste zusammenhaengende Flaeche. Ohne das zaehlt der
    tuerkise softano.eu-Schriftzug unten links als Teil des Geraets und die
    Hoehenmessung laeuft ins Leere."""
    A = np.array(im); a = A[:, :, 3]
    roh = ((a > 200) & (~_scheinmaske(im))).astype(np.uint8)
    n, mark, stat, _ = cv2.connectedComponentsWithStats(roh, 8)
    if n <= 1:
        return roh.astype(bool)
    return mark == 1 + int(np.argmax(stat[1:, cv2.CC_STAT_AREA]))


def freistellen(quelle, toleranz=22):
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
    hg = maske[1:-1, 1:-1]
    alpha = np.where(hg > 0, 0, 255).astype(np.uint8)
    innen = cv2.erode(alpha, np.ones((3, 3), np.uint8), 1)
    alpha = cv2.GaussianBlur(innen, (3, 3), 0)
    alpha = np.where(hg > 0, np.minimum(alpha, 160), alpha).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(np.dstack([bgr, alpha]), cv2.COLOR_BGRA2RGBA))


def reste_weg(im, zeichnung=False, sku=None):
    """Spiegelungen und eingebackene Schatten unter dem Geraet entfernen.

    Manche Herstellerfotos zeigen das Geraet auf einer Glasplatte: darunter
    steht eine gespiegelte Kopie (Dell PowerVault MD3200) oder ein weicher
    grauer Schatten. Beides ist nicht weiss und ueberlebt das Freistellen.
    Der neue tuerkise Schatten laege sonst mitten darin.

    Entfernt wird nur, was ALLE drei Bedingungen erfuellt:
      - gehoert nicht zur groessten zusammenhaengenden Flaeche (dem Geraet),
      - liegt unterhalb von deren Unterkante,
      - ist neutral grau (kein Tuerkis -- der softano.eu-Schriftzug bleibt).
    """
    fest = geraetemaske(im)
    ys, _ = np.where(fest)
    if not len(ys):
        return im, 0
    unten = ys.max()
    A = np.array(im).copy()
    rgb = A[:, :, :3].astype(int)
    neutral = (np.abs(rgb[:, :, 1] - rgb[:, :, 0]) < 12) & (np.abs(rgb[:, :, 2] - rgb[:, :, 1]) < 12)
    unterhalb = np.zeros(fest.shape, bool)
    unterhalb[unten + 1:, :] = True
    # Bild 2 ist die gezeichnete Schaechte-Ansicht. Sie hat keine Spiegelung,
    # aber eine Bildunterschrift (y 887-912), die stehen bleiben muss.
    weg = np.zeros(fest.shape, bool) if zeichnung else (unterhalb & (~fest) & neutral & (A[:, :, 3] > 0))
    # Spiegelungen (Geraet auf einer Glasplatte) haengen am Geraet und zaehlen
    # zur groessten Flaeche -- die Regel oben greift dort nicht.
    #
    # Zwei automatische Regeln dafuer sind am 16.12. gescheitert: beide
    # schnitten Geraete an, die gar keine Spiegelung hatten (RX2540, TX2550,
    # MSA 2040). Ein Produktfoto anzuschneiden ist schlimmer als eine
    # Spiegelung stehen zu lassen. Darum wird NICHT geraten: die betroffenen
    # Artikel stehen namentlich in SPIEGELUNG, jede Kante von Hand geprueft.
    if not zeichnung and sku and sku in SPIEGELUNG:
        kante = SPIEGELUNG[sku]
        darunter = np.zeros(fest.shape, bool)
        darunter[kante:, :] = True
        weg = weg | (darunter & (A[:, :, 3] > 0))
    # Der tuerkise softano.eu-Schriftzug unten links faellt weg: das grosse
    # Wasserzeichen auf dem Geraet reicht (Stergios, 16.12.). Er sitzt bei
    # y 935-953, die Unterschrift endet bei 912 -- Grenze deshalb 925.
    tief = np.zeros(fest.shape, bool)
    tief[925:, :] = True
    weg = weg | (tief & (~fest) & (A[:, :, 3] > 0))
    n = int(weg.sum())
    A[:, :, 3] = np.where(weg, 0, A[:, :, 3])
    return Image.fromarray(A), n


def schatten_setzen(im, stauch, breite, blur, staerke):
    fest = geraetemaske(im)
    # alte Ellipse weg
    A = np.array(im).copy()
    A[:, :, 3] = np.where(_scheinmaske(im) & (~fest), 0, A[:, :, 3])
    im = Image.fromarray(A)
    ys, xs = np.where(fest); unten = ys.max(); H, W = fest.shape
    sil = (fest * 255).astype(np.uint8)
    nh = max(int((ys.max() - ys.min()) * stauch), 16)
    schmal = cv2.resize(sil[ys.min():ys.max() + 1, :], (W, nh), interpolation=cv2.INTER_AREA)
    nw = int(W * breite)
    schmal = cv2.resize(schmal, (nw, nh), interpolation=cv2.INTER_AREA)
    off = (nw - W) // 2
    schmal = schmal[:, off:off + W]
    voll = np.zeros((H, W), np.uint8)
    oben = min(max(unten - nh // 2, 0), H - nh)
    voll[oben:oben + nh, :] = schmal
    m = Image.fromarray(voll).filter(ImageFilter.GaussianBlur(blur))
    m = (np.array(m).astype(float) * staerke).astype(np.uint8)
    f4 = np.zeros((H, W, 4), np.uint8)
    f4[:, :, 0], f4[:, :, 1], f4[:, :, 2] = TUERKIS
    f4[:, :, 3] = np.where(fest, 0, m)
    grund = Image.fromarray(f4)
    grund.alpha_composite(im)
    return grund


def _wz_lage(im, fest, winkel, deck=WZ_DECK, anteil=WZ_ANTEIL, hoehenanteil=WZ_HOEHE):
    """Die senkrechte Lage wird mitgesucht, nicht fest auf die Mitte gesetzt.

    Bei flachen Rack-Geraeten ist die obere Haelfte der schraege Deckel und
    damit halb leer; ein mittig gesetztes Wasserzeichen ragte dort ins Nichts
    (DL360p Gen8: nur 59 Prozent lagen auf dem Geraet). Gesucht wird die Zeile
    mit der dichtesten Geraeteflaeche."""
    ys, xs = np.where(fest); ymin, ymax = ys.min(), ys.max(); gh = ymax - ymin
    a, b = ymin + gh // 3, ymin + 2 * gh // 3
    rr = [(np.where(fest[y])[0].min(), np.where(fest[y])[0].max())
          for y in range(a, b + 1) if fest[y].any()]
    if not rr:
        rr = [(xs.min(), xs.max())]
    lx = int(np.median([p[0] for p in rr])); rx = int(np.median([p[1] for p in rr]))
    bw = rx - lx
    txt = 'softano.eu'; g = 20; f = schrift(g)
    while g < 400:
        nf = schrift(g + 2); bb = nf.getbbox(txt)
        br = (bb[2] - bb[0]) * (0.87 if winkel else 1.0)
        hh = (bb[3] - bb[1]) * (1.6 if winkel else 1.0)
        if br > bw * anteil or hh > gh * hoehenanteil:
            break
        g += 2; f = nf
    bb = f.getbbox(txt)
    t = Image.new('RGBA', (bb[2] - bb[0] + 24, bb[3] - bb[1] + 24), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((12 - bb[0], 12 - bb[1]), txt, font=f, fill=(255, 255, 255, deck))
    if winkel:
        t = t.rotate(winkel, expand=True, resample=Image.BICUBIC)
    px = lx + (bw - t.width) // 2
    # beste senkrechte Lage suchen: dort, wo am meisten Schrift auf Geraet faellt
    tm = np.array(t)[:, :, 3] > 0
    bestes = None
    hoch = max(ymin, 0); tief = min(ymax - t.height, im.size[1] - t.height)
    if tief < hoch:
        kandidaten = [max(min((a + b) // 2 - t.height // 2, im.size[1] - t.height), 0)]
    else:
        kandidaten = list(np.linspace(hoch, tief, 13).astype(int))
    for py in kandidaten:
        fs = fest[py:py + t.height, max(px, 0):max(px, 0) + t.width]
        if fs.shape != tm.shape:
            tmz = tm[:fs.shape[0], :fs.shape[1]]
        else:
            tmz = tm
        if tmz.size == 0:
            continue
        treffer = int((tmz & fs).sum())
        if bestes is None or treffer > bestes[0]:
            bestes = (treffer, py)
    py = bestes[1] if bestes else (a + b) // 2 - t.height // 2
    lage = Image.new('RGBA', im.size, (0, 0, 0, 0))
    # alpha_composite statt paste: paste mit Maske rechnet das Alpha doppelt
    lage.alpha_composite(t, (px, py))
    la = np.array(lage)
    gz = int((la[:, :, 3] > 0).sum()); sb = int(((la[:, :, 3] > 0) & fest).sum())
    return la, sb, gz, g


def wasserzeichen(im):
    """Winkel nach Messung, nicht nach Bauform: es gewinnt der Winkel, der
    die groessere Schrift unterbringt, ohne ueber das Geraet zu ragen.

    Erreicht keiner der beiden 98 Prozent (schmale oder zerklueftete Geraete),
    wird die Schrift schrittweise verkleinert, bis sie ganz auf dem Geraet
    liegt. Ein halbes Wasserzeichen schuetzt nichts und sieht aus wie ein
    Fehler."""
    fest = geraetemaske(im); erg = {}
    for w in (30, 0):
        la, sb, gz, g = _wz_lage(im, fest, w)
        erg[w] = (sb / max(gz, 1), la, g, sb, gz)
    taugt = [w for w in (30, 0) if erg[w][0] >= 0.98]
    if not taugt:
        for anteil_b in (0.70, 0.60, 0.50, 0.42, 0.34):
            for hoehe_b in (0.30, 0.26, 0.22, 0.18):
                for w in (0, 30):
                    la, sb, gz, g = _wz_lage(im, fest, w, anteil=anteil_b,
                                             hoehenanteil=hoehe_b)
                    if sb / max(gz, 1) >= 0.98:
                        erg[w] = (sb / max(gz, 1), la, g, sb, gz)
                        taugt = [w]
                        break
                if taugt: break
            if taugt: break
    if not taugt:
        taugt = [max(erg, key=lambda w: erg[w][0])]
    w = max(taugt, key=lambda x: (erg[x][2], 1 if x else 0))
    anteil, la, g, sb, gz = erg[w]
    la[:, :, 3] = np.where(fest, la[:, :, 3], 0)
    im = im.copy(); im.alpha_composite(Image.fromarray(la))
    return im, dict(winkel=w, schrift=g, anteil=round(100 * anteil), sichtbar=sb, gesamt=gz)


def bauen(quelle, ziel, zeichnung=False, sku=None):
    im = freistellen(quelle)
    im, reste = reste_weg(im, zeichnung=zeichnung, sku=sku)
    vorher = geraetemaske(im)
    im = schatten_setzen(im, **SCHATTEN)
    im, info = wasserzeichen(im)
    im.save(ziel)
    info['geraet_px'] = int(vorher.sum())
    info['reste_entfernt'] = reste
    return info


if __name__ == '__main__':
    import sys, json
    print(json.dumps(bauen(sys.argv[1], sys.argv[2]), ensure_ascii=False))


# ---------------------------------------------------------------------------
#  Kanten-Freistellung und kombinierte Maske (16.12.2026, nachmittags)
# ---------------------------------------------------------------------------
# Stergios meldete weisse Reste und weggeloeschtes Blech. Ursache: Bei manchen
# Herstellerfotos ist Geraeteblech exakt (255,255,255) -- derselbe Wert wie der
# Hintergrund. Ueber die Farbe ist es nicht trennbar, die Information fehlt im
# Foto. Ueber die KANTEN geht es.
#
# Keine der beiden Methoden ist allein gut genug:
#   Farbe  frisst helle Deckel weg (Lenovo SR645), laesst Spiegelungen stehen.
#   Kanten holt die Deckel und laesst Spiegelungen draussen, zerfrisst aber
#          manche Gehaeuse (HPE D3700).
# Darum: Der Umriss kommt von den Kanten, und INNERHALB dieses Umrisses darf
# die Farbmaske ergaenzen. Gemessen an allen 119 Bildern.

def _groesste(maske):
    u = maske.astype(np.uint8)
    n, mark, stat, _ = cv2.connectedComponentsWithStats(u, 8)
    if n <= 1:
        return maske
    return mark == 1 + int(np.argmax(stat[1:, cv2.CC_STAT_AREA]))


def kanten_maske(pfad, c1=10, c2=35, dil=5):
    # 10/35 statt 20/60: bei 20/60 fehlte dem HPE DL365 ein grosses Stueck
    # Deckel, weil die Kante zwischen hellem Blech und weissem Grund zu
    # schwach ist. Noch empfindlicher (6/20) zieht Artefakte herein.
    from scipy.ndimage import binary_fill_holes
    bgr = cv2.imread(pfad, cv2.IMREAD_COLOR)
    h, w = bgr.shape[:2]
    grau = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    k = cv2.Canny(cv2.GaussianBlur(grau, (3, 3), 0), c1, c2)
    k = cv2.dilate(k, np.ones((dil, dil), np.uint8), 1)
    frei = ((k == 0).astype(np.uint8)) * 255
    mm = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(frei, mm, (0, 0), 128)
    innen = (frei != 128) & (k == 0)
    voll = binary_fill_holes(innen | (k > 0))
    voll = _groesste(voll)
    return cv2.erode(voll.astype(np.uint8), np.ones((dil, dil), np.uint8), 1) > 0


def kombimaske(pfad, farb_im):
    ka = kanten_maske(pfad)
    fa = _groesste(geraetemaske(farb_im))
    pts = cv2.findNonZero(ka.astype(np.uint8))
    huelle = np.zeros(ka.shape, np.uint8)
    if pts is not None:
        cv2.fillConvexPoly(huelle, cv2.convexHull(pts), 1)
    return _groesste(ka | (fa & (huelle > 0)))


def glow(im, dicke=26, staerke=0.55, blur=22):
    """Tuerkiser Schein RUND UM die Kontur statt nur darunter.

    Von Stergios am 16.12. gewaehlt (Variante C). Er hebt das Geraet auf dem
    dunklen Menue-Verlauf ab und kaschiert zugleich die letzten unsauberen
    Kanten -- genau seine Ueberlegung beim Vorschlag.
    """
    A = np.array(im)
    a = A[:, :, 3]
    maske = (a > 128).astype(np.uint8) * 255
    gross = cv2.dilate(maske, np.ones((dicke, dicke), np.uint8), 1)
    rand = cv2.GaussianBlur(gross, (0, 0), blur).astype(float)
    rand = np.where(maske > 128, 0, rand)
    rand = (rand * staerke).astype(np.uint8)
    H, W = a.shape
    f = np.zeros((H, W, 4), np.uint8)
    f[:, :, 0], f[:, :, 1], f[:, :, 2] = TUERKIS
    f[:, :, 3] = rand
    g = Image.fromarray(f)
    g.alpha_composite(im)
    return g


def bauen2(quelle, ziel, zeichnung=False):
    """Fassung ab 16.12. nachmittags: kombinierte Maske, Glow statt Schatten."""
    farb_im = freistellen(quelle)
    if zeichnung:
        im, reste = reste_weg(farb_im, zeichnung=True)
        fest = geraetemaske(im)
    else:
        voll = kombimaske(quelle, farb_im)
        rgb = np.array(farb_im)[:, :, :3]
        a = (voll * 255).astype(np.uint8)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        im = Image.fromarray(np.dstack([rgb, a]))
        reste = 0
        fest = voll
    im = glow(im)
    im, info = wasserzeichen(im)
    im.save(ziel)
    info['geraet_px'] = int(fest.sum())
    info['reste_entfernt'] = reste
    return info
