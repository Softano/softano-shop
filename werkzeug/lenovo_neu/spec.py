import re,html,sys
def clean(x):
    x=re.sub(r'<br\s*/?>|</li>|</p>','; ',x); x=re.sub(r'<[^>]+>','',x)
    return re.sub(r'\s+',' ',html.unescape(x)).strip(' ;')
def abschnitt(t,titel):
    m=re.search(r'<h2[^>]*>\s*'+titel+r'\s*(<a|</h2>)',t)
    if not m: return ''
    n=t.find('<h2',m.end()); return t[m.end():n]
def tab(f,titel='Standard specifications'):
    t=open(f,encoding='utf-8',errors='ignore').read(); seg=abschnitt(t,titel)
    rows=[]
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',seg,re.S):
        c=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',tr,re.S)
        if len(c)==2: rows.append((clean(c[0]),clean(c[1])))
    return rows
def text(f,titel): 
    t=open(f,encoding='utf-8',errors='ignore').read(); return clean(abschnitt(t,titel))
if __name__=='__main__':
    for k,v in tab(sys.argv[1]): print('##',k,'::',v[:int(sys.argv[2]) if len(sys.argv)>2 else 600])
