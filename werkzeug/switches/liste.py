# -*- coding: utf-8 -*-
"""Switch-Artikel 55101-55116: Nummer, Herstellernummer, Zustand, "Aehnliche Modelle".
   Stand 19.12.2026: Cisco 3850-24T/48T/48P/12X48U entfallen (Support bei Cisco seit 31.10.2025 beendet),
   daher 16 statt 20 Artikel, fortlaufend neu nummeriert."""
ARTIKEL = {
 '55101': ('Juniper', 'EX4300-48P', 'ref'),
 '55102': ('Juniper', 'EX4300-48MP', 'ref'),
 '55103': ('Cisco', 'C1300-24P-4G', 'neu'),
 '55104': ('Cisco', 'WS-C3560CX-8PC-S', 'ref'),
 '55105': ('Fortinet', 'FS-224E', 'ref'),
 '55106': ('Cisco', 'WS-C2960X-24PD-L', 'ref'),
 '55107': ('Cisco', 'WS-C2960X-48LPS-L', 'ref'),
 '55108': ('Cisco', 'WS-C2960X-48FPD-L', 'ref'),
 '55109': ('Cisco', 'WS-C2960X-48TD-L', 'ref'),
 '55110': ('Cisco', 'WS-C3850-12S-E', 'ref'),
 '55111': ('Cisco', 'WS-C3850-24XS-S', 'ref'),
 '55112': ('Aruba', 'JL259A', 'neu'),
 '55113': ('Cisco', 'C1200-48T-4X', 'ref'),
 '55114': ('Dell', 'S5232F-ON', 'ref'),
 '55115': ('Arista', 'DCS-7060CX-32S', 'ref'),
 '55116': ('Ubiquiti', 'US-48', 'ref'),
}
# Je vier, inhaltlich passend: PoE-Zugang, 1G ohne PoE, kompakt, Glasfaser/10G, Rechenzentrum
VERWANDT = {
 '55101': ['55102', '55108', '55107', '55106'], '55102': ['55101', '55108', '55107', '55103'],
 '55103': ['55106', '55105', '55112', '55104'], '55104': ['55103', '55106', '55105', '55112'],
 '55105': ['55103', '55112', '55106', '55104'], '55106': ['55103', '55105', '55112', '55108'],
 '55107': ['55108', '55101', '55106', '55109'], '55108': ['55107', '55101', '55102', '55106'],
 '55109': ['55113', '55116', '55107', '55110'], '55110': ['55111', '55109', '55113', '55112'],
 '55111': ['55110', '55114', '55115', '55113'], '55112': ['55103', '55105', '55106', '55104'],
 '55113': ['55109', '55116', '55111', '55110'], '55114': ['55115', '55111', '55110', '55113'],
 '55115': ['55114', '55111', '55110', '55113'], '55116': ['55113', '55109', '55107', '55112'],
}
assert all(len(v) == 4 and len(set(v)) == 4 and k not in v and all(x in ARTIKEL for x in v) for k, v in VERWANDT.items())
assert set(VERWANDT) == set(ARTIKEL)
