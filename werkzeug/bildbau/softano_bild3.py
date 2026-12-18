# -*- coding: utf-8 -*-
"""Hardware-Bilder: freistellen, Glow, Wasserzeichen -- dritte Fassung.

Entstanden am 16.12.2026 abends, nachdem Stergios an der zweiten Fassung drei
Fehler fand: der Glow lag nicht rundherum an, die Freistellung liess Fetzen
stehen, und die Schaechte-Zeichnung behielt ihren alten runden Schein, waehrend
der Glow sich um die Bildunterschrift legte.

Die Fehler und ihre Ursachen:

1. GLOW NICHT RUNDHERUM. Nicht der Glow war schuld, sondern die Maske: Beim
   R740xd reichte sie bis zum linken Bildrand (x=0 statt x=63), weil die
   konvexe Huelle Reste des alten Scheins wieder einfing. Wo die Maske am
   Fetzen klebt, kann kein Glow entstehen.
   -> Die Farbmaske darf nur noch Loecher DIREKT AM Geraet fuellen
      (Dilatation 22), nicht irgendwo in der Huelle.

2. FETZEN. Duenne Fortsaetze aus der Kantenerkennung.
   -> ohne_fetzen(): Oeffnen findet den Kern, Dilatieren stellt die Form
      wieder her, der Schnitt mit der Urmaske haelt die Kanten scharf.

3. SCHEINRESTE. Blasse Reste des alten Scheins fielen durch alle Raster.
   -> scheinrest_weg(): rechnet die Kurve 'Tuerkis #23B8A6 auf Weiss' zurueck
      und trifft sie bei jeder Deckkraft.

4. ZEICHNUNG. Alter Schein blieb, Glow lag auf der Unterschrift.
   -> Bei Zeichnungen wird der Schein entfernt, und der Glow umfasst NUR das
      Gehaeuse; die Unterschrift kommt unberuehrt wieder darueber.
"""
import os
import tempfile
from PIL import Image, ImageDraw, ImageFont
import numpy as np, cv2
from scipy.ndimage import binary_fill_holes, median_filter

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
TUERKIS = (35, 184, 166)
GLOW = dict(dicke=26, staerke=0.55, blur=22)
WZ_DECK, WZ_ANTEIL, WZ_HOEHE = 140, 0.80, 0.34


def schrift(groesse, schnitt='Bold'):
    f = ImageFont.truetype(FONT, groesse)
    f.set_variation_by_name(schnitt)          # sonst nimmt PIL den duennsten
    return f


def schein_zu_weiss(bgr, schwelle=11, minhell=190):
    """Den alten tuerkisen Schein im ORIGINAL zu Weiss zurueckrechnen.

    Er wurde als Tuerkis #23B8A6 mit Deckkraft f auf Weiss gezeichnet:
        r = 255 - f*220,  g = 255 - f*71,  b = 255 - f*89
    Punkte auf dieser Kurve, die hell sind, gehoeren zum Schein.

    ⚠ Das ist der entscheidende Schritt. Vorher wurde der Schein NACH dem
    Freistellen entfernt -- und war dort von hellen Geraetedeckeln nicht mehr
    zu unterscheiden: beim HPE DL365 frass die Scheinerkennung 14.973 Punkte
    aus dem Deckel. Vorher angewandt gibt es das Problem nicht: der
    Hintergrund ist danach wieder einheitlich weiss.
    """
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(float)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    f = (255.0 - r) / 220.0
    fehler = np.maximum(np.abs(g - (255.0 - f * 71.0)), np.abs(b - (255.0 - f * 89.0)))
    ist = (f > 0.015) & (f < 0.9) & (fehler < schwelle) & (rgb.mean(2) > minhell)
    aus = rgb.copy()
    aus[ist] = 255.0
    return cv2.cvtColor(aus.astype(np.uint8), cv2.COLOR_RGB2BGR)


def _bereinigt(pfad):
    bgr = cv2.imread(pfad, cv2.IMREAD_COLOR)
    if bgr is None:
        raise IOError('nicht lesbar: ' + pfad)
    return schein_zu_weiss(bgr)


