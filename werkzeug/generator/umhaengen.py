import json, urllib.request, urllib.error, time
T = open('/home/claude/cards/zugang/token').read().strip()
BASE = "https://app.ecwid.com/api/v3/123703327"
def api(method, pfad, body=None):
    daten = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE+pfad, data=daten, method=method)
    r.add_header("Authorization", "Bearer "+T)
    if daten: r.add_header("Content-Type","application/json")
    try:
        with urllib.request.urlopen(r) as a: return json.loads(a.read().decode())
    except urllib.error.HTTPError as e: return {"FEHLER": e.code, "text": e.read().decode()[:300]}

DELL, HPE = 210429787, 210429788
UM = [
 (210433797, "Dell PowerEdge",      DELL, 10),
 (210433545, "Dell PowerVault",     DELL, 20),
 (210433544, "HPE ProLiant",        HPE,  10),
 (210433798, "HPE MSA",             HPE,  20),
 (210433546, "HPE Disk Enclosure",  HPE,  30),
]
for kid, name, parent, order in UM:
    a = api("PUT", "/categories/%d" % kid, {"parentId": parent, "orderBy": order})
    print("%-22s -> parent %d  %s" % (name, parent, a))
    time.sleep(0.4)
