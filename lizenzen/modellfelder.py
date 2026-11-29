# -*- coding: utf-8 -*-
"""Erzeugt die Auswahlfelder je Modell fuer den Konfigurator im Browser.

Quelle ist konfigurator.py, das die Felder aus den Herstellerdaten ableitet -
Prozessoren, Arbeitsspeicherstufen, Laufwerksvarianten, Controller, Netzteile,
Grafikkarten. Nichts davon ist hier noch einmal gepflegt; wer die Technikdaten
aendert, aendert auch diese Datei beim naechsten Lauf.

Geschluesselt nach Artikelnummer, weil der Konfigurator auf der Produktseite
nur die Artikelnummer sicher lesen kann.
"""
import datetime, io, json, os, sys

sys.path.insert(0, '/home/claude/cards/hardware')
sys.path.insert(0, '/home/claude/cards/hardware/bild')
import bauen as B
import konfigurator as K
import ecwid_anlegen as E
import front
from modelle import ALLE

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'modellfelder.json')


def _kerne_stufen(d):
    """Sinnvolle Kernzahlen je Prozessor fuer die Auswahl.

    Microsoft lizenziert nach Kernen, deshalb ist das die wichtigste Zahl im
    ganzen Formular. Obergrenze ist die vom Hersteller angegebene; darunter
    die ueblichen Stufen, damit der Kunde den Lizenzsprung sieht.
    """
    hoechstens = ((d.get('cpu') or {}).get('max_kerne')) or 0
    stufen = [4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 40, 48, 56, 64]
    raus = [s for s in stufen if s <= hoechstens]
    if hoechstens and hoechstens not in raus:
        raus.append(hoechstens)
    return raus


def felder(m):
    d = B.TECHNIK[m]
    i = B.IDENT[m]
    roh = K.felder(m)
    raus = {}
    for f in roh:
        raus[f['feld']] = f['werte']
    gez, zoll, toplader = front.beschreibung(i, d)
    return {
        'modell': m,
        'name': {lg: E.name(m, lg) for lg in ('de', 'en', 'el')},
        'hersteller': i['hersteller'],
        'bauform': i['bauform'],
        'sockel': d.get('sockel') or 0,
        'kerne': _kerne_stufen(d),
        'cpu_familien': (d.get('cpu') or {}).get('familien') or [],
        'speicher_gb': raus.get('arbeitsspeicher_gb') or [],
        'speicher_max_gb': d.get('speicher_max_gb'),
        'laufwerke': raus.get('laufwerke') or [],
        'schaechte_vorn': {'anzahl': gez, 'zoll': zoll, 'toplader': toplader},
        'controller': raus.get('controller') or [],
        'netzteile': raus.get('netzteile') or [],
        'beschleuniger': raus.get('beschleuniger') or [],
    }


def bauen():
    datei = {'stand': datetime.date.today().isoformat(), 'modelle': {}}
    for e in ALLE:
        m = e[0]
        datei['modelle'][E.NUMMER[m]] = felder(m)
    io.open(ZIEL, 'w', encoding='utf-8').write(
        json.dumps(datei, ensure_ascii=False, indent=0, sort_keys=True))
    return datei


if __name__ == '__main__':
    d = bauen()
    n = len(d['modelle'])
    print('Geschrieben: %s  (%d Modelle, %.1f KB)' % (ZIEL, n, os.path.getsize(ZIEL)/1024))
    ohne_kerne = [k for k, v in d['modelle'].items() if not v['kerne']]
    ohne_ram = [k for k, v in d['modelle'].items() if not v['speicher_gb']]
    print('ohne Kernstufen: %d   ohne Speicherstufen: %d' % (len(ohne_kerne), len(ohne_ram)))
    bsp = d['modelle']['50118']
    print('\nBeispiel 50118 — %s' % bsp['name']['de'])
    print('   Sockel %s · Kerne %s' % (bsp['sockel'], bsp['kerne']))
    print('   Speicher %s (max %s GB)' % (bsp['speicher_gb'], bsp['speicher_max_gb']))
    print('   Controller %s' % (bsp['controller'][:4]))
    print('   Laufwerksvarianten %d' % len(bsp['laufwerke']))
