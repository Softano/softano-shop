# -*- coding: utf-8 -*-
"""Stellt die Garantiestaffel in allen Hardware-Artikeln auf die vier
Geraeteklassen vom 29.11.2026 um.

Bis jetzt trugen die Artikel Prozentbetraege vom Geraetepreis, von den
Vorlagen vererbt. Beschlossen sind feste Eurobetraege je Geraeteklasse.
Siehe claude/garantie-und-preise.md.

Die Klassenregel ist aus dem Bestand rekonstruiert und geht genau auf:
12 + 25 + 32 + 14 = 83 Modelle, das Sortiment vom 29.11.
"""
import json, re, subprocess, collections

B = 'https://app.ecwid.com/api/v3/123703327'
TK = open('/home/claude/cards/zugang/token').read().strip()
GEN, SOCK = 338995087, 338995094
SPEICHER_TYP = 46759751
HW = {193565024,210429784,210429785,210429786,210433544,210433797,210433799,210502252,
      210503501,210503502,210503503,210503751,210536001,210536002,210536003,
      210429787,210429788,210433551,210429789,210433545,210433798,210433546}

# Betraege brutto, wie alle Preise im Shop
# Angehoben am 13.12.2026 auf Weisung von Stergios ("Bitte anheben und dann
# so umsetzen"). Anker: rund 10 % unter dem Markt statt 18-39 %, gerechnet
# gegen die Erhebung vom 28.11. (Servershop24, 21 Modelle, 5 Jahre Pickup &
# Return). Die Staffelverhaeltnisse 0,20 / 0,44 / 0,69 / 1,00 bleiben.
PREISE = {1: (50, 110, 175, 255), 2: (100, 225, 350, 510),
          3: (190, 415, 650, 940), 4: (240, 530, 835, 1210)}

ALT      = {'Gen8', 'Gen9', '12G', '13G'}          # aeltere Server
AKT      = {'Gen10', 'Gen10 Plus', '14G', '15G'}   # aktuelle Server
ALT_MARK = {'M2'}                                  # Fujitsu RX2560 M2, Baujahr wie Gen9/13G
AKT_MARK = {'V1', 'M4', 'M5'}                      # ThinkSystem V1, Fujitsu M4/M5
NEU      = {'16G', '17G', 'Gen11', 'V3'}           # neuer als der Beschluss
# Entscheidung Stergios 13.12.2026: die neun neuesten kommen in Klasse 3.


def euro(n):
    return '+ %s,00 €' % ('%d' % n if n < 1000 else '%d.%03d' % (n // 1000, n % 1000))


def klasse(p):
    a = {x['id']: x.get('value') for x in p.get('attributes', [])}
    g = a.get(GEN) or ''
    ein = (a.get(SOCK) or '') == '1'
    name = p.get('name', '')
    if p.get('productClassId') == SPEICHER_TYP:
        return 1 if 'Expansion Enclosure' in name else 4
    if g in ALT or g in ALT_MARK or (g == 'M5' and 'Lenovo System x' in name) \
       or (g == 'X6' and 'Lenovo System x' in name):
        return 1 if ein else 2            # alte Ein-Sockel-Server fallen in Klasse 1
    if g in AKT or g in AKT_MARK or g in NEU:
        return 3
    raise SystemExit('nicht einzuordnen: %s %s (Gen %r)' % (p.get('sku'), name[:40], g))


def ruf(methode, pfad, rumpf=None):
    befehl = ['curl', '-s', '-X', methode, B + pfad, '-H', 'Authorization: Bearer ' + TK]
    if rumpf is not None:
        befehl += ['-H', 'Content-Type: application/json', '--data-binary', '@-']
        pr = subprocess.run(befehl, input=json.dumps(rumpf, ensure_ascii=False).encode(),
                            capture_output=True)
    else:
        pr = subprocess.run(befehl, capture_output=True)
    return json.loads(pr.stdout.decode() or '{}')


def artikel():
    alle, off = [], 0
    while True:
        d = ruf('GET', '/products?limit=100&offset=%d' % off)
        alle += d.get('items', [])
        off += 100
        if off >= d.get('total', 0):
            break
    return [p for p in alle if set(p.get('categoryIds') or []) & HW]


MUSTER = re.compile(r'>(\+ [\d.]+,\d\d €)<')


def neuer_text(html, neu_vier):
    """Ersetzt die vier Garantiebetraege der Reihe nach. Gibt (text, alt) zurueck."""
    alt = MUSTER.findall(html)
    if len(alt) != 4:
        raise SystemExit('%d Betraege gefunden statt 4' % len(alt))
    aus = html
    for a, n in zip(alt, neu_vier):
        aus = aus.replace('>' + a + '<', '>' + n + '<', 1)
    return aus, alt
