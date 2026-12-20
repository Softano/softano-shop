"""Garantie-Kennzeichnung (20.12.2026) — EINE Regel für alle Hardware-Artikel.

Liefert je Artikel: Kategorie, GARAN ja/nein (+ Jahre), auszuweisende Angaben.
Grundlage: claude/garantie-kennzeichnung.md im Claude-Projekt.

GARAN nur, wenn der HERSTELLER kostenlos > 2 Jahre auf das ganze Gerät gibt
und die Laufzeit nicht von Bestellung/Maschinentyp abhängt (VO (EU) 2025/1960,
Anwalt 10.12. Punkt 5). Händlergarantie (Softano bis 5 Jahre) nie GARAN.
Neue Herstellerdaten in hpe.json / lenovo.json / fujitsu.json eintragen.
"""
import json, os
HIER = os.path.dirname(os.path.abspath(__file__))
HERSTELLER = {}
for n in ('hpe', 'lenovo', 'fujitsu'):
    HERSTELLER.update(json.load(open(os.path.join(HIER, n + '.json'))))

def _merkmale(p):
    return {a.get('name'): a.get('value') for a in p.get('attributes', [])}

def hersteller_jahre(sku):
    """Feste Herstellergarantie in Jahren oder None (unbekannt/variabel/<3)."""
    d = HERSTELLER.get(sku)
    if not d: return None
    j = d.get('jahre')
    if isinstance(j, list): return j[0] if len(j) == 1 else None
    return j

def kennzeichnung(p):
    sku = p['sku']; a = _merkmale(p)
    zustand = a.get('Condition') or ''
    if sku[:2] in ('50', '51', '52', '53'):
        bereich = 'server'
    elif sku[:2] == '55':
        bereich = 'switch'
    elif sku[:2] == '59':
        bereich = 'komponente'
    else:
        return None  # keine Hardware
    neu = zustand in ('New', 'New or Refurbished')
    ref = zustand in ('Refurbished', 'New or Refurbished')
    jahre = hersteller_jahre(sku) if (bereich == 'server' and neu) else None
    garan = bool(jahre and jahre > 2)
    if bereich == 'server':
        haendler = 'bis 5 Jahre (wählbar 1–5), Teiletausch' if ref else None
    elif bereich == 'switch':
        haendler = '12 Monate'
    else:
        haendler = '6 Monate'
    return {
        'sku': sku, 'bereich': bereich, 'zustand': zustand,
        'neu': neu, 'refurbished': ref,
        'garan': garan, 'garan_jahre': jahre if garan else None,
        'garan_hinweis_nur_neu': garan and ref,
        'herstellergarantie': ('fest %s J.' % jahre) if jahre else ('variabel/unbekannt' if neu else None),
        'haendlergarantie': haendler,
        'gewaehrleistung': 'B2C 2 Jahre ab Lieferung · B2B 1 Jahr',
        'textbaustein': (['A' if garan else 'B'] if (neu and bereich == 'server') else [])
                        + (['C'] if (ref and bereich == 'server') else [])
                        + (['D'] if bereich in ('switch', 'komponente') else []),
    }
