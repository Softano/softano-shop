# -*- coding: utf-8 -*-
"""Entwuerfe fuer Sprungleiste (Punkt 3) und Hinweiskasten (Punkt 8)."""
import io

T='#23B8A6'; D='#0F2933'; P='#004146'; G6='#018076'; H='#03BFB5'
GR='#949398'; TX='#374151'; LS='#6b7785'; LN='#e2e8ee'; WL='#EFF5F9'

KOPF = """<style>
*{box-sizing:border-box}
body{margin:0;background:#fff;font:15px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif;color:%s}
.blatt{width:1120px;margin:0 auto;padding:20px 0 40px}
.marke{font:700 11px/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:%s;margin:34px 0 10px}
.hinw{font-size:12.5px;color:%s;margin:9px 0 0}
.titel{margin:0}
.auge{font:700 12px/1 system-ui;letter-spacing:.09em;text-transform:uppercase;color:%s;margin:0 0 5px}
.modell{font:700 25px/1.15 system-ui;color:%s;margin:0 0 9px}
.band{display:inline-block;background:#e7f6f9;color:%s;font:700 12px/1 system-ui;
      letter-spacing:.04em;padding:7px 11px;border-radius:6px}
a{text-decoration:none}
</style>""" % (TX, GR, LS, T, D, D)

ABS = ['Technische Daten','Überblick','Zustand und Herkunft',
       'Was Sie bei der Auswahl beachten sollten','Garantie nach Ihrer Wahl',
       'Was erhalten Sie?','Versand und Lieferzeit','Ihre Softano-Vorteile']

def kopfblock():
    return ('<div class="titel"><div class="auge">Dell PowerEdge · 1U Rack</div>'
            '<div class="modell">R320</div><span class="band">Refurbished · Klasse A</span></div>')

# ---------------------------------------------------------------- Sprungleiste
def L_heute():
    kn = ''.join('<button style="background:none;border:0;border-bottom:2px solid transparent;'
                 'padding:11px 13px 9px;font:600 13px/1.25 system-ui;color:#4a5a67;'
                 'white-space:nowrap;cursor:pointer">%s</button>' % a for a in ABS)
    tat = ('<button style="background:none;border:0;border-left:1px solid %s;padding:11px 16px 9px;'
           'font:600 13px/1.25 system-ui;color:%s;white-space:nowrap;cursor:pointer">Konfigurieren</button>'
           % (LN, T))
    return ('<div style="display:flex;gap:6px;background:#fff;border-bottom:1px solid %s;margin:0 0 18px">'
            '<div style="flex:1 1 auto;min-width:0;display:flex;gap:4px;overflow:hidden">%s</div>%s</div>'
            % (LN, kn, tat))

def L1():
    """Ruhiger Streifen: heller Grund, Pillen, klarer Abstand zum Titel."""
    kn = ''.join('<button style="flex:0 0 auto;background:%s;border:1px solid %s;border-radius:999px;'
                 'padding:7px 14px;font:600 13px/1.2 system-ui;color:%s;white-space:nowrap;'
                 'cursor:pointer">%s</button>' % ('#fff', LN, D, a) for a in ABS)
    tat = ('<button style="flex:0 0 auto;background:%s;border:1px solid %s;border-radius:999px;'
           'padding:7px 16px;font:700 13px/1.2 system-ui;color:#fff;white-space:nowrap;'
           'cursor:pointer">Konfigurieren →</button>' % (T, T))
    return ('<div style="margin:30px 0 0;padding:10px 12px;background:%s;border-radius:12px;'
            'display:flex;gap:7px;align-items:center">'
            '<div style="flex:1 1 auto;min-width:0;display:flex;gap:7px;overflow:hidden">%s</div>%s</div>'
            % (WL, kn, tat))

