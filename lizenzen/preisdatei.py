# -*- coding: utf-8 -*-
"""Erzeugt die Preisdatei fuer den Anfrage-Konfigurator.

Warum es diese Datei gibt
-------------------------
Der Konfigurator laeuft im Browser des Kunden und muss Lizenzpreise rechnen.
Zwei naheliegende Wege sind beide falsch:

  * Den Ecwid-Zugangsschluessel in die Seite legen - der Schluessel gehoert
    niemals in etwas, das ein Kunde laedt.
  * Preise fest ins Skript schreiben - sie veralten. Genau daran krankt der
    alte Lizenzberater: 141 Eintraege mit Nettopreisen vom Juni, waehrend der
    Katalog inzwischen 204 aktive Produkte fuehrt.

Deshalb: diese Datei liest den Katalog hier mit dem geheimen Schluessel und
schreibt eine kleine oeffentliche Preisdatei, die ueber jsDelivr ausgeliefert
wird - wie die Datenblaetter.

Alles wird aus den PRODUKTMERKMALEN abgeleitet, nichts an Artikelnummern
festgemacht. Kommen spaeter gebrauchte Zugriffslizenzen dazu, nimmt der
Rechner sie von selbst auf, ohne dass hier eine Zeile geaendert wird.

Sicherung
---------
Aendert sich ein Preis gegenueber der letzten Datei um mehr als 15 Prozent,
wird NICHT geschrieben, sondern gemeldet. Dieselbe Sperre wie bei den
ServerMall-Einstiegspreisen.
"""
import datetime, io, json, os, re, sys, urllib.request

LADEN = '123703327'
WURZEL = 'https://app.ecwid.com/api/v3/%s' % LADEN
HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, 'lizenzpreise.json')
SPERRE = 0.15                      # mehr Abweichung wird gemeldet, nicht geschrieben
RABATT_B2B = 0.00                  # Die Rechner zeigen denselben Preis wie
                                   # der Shop. Ein Nachlass wird im Angebot
                                   # verhandelt, nicht vorab ausgewiesen.
MWST = 0.24                        # griechische MwSt.; der Laden fuehrt
                                   # Bruttopreise (pricesIncludeTax=True),
                                   # deshalb steht netto hier daneben

# Nummernkreise der Microsoft-Lizenzen. 6xxxx (Proxmox, Acronis, Veeam, VMware)
# kommen spaeter dazu - die rechnen nicht nach Kernen und brauchen keine Logik.
KREISE = ('30', '31', '32', '33')

# Der Schluessel steht in einer Umgebungsvariablen oder in einer Datei
# ausserhalb des Repos. Er gehoert niemals in eine Datei, die veroeffentlicht
# wird - und erst recht nicht in die Preisdatei, die der Browser laedt.
_T = os.environ.get('SOFTANO_ECWID_TOKEN') or io.open(
    os.environ.get('SOFTANO_ECWID_TOKEN_DATEI', '/home/claude/cards/zugang/token'),
    encoding='utf-8').read().strip()


def _ruf(weg):
    a = urllib.request.Request(WURZEL + weg)
    a.add_header('Authorization', 'Bearer %s' % _T)
    with urllib.request.urlopen(a, timeout=120) as r:
        return json.loads(r.read().decode('utf-8'))


def katalog():
    raus, weg = [], 0
    felder = ('items(id,sku,name,nameTranslated,price,compareToPrice,'
              'enabled,url,attributes(name,value)),total')
    while True:
        d = _ruf('/products?limit=100&offset=%d&responseFields=%s' % (weg, felder))
        raus += d['items']
        weg += 100
        if weg >= d['total']:
            return raus


# ------------------------------------------------------------------ ableiten
_MENGE = re.compile(r'(\d+)\s*(Cores?|Users?|Devices?)', re.I)
_VARIANTE = re.compile(r'(\d+)\s*-?\s*Core', re.I)
_EDITIONEN = ('Standard', 'Datacenter', 'Enterprise', 'Essentials')

