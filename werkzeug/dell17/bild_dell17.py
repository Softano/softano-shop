# -*- coding: utf-8 -*-
"""Bild 1 (Dell-Foto) und Bild 2 (Schaechte) fuer die 3 Dell-17G-Modelle."""
import sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau'); sys.path.insert(0, '/home/claude/softano-shop/werkzeug/gen11')
import softano_bild3 as B, softano_bild as SB
from bild_g11 import ohne_schatten
ROH = '/home/claude/hw/dell17/roh/'; AUS = '/home/claude/hw/dell17/bilder/'
WAHL = {'50148': 'dell-per470-10x2-5-bezel-ff', '50149': 'dell-per670-10x2-5-dell-bezel-ff', '50150': 'dell-poweredge-r7725-24x2-5-gallery-2'}
SCH = {'50148': (10, 2.5, '1U Rack', 1), '50149': (10, 2.5, '1U Rack', 1), '50150': (24, 2.5, '2U Rack', 2)}
for sku in (sys.argv[1:] or WAHL):
    tmp = AUS + sku + '_frei.png'; k, weg = ohne_schatten(ROH + WAHL[sku] + '.png', tmp)
    i1 = B.bauen_foto(tmp, AUS + sku + '_bild1.png')
    n, z, bf, he = SCH[sku]; roh = AUS + sku + '_bild2_roh.png'
    SB.schaechtebild(n, z, bf, he, roh); i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
    print(sku, WAHL[sku], weg, i1, i2, flush=True)
