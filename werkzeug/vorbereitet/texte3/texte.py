# -*- coding: utf-8 -*-
"""Die drei Karten am Ende der Produktseite, auf gleiche Laenge gebracht.

Vorher (Zeichen im Absatz):
  DE 212 / 277 / 281   EN 176 / 280 / 263   EL 167 / 261 / 321

Der erste Text war in allen drei Sprachen der kuerzeste, der dritte auf
Griechisch der laengste -- im Dreierblock nebeneinander fiel das auf.
Ziel: rund 250 Zeichen je Text und Sprache.

Englisch und Griechisch sind nicht uebersetzt, sondern neu formuliert:
Geschaeftston, keine Woertlichkeit aus dem Deutschen.
"""

NEU = {
 'de': {
  'Beratung vor dem Kauf':
    'Welche Prozessoren, wie viel Arbeitsspeicher, welche Laufwerke? Wir stellen '
    'die Konfiguration gemeinsam mit Ihnen zusammen \u2014 und sagen Ihnen auch, worauf '
    'Sie verzichten k\u00f6nnen, ohne dass es im Betrieb fehlt. Das alles vor der '
    'Bestellung und ohne Verpflichtung f\u00fcr Sie.',
  'Bis zu f\u00fcnf Jahre Garantie, ein Ansprechpartner':
    'Die Garantie l\u00e4uft bis zu f\u00fcnf Jahre auf das Ger\u00e4t \u2014 die Laufzeit w\u00e4hlen Sie '
    'bei Ihrer Anfrage. Im Garantiefall melden Sie sich bei uns: Die technische '
    'Pr\u00fcfung \u00fcbernimmt unser Servicepartner, die Abwicklung f\u00fchren wir f\u00fcr Sie, '
    'in Ihrer Sprache und bis zur L\u00f6sung.',
  'Hardware und Lizenzen zusammen':
    'Windows Server, SQL Server und Zugriffslizenzen bestellen Sie im selben '
    'Vorgang \u2014 passend zur Hardware ausgelegt, auf einer Rechnung. Microsoft '
    'lizenziert nach Kernen: Eine kleinere CPU spart oft mehr an Lizenz als am '
    'Ger\u00e4t. Wir rechnen Ihnen beides vor.',
 },
 'en': {
  'Advice before you buy':
    'Which processors, how much memory, which drives? We put the configuration '
    'together with you \u2014 and we also tell you where you can save without missing '
    'it in daily operation. All of this happens before you order, and it commits '
    'you to nothing.',
  'Up to five years of warranty, one point of contact':
    'The warranty runs for up to five years on the unit \u2014 you choose the term '
    'when you enquire. In a warranty case you come to us: our service partner '
    'carries out the technical examination and we handle the process for you, '
    'in your language and through to the resolution.',
  'Hardware and licenses together':
    'Order Windows Server, SQL Server and access licenses in the same step \u2014 '
    'sized to match the hardware, on a single invoice. Microsoft licenses per '
    'core: a smaller CPU often saves more on the license than on the machine '
    'itself. We work both out for you.',
 },
 'el': {
  '\u03a3\u03c5\u03bc\u03b2\u03bf\u03c5\u03bb\u03ad\u03c2 \u03c0\u03c1\u03b9\u03bd \u03c4\u03b7\u03bd \u03b1\u03b3\u03bf\u03c1\u03ac':
    '\u03a0\u03bf\u03b9\u03bf\u03b9 \u03b5\u03c0\u03b5\u03be\u03b5\u03c1\u03b3\u03b1\u03c3\u03c4\u03ad\u03c2, \u03c0\u03cc\u03c3\u03b7 \u03bc\u03bd\u03ae\u03bc\u03b7, \u03c0\u03bf\u03b9\u03bf\u03b9 \u03b4\u03af\u03c3\u03ba\u03bf\u03b9; \u0394\u03b9\u03b1\u03bc\u03bf\u03c1\u03c6\u03ce\u03bd\u03bf\u03c5\u03bc\u03b5 \u03c4\u03b7 '
    '\u03c3\u03cd\u03bd\u03b8\u03b5\u03c3\u03b7 \u03bc\u03b1\u03b6\u03af \u03c3\u03b1\u03c2 \u2014 \u03ba\u03b1\u03b9 \u03c3\u03b1\u03c2 \u03bb\u03ad\u03bc\u03b5 \u03b5\u03c0\u03af\u03c3\u03b7\u03c2 \u03c0\u03bf\u03cd \u03bc\u03c0\u03bf\u03c1\u03b5\u03af\u03c4\u03b5 \u03bd\u03b1 \u03c0\u03b5\u03c1\u03b9\u03bf\u03c1\u03af\u03c3\u03b5\u03c4\u03b5 \u03c7\u03c9\u03c1\u03af\u03c2 '
    '\u03bd\u03b1 \u03c4\u03bf \u03c3\u03c4\u03b5\u03c1\u03b7\u03b8\u03b5\u03af\u03c4\u03b5 \u03c3\u03c4\u03b7\u03bd \u03ba\u03b1\u03b8\u03b7\u03bc\u03b5\u03c1\u03b9\u03bd\u03ae \u03bb\u03b5\u03b9\u03c4\u03bf\u03c5\u03c1\u03b3\u03af\u03b1. \u038c\u03bb\u03b1 \u03b1\u03c5\u03c4\u03ac \u03c0\u03c1\u03b9\u03bd \u03b1\u03c0\u03cc \u03c4\u03b7\u03bd '
    '\u03c0\u03b1\u03c1\u03b1\u03b3\u03b3\u03b5\u03bb\u03af\u03b1 \u03ba\u03b1\u03b9 \u03c7\u03c9\u03c1\u03af\u03c2 \u03ba\u03b1\u03bc\u03af\u03b1 \u03b4\u03ad\u03c3\u03bc\u03b5\u03c5\u03c3\u03b7 \u03b3\u03b9\u03b1 \u03b5\u03c3\u03ac\u03c2.',
  '\u0388\u03c9\u03c2 \u03c0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7, \u03ad\u03bd\u03b1\u03c2 \u03c5\u03c0\u03b5\u03cd\u03b8\u03c5\u03bd\u03bf\u03c2 \u03b5\u03c0\u03b9\u03ba\u03bf\u03b9\u03bd\u03c9\u03bd\u03af\u03b1\u03c2':
    '\u0397 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7 \u03b9\u03c3\u03c7\u03cd\u03b5\u03b9 \u03ad\u03c9\u03c2 \u03c0\u03ad\u03bd\u03c4\u03b5 \u03c7\u03c1\u03cc\u03bd\u03b9\u03b1 \u03b3\u03b9\u03b1 \u03c4\u03b7 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ae \u2014 \u03c4\u03b7 \u03b4\u03b9\u03ac\u03c1\u03ba\u03b5\u03b9\u03b1 \u03c4\u03b7\u03bd '
    '\u03b5\u03c0\u03b9\u03bb\u03ad\u03b3\u03b5\u03c4\u03b5 \u03ba\u03b1\u03c4\u03ac \u03c4\u03bf \u03b1\u03af\u03c4\u03b7\u03bc\u03ac \u03c3\u03b1\u03c2. \u03a3\u03b5 \u03c0\u03b5\u03c1\u03af\u03c0\u03c4\u03c9\u03c3\u03b7 \u03b5\u03b3\u03b3\u03cd\u03b7\u03c3\u03b7\u03c2 \u03b1\u03c0\u03b5\u03c5\u03b8\u03cd\u03bd\u03b5\u03c3\u03c4\u03b5 \u03c3\u03b5 '
    '\u03b5\u03bc\u03ac\u03c2: \u03c4\u03bf\u03bd \u03c4\u03b5\u03c7\u03bd\u03b9\u03ba\u03cc \u03ad\u03bb\u03b5\u03b3\u03c7\u03bf \u03b1\u03bd\u03b1\u03bb\u03b1\u03bc\u03b2\u03ac\u03bd\u03b5\u03b9 \u03bf \u03c3\u03c5\u03bd\u03b5\u03c1\u03b3\u03ac\u03c4\u03b7\u03c2 \u03bc\u03b1\u03c2 \u03ba\u03b1\u03b9 \u03c4\u03b7 \u03b4\u03b9\u03b5\u03ba\u03c0\u03b5\u03c1\u03b1\u03af\u03c9\u03c3\u03b7 '
    '\u03b5\u03bc\u03b5\u03af\u03c2, \u03c3\u03c4\u03b7 \u03b3\u03bb\u03ce\u03c3\u03c3\u03b1 \u03c3\u03b1\u03c2 \u03ba\u03b1\u03b9 \u03ad\u03c9\u03c2 \u03c4\u03b7\u03bd \u03c0\u03bb\u03ae\u03c1\u03b7 \u03b5\u03c0\u03af\u03bb\u03c5\u03c3\u03b7.',
  '\u03a5\u03bb\u03b9\u03ba\u03cc \u03ba\u03b1\u03b9 \u03ac\u03b4\u03b5\u03b9\u03b5\u03c2 \u03c7\u03c1\u03ae\u03c3\u03b7\u03c2 \u03bc\u03b1\u03b6\u03af':
    '\u03a0\u03b1\u03c1\u03b1\u03b3\u03b3\u03ad\u03bb\u03bd\u03b5\u03c4\u03b5 Windows Server, SQL Server \u03ba\u03b1\u03b9 \u03ac\u03b4\u03b5\u03b9\u03b5\u03c2 \u03c0\u03c1\u03cc\u03c3\u03b2\u03b1\u03c3\u03b7\u03c2 '
    '\u03c3\u03c4\u03b7\u03bd \u03af\u03b4\u03b9\u03b1 \u03b4\u03b9\u03b1\u03b4\u03b9\u03ba\u03b1\u03c3\u03af\u03b1 \u2014 \u03b4\u03b9\u03b1\u03c3\u03c4\u03b1\u03c3\u03b9\u03bf\u03bb\u03bf\u03b3\u03b7\u03bc\u03ad\u03bd\u03b5\u03c2 \u03b3\u03b9\u03b1 \u03c4\u03bf \u03c5\u03bb\u03b9\u03ba\u03cc, \u03c3\u03b5 \u03ad\u03bd\u03b1 '
    '\u03c4\u03b9\u03bc\u03bf\u03bb\u03cc\u03b3\u03b9\u03bf. \u0397 Microsoft \u03b1\u03b4\u03b5\u03b9\u03bf\u03b4\u03bf\u03c4\u03b5\u03af \u03b1\u03bd\u03ac \u03c0\u03c5\u03c1\u03ae\u03bd\u03b1: \u03ad\u03bd\u03b1\u03c2 \u03bc\u03b9\u03ba\u03c1\u03cc\u03c4\u03b5\u03c1\u03bf\u03c2 '
    '\u03b5\u03c0\u03b5\u03be\u03b5\u03c1\u03b3\u03b1\u03c3\u03c4\u03ae\u03c2 \u03b5\u03be\u03bf\u03b9\u03ba\u03bf\u03bd\u03bf\u03bc\u03b5\u03af \u03c3\u03c5\u03c7\u03bd\u03ac \u03c0\u03b5\u03c1\u03b9\u03c3\u03c3\u03cc\u03c4\u03b5\u03c1\u03b1 \u03c3\u03c4\u03b7\u03bd \u03ac\u03b4\u03b5\u03b9\u03b1 '
    '\u03c0\u03b1\u03c1\u03ac \u03c3\u03c4\u03b7 \u03c3\u03c5\u03c3\u03ba\u03b5\u03c5\u03ae. \u03a3\u03b1\u03c2 \u03c4\u03bf \u03c5\u03c0\u03bf\u03bb\u03bf\u03b3\u03af\u03b6\u03bf\u03c5\u03bc\u03b5.',
 },
}

ALT = {
 'de': [212, 277, 281], 'en': [176, 280, 263], 'el': [167, 261, 321],
}

if __name__ == '__main__':
    for l in ['de', 'en', 'el']:
        print('=== %s' % l.upper())
        for i, (k, v) in enumerate(NEU[l].items()):
            print('  %3d -> %3d   %s' % (ALT[l][i], len(v), k[:46]))
        laengen = [len(v) for v in NEU[l].values()]
        print('      Spanne vorher %d, jetzt %d' % (max(ALT[l]) - min(ALT[l]),
                                                    max(laengen) - min(laengen)))