def groesste(maske):
    u = maske.astype(np.uint8)
    n, mark, stat, _ = cv2.connectedComponentsWithStats(u, 8)
    if n <= 1:
        return maske.astype(bool)
    return mark == 1 + int(np.argmax(stat[1:, cv2.CC_STAT_AREA]))


def freistellen(pfad, toleranz=22, bgr=None):
    if bgr is None:
        bgr = _bereinigt(pfad)
    h, w = bgr.shape[:2]
    maske = np.zeros((h + 2, w + 2), np.uint8)
    t = (toleranz,) * 3
    for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if maske[p[1] + 1, p[0] + 1] == 0:
            cv2.floodFill(bgr.copy(), maske, p, 0, t, t,
                          4 | cv2.FLOODFILL_MASK_ONLY
                          | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    hg = maske[1:-1, 1:-1] > 0
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB), ~hg


def kanten_maske(pfad, c1=4, c2=12, dil=5, bgr=None):
    """4/12: Bei 10/35 fehlte elf Geraeten der helle Deckel (HPE DL325/DL365,
    D3700, Lenovo SR645, Fujitsu RX4770 u.a.) -- ihr Blech hat gegen den
    weissen Grund zu wenig Kontrast. Gemessen am DL365: 111.034 Punkte bei
    10/35, 118.307 bei 4/12, der Deckel vollstaendig und ohne Artefakte."""
    if bgr is None:
        bgr = _bereinigt(pfad)
    h, w = bgr.shape[:2]
    grau = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    k = cv2.dilate(cv2.Canny(cv2.GaussianBlur(grau, (3, 3), 0), c1, c2),
                   np.ones((dil, dil), np.uint8), 1)
    frei = ((k == 0).astype(np.uint8)) * 255
    mm = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(frei, mm, (0, 0), 128)
    voll = binary_fill_holes(((frei != 128) & (k == 0)) | (k > 0))
    voll = groesste(voll)
    return cv2.erode(voll.astype(np.uint8), np.ones((dil, dil), np.uint8), 1) > 0


def scheinrest_weg(maske, rgb):
    r = rgb[:, :, 0].astype(float); g = rgb[:, :, 1].astype(float); b = rgb[:, :, 2].astype(float)
    f = (255.0 - r) / 220.0
    fehler = np.maximum(np.abs(g - (255.0 - f * 71.0)), np.abs(b - (255.0 - f * 89.0)))
    return maske & ~((f > 0.015) & (f < 0.85) & (fehler < 11))


