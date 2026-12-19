# -*- coding: utf-8 -*-
"""Bild 1 (HPE-Foto, assets.ext.hpe.com png-alpha) und Bild 2 (Schaechte) der 4 HPE-Gen12-Modelle."""
import sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/gen11')
import softano_bild3 as B, softano_bild as SB
from bild_g11 import ohne_schatten
ROH = '/home/claude/hw/gen12/roh/'; AUS = '/home/claude/hw/gen12/bilder/'
WAHL = {'51128': 'dl320_s00013262', '51129': 'dl360_s00013853', '51130': 'dl380_s00013734', '51209': 'ml350_s00013829'}
SCH = {'51128': (10, 2.5, '1U Rack', 1), '51129': (10, 2.5, '1U Rack', 1), '51130': (24, 2.5, '2U Rack', 2), '51209': (24, 2.5, 'Tower', 0)}
for sku in (sys.argv[1:] or WAHL):
    tmp = AUS + sku + '_frei.png'; k, weg = ohne_schatten(ROH + WAHL[sku] + '.png', tmp)
    i1 = B.bauen_foto(tmp, AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, WAHL[sku], 'Schatten weg', weg, i1, i2, flush=True)
