# -*- coding: utf-8 -*-
"""Schreibt die korrigierten Speicherangaben in den Shop."""
import json, os, subprocess, sys

TOKEN = open('/home/claude/cards/zugang/token').read().strip()
BASIS = 'https://app.ecwid.com/api/v3/123703327'
MM_ID = 338995096          # Merkmal "Max. memory"

BEIDE = {'de': 'bis 2 TB (RDIMM) · 8 TB (LRDIMM)',
         'en': 'up to 2 TB (RDIMM) · 8 TB (LRDIMM)',
         'el': 'έως 2 TB (RDIMM) · 8 TB (LRDIMM)'}

def schlicht(wert):
    return {'de': 'bis ' + wert, 'en': 'up to ' + wert,
            'el': 'έως ' + wert}

# sku -> Merkmalswerte
WERTE = {s: BEIDE for s in ('50123', '51109', '51110', '51112', '51114')}
WERTE.update({'50108': schlicht('384 GB'), '50109': schlicht('384 GB'),
              '50124': schlicht('1 TB'),  '50125': schlicht('2 TB')})

TEXTE = json.load(open('speicher_neu.json'))   # nur fuer die fuenf

def put(pid, rumpf):
    p = subprocess.run(['curl', '-s', '-X', 'PUT',
        '%s/products/%s' % (BASIS, pid),
        '-H', 'Authorization: Bearer ' + TOKEN,
        '-H', 'Content-Type: application/json',
        '--data-binary', '@-'],
        input=json.dumps(rumpf, ensure_ascii=False).encode(), capture_output=True)
    return p.stdout.decode()

for sku in sorted(WERTE):
    alt = json.load(open('sicherung_speicher/%s.json' % sku))
    pid = alt['id']
    attrs = []
    gefunden = False
    for a in alt.get('attributes') or []:
        a = dict(a)
        if a.get('id') == MM_ID:
            a['value'] = WERTE[sku]['en']
            a['valueTranslated'] = dict(WERTE[sku])
            gefunden = True
        attrs.append({k: a[k] for k in ('id', 'value', 'valueTranslated') if k in a})
    if not gefunden:                      # Merkmal fehlte ganz -> anhaengen
        attrs.append({'id': MM_ID, 'value': WERTE[sku]['en'],
                      'valueTranslated': dict(WERTE[sku])})
    rumpf = {'attributes': attrs}
    if sku in TEXTE:
        rumpf['descriptionTranslated'] = TEXTE[sku]
        rumpf['description'] = TEXTE[sku]['en']
    antwort = put(pid, rumpf)
    print('%-6s id %-10s Merkmal %-9s %s' % (
        sku, pid, 'geaendert' if gefunden else 'ERGAENZT', antwort.strip()[:70]))
