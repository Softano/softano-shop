# -*- coding: utf-8 -*-
"""Bild 1 und Bild 2 der Fujitsu-M8/M7-Gruppe (20.12.2026).
Quellen: eu.fsastech.com/media (freigestellte PNG, M8 und TX2550 M7);
Titelbilder der Fsas-System-Konfiguratoren cnfg*.pdf (weisser Grund, M7 und GX2560 M7)."""
import sys
src = open('/home/claude/hw/lenovo_neu/bild_lv4.py').read().split("ROH = ")[0]
exec(src)
ROH = '/home/claude/hw/fujitsu_neu/roh/'; AUS = '/home/claude/hw/fujitsu_neu/bilder/'
SCH = {'53110': (10, 2.5, '1U Rack', 1), '53111': (24, 2.5, '2U Rack', 2), '53112': (24, 2.5, '3U Rack', 3),
       '53113': (10, 2.5, '1U Rack', 1), '53114': (24, 2.5, '2U Rack', 2), '53115': (24, 2.5, '3U Rack', 3),
       '53116': (8, 2.5, '4U Rack', 4), '53205': (32, 2.5, 'Tower', 0)}
import glob
sys.path.insert(0, '/home/claude/hw/fujitsu_neu/werkzeug')
import spiegel


def weiss_ohne_spiegel(q, z):
    t = '/tmp/fj7_ohne_spiegel.png'; spiegel.weg(q, t); return frei_weiss(t, z)


for sku in (sys.argv[1:] or SCH):
    q = glob.glob(ROH + sku + '.*')[0]
    i1 = (weiss_ohne_spiegel if q.endswith('.jpg.png') else B.bauen_foto)(q, AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, i1, i2, flush=True)
