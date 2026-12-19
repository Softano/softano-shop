import sys
sys.path.insert(0, '/home/claude/softano-shop/werkzeug/bildbau')
import softano_bild as SB, softano_bild3 as B
L = {'51121': (6, 2.5, '1U Rack', 1), '51122': (10, 2.5, '1U Rack', 1), '51123': (10, 2.5, '1U Rack', 1),
     '51124': (24, 2.5, '2U Rack', 2), '51125': (10, 2.5, '1U Rack', 1), '51126': (24, 2.5, '2U Rack', 2),
     '51127': (24, 2.5, '2U Rack', 2), '51207': (16, 2.5, 'Tower', 0), '51208': (8, 2.5, 'Tower', 0)}
for sku, (n, z, bf, he) in L.items():
    roh = 'bilder/%s_bild2_roh.png' % sku
    SB.schaechtebild(n, z, bf, he, roh)
    print(sku, B.bauen_zeichnung(roh, 'bilder/%s_bild2.png' % sku))
