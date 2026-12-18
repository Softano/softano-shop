# -*- coding: utf-8 -*-
"""Hinweiskasten auf Entwurf K1 und "verbindliche" raus (18.12.2026).

K1 zerlegt die Zusage in drei zaehlbare Punkte statt eines Textblocks im
Blocksatz. Dazu Stergios' Punkt 4: Im Ablaufkasten faellt "verbindliche"
weg -- drei Angebote sind drei Angebote, das Wort versprach mehr als noetig.
"""
import re

KASTEN = re.compile(r'<div class="sof-hinweis".*?</div></div>', re.S)

PUNKTE = {
 'de': ('So l\u00e4uft Ihre Anfrage',
        [('Drei Angebote', 'zur Auswahl, nicht nur eines'),
         ('Ein Werktag', 'in der Regel bis zum Angebot'),
         ('Unverbindlich', 'keine Kosten, keine Bindung')]),
 'en': ('How your enquiry works',
        [('Three quotations', 'to choose from, not just one'),
         ('One working day', 'to the quotation, as a rule'),
         ('No obligation', 'no cost, no commitment')]),
 'el': ('\u03a0\u03ce\u03c2 \u03bb\u03b5\u03b9\u03c4\u03bf\u03c5\u03c1\u03b3\u03b5\u03af \u03c4\u03bf \u03b1\u03af\u03c4\u03b7\u03bc\u03ac \u03c3\u03b1\u03c2',
        [('\u03a4\u03c1\u03b5\u03b9\u03c2 \u03c0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ad\u03c2', '\u03b3\u03b9\u03b1 \u03bd\u03b1 \u03b5\u03c0\u03b9\u03bb\u03ad\u03be\u03b5\u03c4\u03b5, \u03cc\u03c7\u03b9 \u03bc\u03cc\u03bd\u03bf \u03bc\u03af\u03b1'),
         ('\u039c\u03af\u03b1 \u03b5\u03c1\u03b3\u03ac\u03c3\u03b9\u03bc\u03b7 \u03b7\u03bc\u03ad\u03c1\u03b1', '\u03ad\u03c9\u03c2 \u03c4\u03b7\u03bd \u03c0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ac, \u03ba\u03b1\u03c4\u03ac \u03ba\u03b1\u03bd\u03cc\u03bd\u03b1'),
         ('\u03a7\u03c9\u03c1\u03af\u03c2 \u03b4\u03ad\u03c3\u03bc\u03b5\u03c5\u03c3\u03b7', '\u03ba\u03b1\u03bc\u03af\u03b1 \u03c7\u03c1\u03ad\u03c9\u03c3\u03b7, \u03ba\u03b1\u03bc\u03af\u03b1 \u03c5\u03c0\u03bf\u03c7\u03c1\u03ad\u03c9\u03c3\u03b7')]),
}

ZELLE = ('<div style="flex:1 1 0;min-width:150px;padding:0 16px;{rand}">'
         '<div style="font-size:15px;font-weight:700;line-height:1.25;color:#0F2933;'
         'margin-bottom:3px;">{k}</div>'
         '<div style="font-size:13px;line-height:1.45;color:#6b7785;">{v}</div></div>')


def kasten_neu(lang):
    auge, punkte = PUNKTE[lang]
    z = []
    for i, (k, v) in enumerate(punkte):
        rand = '' if i == 0 else 'border-left:1px solid #bde3e8;'
        z.append(ZELLE.format(rand=rand, k=k, v=v))
    return ('<div class="sof-hinweis" style="background:#e7f6f9;border:1px solid #9fd8de;'
            'border-radius:12px;padding:16px 4px;margin-bottom:20px;">'
            '<div style="font-size:11px;font-weight:700;letter-spacing:.09em;'
            'text-transform:uppercase;color:#018076;margin:0 0 12px;padding:0 16px;">'
            + auge + '</div><div style="display:flex;flex-wrap:wrap;gap:4px;">'
            + ''.join(z) + '</div></div>')


VERBINDLICH = {
 'de': [('>Drei verbindliche Angebote,', '>Drei Angebote,')],
 'en': [('>Three binding quotations,', '>Three quotations,')],
 'el': [('>\u03a4\u03c1\u03b5\u03b9\u03c2 \u03b4\u03b5\u03c3\u03bc\u03b5\u03c5\u03c4\u03b9\u03ba\u03ad\u03c2 \u03c0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ad\u03c2,',
         '>\u03a4\u03c1\u03b5\u03b9\u03c2 \u03c0\u03c1\u03bf\u03c3\u03c6\u03bf\u03c1\u03ad\u03c2,')],
}


def umbauen(text, lang):
    m = KASTEN.search(text)
    a = 0
    if m:
        text = text[:m.start()] + kasten_neu(lang) + text[m.end():]
        a = 1
    b = 0
    for alt, neu in VERBINDLICH[lang]:
        if alt in text:
            text = text.replace(alt, neu, 1); b += 1
    return text, a, b
