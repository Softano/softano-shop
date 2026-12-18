# -*- coding: utf-8 -*-
"""Baut einen neuen Hardware-Artikel aus einer Vorlage und einem Datensatz.

   Die Beschreibung entsteht ueber werkzeug/beschreibungs_generator.py:
   Vorlage zerlegen, Werte austauschen, neu bauen. Die Zeichnung wird dabei
   neu gerechnet, die Zahl der Laufwerksvarianten darf sich also aendern.
"""
import json, re, subprocess, sys
sys.path.insert(0, '/home/claude/hw')
import generator as G

SPR = ('de', 'en', 'el')
BASIS = 'https://app.ecwid.com/api/v3/123703327'


def token():
    return open('/home/claude/cards/zugang/token').read().strip()


def hole_artikel(sku):
    p = subprocess.run(['curl', '-s', '-H', 'Authorization: Bearer ' + token(),
                        '%s/products?sku=%s' % (BASIS, sku)], capture_output=True)
    d = json.loads(p.stdout.decode())
    if not d.get('items'):
        raise SystemExit('Vorlage %s nicht gefunden' % sku)
    return d['items'][0]


def beschreibung(vorlage, spec, spr):
    """Vorlage-HTML + Datensatz -> neue Beschreibung in einer Sprache."""
    d = G.beschreibung_zerlegen(vorlage['descriptionTranslated'][spr])

    k = d['kopf']
    k['augenbraue'] = spec['augenbraue'][spr]
    k['modell'] = spec['modellname']
    k['kacheln'] = spec['kacheln'][spr]

    # Zeilen je Gruppe nach Stellung austauschen
    gi = 0
    for g in d['technik']['gruppen']:
        if g['svg']:
            g['zeichnung'] = (spec['zeichnung'][spr], g['zeichnung'][1])
            continue
        neu = spec['zeilen'][spr][gi]
        if len(neu) == len(g['zeilen']):
            zeilen = []
            for a, wert in zip(g['zeilen'], neu):
                if isinstance(wert, (tuple, list)) and len(wert) == 2:
                    # Bei gleicher Zeilenzahl ist ein Paar immer ein Versehen des
                    # Aufrufers: frueher landete es als Text in der Zelle
                    # ("('Prozessorsockel', '2')"). Jetzt wird es getrennt.
                    zeilen.append((wert[0], wert[1]))
                else:
                    zeilen.append((a[0], a[1] if wert is None else wert))
            g['zeilen'] = zeilen
        else:
            # andere Zeilenzahl: dann muss jede Zeile (Beschriftung, Wert) sein
            for z in neu:
                if not (isinstance(z, (tuple, list)) and len(z) == 2):
                    raise SystemExit('Gruppe %d: bei abweichender Zeilenzahl muss jede '
                                     'Zeile (Beschriftung, Wert) sein (%s)' % (gi, spr))
            g['zeilen'] = [tuple(z) for z in neu]
        gi += 1

    html = G.beschreibung_bauen(d)

    # Erster Satz des Ueberblicks
    alt = spec['ueberblick_alt'][spr]
    if html.count(alt) != 1:
        raise SystemExit('Ueberblick-Satz %d mal gefunden (%s)' % (html.count(alt), spr))
    html = html.replace(alt, spec['ueberblick'][spr])

    # Garantiestaffel, falls die Vorlage eine andere traegt
    if spec.get('garantie'):
        alt = re.findall(r'>(\+ [\d.,]+[^<]*)<', html)
        if len(alt) != 4:
            raise SystemExit('%d Garantiepreise gefunden statt 4 (%s)' % (len(alt), spr))
        for a, neu in zip(alt, spec['garantie']):
            rest = a[a.index(',') + 3:]            # Waehrungsteil wie in der Vorlage
            html = html.replace('>' + a + '<', '>+ %s%s<' % (neu, rest), 1)

    # Modellname ueberall sonst (Ueberblick, SEO-Text im Rumpf)
    for a, b in spec.get('ersetzen', {}).get(spr, []):
        if html.count(a) < 1:
            raise SystemExit('Ersetzung ohne Treffer: %r (%s)' % (a[:50], spr))
        html = html.replace(a, b)
    return html


def pruefe(html, spec, spr):
    """Keine Reste der Vorlage?"""
    reste = [r for r in spec.get('verboten', []) if r in html]
    return reste
