# -*- coding: utf-8 -*-
"""Prueft die Kategorietexte gegen die tatsaechlichen Modelldaten.

Kategorietexte nennen Spannen -- Bauformen, Generationen, Sockelzahl,
Hoechstspeicher. Jeder neue Artikel kann eine davon sprengen, ohne dass es
auffaellt. Dieses Werkzeug rechnet die Spannen aus `modellfelder.json` und der
Kategoriezuordnung im Shop aus und haelt sie gegen das, was im Text steht.

Nach JEDEM neuen Hardware-Artikel laufen lassen -- in derselben Runde wie
Mega-Menue und Kategorie-Adresse.

    python3 -I kategorietexte_pruefen.py
"""
import json, re, subprocess

B = 'https://app.ecwid.com/api/v3/123703327'
TK = open('/home/claude/cards/zugang/token').read().strip()
FELDER = '/home/claude/softano-shop/lizenzen/modellfelder.json'
SERVER_TYP = 46759501
GEN = 338995087

ZAHLWORT = {1: ('eine', 'one', 'μία'), 2: ('zwei', 'two', 'δύο'),
            4: ('vier', 'four', 'τέσσερις'), 8: ('acht', 'eight', 'οκτώ')}
EINHEIT = {'TB': 1024, 'GB': 1}


def _rang(g):
    """Reihenfolge der Generationsnamen. Nach Laenge zu sortieren waere
    falsch: 'Gen10 Plus' ist laenger, aber niedriger als 'Gen11'."""
    m = re.match(r'^(\d+)G$', g)                      # Dell: 12G .. 17G
    if m:
        return (0, int(m.group(1)), 0)
    m = re.match(r'^Gen(\d+)( Plus)?$', g)             # HPE: Gen8 .. Gen11
    if m:
        return (1, int(m.group(1)), 1 if m.group(2) else 0)
    return (2, 0, 0)                                  # Lenovo: V1, V3, M5, X6


def _gen_im_text(g, t):
    """Steht diese Generation im Text? Dell und HPE nennen sie im Klartext,
    bei Lenovo stehen statt V1/V3 die Prozessorgenerationen -- dort nicht
    pruefbar, also auch nicht melden."""
    if re.match(r'^(\d+)G$', g):
        # kein \b am Ende: im Englischen steht '17th', im Griechischen '17η'
        return re.search(r'\b%s' % re.escape(g[:-1]), t) is not None
    if re.match(r'^Gen\d+', g):
        return g in t
    return True


def _ruf(pfad):
    r = subprocess.run(['curl', '-s', B + pfad, '-H', 'Authorization: Bearer ' + TK],
                       capture_output=True)
    return json.loads(r.stdout.decode() or '{}')


def _artikel():
    alle = []; off = 0
    while True:
        d = _ruf('/products?limit=100&offset=%d' % off)
        alle += d.get('items', [])
        if off + 100 >= d.get('total', 0):
            break
        off += 100
    return [p for p in alle if p.get('productClassId') == SERVER_TYP]


def pruefen():
    m = json.load(open(FELDER))['modelle']

    # Elternkette aller Kategorien, damit auch Markenseiten geprueft werden:
    # ein Artikel haengt nur in seiner Unterkategorie, der Markentext spricht
    # aber ueber alles darunter.
    eltern = {}
    off = 0
    while True:
        d = _ruf('/categories?limit=100&offset=%d&hidden_categories=true' % off)
        for c in d.get('items', []):
            eltern[c['id']] = c.get('parentId')
        if off + 100 >= d.get('total', 0):
            break
        off += 100

    def kette(cid):
        aus = []
        while cid:
            aus.append(cid)
            cid = eltern.get(cid)
        return aus

    nach_kat = {}
    for p in _artikel():
        g = ''
        for a in p.get('attributes') or []:
            if a['id'] == GEN:
                g = a.get('value', '')
        gesehen = set()
        for c in p.get('categoryIds') or []:
            for k in kette(c):
                if k not in gesehen:
                    gesehen.add(k)
                    nach_kat.setdefault(k, []).append((p['sku'], g))

    befunde = []
    for cid, eintraege in sorted(nach_kat.items()):
        sk = [s for s, _ in eintraege if s in m]
        if not sk:
            continue
        c = _ruf('/categories/%d' % cid)
        d = c.get('descriptionTranslated') or {}
        if not d.get('de'):
            continue
        speicher = max(m[s]['speicher_max_gb'] for s in sk)
        sockel = max(m[s]['sockel'] for s in sk)
        gens = sorted({g for _, g in eintraege if g})
        for spr, i in (('de', 0), ('en', 1), ('el', 2)):
            t = re.sub(r'<[^>]+>', '', d.get(spr, ''))
            t = re.sub(r'\s+', ' ', t)
            if not t:
                continue
            # Hoechstspeicher
            tr = re.findall(r'(?:bis zu|up to|έως)\s+([\d.,]+)\s*(TB|GB)\s*'
                            r'(?:Arbeitsspeicher|of memory|μνήμης)', t)
            if tr:
                z, eh = tr[-1]
                gb = float(z.replace(',', '.')) * EINHEIT[eh]
                if abs(gb - speicher) >= 1:
                    befunde.append((cid, c.get('name'), spr, 'Speicher',
                                    '%s %s im Text' % (z, eh), '%d GB belegt' % speicher))
            # Sockelzahl -- nur wo der Text ueberhaupt von Fassungen spricht
            wort = ZAHLWORT.get(sockel, (None, None, None))[i]
            spricht = re.search(r'Prozessorfassung|processor socket|υποδοχές επεξεργαστή', t)
            if wort and spricht and wort not in t:
                befunde.append((cid, c.get('name'), spr, 'Sockel',
                                'Zahlwort fehlt', '%d Fassungen belegt' % sockel))
            # hoechste Generation
            if gens:
                hoch = sorted(gens, key=_rang)[-1]
                if not _gen_im_text(hoch, t):
                    befunde.append((cid, c.get('name'), spr, 'Generation',
                                    '%s fehlt' % hoch, 'vorhanden: %s' % ', '.join(gens)))
    return befunde


if __name__ == '__main__':
    b = pruefen()
    if not b:
        print('Alle Kategorietexte stimmen mit den Modelldaten ueberein.')
    for x in b:
        print('%-10s %-24s [%s] %-11s %-26s %s' % x)
