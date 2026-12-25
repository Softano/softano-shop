"""Muster der Ecwid-Bestellbestaetigung im Softano-CI (nur Ansicht, noch kein Freemarker).
Aufruf: python3 muster.py -> bank.html, online.html"""
import base64,io,segno
R="'Roboto','Helvetica Neue',Helvetica,Arial,sans-serif"
CDN='https://cdn.jsdelivr.net/gh/Softano/softano-shop@416056b/mail/'
PB='https://d2j6dbq0eux0bg.cloudfront.net/images/123703327/products/'
from PIL import ImageFont
import re
from texte import T
F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf',46); F.set_variation_by_axes([400,100])
def fuss(l):
    t=T[l]; q=open(f'f_{l}.html').read(); q=q[q.index('  <!-- Fuss -->'):]
    i=q.index('  <!-- Rechtsleiste -->'); oben,re_=q[:i],q[i:]
    L=[(n,u) for u,n in re.findall(r'<a href="([^"]+)" style="color:#E8F5F9;text-decoration:none;">([^<]+)</a>',re_)]
    assert len(L)==7,L
    br=lambda x:-F.getlength(x[0].replace('&amp;','&'))
    li=sorted(L[:4],key=br); rs=sorted(L[4:]+[t['liz']],key=br)
    z=lambda X:'<br>'.join(f'<a href="{u}" style="color:#E8F5F9;text-decoration:none;">{n}</a>' for n,u in X)
    for a,b in (('<td width="52%" valign="top"','<td width="52%" class="s" valign="top"'),('<td width="48%" valign="top"','<td width="48%" class="s" valign="top"'),('<td style="background:#1B232B;','<td class="p" style="background:#1B232B;')):
        assert a in oben; oben=oben.replace(a,b)
    print(l,[n for n,_ in li],[n for n,_ in rs])
    return oben+f'''<tr><td class="p" style="background:#1B232B;border-top:1px solid #38424A;padding:20px 30px 24px;font:400 11.5px/1.8 {R};color:#9E9E9E;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font:400 11.5px/2.1 {R};"><tr><td width="52%" class="k" valign="top">{z(li)}</td><td width="48%" valign="top">{z(rs)}</td></tr></table><div style="margin-top:16px;padding-top:14px;border-top:1px solid #2B353D;">{t['ende']%t['nr']}</div></td></tr></table></td></tr></table></body></html>'''
def qr():
    b=io.BytesIO(); segno.make('Muster: Hier steht spaeter der GiroCode mit Betrag, IBAN und Bestellnummer der Bestellung.',error='m').save(b,kind='png',scale=8,border=0,dark='#1E3A8A')
    return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
SCHLOSS='data:image/svg+xml;base64,'+base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#23B8A6" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/><path d="M12 14.5v2"/></svg>').decode()
lab=lambda t,u=12:f'<div style="font:400 11px/1 {R};letter-spacing:1.4px;color:#5B6F6B;padding-bottom:{u}px;">{t}</div>'
def fortschritt(st,akt):
    o=''
    for i,s in enumerate(st):
        an=i<akt; jetzt=i==akt
        k=f'background:#23B8A6;color:#fff;border:2px solid #23B8A6' if an else f'background:#fff;color:#1E3A8A;border:2px solid #1E3A8A' if jetzt else 'background:#fff;color:#8b97a2;border:2px solid #d5dee3'
        li='#23B8A6' if i and i<=akt else '#d5dee3' ; re='#23B8A6' if i<akt else '#d5dee3'
        linie=lambda c,z:f'<td style="font-size:0;line-height:0;"><div style="height:2px;background:{c if z else "#ffffff"};"></div></td>'
        o+=f'''<td width="33.3%" valign="top" align="center"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{linie(li,i>0)}<td width="30"><div style="width:26px;height:26px;border-radius:50%;{k};font:700 13px/26px {R};text-align:center;">{"&#10003;" if an else i+1}</div></td>{linie(re,i<2)}</tr></table><div style="padding-top:8px;font:{"700" if an or jetzt else "400"} 12.5px/1.3 {R};color:{"#1E3A8A" if jetzt else "#0F7D70" if an else "#5B6F6B"};">{s}</div></td>'''
    return f'<tr><td class="p" style="padding:26px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{o}</tr></table></td></tr>'
def schritte(lt,L):
    o=''
    for i,(a,b) in enumerate(L):
        u=20 if i<len(L)-1 else 0
        o+=f'<tr><td width="46" valign="top" style="padding:0 0 {u}px;font:800 26px/1 {R};color:{"#23B8A6" if u else "#1E3A8A"};letter-spacing:-1px;">0{i+1}</td><td valign="top" style="padding:0 0 {u}px;font:400 14px/1.6 {R};color:#243734;"><b>{a}</b><br><span style="color:#5B6F6B;">{b}</span></td></tr>'
    return f'<tr><td class="p" style="padding:30px 30px 0;">{lab(lt,18)}<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{o}</table></td></tr>'
