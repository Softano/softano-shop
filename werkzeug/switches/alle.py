# -*- coding: utf-8 -*-
"""Alle Switch-Datensaetze, Artikelnamen und SEO-Felder an einem Ort."""
import k55101, k_juniper, k_cisco, k_rest, liste
K = {'55101': k55101.S}
for m in (k_juniper, k_cisco, k_rest):
    K.update(m.K)
assert set(K) == set(liste.ARTIKEL), set(K) ^ set(liste.ARTIKEL)

P = lambda n: ('%s-Port-PoE+-Switch' % n, '%s-Port PoE+ Switch' % n, 'Switch %s θυρών PoE+' % n)
S_ = lambda n: ('%s-Port-Switch' % n, '%s-Port Switch' % n, 'Switch %s θυρών' % n)
TYP = {
 '55101': P(48), '55102': ('48-Port-Multigigabit-Switch', '48-Port Multigigabit Switch', 'Switch multigigabit 48 θυρών'),
 '55103': P(24), '55104': ('8-Port-PoE+-Kompaktswitch', '8-Port PoE+ Compact Switch', 'Compact switch 8 θυρών PoE+'),
 '55105': S_(24), '55106': P(24), '55107': P(48), '55108': P(48), '55109': S_(48),
 '55110': ('12-Port-SFP-Switch', '12-Port SFP Switch', 'Switch 12 θυρών SFP'),
 '55111': ('24-Port-10-GbE-Switch', '24-Port 10 GbE Switch', 'Switch 24 θυρών 10 GbE'),
 '55112': S_(24), '55113': S_(48),
 '55114': ('32-Port-100-GbE-Switch', '32-Port 100 GbE Switch', 'Switch 32 θυρών 100 GbE'),
 '55115': ('32-Port-100-GbE-Switch', '32-Port 100 GbE Switch', 'Switch 32 θυρών 100 GbE'),
 '55116': S_(48),
}
ART = {'de': 'Switch', 'en': 'Switch', 'el': 'Switch'}
ZU = {'neu': (('Neu', 'New', 'Καινούριο'), ('neu', 'new', 'καινούριο')),
      'ref': (('Refurbished',) * 3, ('refurbished',) * 3)}
ENDE = (' 12 Monate Garantie – Angebot anfragen.', ' 12 months warranty – request a quotation.', ' Εγγύηση 12 μηνών – ζητήστε προσφορά.')
SPR = ('de', 'en', 'el')


def kopf(nr):
    S = K[nr]; gross, klein = ZU[S['zustand']]
    name, seot, seod = {}, {}, {}
    for i, s in enumerate(SPR):
        name[s] = '%s – %s (%s)' % (S['karte'], TYP[nr][i], gross[i])
        t = '%s – %s | Softano.eu' % (S['karte'], TYP[nr][i])
        if len(t) > 60:
            t = '%s | Softano.eu' % S['karte']
        assert len(t) <= 60, (nr, t)
        seot[s] = t
        k = [w for _, w in S[s]['kacheln'][:5]]
        d = '%s, %s, %s.%s' % (TYP[nr][i], klein[i], ', '.join(k[:4]), ENDE[i])
        if len(d) > 160:
            d = '%s, %s, %s.%s' % (TYP[nr][i], klein[i], ', '.join(k[:3]), ENDE[i])
        assert len(d) <= 160, (nr, s, len(d))
        seod[s] = d
    return name, seot, seod

LINIE = {'55101': 'Juniper EX', '55102': 'Juniper EX', '55103': 'Cisco Catalyst', '55104': 'Cisco Catalyst',
         '55105': 'Fortinet FortiSwitch', '55106': 'Cisco Catalyst', '55107': 'Cisco Catalyst', '55108': 'Cisco Catalyst',
         '55109': 'Cisco Catalyst', '55110': 'Cisco Catalyst', '55111': 'Cisco Catalyst', '55112': 'Aruba 2930F',
         '55113': 'Cisco Catalyst', '55114': 'Dell PowerSwitch', '55115': 'Arista 7060X', '55116': 'Ubiquiti UniFi'}
HERSTELLER = {'55101': 'Juniper', '55102': 'Juniper', '55105': 'Fortinet', '55112': 'HPE Aruba Networking',
              '55114': 'Dell', '55115': 'Arista', '55116': 'Ubiquiti'}
BAUFORM = {'55104': ('Compact', None)}   # alle uebrigen: 1U Rack, 1U