# Mindestkernzahl je Produktfamilie und ob es eine Grundlizenz gibt.
#   Windows Server: mindestens 16 Kerne, eine Grundlizenz plus Add-Ons.
#   SQL Server:     mindestens  4 Kerne, nur 2-Core-Pakete, keine Grundlizenz.
REGEL = {'Windows Server': {'mindestens': 16, 'grundlizenz': True},
         'SQL Server':     {'mindestens':  4, 'grundlizenz': False}}


def _menge(m):
    """Stueckzahl eines Bausteins: Kerne, Nutzer oder Geraete.

    Erst das Merkmal 'License quantity' (bei 115 von 131 gepflegt), sonst die
    'Variant' - dort steht sie als 'Standard - 24-Core' oder
    'Datacenter - 16-Core Add-On'. Bleibt beides leer, ist es eine Sonderform
    (Essentials, SQL Server im Server+CAL-Modell) und wird als solche gefuehrt.
    """
    t = m.get('License quantity') or ''
    g = _MENGE.search(t)
    if g:
        return int(g.group(1))
    g = _VARIANTE.search(m.get('Variant') or '')
    return int(g.group(1)) if g else None


def _edition(m, hergeleitet):
    """Edition, notfalls aus der Variante.

    Bei 16 Lizenzprodukten fehlt das Merkmal 'Edition' im Shop. Die
    'Variant' traegt sie dort zuverlaessig als 'Standard - 2-Core Add-On'
    oder 'Enterprise - 2-Core'. Ohne diesen Rueckfall fielen genau diese
    16 aus der Rechnung - darunter die gebrauchten 2022er-Add-Ons, womit
    bei 32 Kernen faelschlich eine Neulizenz empfohlen worden waere.
    """
    e = m.get('Edition')
    if e:
        return e, False
    v = m.get('Variant') or ''
    for kandidat in _EDITIONEN:
        if v.startswith(kandidat):
            hergeleitet.append('Edition')
            return kandidat, True
    return '', False


def _art(m, hergeleitet):
    """kern | cal_nutzer | cal_geraet | server

    'Licensing' steht bei denselben 16 Produkten falsch auf 'Per device' -
    auch bei einem 2-Core-Add-On. Wo die Variante eine Kernzahl nennt,
    gilt deshalb die Variante.
    """
    v = m.get('Variant') or ''
    if _VARIANTE.search(v):
        if not (m.get('Licensing') or '').lower().startswith('per core'):
            hergeleitet.append('Lizenzierung')
        return 'kern'
    if v.strip() in ('Standard Edition', 'Essentials'):
        # SQL Server im Server+CAL-Modell und Windows Server Essentials:
        # Serverlizenz ohne Kernzahl.
        return 'server'
    lz = (m.get('Licensing') or '').lower()
    if 'core' in lz:
        return 'kern'
    if 'user' in lz:
        return 'cal_nutzer'
    if 'device' in lz:
        return 'cal_geraet'
    return 'unbekannt'


def baustein(p):
    m = {a.get('name'): a.get('value') for a in (p.get('attributes') or [])}
    # Beide Schreibweisen nebeneinander fuehren. Die Merkmale heissen seit
    # Dezember 2026 'License ...'; aeltere Staende und fremde Importe koennen
    # noch 'Licence ...' tragen. So findet jede Abfrage ihren Wert, egal
    # welche Schreibweise gerade im Laden steht.
    for _k in list(m):
        if _k and 'Licence' in _k:
            m.setdefault(_k.replace('Licence', 'License'), m[_k])
        elif _k and 'License' in _k:
            m.setdefault(_k.replace('License', 'Licence'), m[_k])
    if m.get('Manufacturer') != 'Microsoft':
        return None
    hergeleitet = []
    menge = _menge(m)
    if menge is not None and not m.get('License quantity'):
        hergeleitet.append('Menge')
    variante = m.get('Variant') or ''
    edition, _ = _edition(m, hergeleitet)
    art = _art(m, hergeleitet)
    familie = m.get('Product family') or ''
    return {
        'sku': p['sku'],
        # Die interne Ecwid-Nummer. Ecwid.Cart.addProduct() verlangt sie;
        # die Artikelnummer (sku) nimmt es nicht an.
        'id': p['id'],
        'preis': round(float(p['price']), 2),
        'preis_netto': round(float(p['price']) / (1 + MWST), 2),
        'streichpreis': (round(float(p['compareToPrice']), 2)
                         if p.get('compareToPrice') else None),
        'streichpreis_netto': (round(float(p['compareToPrice']) / (1 + MWST), 2)
                               if p.get('compareToPrice') else None),
        'zustand': 'gebraucht' if m.get('Condition') == 'Pre-Owned' else 'neu',
        'kanal': m.get('License channel') or '',
        'familie': familie,
        'version': m.get('Version') or '',
        'edition': edition,
        'art': art,
        'menge': menge,
        'zusatz': 'add-on' in variante.lower(),
        'sonderform': art == 'server' or menge is None,
        'hergeleitet': hergeleitet,
        'name': {lg: (p.get('nameTranslated') or {}).get(lg) or p['name']
                 for lg in ('de', 'en', 'el')},
        'pfad': (p.get('url') or '').replace('https://softano.eu', ''),
    }


