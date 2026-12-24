"""Weitere Bestellmails (Muster) aus denselben Bausteinen wie muster.py. Aufruf: python3 mails.py -> <mail>_<sprache>.html"""
import copy
from muster import *
from texte5 import N
def teile(l):
    q=mail(l,False); a=q.index('<tr><td class="p" style="padding:26px 30px 0;">'); k=q.index('<tr><td class="p" style="padding:16px 30px 0;">'); v=q.index('<tr><td class="p" style="padding:22px 30px 28px;'); f=q.index('  <!-- Fuss -->')
    return q[:a],q[k:v],q[f:]
def box(titel,text):
    return f'<tr><td class="p" style="padding:30px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F7FCFC;border-radius:14px;border:1px solid #d3ebe8;"><tr><td width="60" valign="top" style="width:40px;padding:18px 0 18px 20px;"><img src="{SCHLOSS}" width="34" height="34" alt="" style="display:block;"></td><td style="padding:18px 20px 18px 6px;width:100%;font:400 13px/1.6 {R};color:#5B6F6B;"><div style="font:700 14.5px/1.4 {R};color:#1E3A8A;padding-bottom:4px;">{titel}</div><div style="text-align:justify;hyphens:auto;">{text}</div></td></tr></table></td></tr>'
def dateien(t):
    o=''
    for i,(a,b) in enumerate(t['f']):
        kn=f'<td align="right" valign="middle" style="padding:14px 0 14px 12px;"><a href="#" style="display:inline-block;background:#23B8A6;color:#fff;font:700 13px/1 {R};text-decoration:none;padding:11px 18px;border-radius:999px;white-space:nowrap;">{t["k"]}</a></td>' if t['k'] else ''
        r='border-top:1px solid #d3ebe8;' if i else ''
        o+=f'<tr><td style="{r}padding:0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td width="44" valign="middle" style="padding:14px 0;"><div style="width:34px;border-radius:6px;background:#1E3A8A;color:#fff;font:700 10px/34px {R};text-align:center;letter-spacing:.5px;">PDF</div></td><td valign="middle" style="padding:14px 0;font:400 12.5px/1.5 {R};color:#5B6F6B;"><div style="font:700 14px/1.4 {R};color:#1E3A8A;">{a}</div>{b}</td>{kn}</tr></table></td></tr>'
    return f'<tr><td class="p" style="padding:28px 30px 0;">{lab(t["dl"],12)}<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F2FBFA;border-radius:14px;border-left:3px solid #23B8A6;"><tr><td style="padding:4px 20px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{o}</table></td></tr></table></td></tr>'
def baue(m,l):
    t=N[m][l]; B=T[l]; kopf,kontakt,fu=teile(l)
    kopf=kopf.replace(B['h'],t['d']).replace(B['uo'],t['u']); kopf=kopf.replace(B['titel'],'Softano · '+t['d'].rstrip('.;?'))
    r=kopf+(fortschritt(B['st'],t['a']) if t['a'] is not None else '')
    r+=f'<tr><td class="p" style="padding:28px 30px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td valign="top" style="font:400 14.5px/1.7 {R};color:#243734;"><div style="padding-bottom:10px;">{B["anr"]}</div><div style="text-align:justify;hyphens:auto;">{t["p"]}</div></td><td width="156" class="w" align="right" valign="top" style="padding-left:20px;"><img src="{BADGE}" width="136" height="93" alt="Microsoft Solutions Partner" style="display:block;border:0;"></td></tr></table></td></tr>'
    if 'z' in t:
        b=copy.deepcopy(B); b['z'][-1]=t['z']; r+=zahlen(b)
    if 'f' in t: r+=dateien(t)
    r+=schritte(t['sl'],t['s'])
    if 'bt' in t: r+=box(t['bt'],t['bx'])
    r+=f'<tr><td align="center" class="p" style="padding:28px 30px 0;"><a href="https://softano.eu" style="display:inline-block;background:#23B8A6;color:#fff;font:700 14px/1 {R};text-decoration:none;padding:15px 30px;border-radius:999px;">{t.get("kn",B["kn"])}</a></td></tr>'
    return r+kontakt.replace('padding:16px 30px 0;','padding:30px 30px 30px;',1)+fu
for m in N:
    for l in T: open(f'{m}_{l}.html','w').write(baue(m,l))