def ohne_fetzen(maske, kern=17):
    """Duenne Fortsaetze aus der Kantenerkennung entfernen.

    Oeffnen findet den Kern, Dilatieren stellt die Form wieder her, der
    Schnitt mit der Urmaske haelt die Kanten scharf.

    ⚠ Selbstkorrigierend seit 16.12.: Bei flachen Geraeten mit sehr hellem
    Deckel (Lenovo SR630/SR645/SR650 V2) haengt die dunkle Front nur duenn am
    Deckel; ein Oeffnen mit 17 trennte sie ab -- beim SR645 fehlten 100 von
    254 Zeilen. Kostet das Oeffnen mehr als ein Zehntel der Flaeche ODER der
    Hoehe, hat es Geraet abgetrennt statt Fetzen: dann mit kleinerem Kern
    erneut.
    """
    ys0, _ = np.where(maske)
    if not len(ys0):
        return maske
    f0, h0 = int(maske.sum()), ys0.max() - ys0.min()
    erg = maske
    for k in (kern, 11, 7, 5):
        u = maske.astype(np.uint8)
        kk = cv2.morphologyEx(u, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
        kk = groesste(kk > 0).astype(np.uint8)
        zurueck = cv2.dilate(kk, np.ones((k + 6, k + 6), np.uint8), 1) > 0
        erg = groesste(maske & zurueck)
        if not erg.any():
            continue
        ys, _ = np.where(erg)
        if int(erg.sum()) >= 0.90 * f0 and (ys.max() - ys.min()) >= 0.90 * h0:
            return erg
    return erg


def geraetemaske(pfad):
    """Der Schein ist schon im Original zu Weiss gerechnet (siehe
    schein_zu_weiss), darum braucht es hier keine Sonderbehandlung mehr.
    Umriss von den Kanten, Loecher direkt am Geraet von der Farbmaske."""
    bgr = _bereinigt(pfad)
    rgb, nichtweiss = freistellen(pfad, bgr=bgr)
    ka = kanten_maske(pfad, bgr=bgr)
    nah = cv2.dilate(ka.astype(np.uint8), np.ones((22, 22), np.uint8), 1) > 0
    voll = binary_fill_holes(groesste(ka | (nichtweiss & nah)))
    voll = oberkante_glaetten(ohne_fetzen(voll))
    voll = taeler_fuellen(voll)
    voll = helle_reste_unten(voll, rgb)
    voll = boden_weg(voll, rgb)
    return rgb, groesste(voll)


def boden_weg(maske, rgb, dunkel=200, hell=222):
    """Hellen Studioboden unter dem Geraet entfernen.

    Viele Rack-Fotos stehen auf einer hellgrauen Flaeche, die beim Freistellen
    als Sockel stehen bleibt (Lenovo SR650, HPE DL380). Je Spalte die unterste
    DUNKLE Geraetezeile suchen; nur was darunter liegt UND hell ist, faellt weg.
    Dunkles Material bleibt immer stehen, darum schneidet die Regel kein Geraet
    an -- an Towern mit Fuss (Dell T640, Fujitsu TX2550) gegengeprueft.
    """
    grau = rgb.astype(float).mean(2)
    H, W = maske.shape
    weg = np.zeros(maske.shape, bool)
    for x in range(W):
        sp = np.where(maske[:, x])[0]
        if not len(sp):
            continue
        d = sp[grau[sp, x] < dunkel]
        if not len(d):
            continue
        rest = sp[sp > d.max()]
        weg[rest[grau[rest, x] > hell], x] = True
    m = maske & ~weg
    return groesste(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN,
                                     np.ones((7, 7), np.uint8)) > 0)


def helle_reste_unten(maske, rgb, ab=0.80, hell=232):
    """Weisse Flaechen unter dem Geraet entfernen -- der Studioboden unter
    Tower-Fuessen (HPE ML350, Dell T640, T440).

    Sehr eng gefasst: nur sehr helle Punkte (>232) und nur im untersten
    Fuenftel. Zwei fruehere, breitere Regeln haben Geraete angeschnitten.
    An Towern ohne solchen Rest (Fujitsu TX2550, Dell T630) gegengeprueft:
    unveraendert.
    """
    ys, _ = np.where(maske)
    if not len(ys):
        return maske
    grenze = ys.min() + int((ys.max() - ys.min()) * ab)
    unten = np.zeros(maske.shape, bool)
    unten[grenze:, :] = True
    grau = rgb.astype(float).mean(2)
    return maske & ~(maske & unten & (grau > hell))


def taeler_fuellen(maske, fenster=320, max_tief=0.45):
    """Kerben in der Oberkante schliessen.

    Beim HPE DL180 ist ein Lichtreflex auf dem Deckel exakt reinweiss; dort
    klafft eine 250 px breite, 79 px tiefe Kerbe. Die Median-Glaettung greift
    nicht, weil ihr Fenster schmaler ist als die Kerbe.

    Der Unterschied zwischen Kerbe und echtem Randabfall: eine Kerbe hat links
    UND rechts eine hoehere Kante, ein perspektivischer Abfall nur auf einer
    Seite. Darum je Spalte das Minimum links und das Minimum rechts nehmen und
    das GROESSERE als Ziel -- Raender bleiben unberuehrt.

    An Rack- und Tower-Geraeten quer durch den Bestand gegengeprueft:
    hoechstens 322 px Veraenderung, keine Beschaedigung.
    """
    ys, xs = np.where(maske)
    if not len(ys):
        return maske
    breite, hoehe = xs.max() - xs.min(), ys.max() - ys.min()
    if breite < 2 * hoehe:
        return maske
    H, W = maske.shape
    ob = np.full(W, -1, int)
    for x in range(W):
        sp = np.where(maske[:, x])[0]
        if len(sp):
            ob[x] = sp[0]
    g = np.where(ob >= 0)[0]
    if len(g) < 100:
        return maske
    v = ob[g].astype(float)
    n = len(v)
    f = min(fenster, n)
    li = np.array([v[max(i - f, 0):i + 1].min() for i in range(n)])
    re = np.array([v[i:min(i + f + 1, n)].min() for i in range(n)])
    ziel = np.maximum(li, re)
    neu = maske.copy()
    grenze = max_tief * hoehe
    for i, x in enumerate(g):
        z, ist = int(ziel[i]), ob[x]
        if 0 < ist - z <= grenze:
            neu[z:ist, x] = True
    return binary_fill_holes(neu)


