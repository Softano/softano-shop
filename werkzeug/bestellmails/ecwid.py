"""Baut aus den freigegebenen Mustern (muster.py, mails.py) die Ecwid-Vorlagen in FreeMarker.
Aufruf: python3 ecwid.py <ausgabeordner> -> bestellbestaetigung.ftl, zahlung.ftl, *_betreff.ftl
Im Ordner muessen f_de/en/el.html und plakette-cloud-gross.png liegen. Bilder kommen vom CDN, nichts eingebettet.
Bankdaten: nur im Kopf der Vorlage (bank_*), nie im Repo."""
import sys,os,copy
aus=os.path.abspath(sys.argv[1]); sys.argv=sys.argv[:1]; os.makedirs(aus,exist_ok=True)
import muster as M, mails as X
from texte5 import N
BILD='https://cdn.jsdelivr.net/gh/Softano/softano-shop@__STAND__/mail/'
NR='${order.number}'
# Ausdruecke, die in allen Mails gleich sind
VOR='''<#assign spr="en"><#attempt><#assign probe><@rosetta.message key="__KEY__" /></#assign><#assign probe=probe?trim?lower_case><#if probe?contains("bestell") || probe?contains("herunter") || probe?contains("datei")><#assign spr="de"><#elseif probe?contains("α") || probe?contains("ο") || probe?contains("ι")><#assign spr="el"></#if><#recover><#assign spr="en"></#attempt>
<#assign bank_name="[Softano Enterprise Solutions IKE]" bank_iban="[IBAN folgt]" bank_bic="[BIC folgt]" qr_dienst="">
<#assign bezahlt=(order.isPaid)!false online=(order.paymentMethod.isOnline)!false>
<#assign ueberweisung=!bezahlt && !online wartet=!bezahlt && online>
<#assign adr=(order.billingAddress)!(order.shippingAddress)!{}>
<#assign kunde=(customer.name)!(adr.name)!"" kmail=(customer.email)!"">
<#assign rabatt=false><#list 1..9 as zi><#if ((order.totalDiscount)!"")?contains(zi?string)><#assign rabatt=true></#if></#list>
<#assign handy=""><#attempt><#assign handy=(getOrderExtraFieldValue("handynummer"))!""><#recover></#attempt><#if !handy?has_content><#assign handy=(adr.phone)!(order.shippingAddress.phone)!""></#if>
<#assign handy=handy?trim><#if (handy?length>8)><#assign handym=handy?substring(0,handy?length-7)+" \\u2022\\u2022\\u2022 "+handy?substring(handy?length-4)><#else><#assign handym=handy></#if>
'''.replace('\\u2022','•')
h=lambda x:'${('+x+')?html}'
T0=copy.deepcopy(M.T)
WORT={
'de':dict(art='Art.-Nr. %s · Menge %s',zw='Zwischensumme',rab='Rabatt',vs='Versand',mail='Lieferung per E-Mail',frei='kostenfrei',tel='Passwort an',bez='Bezahlt mit',zahl='Zahlung per',zus='Der Betrag enthält die gesetzliche Umsatzsteuer.',gt='Guten Tag',cert='Zertifikat an',wt='Wir warten noch auf die Bestätigung Ihrer Zahlung.'),
'en':dict(art='Item no. %s · Quantity %s',zw='Subtotal',rab='Discount',vs='Shipping',mail='Delivery by email',frei='free',tel='Password to',bez='Paid by',zahl='Payment by',gt='Dear',cert='Certificate to',wt='We are still waiting for confirmation of your payment.'),
'el':dict(art='Κωδ. %s · Ποσότητα %s',zw='Μερικό σύνολο',rab='Έκπτωση',vs='Αποστολή',mail='Παράδοση με email',frei='δωρεάν',tel='Κωδικός:',bez='Πληρωμή με',zahl='Πληρωμή με',gt='',cert='Πιστοποιητικό:',wt='Αναμένουμε την επιβεβαίωση της πληρωμής σας.')}
wenn=lambda b,a,c:f'<#if {b}>{a}<#else>{c}</#if>'
_f,_s,_z,_a=M.fortschritt,M.schritte,M.zahlen,M.artikel
def texte(l):
    t=copy.deepcopy(T0[l]); w=WORT[l]
    t['nr']=NR; t['h']=t['h']
    t['ub']=f'<#if ueberweisung>{T0[l]["ub"]}<#elseif wartet>{w["wt"]}<#else>{T0[l]["uo"]}</#if>'; t['uo']=t['ub']
    t['anr']='Αξιότιμε πελάτη,' if l=='el' else f'<#if kunde?has_content>{w["gt"]} {h("kunde")}<#else>{dict(de="Guten Tag",en="Hello")[l]}</#if>,'
    t['zt']=t['zt'].split('675,73')[0].split('€675.73')[0].split('837,90')[0].rstrip()+' ${order.total}'
    t['z']=[(t['z'][0][0],h('bank_name')),(t['z'][1][0],h('bank_iban')),(t['z'][2][0],h('bank_bic'))]+t['z'][3:]
    if l=='en': t['zt']='Please transfer ${order.total}'
    t['bl']={'de':'IHRE BESTELLUNG VOM ','en':'YOUR ORDER OF ','el':'Η ΠΑΡΑΓΓΕΛΙΑ ΣΑΣ · '}[l]+'${order.dateCreated}'
    t['ra']=(t['ra'][0],'<#if (adr.companyName)?has_content><b>${adr.companyName?html}</b><br></#if><#if (adr.name)?has_content>${adr.name?html}<br></#if><#if (adr.street)?has_content>${adr.street?html}<br></#if>${((adr.postalCode)!"")?html} ${((adr.city)!"")?html}<br>${((adr.country)!"")?html}')
    t['lzt']=f'{w["cert"]} {h("kmail")}<br><#if handym?has_content>{w["tel"]} {h("handym")}<br></#if>'
    zm='${((order.paymentMethod.name)!"")?html}'
    t['zb']=t['zo']=wenn('bezahlt',f'{w["bez"]} {zm}',f'{w["zahl"]} {zm}')
    t['st_h']=''; t['su']=[]; t['ges']=(t['ges'][0],'${order.total}')
    return t
