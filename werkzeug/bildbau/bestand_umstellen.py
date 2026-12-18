# -*- coding: utf-8 -*-
"""Stellt die Schatten aller Hardware-Bilder auf die dezente Stufe um.

Jedes Original wird vorher nach hw/bild_sicherung gespeichert. Bearbeitet
wird nur der Bereich unter der Geraeteunterkante; Wasserzeichen und
Schriftzug bleiben unberuehrt (an Artikel 51107 nachgewiesen).
"""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, '/home/claude/hw/bildbau')
from schatten_abschwaechen import abschwaechen

T = open('/home/claude/cards/zugang/token').read().strip()
B = "https://app.ecwid.com/api/v3/123703327"
SICHER = '/home/claude/hw/bild_sicherung'
ARBEIT = '/home/claude/hw/bild_arbeit'
FERTIG = '/home/claude/hw/bild_umgestellt'
for d in (SICHER, ARBEIT, FERTIG):
    os.makedirs(d, exist_ok=True)


def ruf(method, pfad, daten=None, typ=None):
    r = urllib.request.Request(B + pfad, data=daten, method=method)
    r.add_header("Authorization", "Bearer " + T)
    if typ:
        r.add_header("Content-Type", typ)
    try:
        with urllib.request.urlopen(r) as a:
            return a.status, a.read().decode()[:200]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:200]


def lauf(skus, schon_fertig=()):
    produkte = {x.get('sku'): x for x in
                json.load(open('/home/claude/hw/produkte_nachher.json'))['items']}
    bericht = []
    for n, sku in enumerate(skus, 1):
        if sku in schon_fertig:
            continue
        x = produkte[sku]
        pid = x['id']
        bilder = sorted((x.get('media') or {}).get('images') or [],
                        key=lambda b: b.get('orderBy', 0))
        if not bilder:
            bericht.append((sku, 'ohne Bild', 0)); continue
        pfade = []
        fehler = None
        for i, b in enumerate(bilder):
            u = b.get('imageOriginalUrl')
            roh = os.path.join(SICHER, '%s_%d_original.png' % (sku, i + 1))
            neu = os.path.join(FERTIG, '%s_%d.png' % (sku, i + 1))
            try:
                if not os.path.exists(roh):
                    with urllib.request.urlopen(u, timeout=40) as a:
                        open(roh, 'wb').write(a.read())
                e = abschwaechen(roh, neu)
                if not e.get('bearbeitet'):
                    fehler = 'kein Schatten gefunden'
                pfade.append(neu)
            except Exception as ex:
                fehler = 'Download/Bearbeitung: %s' % ex
                break
            time.sleep(0.25)
        if fehler or len(pfade) != len(bilder):
            bericht.append((sku, fehler or 'unvollstaendig', 0)); continue
        s, _ = ruf("POST", "/products/%d/image" % pid,
                   open(pfade[0], 'rb').read(), "image/png")
        if s != 200:
            bericht.append((sku, 'Hauptbild HTTP %s' % s, 0)); continue
        time.sleep(0.4)
        hoch = 1
        if len(pfade) > 1:
            ruf("DELETE", "/products/%d/gallery" % pid)
            time.sleep(0.4)
            for p in pfade[1:]:
                s2, _ = ruf("POST", "/products/%d/gallery" % pid,
                            open(p, 'rb').read(), "image/png")
                if s2 == 200:
                    hoch += 1
                time.sleep(0.4)
        bericht.append((sku, 'ok', hoch))
        if n % 15 == 0:
            time.sleep(8)
    return bericht