def L2():
    """Kurznamen statt voller Überschriften -- dann passt alles ohne Überlauf."""
    kurz = ['Technische Daten','Überblick','Zustand','Auswahl','Garantie',
            'Lieferumfang','Versand','Vorteile']
    kn = ''.join('<button style="flex:0 0 auto;background:none;border:0;border-bottom:2px solid transparent;'
                 'padding:10px 2px 8px;margin:0 9px;font:600 13.5px/1.2 system-ui;color:#4a5a67;'
                 'white-space:nowrap;cursor:pointer">%s</button>' % a for a in kurz)
    tat = ('<a style="flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;background:%s;'
           'border-radius:8px;padding:8px 15px;font:700 13px/1.2 system-ui;color:#fff;'
           'white-space:nowrap;margin-left:12px">Konfigurieren →</a>' % T)
    return ('<div style="margin:30px 0 0;border-top:1px solid %s;border-bottom:1px solid %s;'
            'display:flex;align-items:center;gap:0;padding:3px 0">'
            '<div style="flex:1 1 auto;min-width:0;display:flex;overflow:hidden">%s</div>%s</div>'
            % (LN, LN, kn, tat))

def L3():
    """Dunkler Streifen in der zweiten Palette -- hebt sich klar vom Text ab."""
    kurz = ['Technische Daten','Überblick','Zustand','Auswahl','Garantie',
            'Lieferumfang','Versand','Vorteile']
    kn = ''.join('<button style="flex:0 0 auto;background:none;border:0;padding:9px 13px;'
                 'border-radius:7px;font:600 13px/1.2 system-ui;color:rgba(255,255,255,.80);'
                 'white-space:nowrap;cursor:pointer">%s</button>' % a for a in kurz)
    tat = ('<a style="flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;background:%s;'
           'border-radius:7px;padding:9px 15px;font:700 13px/1.2 system-ui;color:%s;'
           'white-space:nowrap">Konfigurieren →</a>' % (H, P))
    return ('<div style="margin:30px 0 0;padding:7px 10px;border-radius:12px;'
            'background:linear-gradient(100deg,%s,%s);display:flex;align-items:center;gap:6px">'
            '<div style="flex:1 1 auto;min-width:0;display:flex;gap:2px;overflow:hidden">%s</div>%s</div>'
            % (P, G6, kn, tat))

# ---------------------------------------------------------------- Hinweiskasten
TEXT = ('Den Preis ermitteln wir nach Ihrer Konfiguration. Sie bekommen von uns '
        '<strong>immer drei Angebote</strong> zur Auswahl, nicht nur eines – in der Regel '
        'binnen eines Werktages und für Sie unverbindlich.')

def K_heute():
    return ('<div style="background:#e7f6f9;border:1.5px solid %s;border-radius:12px;padding:14px 16px;'
            'display:flex;gap:11px;align-items:flex-start">'
            '<span style="color:%s;display:inline-flex"><svg fill="none" height="17" stroke="currentColor" '
            'stroke-width="1.4" viewBox="0 0 16 16" width="17"><circle cx="8" cy="8" r="6"></circle>'
            '<path d="M8 5v3.5l2.5 1.5"></path></svg></span>'
            '<div style="font-size:15px;line-height:1.6;color:%s;text-align:justify">%s</div></div>'
            % (T, T, TX, TEXT))

def K1():
    """Drei Punkte statt eines Blocks -- das Versprechen wird zählbar."""
    punkte = [('Drei Angebote', 'zur Auswahl, nicht nur eines'),
              ('Ein Werktag', 'in der Regel bis zum Angebot'),
              ('Unverbindlich', 'keine Kosten, keine Bindung')]
    z = ''.join('<div style="flex:1 1 0;min-width:150px;padding:0 16px;%s">'
                '<div style="font:700 15px/1.25 system-ui;color:%s;margin:0 0 3px">%s</div>'
                '<div style="font-size:13px;line-height:1.45;color:%s">%s</div></div>'
                % ('' if i == 0 else 'border-left:1px solid #bde3e8;', D, a, LS, b)
                for i, (a, b) in enumerate(punkte))
    return ('<div style="background:#e7f6f9;border:1px solid #9fd8de;border-radius:12px;padding:16px 4px">'
            '<div style="font:700 11px/1 system-ui;letter-spacing:.09em;text-transform:uppercase;'
            'color:%s;margin:0 0 12px;padding:0 16px">So läuft Ihre Anfrage</div>'
            '<div style="display:flex;flex-wrap:wrap;gap:4px">%s</div></div>' % (G6, z))

