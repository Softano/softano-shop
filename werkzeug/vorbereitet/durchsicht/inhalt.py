# -*- coding: utf-8 -*-
"""Inhaltliche Durchsicht: Stimmen die drei Sprachen ueberein, passen die
Kerndaten zu den Ecwid-Merkmalen, und ist irgendwo Deutsch stehengeblieben?"""
import json, re, collections

alles = json.load(open('stand.json'))
SVG = re.compile(r'<svg[^>]*viewBox="0 0 628 \d+".*?</svg>', re.S)
RX2 = re.compile(r'<rect[^>]*rx="2"')
mangel = collections.defaultdict(list)

# Woerter, die in EN/EL nichts zu suchen haben (ausser in Produktnamen)
DEUTSCH = re.compile(r'\b(und|oder|nicht|nach|bei|mit|f\u00fcr|wird|werden|k\u00f6nnen|'
                     r'Laufwerke|Speicher|Geh\u00e4use|Anschl\u00fcsse|Garantie|Lieferzeit|'
                     r'Zustand|Herkunft|\u00dcberblick|Netzteile|Erweiterung)\b')

def zahlen_aus(text):
    """ALLE Zahlen im Text, als Multimenge -- sie muessen in den drei Sprachen
    gleich sein.

    ⚠ Nur Zahlen mit Einheit zu vergleichen war zu wenig: Eine verfaelschte
    Kernzahl ("bis 64" -> "bis 99") fiel durch, weil "64" dort ohne Einheit
    steht. Beim Test am 18.12. nicht erkannt.

    Die Zeichnung wird vorher herausgenommen -- ihre SVG-Koordinaten sind
    hunderte Zahlen und saemtlich Rauschen. Sie wird ueber Schacht- und
    Variantenzahl eigens geprueft.

    Diese Schreibweisen sind KEIN Fehler, sondern je Sprache richtig:
      1.100 W (de) / 1,100 W (en)   Tausendertrennzeichen
      1,5 TB  (de) / 1.5 TB  (en)   Dezimalzeichen
      2 HE    (de) / 2U (en, el)    nur Deutsch schreibt die Einheit aus
    """
    roh = SVG.sub(' ', text)
    roh = re.sub(r'<[^>]+>', ' ', roh)
    roh = re.sub(r'(\d)[.,](\d{3})\b', r'\1\2', roh)
    roh = re.sub(r'(\d),(\d)', r'\1.\2', roh)
    roh = re.sub(r'(\d+)\s*HE\b', r'\1U', roh)
    # Erreichbarkeitszeiten sind je Sprache verschieden und sollen es sein:
    # deutschsprachig 9:00-17:00, englisch und griechisch 10:00-18:00.
    roh = re.sub(r'\d{1,2}[:.]\d{2}', ' ', roh)
    return collections.Counter(re.findall(r'\d+(?:\.\d+)?', roh))


for sku in sorted(alles):
    p = alles[sku]
    at = p['de']['attributes']

    # 1) Schachtzahlen in allen drei Sprachen gleich
    schacht = {}
    for lang in ['de', 'en', 'el']:
        m = SVG.search(p[lang]['description'])
        schacht[lang] = len(RX2.findall(m.group(0))) if m else None
    if len(set(schacht.values())) > 1:
        mangel['Schachtzahl je Sprache verschieden'].append((sku, schacht))

    # 2) Variantenzahl gleich
    var = {}
    for lang in ['de', 'en', 'el']:
        m = SVG.search(p[lang]['description'])
        var[lang] = len(re.findall(r'fill="#23B8A6">', m.group(0))) if m else None
    if len(set(var.values())) > 1:
        mangel['Variantenzahl je Sprache verschieden'].append((sku, var))

    # 3) Kerndaten-Kacheln: Sockel muss zum Merkmal passen
    sockel_merkmal = (at.get('Prozessorsockel') or '').strip()
    if sockel_merkmal:
        roh = re.sub(r'<[^>]+>', '|', p['de']['description'])
        kachel = re.search(r'Sockel\|+\s*([^|]{1,22})', roh)
        if kachel and kachel.group(1).strip() != sockel_merkmal:
            mangel['Sockel-Kachel passt nicht zum Merkmal'].append(
                (sku, 'Kachel "%s" / Merkmal "%s"' % (kachel.group(1).strip(), sockel_merkmal)))

    # 4) Garantie in der Kachel gegen das Merkmal
    gar = (at.get('Garantie') or '').strip()
    if gar and gar not in p['de']['description']:
        mangel['Garantie-Merkmal steht nicht im Text'].append((sku, gar))

    # 5) Deutsch in EN/EL stehengeblieben
    for lang in ['en', 'el']:
        roh = re.sub(r'<[^>]+>', ' ', p[lang]['description'])
        # Produktname und Herstellerangaben ausblenden
        roh = roh.replace(p[lang]['name'], ' ')
        roh = re.sub(r'(GmbH|Deutschland|Frankfurt|Main|Stra\u00dfe|stiege)[^.]{0,60}', ' ', roh)
        tr = DEUTSCH.findall(roh)
        if tr:
            mangel['Deutsch in %s' % lang.upper()].append((sku, collections.Counter(tr).most_common(4)))

    # 6) Zahlenwerte je Sprache gleich
    z = {l: zahlen_aus(p[l]['description']) for l in ['de', 'en', 'el']}
    for l in ['en', 'el']:
        fehlt = z['de'] - z[l]
        zuviel = z[l] - z['de']
        if fehlt or zuviel:
            mangel['Zahlenwerte DE/%s verschieden' % l.upper()].append(
                (sku, 'fehlt: %s | zuviel: %s' % (dict(list(fehlt.items())[:3]), dict(list(zuviel.items())[:3]))))

    # 7) Laenge je Sprache plausibel (keine abgeschnittene Uebersetzung)
    laengen = {l: len(p[l]['description']) for l in ['de', 'en', 'el']}
    kurz = min(laengen.values()); lang_ = max(laengen.values())
    if kurz < lang_ * 0.65:
        mangel['Sprachfassung auffaellig kuerzer'].append((sku, laengen))

print('119 Artikel inhaltlich geprueft\n')
if not mangel:
    print('KEINE BEANSTANDUNG')
else:
    for art in sorted(mangel, key=lambda x: -len(mangel[x])):
        liste = mangel[art]
        print('%-40s %4d' % (art, len(liste)))
        for e in liste[:5]:
            print('      ', e)
        if len(liste) > 5:
            print('       ... und %d weitere' % (len(liste) - 5))
        print()
