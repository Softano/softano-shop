import json, urllib.request, urllib.error, time
T=open('/home/claude/cards/zugang/token').read().strip()
B="https://app.ecwid.com/api/v3/123703327"
def api(m,p,b=None):
    d=json.dumps(b).encode() if b is not None else None
    r=urllib.request.Request(B+p,data=d,method=m); r.add_header("Authorization","Bearer "+T)
    if d: r.add_header("Content-Type","application/json")
    try:
        with urllib.request.urlopen(r) as a: return json.loads(a.read().decode())
    except urllib.error.HTTPError as e: return {"FEHLER":e.code,"text":e.read().decode()[:300]}

# 1) meine neue Dublette entfernen
print("loesche meine 210429792:", api("DELETE","/categories/210429792"))
time.sleep(0.5)
# 2) die alte unter Hardware haengen, neben Dell und HPE
print("haenge 203821506 unter Hardware:", api("PUT","/categories/203821506",{"parentId":193565024,"orderBy":70}))
