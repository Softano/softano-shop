"""Baut Vorlagen.gs fuer die Bestellautomatik (Apps Script) aus den freigegebenen Mustern.
Aufruf im Ordner mit f_*.html: python3 automat.py <stand> <ausgabe.gs>
Platzhalter {{...}} ersetzt das Skript; <!--QR--> ... <!--/QR--> entfaellt ohne QR-Dienst."""
import sys,copy,json
stand,aus=sys.argv[1:3]; sys.argv=sys.argv[:1]
import muster as M, mails as X
from texte5 import N
BILD=f'https://cdn.jsdelivr.net/gh/Softano/softano-shop@{stand}/mail/'
T0=copy.deepcopy(M.T)
for l,t in M.T.items():
    t['nr']='{{nr}}'; t['anr']='{{anrede}}'
    t['zt']={'de':'Bitte überweisen Sie {{betrag}}','en':'Please transfer {{betrag}}','el':'Ποσό πληρωμής: {{betrag}}'}[l]
    t['z']=[(t['z'][0][0],'{{bank_name}}'),(t['z'][1][0],'{{bank_iban}}'),(t['z'][2][0],'{{bank_bic}}')]+t['z'][3:]
M.SCHLOSS=X.SCHLOSS=BILD+'ic-schloss.png'; M.BADGE=X.BADGE=BILD+'plakette-cloud-gross.png'
_q=M.qr; M.qr=lambda:'{{qr}}'
DAT={'de':('24.12.2026','07.01.2027'),'en':('24 December 2026','7 January 2027'),'el':('24.12.2026','07.01.2027')}
LINK={'erinnerung':'{{konto}}','storno':'{{shop}}','nachfrage':'mailto:support@softano.eu?subject={{nr}}'}
BETREFF={'erinnerung':{'de':'Ihre Bestellung {{nr}}: Zahlung noch offen','en':'Your order {{nr}}: payment outstanding','el':'Παραγγελία {{nr}}: εκκρεμεί η πληρωμή'},
 'storno':{'de':'Ihre Bestellung {{nr}} ist storniert','en':'Your order {{nr}} has been cancelled','el':'Η παραγγελία σας {{nr}} ακυρώθηκε'},
 'nachfrage':{'de':'Hat die Aktivierung geklappt? Bestellung {{nr}}','en':'Did the activation work? Order {{nr}}','el':'Ολοκληρώθηκε η ενεργοποίηση; Παραγγελία {{nr}}'}}
R={}
for m in ('erinnerung','storno','nachfrage'):
    R[m]={}
    for l in ('de','en','el'):
        t=copy.deepcopy(N[m][l]); s=json.dumps(t,ensure_ascii=False)
        s=s.replace(DAT[l][0],'{{datum}}').replace(DAT[l][1],'{{frist}}'); X.N={m:{l:json.loads(s)}}
        q=X.baue(m,l)
        if '{{qr}}' in q:
            a=q.index('<td width="112" class="w" valign="top" align="center"'); b=q.index('</td>',a)+5
            q=q[:a]+'<!--QR-->'+q[a:b]+'<!--/QR-->'+q[b:]
        a='href="https://softano.eu" style="display:inline-block;background'; assert q.count(a)==1
        q=q.replace(a,f'href="{LINK[m]}" style="display:inline-block;background')
        for x in ('24.12.','07.01.','675','837','Weber','Collins','SOF-','data:image','[GR','example'): assert x not in q,(m,l,x)
        R[m][l]={'betreff':BETREFF[m][l],'html':q}
open(aus,'w').write('// Automatisch gebaut mit werkzeug/bestellmails/automat.py -- nicht von Hand aendern.\nvar MAILS = '+json.dumps(R,ensure_ascii=False)+';\n')
import re; print(len(open(aus).read()),sorted(set(re.findall(r'\{\{\w+\}\}',open(aus).read()))))