# ------------------------------------------------------------------ Sicherung
def pruefen(neu, alt):
    """Gibt die Bausteine zurueck, deren Preis sich zu stark bewegt hat."""
    if not alt:
        return []
    vorher = {b['sku']: b['preis'] for b in alt.get('bausteine', [])}
    auffaellig = []
    for b in neu:
        v = vorher.get(b['sku'])
        if not v:
            continue
        if abs(b['preis'] - v) / v > SPERRE:
            auffaellig.append((b['sku'], v, b['preis'], b['name']['de']))
    return auffaellig


def bauen(trotzdem=False):
    roh = katalog()
    lz = [p for p in roh if p.get('enabled') and (p.get('sku') or '')[:2] in KREISE]
    neu = [b for b in (baustein(p) for p in lz) if b]
    neu.sort(key=lambda b: b['sku'])

    alt = None
    if os.path.exists(ZIEL):
        alt = json.load(io.open(ZIEL, encoding='utf-8'))
    auffaellig = pruefen(neu, alt)
    if auffaellig and not trotzdem:
        print('NICHT GESCHRIEBEN - %d Preise haben sich um mehr als %d %% bewegt:'
              % (len(auffaellig), SPERRE * 100))
        for s, v, n, name in auffaellig:
            print('   %-7s %8.2f  ->  %8.2f €   %s' % (s, v, n, name[:50]))
        print('\nPruefen und, wenn richtig, mit bauen(trotzdem=True) schreiben.')
        return None

    datei = {
        'stand': datetime.date.today().isoformat(),
        'waehrung': 'EUR',
        'rabatt_b2b': RABATT_B2B,
        'mwst': MWST,
        'regel': REGEL,
        'hinweis': ('preis ist der Preis, den der Shop zeigt: brutto, mit '
                    'griechischer MwSt. (pricesIncludeTax). Die Rechner '
                    'weisen denselben Betrag aus, damit Shop, Warenkorb und '
                    'Rechner dieselbe Zahl nennen. preis_netto liegt daneben '
                    'fuer die Umschaltung auf Reverse-Charge; abgezogen wird '
                    'die Steuer aber erst in der Kasse, nach Pruefung der '
                    'USt-IdNr. eines Kunden aus einem anderen EU-Land.'),
        'bausteine': neu,
    }
    io.open(ZIEL, 'w', encoding='utf-8').write(
        json.dumps(datei, ensure_ascii=False, indent=0, sort_keys=False))
    return datei


if __name__ == '__main__':
    d = bauen(trotzdem='--trotzdem' in sys.argv)
    if d:
        from collections import Counter
        z = Counter((b['familie'], b['zustand']) for b in d['bausteine'])
        print('Geschrieben: %s  (%d Bausteine, %.1f KB)'
              % (ZIEL, len(d['bausteine']), os.path.getsize(ZIEL) / 1024))
        print('\n%-24s %-11s %s' % ('Familie', 'Zustand', 'Anzahl'))
        for (f, zu), n in sorted(z.items()):
            print('%-24s %-11s %d' % (f[:24], zu, n))
        s = [b for b in d['bausteine'] if b['sonderform']]
        print('\nSonderformen ohne Mengenangabe: %d  (%s)'
              % (len(s), ', '.join(b['sku'] for b in s)))
