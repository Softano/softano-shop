# -*- coding: utf-8 -*-
"""Durchsicht aller Hardware-Artikel, dreisprachig.

Prueft, was im Seitentext steht. Was erst der Browser zeigt (Sprungleiste,
Bildfeld, Reihenfolge), prueft die Live-Stichprobe.
"""
import json, re, collections

OHNE_ZEICHNUNG = {'51309', '50312', '50309'}   # grosse Storage-Gehaeuse, bekannt

DREI = {'de': 'drei Angebote', 'en': 'three offers', 'el': 'τρεις προσφορές'}

alles = json.load(open('stand.json'))
SVG = re.compile(r'<svg[^>]*viewBox="0 0 628 \d+".*?</svg>', re.S)
mangel = collections.defaultdict(list)
zahlen = collections.Counter()

for sku in sorted(alles):
    for lang in ['de', 'en', 'el']:
        p = alles[sku].get(lang)
        if not p:
            mangel['Sprache fehlt ganz'].append((sku, lang)); continue
        d = p['description']
        kenn = (sku, lang)
        zahlen['geprueft'] += 1

        if not p['name'].strip():
            mangel['Name leer'].append(kenn)
        if not p['url']:
            mangel['keine Adresse'].append(kenn)
        if p['enabled'] is False:
            mangel['Artikel abgeschaltet'].append(kenn)
        if p['bilder'] < 1:
            mangel['kein Bild'].append(kenn)

        if len(d) < 4000:
            mangel['Beschreibung sehr kurz'].append((sku, lang, len(d)))
        if 'class="sof-hw"' not in d:
            mangel['Kopfteil sof-hw fehlt'].append(kenn)

        k = len(re.findall(r'class="sof-kachel"', d))
        if k != 6:
            mangel['nicht 6 Kerndaten-Kacheln'].append((sku, lang, k))

        if 'class="sof-hinweis"' not in d:
            mangel['Hinweiskasten fehlt'].append(kenn)
        elif DREI[lang] not in d:
            mangel['neuer Hinweistext fehlt'].append(kenn)

        m = SVG.search(d)
        if sku in OHNE_ZEICHNUNG:
            if m: mangel['Zeichnung wo keine sein sollte'].append(kenn)
        elif not m:
            mangel['Zeichnung fehlt'].append(kenn)
        else:
            s = m.group(0)
            if '#c3ced9' in s or '#fafbfc' in s:
                mangel['alte Zeichnungsfarben'].append(kenn)
            if '#e8edf3' not in s:
                mangel['neue Zeichnungsfarbe fehlt'].append(kenn)
            et = re.findall(r'fill="#23B8A6">([^<]*)</text>', s)
            if len(et) != len(set(et)):
                mangel['doppelte Etiketten'].append(kenn)
            hoch = int(re.search(r'viewBox="0 0 628 (\d+)"', s).group(1))
            if hoch > 900:
                mangel['Zeichnung noch sehr hoch'].append((sku, lang, hoch))

        det = len(re.findall(r'<details', d))
        if det < 3:
            mangel['weniger als 3 Abschnitte'].append((sku, lang, det))
        zahlen['abschnitte_%d' % det] += 1

        # offene Platzhalter
        for muster in ['TBD', 'TODO', 'XXX', 'Lorem', 'undefined', 'NaN', 'None',
                       '{{', '}}', '@COMMIT']:
            if muster in d:
                mangel['Platzhalter "%s"' % muster].append(kenn)
        if re.search(r'>\s*(-|—|n/?a)\s*<', d, re.I):
            mangel['leerer Wert im Text'].append(kenn)

print('geprueft: %d Texte (119 Artikel x 3 Sprachen)\n' % zahlen['geprueft'])
if not mangel:
    print('KEINE BEANSTANDUNG')
else:
    for art in sorted(mangel, key=lambda x: -len(mangel[x])):
        liste = mangel[art]
        print('%-34s %4d' % (art, len(liste)))
        for e in liste[:6]:
            print('      ', e)
        if len(liste) > 6:
            print('       ... und %d weitere' % (len(liste) - 6))
print('\nAbschnittszahlen:', {k.replace('abschnitte_',''):v for k,v in sorted(zahlen.items()) if k.startswith('abschnitte_')})