def aendern():
    for l in M.T: M.T[l]=texte(l)
    X.T=M.T
    M.fuss=fuss_roh
    M.SCHLOSS=X.SCHLOSS=BILD+'ic-schloss.png'; M.BADGE=X.BADGE=BILD+'plakette-cloud-gross.png'
_fuss=M.fuss
def fuss_roh(l):
    q=_fuss(l); assert NR in q; return q
def bestaetigung(l):
    t=M.T[l]; w=WORT[l]; t['qr']='' if l=='el' else T0[l]['qr']
    M.fortschritt=lambda st,a:wenn('bezahlt',_f(st,2),_f(st,1))
    M.schritte=lambda s,x:f"<#if bezahlt>{_s(s,t['so'])}<#elseif wartet>{_s(s,t['sb'][1:])}<#else>{_s(s,t['sb'])}</#if>"
    def z(tt):
        a=_z(dict(tt,qr='')); b=_z(tt) if tt['qr'] else a
        if tt['qr']:
            i=b.index('data:image/png'); k=b.index('"',i); b=b[:i]+'${qr_dienst}?b=${order.total?url("UTF-8")}&amp;n=${order.number?url("UTF-8")}'+b[k:]
            return f'<#if ueberweisung>{wenn("qr_dienst?has_content",b,a)}</#if>'
        return f'<#if ueberweisung>{a}</#if>'
    M.zahlen=z
    art=_a('BILDX','${(orderItem.name!"")?html}',w['art']%('${(orderItem.sku!"")?html}','${orderItem.quantity}')+'<#list orderItem.options![] as option><br>${(option.name!"")?html}: ${(option.value!"")?html}</#list>','${orderItem.subtotal}')
    art=art.replace(f'<img src="{M.PB}BILDX" ','<#if (orderItem.imageUrl)?has_content><img src="${orderItem.imageUrl}" ').replace('border-radius:8px;"></td>','border-radius:8px;"></#if></td>',1)
    M.artikel=lambda *a:''
    q=M.mail(l,True)
    a=q.index(M.lab(t['bl'],14))+len(M.lab(t['bl'],14)); k=q.index('</table>',a)
    q=q[:k]+f'<#list order.items as orderItem>{art}</#list>'+q[k:]
    S=M.summe
    su=S(w['zw'],'${order.subtotal}')+f'<#if rabatt>{S(w["rab"],"−${order.totalDiscount}")}</#if>'
    su+=wenn('(order.isShippingRequired)!false',S(w['vs'],'${(order.shippingCost)!""}'),S(w['mail'],w['frei']))
    su+='<#list order.taxes![] as tax>'+S('${(tax.name!"")?html}','${tax.value}')+'</#list>'
    g=S(*t['ges'],True); assert q.count(g)==1; q=q.replace(g,su+g)
    q=q.replace(f'<div style="padding-top:8px;font:400 12px/1.6 {M.R};color:#5B6F6B;text-align:justify;hyphens:auto;"></div>','')
    q=q.replace('href="https://softano.eu" style="display:inline-block;background','href="${(order.customerUrl)!(store.storeUrl)!"https://softano.eu"}" style="display:inline-block;background')
    return q

