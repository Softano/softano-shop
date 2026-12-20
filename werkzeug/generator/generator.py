# -*- coding: utf-8 -*-
"""Nachbau des verlorenen Beschreibungs-Generators fuer Server.

   Zerlegt eine vorhandene Beschreibung in ihre Bestandteile und baut sie
   daraus wieder auf. Was sich zeichengenau zurueckbauen laesst, ist
   verstanden; alles andere faellt beim Rundlauf auf.
"""
import re

# ---------------------------------------------------------------- Zerlegen

def abschnitte(t):
    """Beschreibung -> [(name, html)] : KOPF, je <details>, FUSS"""
    i = t.find('<details')
    teile = [('KOPF', t[:i])]
    rest = t[i:]
    pos = 0
    for m in re.finditer(r'<details.*?</details>', rest, re.S):
        if m.start() > pos:
            teile.append(('ZWISCHEN', rest[pos:m.start()]))
        ue = re.search(r'<h3[^>]*>([^<]{2,60})</h3>', m.group(0))
        teile.append((ue.group(1).strip() if ue else '?', m.group(0)))
        pos = m.end()
    teile.append(('FUSS', rest[pos:]))
    return teile


ZEILE = ('<div class="sof-zeile" style="display:flex;gap:12px;padding:7px 0;'
         'border-bottom:1px solid #eef2f6;font-size:15px;">'
         '<div class="sof-kopf" style="flex:0 0 38%;color:#0F2933;font-weight:600;'
         'min-width:0;overflow-wrap:anywhere;">{k}</div>'
         '<div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">{v}</div></div>')

KACHEL = ('<div class="sof-kachel" style="flex:1 1 calc(33.333% - 7px);min-width:150px;'
          'border:1px solid #e2e8ee;border-radius:11px;padding:11px 13px;background:#fff;'
          'min-width:0;"><div style="font-size:11px;font-weight:700;letter-spacing:.06em;'
          'text-transform:uppercase;color:#7b8794;margin-bottom:3px;">{k}</div>'
          '<div style="font-size:17px;font-weight:700;color:#0F2933;line-height:1.25;'
          'word-break:break-word;">{v}</div></div>')

GRUPPE = ('<div style="font-size:11px;font-weight:700;letter-spacing:.07em;'
          'text-transform:uppercase;color:#23B8A6;margin-bottom:{mb}px;">{k}</div>')


def zeilen_lesen(html):
    return re.findall(
        r'class="sof-kopf"[^>]*>(.*?)</div>'
        r'<div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">(.*?)</div></div>',
        html, re.S)


def gruppen_lesen(html):
    """Technikblock -> [{ueberschrift, mb, zeilen, svg}]"""
    inner = re.search(r'border-top:1px solid #eef2f6;">(.*)</div></details>', html, re.S)
    if not inner:
        return []
    aus = []
    for s in re.split(r'(?=<div style="margin-bottom:16px;">)', inner.group(1)):
        if not s.strip():
            continue
        u = re.search(r'text-transform:uppercase;color:#23B8A6;margin-bottom:(\d)px;">([^<]{2,40})</div>', s)
        svg = None
        for m in re.finditer(r'<svg.*?</svg>', s, re.S):
            if 'font-size="12.5" fill="#374151"' in m.group(0):
                svg = m.group(0)
        aus.append({'ueberschrift': u.group(2) if u else None,
                    'mb': int(u.group(1)) if u else 5,
                    'zeilen': zeilen_lesen(s),
                    'svg': svg})
    return aus


def technik_bauen(gruppen):
    aus = []
    for g in gruppen:
        inhalt = ''
        if g['ueberschrift']:
            inhalt += GRUPPE.format(mb=g['mb'], k=g['ueberschrift'])
        if g['svg']:
            inhalt += g['svg']
        inhalt += ''.join(ZEILE.format(k=k, v=v) for k, v in g['zeilen'])
        aus.append('<div style="margin-bottom:16px;">' + inhalt + '</div>')
    return ''.join(aus)


