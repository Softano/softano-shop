# -*- coding: utf-8 -*-
"""Oberer Bereich der Hardware-Produktseiten, Durchgang vom 18.12. abends.

Zwei Aenderungen im Beschreibungstext, zusammen in einem Schreiblauf:

1. Die vier Schnellbuttons werden zur Vierer-Reihe mit Trennlinien
   (Entwurf S2). Grund: Die alten Chips trugen die Schriftfarbe #1E3A8A --
   ein Blau, das in der Softano-Palette nicht vorkommt -- und klebten 34 px
   unter dem Band. Die neue Form stammt aus Stergios' Startseiten-Entwurf.

2. "Fuenf Jahre Garantie" wird zu "Bis zu fuenf Jahre". Die Seite
   widersprach sich: In der Kachel stand "bis 5 Jahre", in der Ueberschrift
   "Fuenf Jahre Garantie". Wenn die fuenf Jahre Aufpreis kosten, ist die
   absolute Form zudem angreifbar.
"""
import re

# -------------------------------------------------------- 1) Vierer-Reihe

REIHE_AUF = re.compile(
    r'<div style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;">')

FELDER = {
 'de': [('Zustand', 'Refurbished, Klasse A'),
        ('Garantie', 'Bis zu 5 Jahre'),
        ('Versand', 'Frei ab 500,00 \u20ac'),
        ('Angebot', 'Binnen eines Werktages')],
 'en': [('Condition', 'Refurbished, class A'),
        ('Warranty', 'Up to 5 years'),
        ('Shipping', 'Free from 500,00 \u20ac'),
        ('Quote', 'Within one working day')],
 'el': [('\u039a\u03b1\u03c4\u03ac\u03c3\u03c4\u03b1\u03c3\u03b7', 'Refurbished, \u03ba\u03b1\u03c4\u03b7\u03b3\u03bf\u03c1\u03af\u03b1 A'),
        ('\u0395\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7', '\u0388\u03c9\u03c2 5 \u03ad\u03c4\u03b7'),
        ('\u0391\u03c0\u03bf\u03c3\u03c4\u03bf\u03bb\u03ae', '\u0394\u03c9\u03c1\u03b5\u03ac\u03bd \u03b1\u03c0\u03cc 500,00 \u20ac'),
        ('\u03a0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ac', '\u0395\u03bd\u03c4\u03cc\u03c2 \u03bc\u03af\u03b1\u03c2 \u03b5\u03c1\u03b3\u03ac\u03c3\u03b9\u03bc\u03b7\u03c2 \u03b7\u03bc\u03ad\u03c1\u03b1\u03c2')],
}

ZELLE = ('<div class="sof-vier__z" style="padding:0 18px;{rand}">'
         '<div style="font-size:11px;font-weight:700;letter-spacing:.09em;'
         'text-transform:uppercase;color:#949398;margin-bottom:6px;">{k}</div>'
         '<div style="font-size:14px;font-weight:600;line-height:1.35;'
         'color:#0F2933;">{v}</div></div>')


def _block_ende(text, ab):
    """Ende des <div>-Blocks, der bei ab schon geoeffnet ist."""
    tiefe, i = 1, ab
    while i < len(text) and tiefe > 0:
        o = text.find('<div', i)
        c = text.find('</div>', i)
        if c < 0:
            return -1
        if 0 <= o < c:
            tiefe += 1; i = o + 4
        else:
            tiefe -= 1; i = c + 6
    return i


def viererreihe(lang):
    zellen = []
    for n, (k, v) in enumerate(FELDER[lang]):
        rand = '' if n == 0 else 'border-left:1px solid #e2e8ee;'
        zellen.append(ZELLE.format(rand=rand, k=k, v=v))
    # Klasse sof-vier: der Umbruch auf schmalen Schirmen kommt aus dem
    # Shop-CSS -- eine Media-Query laesst sich nicht inline schreiben.
    return ('<div class="sof-vier" style="display:grid;'
            'grid-template-columns:repeat(4,1fr);margin:0 0 26px;padding:16px 0;'
            'border-top:1px solid #e2e8ee;border-bottom:1px solid #e2e8ee;">'
            + ''.join(zellen) + '</div>')


def chips_ersetzen(text, lang):
    """-> (neuer Text, Anzahl ersetzter Reihen)"""
    m = REIHE_AUF.search(text)
    if not m:
        return text, 0
    ende = _block_ende(text, m.end())
    if ende < 0:
        return text, 0
    alt = text[m.start():ende]
    if alt.count('Refurbished') < 1:
        return text, 0          # andere Reihe erwischt -- lieber nichts tun
    return text[:m.start()] + viererreihe(lang) + text[ende:], 1


# -------------------------------------------------------- 2) Garantie

GARANTIE = {
 'de': [('>F\u00fcnf Jahre Garantie, ein Ansprechpartner',
         '>Bis zu f\u00fcnf Jahre Garantie, ein Ansprechpartner'),
        ('Die Garantie l\u00e4uft f\u00fcnf Jahre auf das Ger\u00e4t.',
         'Die Garantie l\u00e4uft bis zu f\u00fcnf Jahre auf das Ger\u00e4t \u2014 die Laufzeit '
         'w\u00e4hlen Sie bei Ihrer Anfrage.')],
 'en': [('>Five years of warranty, one point of contact',
         '>Up to five years of warranty, one point of contact'),
        ('The warranty runs for five years on the unit.',
         'The warranty runs for up to five years on the unit \u2014 you choose the '
         'term when you enquire.')],
 'el': [('>\u03a0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7, \u03ad\u03bd\u03b1\u03c2 \u03c5\u03c0\u03b5\u03cd\u03b8\u03c5\u03bd\u03bf\u03c2 \u03b5\u03c0\u03b9\u03ba\u03bf\u03b9\u03bd\u03c9\u03bd\u03af\u03b1\u03c2',
         '>\u0388\u03c9\u03c2 \u03c0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7, \u03ad\u03bd\u03b1\u03c2 \u03c5\u03c0\u03b5\u03cd\u03b8\u03c5\u03bd\u03bf\u03c2 \u03b5\u03c0\u03b9\u03ba\u03bf\u03b9\u03bd\u03c9\u03bd\u03af\u03b1\u03c2'),
        ('\u0397 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03b9\u03c3\u03c7\u03cd\u03b5\u03b9 \u03c0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b3\u03b9\u03b1 \u03c4\u03b7 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ae.',
         '\u0397 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03b9\u03c3\u03c7\u03cd\u03b5\u03b9 \u03ad\u03c9\u03c2 \u03c0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b3\u03b9\u03b1 \u03c4\u03b7 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ae \u2014 \u03c4\u03b7 '
         '\u03b4\u03b9\u03ac\u03c1\u03ba\u03b5\u03b9\u03b1 \u03c4\u03b7\u03bd \u03b5\u03c0\u03b9\u03bb\u03ad\u03b3\u03b5\u03c4\u03b5 \u03ba\u03b1\u03c4\u03ac \u03c4\u03bf \u03b1\u03af\u03c4\u03b7\u03bc\u03ac \u03c3\u03b1\u03c2.')],
}


def garantie_ersetzen(text, lang):
    n = 0
    for alt, neu in GARANTIE[lang]:
        if alt in text:
            text = text.replace(alt, neu, 1); n += 1
    return text, n


def umbauen(text, lang):
    t, a = chips_ersetzen(text, lang)
    t, b = garantie_ersetzen(t, lang)
    return t, a, b