SPR={'de':'(Deutsch)','en':'(English)','el':'(Ελληνικά)'}
OHNE={'de':('Wir senden es an Ihre Handynummer.','So sind Sie bereit, sobald Ihre Lizenz eintrifft.'),
 'en':('We send it to your mobile number.','This way you are ready as soon as your licence arrives.'),
 'el':('Αποστέλλεται στο κινητό σας.','Έτσι θα είστε έτοιμοι μόλις λάβετε την άδεια χρήσης.')}
def zahlung(l):
    t=copy.deepcopy(N['zahlung'][l]); o=t['p']; import re
    t['p']=re.sub(r'<b>[^<]+</b>','<b>${order.total}</b>',o)
    s=[list(x) for x in t['s']]
    s[0][1]=wenn('usb',s[0][1],OHNE[l][1])
    m={'de':'t.weber@example.com','en':'s.collins@example.com','el':'n.papadopoulos@example.com'}[l]; p={'de':'+49 171 ••• 45 67','en':'+353 85 ••• 45 67','el':'+30 694 ••• 45 67'}[l]
    assert m in s[1][1] and p in s[2][1]
    s[1][1]=s[1][1].replace(m,h('kmail')); s[2][1]=wenn('handym?has_content',s[2][1].replace(p,h('handym')),OHNE[l][0])
    t['s']=s
    t['f']=[('${(orderItem.name!"")?html}','${(file.description!file.name!"")?html} · ${(file.type!((file.fileName!file.name!"")?keep_after_last(".")))?upper_case?html}')]
    M.fortschritt=X.fortschritt=_f; M.schritte=X.schritte=_s; M.zahlen=X.zahlen=_z; N2=dict(zahlung={l:t}); X.N=N2
    e=X.dateien(t); q=X.baue('zahlung',l); assert q.count(e)==1
    a=e.index('<tr><td style="padding:0;">'); b=e.rindex('</table></td></tr></table></td></tr>'); z=e[a:b]
    z=z.replace('href="#"','href="${file.url}"').replace('<tr><td style="padding:0;">','<tr><td style="<#if erst><#assign erst=false><#else>border-top:1px solid #d3ebe8;</#if>padding:0;">')
    z=z.replace('>PDF</div>','><#if (file.name!"")?lower_case?ends_with(".xml")>XML<#else>PDF</#if></div>')
    lf=f'<#assign erst=true><#list order.items as orderItem><#list orderItem.files![] as file><#assign fd=(file.description!"")><#if fd?contains("{SPR[l]}") || !(fd?contains("(Deutsch)") || fd?contains("(English)") || fd?contains("(Ελληνικά)"))>{z}</#if></#list></#list>'
    q=q.replace(e,'<#if hatdatei>'+e[:a]+lf+e[b:]+'</#if>')
    return q.replace('href="https://softano.eu" style="display:inline-block;background','href="${(order.customerUrl)!(store.storeUrl)!"https://softano.eu"}" style="display:inline-block;background')
aendern()
VOR2='''<#assign hatdatei=false usb=false><#list order.items as orderItem><#list orderItem.files![] as file><#assign hatdatei=true><#if (file.name!"")?contains("_Anleitung_Windows_")><#assign usb=true></#if></#list></#list>
'''
BET={'best':{'de':'Ihre Bestellung %s bei Softano','en':'Your Softano order %s','el':'Η παραγγελία σας %s στο Softano'},'zahl':{'de':'Zahlung eingegangen · Bestellung %s','en':'Payment received · Order %s','el':'Λάβαμε την πληρωμή σας · Παραγγελία %s'}}
def fertig(name,fn,key,bet,vor2=''):
    P=VOR.replace('__KEY__',key)
    k=''.join(('<#if' if i==0 else '<#elseif')+f' spr=="{l}">'+fn(l)+'\n' for i,l in enumerate(('de','el')))+'<#else>'+fn('en')+'</#if>'
    open(f'{aus}/{name}.ftl','w').write(P+vor2+k)
    b=BET[bet]; p1=P[:P.index('<#assign bank_name')].strip()
    open(f'{aus}/{name}_betreff.ftl','w').write(p1+''.join(('<#if' if i==0 else '<#elseif')+f' spr=="{l}">'+b[l]%NR for i,l in enumerate(('de','el')))+'<#else>'+b['en']%NR+'</#if>')
    print(name,len(P+vor2+k),'Zeichen; data:',k.count('data:image'))
fertig('bestellbestaetigung',bestaetigung,'OrderConfirmation.title','best')
fertig('zahlung',zahlung,'DownloadEgoods.title','zahl',VOR2)
