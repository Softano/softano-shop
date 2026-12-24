"""Partnerplakette mit sauberem Rahmen: alte Haarlinie und Schatten weg, gleichmaessiger Rand. 408x279 fuer 136x93 Anzeige."""
from PIL import Image, ImageDraw
q=Image.open('/home/claude/softano-shop/logos/partner_ms_cloud.webp').convert('RGBA')
b=Image.new('RGBA',q.size,'white'); b.alpha_composite(q)
W,H,S=408,279,6; k=b.convert('RGB').crop((13,13,503,347)).resize((W,H),Image.LANCZOS)
def maske(r,i):
    m=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m).rounded_rectangle((i*S,i*S,(W-i)*S-1,(H-i)*S-1),(r-i)*S,fill=255); return m.resize((W,H),Image.LANCZOS)
o=Image.new('RGB',(W,H),'white'); o.paste((201,209,214),(0,0,W,H),maske(20,0)); o.paste(k,(0,0),maske(20,3)); o.save('plakette-cloud-gross.png')
