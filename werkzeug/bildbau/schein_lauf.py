# -*- coding: utf-8 -*-
"""Alle Hardware-Bilder auf den reinen Softano-Schein nachziehen.

Muster wie beim Schatten-Durchgang vom 13.12.: Original sichern, oertlich
reparieren, hochladen. Die Staerke des Scheins bleibt unveraendert -- nur der
graugruene Rand wird durch reines Tuerkis ersetzt.
"""
import json, os, subprocess, sys, time
sys.path.insert(0, '/home/claude/hw/bildbau')
from schein_reparieren import reparieren

B = 'https://app.ecwid.com/api/v3/123703327'
TK = open('/home/claude/cards/zugang/token').read().strip()
SICHER = '/home/claude/hw/bild_sicherung_schein'
FERTIG = '/home/claude/hw/bild_schein_neu'
for d in (SICHER, FERTIG):
    os.makedirs(d, exist_ok=True)


def ruf(m, pfad, binaer=None, typ=None, daten=None):
    c = ['curl', '-s', '-w', '\n%{http_code}', '-X', m, B + pfad,
         '-H', 'Authorization: Bearer ' + TK]
    ein = None
    if binaer is not None:
        c += ['-H', 'Content-Type: ' + typ, '--data-binary', '@-']; ein = binaer
    elif daten is not None:
        c += ['-H', 'Content-Type: application/json', '--data-binary', '@-']
        ein = json.dumps(daten).encode()
    r = subprocess.run(c, input=ein, capture_output=True)
    t = r.stdout.decode().rsplit('\n', 1)
    return (int(t[-1]) if t[-1].isdigit() else 0), t[0]


def hole(url, ziel):
    if os.path.exists(ziel) and os.path.getsize(ziel) > 1000:
        return True
    r = subprocess.run(['curl', '-s', '--max-time', '60', url, '-o', ziel],
                       capture_output=True)
    return r.returncode == 0 and os.path.getsize(ziel) > 1000


def produkte():
    alle = []; off = 0
    while True:
        s, t = ruf('GET', '/products?limit=100&offset=%d' % off)
        d = json.loads(t); alle += d.get('items', [])
        if off + 100 >= d.get('total', 0):
            break
        off += 100
    return [p for p in alle if p.get('productClassId') == 46759501]


def lauf(nur=None, schon=()):
    bericht = []
    hw = produkte()
    if nur is not None:
        hw = [p for p in hw if p['sku'] in nur]
    for n, p in enumerate(sorted(hw, key=lambda x: x['sku']), 1):
        sku, pid = p['sku'], p['id']
        if sku in schon:
            continue
        bilder = sorted((p.get('media') or {}).get('images') or [],
                        key=lambda b: b.get('orderBy', 0))
        if len(bilder) != 2:
            bericht.append((sku, 'Bildzahl %d' % len(bilder), 0)); continue
        pfade = []; fehler = None
        for i, b in enumerate(bilder):
            roh = os.path.join(SICHER, '%s_%d.png' % (sku, i + 1))
            neu = os.path.join(FERTIG, '%s_%d.png' % (sku, i + 1))
            try:
                if not hole(b.get('imageOriginalUrl') or b.get('image1500pxUrl'), roh):
                    fehler = 'Download'; break
                e = reparieren(roh, neu)
                if e['ersetzte_bildpunkte'] < 5000:
                    fehler = 'nur %d Bildpunkte ersetzt' % e['ersetzte_bildpunkte']; break
                if e['unterkante'] > 850:
                    fehler = 'Unterkante %d -- Unterschrift als Geraet gelesen' % e['unterkante']; break
                p2 = ist_rein(neu)
                if not (p2 and p2.get('rein')):
                    fehler = 'nach Reparatur nicht rein: %s' % p2; break
                pfade.append(neu)
            except Exception as ex:
                fehler = '%s: %s' % (type(ex).__name__, ex); break
        if fehler:
            bericht.append((sku, fehler, 0)); continue
        s, _ = ruf('POST', '/products/%s/image' % pid,
                   binaer=open(pfade[0], 'rb').read(), typ='image/png')
        if s != 200:
            bericht.append((sku, 'Hauptbild HTTP %s' % s, 0)); continue
        time.sleep(0.4)
        ruf('DELETE', '/products/%s/gallery' % pid)
        time.sleep(0.4)
        s2, _ = ruf('POST', '/products/%s/gallery' % pid,
                    binaer=open(pfade[1], 'rb').read(), typ='image/png')
        bericht.append((sku, 'ok' if s2 == 200 else 'Galerie HTTP %s' % s2,
                        2 if s2 == 200 else 1))
        with open('/home/claude/hw/schein_fortschritt.txt', 'a') as f:
            f.write('%s %s\n' % (sku, bericht[-1][1]))
        time.sleep(0.4)
        if n % 15 == 0:
            time.sleep(6)
    return bericht


# ---------------------------------------------------------------- Pruefung
import numpy as np, cv2
TUERKIS = (35.0, 184.0, 166.0)

def ist_rein(pfad):
    """Ist der Schein reines Tuerkis? Aus dem Rotwert die Deckkraft bestimmen
    und pruefen, ob Gruen und Blau dazu passen."""
    a = cv2.imread(pfad, cv2.IMREAD_COLOR)
    if a is None:
        return None
    rgb = a[:, :, ::-1].astype(float)
    # NUR unterhalb der Geraeteunterkante suchen. Im Geraet selbst gibt es
    # tuerkise und cyanfarbene Stellen (Leuchten, Anschluesse, die Punkte der
    # Zeichnung), die sonst statt des Scheins gefunden werden.
    from schein_reparieren import _unterkante_schaetzen
    unten = _unterkante_schaetzen(rgb)
    ton = rgb[:, :, 1] - rgb[:, :, 0]
    ton[:unten + 3, :] = -99
    ton[900:, :] = -99                       # Schriftzug und Unterschrift
    ton[rgb.min(2) < 180] = -99              # der Schein liegt ueber Weiss
    y, x = np.unravel_index(ton.argmax(), ton.shape)
    r, g, b = rgb[y, x]
    if ton[y, x] < 8:
        return {'rein': None, 'grund': 'kein Schein gefunden'}
    k = (255.0 - r) / (255.0 - TUERKIS[0])
    gsoll = 255.0 - (255.0 - TUERKIS[1]) * k
    bsoll = 255.0 - (255.0 - TUERKIS[2]) * k
    rest = max(abs(g - gsoll), abs(b - bsoll))
    return {'rein': bool(rest < 4.0), 'rest': float(round(rest, 1)), 'punkt': (int(y), int(x)),
            'rgb': (int(r), int(g), int(b)), 'deckkraft': float(round(k, 3))}


def pruefe_bestand(behalte='/tmp/scheinpruef'):
    os.makedirs(behalte, exist_ok=True)
    erg = {}
    for p in sorted(produkte(), key=lambda x: x['sku']):
        b = sorted((p.get('media') or {}).get('images') or [],
                   key=lambda z: z.get('orderBy', 0))
        zeile = []
        for i, bb in enumerate(b):
            z = os.path.join(behalte, '%s_%d.png' % (p['sku'], i + 1))
            if hole(bb.get('imageOriginalUrl') or bb.get('image1500pxUrl'), z):
                zeile.append(ist_rein(z))
            else:
                zeile.append({'rein': None, 'grund': 'Download'})
        erg[p['sku']] = zeile
    return erg
