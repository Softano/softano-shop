# -*- coding: utf-8 -*-
"""Baut die R760-Beschreibung aus dem R750-Geruest. Jedes Muster genau einmal."""
import json, re

Q = json.load(open('r750_frisch.json'))['descriptionTranslated']

KACHEL = ('<div class="sof-kachel" style="flex:1 1 calc(33.333%% - 7px);min-width:150px;border:1px solid '
 '#e2e8ee;border-radius:11px;padding:11px 13px;background:#fff;min-width:0;"><div style="font-size:11px;'
 'font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#7b8794;margin-bottom:3px;">%s</div>'
 '<div style="font-size:17px;font-weight:700;color:#0F2933;line-height:1.25;word-break:break-word;">%s</div></div>')
ZEILE = ('<div class="sof-zeile" style="display:flex;gap:12px;padding:7px 0;border-bottom:1px solid #eef2f6;'
 'font-size:15px;"><div class="sof-kopf" style="flex:0 0 38%%;color:#0F2933;font-weight:600;min-width:0;'
 'overflow-wrap:anywhere;">%s</div><div style="flex:1;color:#374151;min-width:0;overflow-wrap:anywhere;">'
 '%s</div></div>')

NEU_KACHEL = {'de':('Speicher','bis 4 TB (RDIMM)'),'en':('Memory','up to 4 TB (RDIMM)'),
              'el':('Μνήμη','έως 4 TB (RDIMM)')}
NEU_ZEILE  = {'de':('Speicher maximal','4 TB (RDIMM) · 8 TB (3DS RDIMM)'),
              'en':('Maximum memory','4 TB (RDIMM) · 8 TB (3DS RDIMM)'),
              'el':('Μέγιστη μνήμη','4 TB (RDIMM) · 8 TB (3DS RDIMM)')}
KERNE_LAB  = {'de':'Kerne','en':'Cores','el':'Πυρήνες'}
STYP_LAB   = {'de':'Speichertyp','en':'Memory type','el':'Τύπος μνήμης'}
PMEM       = {'de':'Persistenter Speicher','en':'Persistent memory','el':'Μόνιμη μνήμη'}

R = {
 'de':[("HBA355i (HBA), HBA355e (extern, HBA), PERC H345, PERC H745, PERC H755, PERC H755N, PERC H840, S150 (Software)",
        "HBA355i (HBA), HBA355e (extern, HBA), PERC H355, PERC H755, PERC H755N, PERC H965i, PERC H965e (extern), S160 (Software)"),
       ("700 W Titanium, 800 W Platinum, 1.100 W Titanium, 1.100 W, 1.400 W Platinum, 1.800 W Titanium, 2.400 W Platinum, 2.800 W Titanium",
        "700 W Titanium, 800 W Platinum, 1.100 W Titanium, 1.400 W Platinum, 1.400 W Titanium, 1.800 W Titanium, 2.400 W Platinum, 2.800 W Titanium, 3.200 W Titanium"),
       ("BOSS S1, BOSS S2, 2x M.2 SSD", "BOSS-N1, 2x NVMe M.2 SSD"),
       (">8 Steckplätze PCIe 4.0, davon 6x x16<", ">PCIe 5.0 und PCIe 4.0<"),
       ("bis 2 Karten mit 300 W, alternativ 4 Karten mit 150 W, alternativ 6 Karten mit 75 W",
        "bis 2 Karten mit 350 W, alternativ 6 Karten mit 75 W"),
       (">73,6 cm<", ">75,8 cm; 77,2 cm mit Blende<"),
       ("DDR4 RDIMM oder LRDIMM oder PMem, bis 3200 MT/s, ECC", "DDR5 RDIMM, bis 5600 MT/s, ECC"),
       ("Intel Xeon Scalable 3. Gen, bis 40 Kerne je Prozessor",
        "Intel Xeon Scalable 4. und 5. Gen, bis 64 Kerne je Prozessor"),
       (">bis 40 je CPU<", ">bis 64 je CPU<"),
       ("für bis zu 2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.",
        "für bis zu 4 TB mit RDIMM-Bausteinen und bis zu 8 TB mit 3DS-RDIMM.")],
 'en':[("HBA355i (HBA), HBA355e (external, HBA), PERC H345, PERC H745, PERC H755, PERC H755N, PERC H840, S150 (software)",
        "HBA355i (HBA), HBA355e (external, HBA), PERC H355, PERC H755, PERC H755N, PERC H965i, PERC H965e (external), S160 (software)"),
       ("700 W Titanium, 800 W Platinum, 1,100 W Titanium, 1,100 W, 1,400 W Platinum, 1,800 W Titanium, 2,400 W Platinum, 2,800 W Titanium",
        "700 W Titanium, 800 W Platinum, 1,100 W Titanium, 1,400 W Platinum, 1,400 W Titanium, 1,800 W Titanium, 2,400 W Platinum, 2,800 W Titanium, 3,200 W Titanium"),
       ("BOSS S1, BOSS S2, 2x M.2 SSD", "BOSS-N1, 2x NVMe M.2 SSD"),
       (">8 slots PCIe 4.0, of which 6x x16<", ">PCIe 5.0 and PCIe 4.0<"),
       ("up to 2 cards with 300 W, alternatively 4 cards with 150 W, alternatively 6 cards with 75 W",
        "up to 2 cards with 350 W, alternatively 6 cards with 75 W"),
       (">73.6 cm<", ">75.8 cm; 77.2 cm with bezel<"),
       ("DDR4 RDIMM or LRDIMM or PMem, up to 3200 MT/s, ECC", "DDR5 RDIMM, up to 5600 MT/s, ECC"),
       ("Intel Xeon Scalable 3. Gen, up to 40 cores per processor",
        "Intel Xeon Scalable 4th and 5th Gen, up to 64 cores per processor"),
       (">up to 40 per CPU<", ">up to 64 per CPU<"),
       ("for up to 2 TB with RDIMM modules and up to 8 TB with LRDIMM.",
        "for up to 4 TB with RDIMM modules and up to 8 TB with 3DS RDIMM.")],
 'el':[("HBA355i (HBA), HBA355e (εξωτερικό, HBA), PERC H345, PERC H745, PERC H755, PERC H755N, PERC H840, S150 (λογισμικού)",
        "HBA355i (HBA), HBA355e (εξωτερικό, HBA), PERC H355, PERC H755, PERC H755N, PERC H965i, PERC H965e (εξωτερικό), S160 (λογισμικού)"),
       ("700 W Titanium, 800 W Platinum, 1.100 W Titanium, 1.100 W, 1.400 W Platinum, 1.800 W Titanium, 2.400 W Platinum, 2.800 W Titanium",
        "700 W Titanium, 800 W Platinum, 1.100 W Titanium, 1.400 W Platinum, 1.400 W Titanium, 1.800 W Titanium, 2.400 W Platinum, 2.800 W Titanium, 3.200 W Titanium"),
       ("BOSS S1, BOSS S2, 2x M.2 SSD", "BOSS-N1, 2x NVMe M.2 SSD"),
       (">8 υποδοχές PCIe 4.0, από αυτά 6x x16<", ">PCIe 5.0 και PCIe 4.0<"),
       ("έως 2 κάρτες με 300 W, εναλλακτικά 4 κάρτες με 150 W, εναλλακτικά 6 κάρτες με 75 W",
        "έως 2 κάρτες με 350 W, εναλλακτικά 6 κάρτες με 75 W"),
       (">73,6 cm<", ">75,8 cm; 77,2 cm με πρόσοψη<"),
       ("DDR4 RDIMM ή LRDIMM ή PMem, έως 3200 MT/s, ECC", "DDR5 RDIMM, έως 5600 MT/s, ECC"),
       ("Intel Xeon Scalable 3. Gen, έως 40 πυρήνες ανά επεξεργαστή",
        "Intel Xeon Scalable 4ης και 5ης γενιάς, έως 64 πυρήνες ανά επεξεργαστή"),
       (">έως 40 ανά CPU<", ">έως 64 ανά CPU<"),
       ("για έως 2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM.",
        "για έως 4 TB με μονάδες RDIMM και έως 8 TB με 3DS RDIMM."),
 ],
}