def oberkante_glaetten(maske, fenster=301, max_sprung=300):
    """Einbuchtungen in der Oberkante schliessen.

    Wo das Deckelblech fast reinweiss ist, findet auch die empfindlichste
    Kantenerkennung nichts -- beim HPE DL365 und dem D3600 klaffen dort
    Einkerbungen. Die Oberkante eines Rack-Geraets verlaeuft aber glatt.
    Darum: je Spalte die oberste Maskenzeile mit dem Median der Nachbarschaft
    vergleichen und Einbuchtungen auffuellen.

    ⚠ Nur bei flachen Geraeten (Breite groesser als doppelte Hoehe). Bei einem
    Tower wuerde das einen Griff oder eine Mulde im Deckel zuschmieren.
    """
    ys, xs = np.where(maske)
    if not len(ys):
        return maske
    breite, hoehe = xs.max() - xs.min(), ys.max() - ys.min()
    if breite < 2 * hoehe:
        return maske
    H, W = maske.shape
    oben = np.full(W, -1, int)
    for x in range(W):
        sp = np.where(maske[:, x])[0]
        if len(sp):
            oben[x] = sp[0]
    gueltig = np.where(oben >= 0)[0]
    if len(gueltig) < 50:
        return maske
    glatt = median_filter(oben[gueltig].astype(float), size=fenster, mode='nearest')
    neu = maske.copy()
    for i, x in enumerate(gueltig):
        ziel, ist = int(glatt[i]), oben[x]
        if 0 < ist - ziel <= max_sprung:
            neu[ziel:ist, x] = True
    return binary_fill_holes(neu)


def alpha_bauen(rgb, maske, schrumpf=2, weiss=250.0, voll=205.0, zone=5,
                mindest=0.80):
    """Weissen Saum entfernen und die Kante weich auslaufen lassen.

    Eine binaere Maske plus Weichzeichnen nimmt Hintergrundweiss mit: beim
    R740xd stand bei y=536 ein Punkt (232,233,237) noch zu 81 Prozent deckend
    in der Maske. Dieser Saum ueberdeckte seitlich den Glow -- deshalb sah er
    aus, als laege er nur oben und unten an.

    Schrumpfen um 2 Punkte nimmt den Saum (heller Randanteil faellt von 22 auf
    4 Prozent, Flaechenverlust 1,6 Prozent); bei 3 geht sichtbar Geraet weg.
    ⚠ Mindestdeckkraft seit 16.12.: Die weiche Kante richtet sich nach der
    Helligkeit, und ein fast weisser Serverdeckel (Lenovo SR645/SR650 V2,
    Fujitsu RX1330) liegt bei 250+ -- er wurde dadurch halb durchsichtig, das
    Tuerkis schien hindurch. Bei einem flachen Geraet ist der Deckel nur ein
    schmaler Streifen und faellt fast ganz in die Randzone. Darum darf nur der
    aeusserste Saum (5 Punkte) ganz auslaufen; weiter innen bleiben mindestens
    80 Prozent Deckkraft.
    """
    m = maske.astype(np.uint8)
    if schrumpf:
        m = cv2.erode(m, np.ones((2 * schrumpf + 1,) * 2, np.uint8), 1)
    kern = m > 0
    innen = cv2.erode(m, np.ones((2 * zone + 1,) * 2, np.uint8), 1) > 0
    grau = rgb.astype(float).mean(2)
    weich = np.clip((weiss - grau) / (weiss - voll), 0.0, 1.0)
    saum = cv2.erode(m, np.ones((5, 5), np.uint8), 1) > 0
    weich = np.where(saum, np.maximum(weich, mindest), weich)
    alpha = np.where(innen, 1.0, np.where(kern, weich, 0.0))
    return cv2.GaussianBlur((alpha * 255).astype(np.uint8), (3, 3), 0), kern