def K2():
    """Aussage gross, Begründung klein -- der Satz wird zur Zusage."""
    return ('<div style="border:1px solid #9fd8de;border-radius:14px;overflow:hidden;'
            'display:flex;flex-wrap:wrap">'
            '<div style="flex:0 0 auto;width:150px;background:linear-gradient(150deg,%s,%s);'
            'padding:20px 18px;color:#fff;display:flex;flex-direction:column;justify-content:center">'
            '<div style="font:700 30px/1 system-ui">3</div>'
            '<div style="font:600 13px/1.3 system-ui;margin:5px 0 0;color:rgba(255,255,255,.88)">'
            'Angebote zur<br>Auswahl</div></div>'
            '<div style="flex:1 1 300px;min-width:0;background:#e7f6f9;padding:18px 20px">'
            '<div style="font:600 15.5px/1.45 system-ui;color:%s;margin:0 0 6px">'
            'Den Preis ermitteln wir nach Ihrer Konfiguration.</div>'
            '<div style="font-size:13.5px;line-height:1.55;color:%s">Sie bekommen immer drei Angebote '
            'zur Auswahl, nicht nur eines – in der Regel binnen eines Werktages und für Sie '
            'unverbindlich. Das macht sonst kaum ein Anbieter.</div></div></div>'
            % (P, G6, D, LS))

def K3():
    """Schlicht und hell -- nur Typografie, kein Farbkasten."""
    return ('<div style="border-left:3px solid %s;padding:4px 0 4px 18px">'
            '<div style="font:600 16.5px/1.45 system-ui;color:%s;margin:0 0 7px">'
            'Immer drei Angebote zur Auswahl – nicht nur eines.</div>'
            '<div style="font-size:14px;line-height:1.6;color:%s">Den Preis ermitteln wir nach Ihrer '
            'Konfiguration, in der Regel binnen eines Werktages. Für Sie unverbindlich.</div></div>'
            % (T, D, LS))

bloecke = [
 ('SPRUNGLEISTE — HEUTE', kopfblock() + L_heute(), 'Acht volle Überschriften, 265 px laufen über den Rand. Keine Luft zum Titel.'),
 ('L1 — Pillen auf hellem Grund', kopfblock() + L1(), '30 px Abstand, abgesetzter Streifen, „Konfigurieren" als gefüllte Pille.'),
 ('L2 — Kurznamen, feine Linien', kopfblock() + L2(), 'Kurznamen statt voller Überschriften: alles passt ohne Überlauf.'),
 ('L3 — dunkler Streifen', kopfblock() + L3(), 'Verlauf aus der zweiten Palette. Hebt sich klar vom Text ab.'),
 ('HINWEISKASTEN — HEUTE', K_heute(), 'Ein Textblock im Blocksatz mit Uhr-Symbol.'),
 ('K1 — drei Punkte', K1(), 'Macht das Versprechen zählbar: drei Angebote, ein Werktag, unverbindlich.'),
 ('K2 — die Drei als Zahl', K2(), 'Die Zusage wird zum Blickfang, der Text bleibt daneben lesbar.'),
 ('K3 — schlicht, nur Typografie', K3(), 'Kein Kasten, nur ein Strich. Ruhigste Lösung.'),
]
teile=[KOPF,'<div class="blatt">']
for n,h,note in bloecke:
    teile.append('<div class="marke">%s</div>%s<div class="hinw">%s</div>' % (n,h,note))
teile.append('</div>')
io.open('entwuerfe.html','w',encoding='utf-8').write(''.join(teile))
print('gebaut')