# ------------------------------------------------------- Zeichnung

MASS = {   # Zoll -> (Breite, Hoehe, Schritt x, Schritt y, je Reihe)
    '3.5': (147, 34, 150, 37, 4),
    '2.5': (21, 79, 24, 82, 24),
    '1.8': (21, 79, 24, 82, 24),
    'E3.S': (12, 79, 15, 82, 32),   # EDSFF E3.S, schmal und hochkant (20.12.2026)
}

ETIKETT = ('<text x="14" y="%d" font-size="10" font-weight="700" letter-spacing=".07em" '
           'fill="#23B8A6">%s</text>')
# Beschriftung neben dem Rahmen, wo Platz ist
BESCHR_RECHTS = '<text x="%s" y="%s" font-size="12.5" fill="#374151">%s</text>'
PLATZ = 600          # nutzbare Breite rechts von x=14
TEXT_BREIT = 210     # was die laengste Beschriftung braucht
# Der Rahmen ist so breit wie die Schaechte reichen, nicht 600 px: sonst steht
# bei "2x 2,5"" ein fast leerer Kasten ueber die volle Breite.
RAHMEN = '<rect x="14" y="%s" width="%s" height="%s" rx="5" fill="#ffffff" stroke="#cbd5e1"/>'
# Fuellung statt Weiss-auf-fast-Weiss: die alten Werte (#ffffff auf #fafbfc mit
# Rand #c3ced9) waren auf dem Schirm kaum zu sehen.
SCHACHT = ('<rect x="%s" y="%s" width="%d" height="%d" rx="2" fill="#e8edf3" '
           'stroke="#94a3b8" stroke-width="1"/>')
SCHACHT_NVME = ('<rect x="%s" y="%s" width="%d" height="%d" rx="2" fill="#d3f0f5" '
                'stroke="#23B8A6" stroke-width="1"/>')
_NOTE_ANZ = re.compile(r'(\d+)\u00d7')
BESCHRIFTUNG = '<text x="14" y="%d" font-size="12.5" fill="#374151">%s</text>'
NOTE = '<text x="14" y="%d" font-size="11.5" fill="#7b8794">%s</text>'
FUSS = '<text x="14" y="%d" font-size="10.5" fill="#7b8794">%s</text>'
HUELLE = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 628 %d" width="100%%" '
          'style="max-width:628px;height:auto;font-family:system-ui,-apple-system,Segoe UI,'
          'sans-serif;">%s</svg>')


def _nummeriert(varianten):
    """Gleichnamige Etiketten durchnummerieren: zwei Zeilen "RUECKSEITE .
    ZUSAETZLICH" waren nicht auseinanderzuhalten. Sprachneutral, es wird nur
    eine Zahl angehaengt -- so trifft es DE, EN und EL gleich."""
    zahl = {}
    for e, _a, _z, _b, _n in varianten:
        if e:
            zahl[e] = zahl.get(e, 0) + 1
    lauf = {}
    aus = []
    for e, anz, zoll, besch, note in varianten:
        if e and zahl.get(e, 0) > 1:
            lauf[e] = lauf.get(e, 0) + 1
            e = '%s %d' % (e, lauf[e])
        aus.append((e, anz, zoll, besch, note))
    return aus


def _masse(anzahl, zoll):
    """(Rahmenbreite, Rahmenhoehe, Schachtbreite, Schachthoehe, Schritt x,
    Schritt y, je Reihe) -- alles auf hoechstens 30 px Schachthoehe gebracht,
    damit neun Varianten nicht 1.200 px fuellen."""
    w, h, sx, sy, je = MASS[zoll]
    f = 30.0 / h if h > 30 else 1.0
    w2, h2, sx2, sy2 = w * f, h * f, sx * f, sy * f
    reihen = (anzahl + je - 1) // je
    spalten = min(anzahl, je)
    bw = spalten * sx2 - (sx2 - w2) + 6
    bh = reihen * sy2 + 3
    return bw, bh, w2, h2, sx2, sy2, je


