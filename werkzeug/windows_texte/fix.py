import sys,json,re,copy,gzip;sys.path.insert(0,'/home/claude/hw')
from anlegen import _ruf
L=('de','en','el')
SK10=['10000','10010','10011','10012','10020','10030','10040','10060','10065','10070','10075']
SK11=['11000','11010','11011','11012','11020','11030','11040','11060','11070']
VOL=['10012','10030','10040','10060','10065','10070','10075','11012','11030','11040','11060','11070']
MAK=['10030','10040','10060','10065','10070','10075','11030','11040','11060','11070']
def hol(s):
    r=_ruf('GET','/products?sku=%s'%s)['items']; r=[x for x in r if x['sku']==s]; assert len(r)==1; return r[0]
SNAP={'de':('>Snap Layouts für Multitasking<','>Fenster andocken (Snap)<'),'en':('>Snap Layouts for multitasking<','>Snap windows side by side<'),'el':('>Snap Layouts για multitasking<','>Τακτοποίηση παραθύρων (Snap)<')}
ESU={'de':('Es erscheinen keine kostenlosen Sicherheitsupdates mehr. Für Geschäftskunden bietet Microsoft kostenpflichtige Extended Security Updates (ESU) für längstens drei weitere Jahre an.',
 'Sicherheitsupdates gibt es seitdem nur noch über das Programm Extended Security Updates (ESU): für privat genutzte PCs bis zum 12. Oktober 2027, für Geschäftskunden kostenpflichtig für längstens drei Jahre ab Support-Ende.'),
'en':('No further free security updates are released. For business customers Microsoft offers paid Extended Security Updates (ESU) for up to three more years.',
 'Since then, security updates have only been available through the Extended Security Updates (ESU) program: until 12 October 2027 for PCs in personal use, and as a paid service for business customers for up to three years after end of support.'),
'el':('Δεν κυκλοφορούν πλέον δωρεάν ενημερώσεις ασφαλείας. Για επιχειρήσεις η Microsoft προσφέρει επί πληρωμή Extended Security Updates (ESU) για έως τρία ακόμη χρόνια.',
 'Έκτοτε οι ενημερώσεις ασφαλείας διατίθενται μόνο μέσω του προγράμματος Extended Security Updates (ESU): για υπολογιστές προσωπικής χρήσης έως τις 12 Οκτωβρίου 2027 και για επιχειρήσεις επί πληρωμή, για έως τρία χρόνια μετά τη λήξη της υποστήριξης.')}
VV={'de':('Vollversion','Upgrade-Lizenz'),'en':('Full version','Upgrade license'),'el':('Πλήρης έκδοση','Άδεια αναβάθμισης')}
E11000={'de':('Dieselbe Pro-Edition als geprüfte Pre-Owned-Lizenz — funktionsidentisch,','Mehr Funktionen als Home: die Pro-Edition als geprüfte Pre-Owned-Lizenz — funktionsidentisch zur Neulizenz,'),
'en':('The same Pro edition as a verified pre-owned license — functionally identical,','More features than Home: the Pro edition as a verified pre-owned license — functionally identical to a new one,'),
'el':('Η ίδια έκδοση Pro ως ελεγμένη μεταχειρισμένη άδεια χρήσης — λειτουργικά ταυτόσημη,','Περισσότερες δυνατότητες από την έκδοση Home: η έκδοση Pro ως ελεγμένη μεταχειρισμένη άδεια χρήσης — λειτουργικά ταυτόσημη με νέα,')}
E11020={'de':(E11000['de'][0],'Wenn Sie die Zusatzfunktionen von Pro for Workstations nicht benötigen, ist Windows 11 Pro Volume die wirtschaftlichere Wahl — als geprüfte Pre-Owned-Lizenz,'),
'en':(E11000['en'][0],'If you do not need the additional features of Pro for Workstations, Windows 11 Pro Volume is the more economical choice — a verified pre-owned license,'),
'el':(E11000['el'][0],'Αν δεν χρειάζεστε τις πρόσθετες δυνατότητες της έκδοσης Pro for Workstations, το Windows 11 Pro Volume είναι η πιο οικονομική επιλογή — ελεγμένη μεταχειρισμένη άδεια χρήσης,')}
def ws(x):
    if isinstance(x,str): return re.sub(r'for Workstation(?!s)','for Workstations',x)
    if isinstance(x,dict): return {k:ws(v) for k,v in x.items()}
    return x