def artikel(bild,name,zus,preis):
    return f'''<tr><td width="92" valign="top" style="padding:8px 6px 8px 0;border-top:1px solid #e3eaee;"><img src="{PB}{bild}" width="86" height="86" alt="" style="display:block;border:0;border-radius:8px;"></td><td valign="top" style="padding:14px 12px 14px 0;border-top:1px solid #e3eaee;font:400 12.5px/1.6 {R};color:#5B6F6B;"><div style="font:700 14px/1.4 {R};color:#1E3A8A;">{name}</div>{zus}</td><td align="right" valign="top" style="padding:14px 0;border-top:1px solid #e3eaee;font:700 14px/1.4 {R};color:#243734;white-space:nowrap;">{preis}</td></tr>'''
def summe(a,b,fett=False):
    s=f'font:700 17px/1.4 {R};color:#1E3A8A;padding:12px 0 0;border-top:2px solid #1E3A8A;' if fett else f'font:400 13.5px/1.5 {R};color:#5B6F6B;padding:0 0 7px;'
    return f'<tr><td style="{s}">{a}</td><td align="right" style="{s}white-space:nowrap;">{b}</td></tr>'
def zahlen(t):
    qrz=f'''<td width="112" class="w" valign="top" align="center" style="padding-left:14px;"><img src="{qr()}" width="104" height="104" alt="GiroCode" style="display:block;border:6px solid #fff;border-radius:8px;"><div style="padding-top:7px;font:400 11px/1.35 {R};color:#5B6F6B;">{t['qr']}</div></td>''' if t['qr'] else ''
    z=lambda a,b:f'<tr><td width="128" valign="top" style="padding:5px 0;color:#5B6F6B;">{a}</td><td valign="top" style="padding:5px 0;font-weight:700;color:#243734;">{b}</td></tr>'
    return f'''<tr><td class="p" style="padding:28px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F2FBFA;border-radius:14px;border-left:3px solid #23B8A6;"><tr><td class="p" style="padding:22px 22px 20px;">
<div style="font:700 17px/1.3 {R};color:#1E3A8A;padding-bottom:12px;">{t['zt']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td valign="top"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="font:400 13.5px/1.5 {R};">
{''.join(z(a,b.replace('#','<span style="color:#0F7D70;">'+t['nr']+'</span>')) for a,b in t['z'])}</table></td>
{qrz}</tr></table>
<div style="margin-top:14px;padding-top:12px;border-top:1px solid #d3ebe8;font:400 12.5px/1.6 {R};color:#5B6F6B;text-align:justify;hyphens:auto;">{t['zs']}</div>
</td></tr></table></td></tr>'''
BADGE='data:image/png;base64,'+base64.b64encode(open('plakette-cloud-gross.png','rb').read()).decode()
def mail(l,bank):
    t=T[l]
    k=lambda y,x:f'<td width="50%" valign="top" class="s" style="padding:0 14px 0 0;font:400 13.5px/1.65 {R};color:#243734;">{lab(y,10)}{x}</td>'
    return f'''<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>{t['titel']}</title><style>@media only screen and (max-width:620px){{.r{{width:100%!important}}.a{{padding:12px 0!important}}.p{{padding-left:18px!important;padding-right:18px!important}}.s{{display:block!important;width:auto!important;padding:0 0 18px!important}}.w,.d{{display:none!important}}.z{{display:block!important;padding-left:24px}}.k{{padding-right:8px}}.h{{font-size:25px!important}}.q{{display:block!important;width:auto!important;padding:14px 0 0!important}}.j{{text-align:left!important}}}}</style></head>
<body style="margin:0;padding:0;background:#eef2f4;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#eef2f4;"><tr><td align="center" class="a" style="padding:28px 12px;">
<table role="presentation" width="600" class="r" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:100%;background:#fff;border-radius:14px;overflow:hidden;font-family:{R};">
<tr><td bgcolor="#1E3A8A" class="p" style="background-color:#1E3A8A;background-image:linear-gradient(118deg,#0D6F66 0%,#125F6E 38%,#1A3F7E 72%,#1E3A8A 100%);padding:28px 30px 32px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td><img src="{CDN}logo-hell.png" width="190" height="35" alt="Softano.eu" style="display:block;border:0;color:#ffffff;font:700 20px/35px Arial,sans-serif;"></td><td align="right"><span style="font:400 12px/1 'SF Mono',Consolas,'Liberation Mono',monospace;color:#43E8C9;background:rgba(255,255,255,.14);padding:7px 12px;border-radius:7px;letter-spacing:.5px;">{t['nr']}</span></td></tr></table>
<div class="h" style="padding:28px 0 0;font:700 30px/1.2 {R};color:#fff;letter-spacing:-.6px;">{t['h']}</div><div style="padding-top:12px;font:400 14.5px/1.6 {R};color:#E8F5F9;">{t['ub' if bank else 'uo']}</div></td></tr>
<tr><td style="height:3px;background:#23B8A6;font-size:0;line-height:0;">&nbsp;</td></tr>
{fortschritt(t['st'],1 if bank else 2)}
<tr><td class="p" style="padding:28px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td valign="top" style="font:400 14.5px/1.7 {R};color:#243734;"><div style="padding-bottom:10px;">{t['anr']}</div><div style="text-align:justify;hyphens:auto;">{t['dank']}</div></td><td width="156" class="w" align="right" valign="top" style="padding-left:20px;"><img src="{BADGE}" width="136" height="93" alt="Microsoft Solutions Partner" style="display:block;border:0;"></td></tr></table></td></tr>
{zahlen(t) if bank else ''}{schritte(t['sl'],t['sb' if bank else 'so'])}
<tr><td class="p" style="padding:32px 30px 0;">{lab(t['bl'],14)}<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
{''.join(artikel(b,n,t['zus']%nr,p) for (n,p),b,nr in zip(t['art'],('841678435/6428529184.png','880281367/6472138328.png'),('33100','33312')))}</table>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid #e3eaee;"><tr><td colspan="2" style="height:12px;font-size:0;">&nbsp;</td></tr>{''.join(summe(a,b) for a,b in t['su'])}{summe(*t['ges'],True)}</table>
<div style="padding-top:8px;font:400 12px/1.6 {R};color:#5B6F6B;text-align:justify;hyphens:auto;">{t['st_h']}</div></td></tr>
<tr><td class="p" style="padding:28px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{k(*t['ra'])}{k(t['lz'],t['lzt']+t['zb' if bank else 'zo'])}</tr></table></td></tr>
<tr><td align="center" class="p" style="padding:28px 30px 0;"><a href="https://softano.eu" style="display:inline-block;background:#23B8A6;color:#fff;font:700 14px/1 {R};text-decoration:none;padding:15px 30px;border-radius:999px;">{t['kn']}</a></td></tr>
<tr><td class="p" style="padding:30px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F7FCFC;border-radius:14px;border:1px solid #d3ebe8;"><tr><td width="60" valign="top" style="width:40px;padding:18px 0 18px 20px;"><img src="{SCHLOSS}" width="34" height="34" alt="" style="display:block;"></td><td class="p" style="padding:18px 20px 18px 6px;width:100%;font:400 13px/1.6 {R};color:#5B6F6B;"><div style="font:700 14.5px/1.4 {R};color:#1E3A8A;padding-bottom:4px;">{t['kt']}</div><div style="text-align:justify;hyphens:auto;">{t['kx']}</div></td></tr></table></td></tr>
<tr><td class="p" style="padding:16px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F7FCFC;border-radius:14px;border-left:3px solid #23B8A6;"><tr><td class="p" style="padding:18px 20px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="72" valign="top"><img src="{CDN}avatar-{l}.png" width="56" height="56" alt="" style="display:block;border-radius:50%;"></td><td valign="top" style="font:400 13.5px/1.8 {R};color:#5B6F6B;">{lab(t['al'],7)}<div style="font:700 15px/1.3 {R};color:#1E3A8A;">{t['an']}</div><div style="font-size:12px;padding-bottom:6px;">{t['ar']}</div>
<img src="{CDN}ic-telefon-grau.png" width="16" height="16" alt="" style="vertical-align:-3px;"> &nbsp;{t['tel']} <span class="d">·</span> <span class="z">{t['zeit']}</span><br><img src="{CDN}ic-mail-tuerkis.png" width="16" height="16" alt="" style="vertical-align:-3px;"> &nbsp;<span style="color:#0F7D70;">support@softano.eu</span></td></tr></table></td></tr></table></td></tr>
<tr><td class="p" style="padding:22px 30px 28px;font:400 12px/1.65 {R};color:#5B6F6B;"><div style="text-align:justify;hyphens:auto;">{t['vb']}</div></td></tr>
{fuss(l)}'''
for l in T:
    for n,b in(('bank',True),('online',False)): open(f'{n}_{l}.html','w').write(mail(l,b))
