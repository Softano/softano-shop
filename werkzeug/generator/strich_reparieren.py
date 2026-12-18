# -*- coding: utf-8 -*-
import json, glob, re, subprocess
TOKEN=open('/home/claude/cards/zugang/token').read().strip()
BASIS='https://app.ecwid.com/api/v3/123703327'

WERT={  # sku -> (de, en, el)  Satzteil nach "bis zu" / "up to" / "έως"
 '50108': ('384 GB','384 GB','384 GB'),
 '50109': ('384 GB','384 GB','384 GB'),
 '50124': ('1 TB','1 TB','1 TB'),
 '50125': ('2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM',
           '2 TB with RDIMM modules and up to 8 TB with LRDIMM',
           '2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM'),
}
ALT={'de':'für bis zu -.','en':'for up to -.','el':'για έως -.'}
VOR={'de':'für bis zu ','en':'for up to ','el':'για έως '}

prods=[]
for f in sorted(glob.glob('all_*.json')): prods+=json.load(open(f)).get('items',[])
fehler=0; fertig={}
for sku,(wde,wen,wel) in WERT.items():
    p=[x for x in prods if x.get('sku')==sku][0]
    dt=dict(p['descriptionTranslated'])
    for spr,w in (('de',wde),('en',wen),('el',wel)):
        c=dt[spr].count(ALT[spr])
        if c!=1:
            print('%s/%s >>> %d Treffer' % (sku,spr,c)); fehler+=1
        dt[spr]=dt[spr].replace(ALT[spr], VOR[spr]+w+'.')
    fertig[sku]=(p['id'],dt)
print('Muster mit falscher Trefferzahl:', fehler)
if fehler: raise SystemExit(1)

json.dump({k:v[1] for k,v in fertig.items()}, open('strich_neu.json','w'), ensure_ascii=False)
for sku,(pid,dt) in sorted(fertig.items()):
    rumpf={'descriptionTranslated':dt,'description':dt['en']}
    r=subprocess.run(['curl','-s','-X','PUT','%s/products/%s'%(BASIS,pid),
       '-H','Authorization: Bearer '+TOKEN,'-H','Content-Type: application/json','--data-binary','@-'],
       input=json.dumps(rumpf,ensure_ascii=False).encode(),capture_output=True)
    print('%-6s %s' % (sku, r.stdout.decode().strip()[:40]))