def glow(im, dicke=GLOW['dicke'], staerke=GLOW['staerke'], blur=GLOW['blur'], maske=None):
    A = np.array(im)
    a = A[:, :, 3]
    basis = (maske if maske is not None else (a > 128)).astype(np.uint8) * 255
    gross = cv2.dilate(basis, np.ones((dicke, dicke), np.uint8), 1)
    rand = cv2.GaussianBlur(gross, (0, 0), blur).astype(float)
    rand = np.where(basis > 128, 0, rand)
    H, W = a.shape
    f = np.zeros((H, W, 4), np.uint8)
    f[:, :, 0], f[:, :, 1], f[:, :, 2] = TUERKIS
    f[:, :, 3] = (rand * staerke).astype(np.uint8)
    g = Image.fromarray(f)
    g.alpha_composite(im)
    return g


def _wz_lage(groesse_fest, winkel, deck, anteil, hoehenanteil, grau=None):
    fest = groesse_fest
    ys, xs = np.where(fest)
    ymin, ymax = ys.min(), ys.max(); gh = ymax - ymin
    a, b = ymin + gh // 3, ymin + 2 * gh // 3
    rr = [(np.where(fest[y])[0].min(), np.where(fest[y])[0].max())
          for y in range(a, b + 1) if fest[y].any()] or [(xs.min(), xs.max())]
    lx = int(np.median([p[0] for p in rr])); rx = int(np.median([p[1] for p in rr]))
    bw = rx - lx
    txt = 'softano.eu'; g = 20; f = schrift(g)
    while g < 400:
        nf = schrift(g + 2); bb = nf.getbbox(txt)
        if ((bb[2] - bb[0]) * (0.87 if winkel else 1.0) > bw * anteil
                or (bb[3] - bb[1]) * (1.6 if winkel else 1.0) > gh * hoehenanteil):
            break
        g += 2; f = nf
    bb = f.getbbox(txt)
    t = Image.new('RGBA', (bb[2] - bb[0] + 24, bb[3] - bb[1] + 24), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((12 - bb[0], 12 - bb[1]), txt, font=f, fill=(255, 255, 255, deck))
    if winkel:
        t = t.rotate(winkel, expand=True, resample=Image.BICUBIC)
    px = lx + (bw - t.width) // 2
    tm = np.array(t)[:, :, 3] > 0
    H, W = fest.shape
    hoch, tief = max(ymin, 0), min(ymax - t.height, H - t.height)
    kand = ([max(min((a + b) // 2 - t.height // 2, H - t.height), 0)] if tief < hoch
            else list(np.linspace(hoch, tief, 13).astype(int)))
    # Bei gleich guter Ueberdeckung gewinnt die DUNKLERE Stelle: die Schrift ist
    # weiss, auf einem hellen Serverdeckel verschwindet sie fast. Darum zaehlt
    # zuerst, wie viel vom Schriftzug auf dem Geraet liegt, und danach, wie
    # dunkel der Untergrund dort ist.
    bestes = None
    for py in kand:
        fs = fest[py:py + t.height, max(px, 0):max(px, 0) + t.width]
        tmz = tm[:fs.shape[0], :fs.shape[1]] if fs.shape != tm.shape else tm
        if tmz.size == 0:
            continue
        tr = int((tmz & fs).sum())
        anteil_voll = tr / max(int(tmz.sum()), 1)
        if grau is not None:
            gz = grau[py:py + t.height, max(px, 0):max(px, 0) + t.width]
            gzm = gz[:tmz.shape[0], :tmz.shape[1]]
            dunkel = -float(gzm[tmz[:gzm.shape[0], :gzm.shape[1]]].mean()) if gzm.size else 0.0
        else:
            dunkel = 0.0
        punkte = (round(anteil_voll, 3), dunkel)
        if bestes is None or punkte > bestes[0]:
            bestes = (punkte, py)
    py = bestes[1] if bestes else (a + b) // 2 - t.height // 2
    lage = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    lage.alpha_composite(t, (px, py))          # paste rechnet das Alpha doppelt
    la = np.array(lage)
    return la, int(((la[:, :, 3] > 0) & fest).sum()), int((la[:, :, 3] > 0).sum()), g


def wasserzeichen(im, fest):
    grau = np.array(im.convert('RGB')).astype(float).mean(2)
    erg = {}
    for w in (30, 0):
        la, sb, gz, g = _wz_lage(fest, w, WZ_DECK, WZ_ANTEIL, WZ_HOEHE, grau)
        erg[w] = (sb / max(gz, 1), la, g)
    taugt = [w for w in (30, 0) if erg[w][0] >= 0.98]
    if not taugt:
        for ab in (0.70, 0.60, 0.50, 0.42, 0.34):
            for hb in (0.30, 0.26, 0.22, 0.18):
                for w in (0, 30):
                    la, sb, gz, g = _wz_lage(fest, w, WZ_DECK, ab, hb, grau)
                    if sb / max(gz, 1) >= 0.98:
                        erg[w] = (sb / max(gz, 1), la, g); taugt = [w]; break
                if taugt: break
            if taugt: break
    if not taugt:
        taugt = [max(erg, key=lambda w: erg[w][0])]
    w = max(taugt, key=lambda x: (erg[x][2], 1 if x else 0))
    anteil, la, g = erg[w]
    la[:, :, 3] = np.where(fest, la[:, :, 3], 0)
    im = im.copy(); im.alpha_composite(Image.fromarray(la))
    return im, dict(winkel=w, schrift=g, anteil=round(100 * anteil))


def schon_frei(quelle, rand=880):
    """Quellen, die der Hersteller bereits freigestellt liefert (RGBA mit
    echter Transparenz): der Alphakanal IST die Maske, Freistellen entfaellt.
    Gibt (rgb, maske) auf 1000x1000 zurueck, sonst None."""
    im = Image.open(quelle)
    # ⚠ Nicht nur RGBA: ein Palette-PNG (mode 'P') traegt seine Transparenz
    # in der Palette, ein 'LA' im zweiten Kanal. Beide wurden hier frueher
    # abgewiesen und liefen in auf_leinwand, wo convert('RGB') durchsichtige
    # Stellen SCHWARZ faerbt -- am 17.12.2026 kam der DL380p Gen8 (51102)
    # darum mit schwarzem Hintergrund heraus.
    if im.mode not in ('RGBA', 'LA', 'P'):
        return None
    if im.mode != 'RGBA':
        if im.mode == 'P' and 'transparency' not in im.info:
            return None
        im = im.convert('RGBA')
    a = np.array(im)[:, :, 3]
    if (a < 128).mean() < 0.02:           # praktisch undurchsichtig: normale Quelle
        return None
    ys, xs = np.where(a > 8)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    w, h = im.size
    k = float(rand) / max(w, h)
    im = im.resize((max(int(w * k), 1), max(int(h * k), 1)), Image.LANCZOS)
    lein = Image.new('RGBA', (1000, 1000), (255, 255, 255, 0))
    lein.paste(im, ((1000 - im.size[0]) // 2, (1000 - im.size[1]) // 2))
    A = np.array(lein)
    rgb = A[:, :, :3].copy()
    rgb[A[:, :, 3] < 8] = 255             # voll durchsichtige Stellen auf Weiss
    return rgb, A[:, :, 3]


def auf_leinwand(quelle, rand=880):
    """Jede Quelle ohne echte Transparenz auf eine weisse 1000x1000-Leinwand
    bringen, Geraet zentriert, laengste Seite `rand`.

    ⚠ Warum das hier noetig ist: schon_frei() normiert nur RGBA-Quellen mit
    Transparenz. Alle uebrigen liefen frueher in Originalgroesse durch die
    ganze Pipeline und kamen in ihrer Quellgroesse heraus -- am 17.12.2026
    waren das 9 von 57 Bildern (500x173 bis 1983x1983). Derselbe Fehler war
    schon einmal bei 51309 aufgetreten und damals nur im Einzelfall
    nachkorrigiert worden, nicht an der Wurzel. Der Shop braucht aber
    ueberall 1000x1000, sonst stehen die Geraete in den Kacheln
    unterschiedlich gross.
    Die Leinwand ist WEISS und nicht durchsichtig: bei diesen Quellen ist
    Weiss der Hintergrund, den das Freistellen danach erst entfernt.
    Gibt den Pfad einer Datei zurueck, die weiterverarbeitet werden kann --
    die Quelle selbst bleibt unberuehrt."""
    im = Image.open(quelle)
    # ⚠ Erst auf Weiss setzen, dann nach RGB: convert('RGB') allein macht
    # durchsichtige Stellen schwarz, nicht weiss.
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        u = Image.new('RGBA', im.size, (255, 255, 255, 255))
        u.alpha_composite(im)
        im = u.convert('RGB')
    else:
        im = im.convert('RGB')
    g = np.array(im.convert('L'))
    nw = g < 244                                  # alles, was nicht Hintergrund ist
    if not nw.any():
        return quelle
    ys, xs = np.where(nw)
    im = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    w, h = im.size
    k = float(rand) / max(w, h)
    im = im.resize((max(int(w * k), 1), max(int(h * k), 1)), Image.LANCZOS)
    lein = Image.new('RGB', (1000, 1000), (255, 255, 255))
    lein.paste(im, ((1000 - im.size[0]) // 2, (1000 - im.size[1]) // 2))
    ziel = os.path.join(tempfile.mkdtemp(prefix='lein-'), 'quelle.png')
    lein.save(ziel)
    return ziel


def bauen_foto(quelle, ziel):
    frei = schon_frei(quelle)
    if frei is None:
        quelle = auf_leinwand(quelle)
    if frei is not None:
        rgb, a = frei
        fest = a > 128
        im = Image.fromarray(np.dstack([rgb, a]))
        im = glow(im, maske=fest)
        im, info = wasserzeichen(im, fest)
        im.save(ziel)
        info['geraet_px'] = int(fest.sum())
        return info
    rgb, roh = geraetemaske(quelle)
    a, fest = alpha_bauen(rgb, roh)
    im = Image.fromarray(np.dstack([rgb, a]))
    im = glow(im, maske=fest)
    im, info = wasserzeichen(im, fest)
    im.save(ziel)
    info['geraet_px'] = int(fest.sum())
    return info


def bauen_zeichnung(quelle, ziel):
    """Die Zeichnung hat eine Bildunterschrift, die weder Glow noch
    Wasserzeichen bekommen darf, und einen alten runden Schein, der weg muss."""
    bgr = _bereinigt(quelle)
    rgb, ohne = freistellen(quelle, bgr=bgr)
    gehaeuse = groesste(ohne)
    ys, _ = np.where(gehaeuse)
    unterschrift = ohne.copy()
    unterschrift[:ys.max() + 1, :] = False     # alles unter dem Gehaeuse
    # Der alte tuerkise softano.eu-Schriftzug unten links faellt weg; das
    # grosse Wasserzeichen reicht. Er sitzt bei y 935-953, die Unterschrift
    # endet bei 912 -- Grenze deshalb 925.
    unterschrift[925:, :] = False
    sichtbar = gehaeuse | unterschrift
    a = cv2.GaussianBlur((sichtbar * 255).astype(np.uint8), (3, 3), 0)
    im = Image.fromarray(np.dstack([rgb, a]))
    im = glow(im, maske=gehaeuse)               # NUR um das Gehaeuse
    im, info = wasserzeichen(im, gehaeuse)
    im.save(ziel)
    info['geraet_px'] = int(gehaeuse.sum())
    return info
