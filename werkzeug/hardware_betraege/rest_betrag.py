import sys,json,gzip,re,collections;sys.path.insert(0,'/home/claude/hw/win_fix')
from fix import hol,_ruf
A=[p for p in json.load(open('/tmp/alle.json')) if not re.match(r'5[0-3]\d{3}$',p['sku']) and p.get('descriptionTranslated')]
BET=re.compile(r'(?<![\d.,])(\d{1,3}(?:\.\d{3})*),(\d\d)(?=(?:\s|&nbsp;|\u00a0|\u202f)?(?:€|&euro;))')
def en(d): return BET.sub(lambda m:m[1].replace('.',',')+'.'+m[2],d)
c=collections.Counter(); plan={}
for p in A:
    D=dict(p['descriptionTranslated']); n=len(BET.findall(D['en'])); D['en']=en(D['en']) if p['sku'][:2] in('55','59') else D['en']; c['betraege',n]+=1
    for l,w in(('en','Germany'),('el','Γερμανία')):
        k=D[l].count('Deutschland'); c[l,'Deutschland',k]+=1
        for m in re.finditer(r'.{25}Deutschland.{12}',D[l],re.S): c['ort',l,re.sub(r'\s+',' ',m[0])]+=1
        D[l]=D[l].replace(' · Deutschland',' · '+w)
        for m in re.finditer(r'.{30}Deutschland.{20}',D[l],re.S): c['BLEIBT',l,re.sub(r'\s+',' ',m[0])]+=1
    for x in re.findall(r'[\d.,]*,\d\d\s?€',re.sub('<[^>]+>','|',D['en'])): c['REST',x]+=1
    for x in set(re.findall(r'[\d.,]+\.\d\d(?=\s?€)',D['en'])): c['neu',x]+=1
    if D!=p['descriptionTranslated']: plan[p['sku']]=D
for k,v in sorted(c.items(),key=str): print(v,k)
print(len(plan))
if len(sys.argv)<2: sys.exit()
import concurrent.futures as cf
S='/home/claude/hw/win_fix/SICHERUNG_uebrige_vor_land_2026-12-24.json.gz'
alt={p['sku']:p for p in A}
gzip.open(S,'wt').write(json.dumps(alt,ensure_ascii=False))
def tu(s):
    a=alt[s]; q=hol(s)
    if q['descriptionTranslated']!=a['descriptionTranslated']: return s,'inzwischen geaendert'
    r=_ruf('PUT',f"/products/{a['id']}",{'descriptionTranslated':plan[s]})
    if r['updateCount']!=1: return s,r
    q=hol(s)
    ok=q['descriptionTranslated']==plan[s] and all(q.get(k)==a.get(k) for k in('name','nameTranslated','attributes','price','enabled','url','relatedProducts'))
    return s,ok
with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(tu,plan))
print('gut',sum(x[1] is True for x in R),'von',len(R),[x for x in R if x[1] is not True][:10])