fehler=0; neu={}
for spr in ('de','en','el'):
    t=Q[spr]
    for alt,n in R[spr]:
        c=t.count(alt)
        if c!=1: print('%s >>> %d Treffer: %s'%(spr,c,alt[:62])); fehler+=1
        t=t.replace(alt,n)
    # PMem-Zeile raus
    mu=r'<div class="sof-zeile" style="[^"]*"><div[^>]*>'+re.escape(PMEM[spr])+r'</div><div[^>]*>[^<]*</div></div>'
    c=len(re.findall(mu,t))
    if c!=1: print('%s >>> PMem %d Treffer'%(spr,c)); fehler+=1
    t=re.sub(mu,'',t,count=1)
    # Speicher-Kachel hinter die Kerne-Kachel
    i=t.find('>'+KERNE_LAB[spr]+'</div>')
    a=t.rfind('<div class="sof-kachel"',0,i); e=t.find('</div></div>',i)+len('</div></div>')
    if a<0 or e<len('</div></div>'): print('%s >>> Kerne-Kachel nicht gefunden'%spr); fehler+=1
    else: t = t[:e] + (KACHEL % NEU_KACHEL[spr]) + t[e:]
    # Zeile "Speicher maximal" hinter "Speichertyp"
    i=t.find('>'+STYP_LAB[spr]+'</div>')
    a=t.rfind('<div class="sof-zeile"',0,i); e=t.find('</div></div>',i)+len('</div></div>')
    if a<0: print('%s >>> Speichertyp-Zeile nicht gefunden'%spr); fehler+=1
    else: t = t[:e] + (ZEILE % NEU_ZEILE[spr]) + t[e:]
    # Modell- und Generationsname
    for alt,n,soll in (('R750','R760',2),('15G','16G',2)):
        c=t.count(alt)
        if c!=soll: print('%s >>> "%s" %d statt %d'%(spr,alt,c,soll)); fehler+=1
        t=t.replace(alt,n)
    neu[spr]=t
    print('%s fertig: %d → %d Zeichen'%(spr,len(Q[spr]),len(t)))
print(); print('Fehler:',fehler)
if fehler==0:
    json.dump(neu,open('r760_text.json','w'),ensure_ascii=False)
    print('geschrieben nach r760_text.json')