def zeichnung_bauen(varianten, fusstext):
    """varianten: [(etikett, anzahl, zoll, beschriftung, note|None)]

    Der Rahmen ist so breit wie die Schaechte reichen; die Beschriftung steht
    rechts daneben, wo sie hinpasst, sonst darunter."""
    varianten = _nummeriert(varianten)
    st = []
    ly = 14
    for etikett, anzahl, zoll, besch, note in varianten:
        bw, bh, w2, h2, sx2, sy2, je = _masse(anzahl, zoll)
        if etikett:
            st.append(ETIKETT % (ly, etikett))
            fy = ly + 6
        else:
            fy = ly - 4
        st.append(RAHMEN % (round(fy, 1), round(bw, 1), round(bh, 1)))
        hervor = 0
        if note:
            mn = _NOTE_ANZ.search(re.sub(r'<[^>]+>', '', note))
            hervor = int(mn.group(1)) if mn else 0
        for n in range(anzahl):
            r, c = divmod(n, je) if anzahl > je else (0, n)
            vorlage = SCHACHT_NVME if n >= anzahl - hervor else SCHACHT
            st.append(vorlage % (round(17 + c * sx2, 1), round(fy + 3 + r * sy2, 1),
                                 int(round(w2)), int(round(h2))))
        if bw + 18 + TEXT_BREIT <= PLATZ and not note:
            # Beschriftung rechts neben dem Rahmen, auf halber Hoehe
            st.append(BESCHR_RECHTS % (round(14 + bw + 18, 1),
                                       round(fy + bh / 2.0 + 5, 1), besch))
            ly = fy + bh + 16
        else:
            cy = fy + bh + 16
            st.append(BESCHRIFTUNG % (cy, besch))
            if note:
                st.append(NOTE % (cy + 14, note))
                cy += 14
            # Nach einer Note mehr Luft, sonst klebt das naechste Etikett an
            # der Note und die Zusammengehoerigkeit geht verloren.
            ly = cy + (21 if note else 14)
    st.append(FUSS % (ly + 4, fusstext))
    return HUELLE % (ly + 14, ''.join(st))


_BLOCK = re.compile(
    r'(?:font-size="10" font-weight="700" letter-spacing="\.07em" fill="#23B8A6">([^<]*)</text>)?'
    r'(?:(?!font-size="10" font-weight="700").)*?'
    r'<text x="14" y="\d+" font-size="12\.5" fill="#374151">([^<]*)</text>'
    r'(?:<text x="14" y="\d+" font-size="11\.5" fill="#7b8794">(.*?)</text>)?', re.S)
_ANZ = re.compile(r'(\d+)× ([\d,\.]+)"')


def zeichnung_lesen(svg):
    """SVG -> ([(etikett, anzahl, zoll, beschriftung, note|None)], fusstext)"""
    aus = []
    for e, b, n in _BLOCK.findall(svg):
        m = _ANZ.match(b)
        if not m:
            return None, None
        aus.append((e or '', int(m.group(1)), m.group(2).replace(',', '.'), b, n or None))
    fuss = re.search(r'font-size="10\.5" fill="#7b8794">([^<]*)</text>', svg)
    return aus, (fuss.group(1) if fuss else '')


# ------------------------------------------------------------ Kopfteil

KOPF_RAHMEN = (
    '<div class="sof-hw" lang="{lang}"><div style="display:flex;flex-wrap:wrap;gap:14px;'
    'align-items:flex-start;justify-content:space-between;padding-bottom:14px;margin-bottom:18px;'
    'border-bottom:2px solid #23B8A6;"><div style="min-width:0;"><div style="font-size:12px;'
    'font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#23B8A6;'
    'margin-bottom:4px;">{augenbraue}</div><h2 style="margin:0 0 9px;font-size:25px;'
    'font-weight:700;color:#0F2933;line-height:1.15;">{modell}</h2><span style="display:inline-block;'
    'background:#e7f6f9;color:#0F2933;font-size:12px;font-weight:700;letter-spacing:.04em;'
    'padding:4px 11px;border-radius:999px;border:1px solid #23B8A6;">{abzeichen}</span></div></div>'
    '<div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:22px;">{kacheln}</div>')