def neu(p):
    s=p['sku']; D=dict(p['descriptionTranslated']); at=copy.deepcopy(p['attributes']); b={}
    for l in L:
        d=D[l]
        def r(a,z,n=1):
            nonlocal d
            assert d.count(a)==n,(s,l,d.count(a),a[:70]); d=d.replace(a,z)
        if s in SK10: r(*SNAP[l])
        if s in('10000','10010','10011','10012','10020'): r(*ESU[l])
        if s in VOL: r('>%s<'%VV[l][0],'>%s<'%VV[l][1])
        if s=='11000': r(*E11000[l])
        if s=='11020': r(*E11020[l])
        if s!='11012':
            z='69.' if l=='en' else '69,'
            r('>%s<span data-sofp-sku="11012">'%z,'><span data-sofp-sku="11012">')
        if s in('10000','11000'):
            c=(',','.')[l=='en']
            r('data-sofp-sku="11012">69%s95 €'%c,'data-sofp-sku="11011">89%s95 €'%c)
            r('data-sofp-diff="11010|11012">180%s00 €'%c,'data-sofp-diff="11010|11011">160%s00 €'%c)
            r('Windows 11 Pro Volume','Windows 11 Pro System Builder',2)
            r('/products/microsoft-windows-11-pro-volume','/products/microsoft-windows-11-pro-system-builder')
        D[l]=d
    for a in at:
        if a['name']=='License type' and s in VOL:
            assert a['value']=='Full version'; a['value']=VV['en'][1]; a['valueTranslated']={l:VV[l][1] for l in L}
        if a['name']=='Activation' and s in MAK:
            assert a['value']=='MAK / KMS'; a['value']='MAK (online)'; a['valueTranslated']={'de':'MAK (online)','en':'MAK (online)','el':'MAK (online)'}
    if s in('10020','11020'):
        assert p['customSlug']
        D=ws(D)
        for a in at: a['value']=ws(a['value']); a['valueTranslated']=ws(a.get('valueTranslated') or {})
        for k in('name','nameTranslated','seoTitle','seoTitleTranslated','seoDescription','seoDescriptionTranslated'): b[k]=ws(p[k])
    b['descriptionTranslated']=D
    if at!=p['attributes']:
        b['attributes']=[{k:a[k] for k in('id','value','valueTranslated') if k in a} for a in at]
    return b,at
if __name__=='__main__':
    alt={s:hol(s) for s in SK10+SK11}
    plan={s:neu(p) for s,p in alt.items()}
    print('Plan ok',len(plan)); 
    for s in('10020','11020'): print(plan[s][0]['seoTitleTranslated']['de'],{l:len(plan[s][0]['seoDescriptionTranslated'][l]) for l in L})
    if sys.argv[1:]==['schreiben']:
        with gzip.open('/home/claude/hw/win_fix/SICHERUNG_20_windows_2026-12-23.json.gz','wt') as f: json.dump(alt,f,ensure_ascii=False)
        for s,(b,_) in plan.items():
            r=_ruf('PUT','/products/%d'%alt[s]['id'],b); assert r.get('updateCount')==1,(s,r)
        f=0
        for s,(b,at) in plan.items():
            n=hol(s); soll=dict(alt[s]); soll.update({k:v for k,v in b.items() if k!='attributes'})
            for k in set(soll)|set(n):
                if k in('updated','updateTimestamp','lastModified','description','attributes','url'): continue
                if n.get(k)!=soll.get(k): f+=1; print('ABWEICHUNG',s,k,str(n.get(k))[:120],'|',str(soll.get(k))[:120])
            g=lambda x:sorted((a['id'],a['value'],json.dumps(a.get('valueTranslated'),sort_keys=True)) for a in x)
            if g(n['attributes'])!=g(at): f+=1; print('MERKMALE',s,set(g(n['attributes']))^set(g(at)))
            if n['url']!=alt[s]['url']: f+=1; print('URL',s,n['url'])
        print('geprueft 20, Abweichungen',f)
