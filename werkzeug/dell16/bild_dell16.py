# -*- coding: utf-8 -*-
"""Bild 1 (Dell-Foto, freigestellt, Glow + Wasserzeichen) und Bild 2 (Schaechte)
   fuer die 13 Dell-16G-Modelle. Fotos: i.dell.com (fmt=png-alpha)."""
import sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau')
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/gen11')
import softano_bild3 as B, softano_bild as SB
from bild_g11 import ohne_schatten
ROH = '/home/claude/hw/dell16/roh/alle/'
AUS = '/home/claude/hw/dell16/bilder/'
WAHL = {'50137': 'r360_2', '50138': 'r660xs_2', '50139': 'r6615_2', '50140': 'r6625_2',
        '50141': 'r760xa_2', '50142': 'r760xd2_1', '50143': 'r760xs_2',
        '50144': 'r7615_dell-per7615-24x2-5-lcd-bezel-ff-td', '50145': 'r7625_2',
        '50146': 'r860_2', '50147': 'r960_2', '50216': 't160_1', '50217': 't560_1'}
SCH = {'50137': (8, 2.5, '1U Rack', 1), '50138': (10, 2.5, '1U Rack', 1), '50139': (10, 2.5, '1U Rack', 1),
       '50140': (10, 2.5, '1U Rack', 1), '50141': (8, 2.5, '2U Rack', 2), '50142': (12, 3.5, '2U Rack', 2),
       '50143': (24, 2.5, '2U Rack', 2), '50144': (24, 2.5, '2U Rack', 2), '50145': (24, 2.5, '2U Rack', 2),
       '50146': (24, 2.5, '2U Rack', 2), '50147': (32, 2.5, '4U Rack', 4), '50216': (3, 3.5, 'Tower', 0),
       '50217': (24, 2.5, 'Tower', 0)}
if __name__ == '__main__':
    nur = sys.argv[1:] or list(WAHL)
    for sku in nur:
        tmp = AUS + sku + '_frei.png'
        k, weg = ohne_schatten(ROH + WAHL[sku] + '.png', tmp)
        i1 = B.bauen_foto(tmp, AUS + sku + '_bild1.png')
        n, z, bf, he = SCH[sku]
        roh = AUS + sku + '_bild2_roh.png'
        SB.schaechtebild(n, z, bf, he, roh)
        i2 = B.bauen_zeichnung(roh, AUS + sku + '_bild2.png')
        print(sku, WAHL[sku], 'Schatten weg', weg, i1, i2, flush=True)