_KACHELN_CONT = '<div style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:22px;">'


def kopf_lesen(kopf):
    """KOPF -> dict mit stil, lang, augenbraue, modell, abzeichen, kacheln, schweif"""
    i = kopf.find('<div class="sof-hw"')
    stil = kopf[:i]
    m = re.search(r'<div class="sof-hw" lang="([a-z]{2})">', kopf)
    au = re.search(r'margin-bottom:4px;">([^<]*)</div><h2[^>]*>([^<]*)</h2>', kopf)
    ab = re.search(r'border:1px solid #23B8A6;">([^<]*)</span>', kopf)
    j = kopf.find(_KACHELN_CONT)
    k = kopf.find('</div>', kopf.rfind('</div></div>', j, len(kopf)))
    kacheln = re.findall(r'<div class="sof-kachel".*?</div></div>', kopf[j:], re.S)
    ende = kopf.rindex(kacheln[-1]) + len(kacheln[-1]) + len('</div>')
    return {'stil': stil, 'lang': m.group(1) if m else 'de',
            'augenbraue': au.group(1) if au else '', 'modell': au.group(2) if au else '',
            'abzeichen': ab.group(1) if ab else '',
            'kacheln': [re.search(r'margin-bottom:3px;">([^<]*)</div><div style="font-size:17px[^"]*">([^<]*)</div>', x).groups()
                        for x in kacheln],
            'schweif': kopf[ende:]}


def kopf_bauen(d):
    kach = ''.join(KACHEL.format(k=k, v=v) for k, v in d['kacheln'])
    return d['stil'] + KOPF_RAHMEN.format(lang=d['lang'], augenbraue=d['augenbraue'],
                                          modell=d['modell'], abzeichen=d['abzeichen'],
                                          kacheln=kach) + d['schweif']


# -------------------------------------------------- vollstaendige Beschreibung

def beschreibung_zerlegen(t):
    """Beschreibung -> Bauteile, aus denen sie sich wieder erzeugen laesst."""
    ab = abschnitte(t)
    d = {'reihenfolge': [n for n, _ in ab], 'fest': {}, 'kopf': None, 'technik': None}
    for n, h in ab:
        if n == 'KOPF':
            d['kopf'] = kopf_lesen(h)
        elif n == 'Technische Daten' or (d['technik'] is None and '<svg' in h and 'sof-zeile' in h
                                         and n not in ('KOPF', 'FUSS')):
            gr = gruppen_lesen(h)
            i = h.find('border-top:1px solid #eef2f6;">') + len('border-top:1px solid #eef2f6;">')
            d['technik'] = {'name': n, 'rumpf': h[:i], 'gruppen': gr}
            for g in gr:
                if g['svg']:
                    g['zeichnung'] = zeichnung_lesen(g['svg'])
        else:
            d['fest'].setdefault(n, []).append(h)
    return d


def beschreibung_bauen(d):
    aus = []
    verbraucht = {}
    for n in d['reihenfolge']:
        if n == 'KOPF':
            aus.append(kopf_bauen(d['kopf']))
        elif d['technik'] and n == d['technik']['name'] and 'TECHNIK' not in verbraucht:
            verbraucht['TECHNIK'] = True
            gr = []
            for g in d['technik']['gruppen']:
                g = dict(g)
                if g.get('zeichnung') and g['zeichnung'][0] is not None:
                    g['svg'] = zeichnung_bauen(*g['zeichnung'])
                gr.append(g)
            aus.append(d['technik']['rumpf'] + technik_bauen(gr) + '</div></details>')
        else:
            k = verbraucht.get(n, 0)
            aus.append(d['fest'][n][k])
            verbraucht[n] = k + 1
    return ''.join(aus)
