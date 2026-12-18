# -*- coding: utf-8 -*-
"""Merkmale, Namen und SEO der dreizehn Fujitsu-PRIMERGY-Artikel."""
import json, sys
sys.path.insert(0,'/home/claude/hw')
import anlegen as A

def d(de,en,el): return {'de':de,'en':en,'el':el}
def nur_en(en):  return {'de':'','en':en,'el':''}
HERST=294459818; GEN=338995087; LINIE=338995088; VAR=338995089
FORM=338995092; HE=338995093; SOCK=338995094; PROZ=338995095
SPMAX=338995096; SPSLOT=338995097; SCHACHT=338995098; SPKLASSE=339893507

PG_R=[193565024, 210536001, 210536002]   # Infrastructure / Fujitsu PRIMERGY / Rack
PG_T=[193565024, 210536001, 210536003]   # ...                               / Tower

# Speicherklassen -- genau die fuenf Werte, die es im Shop schon gibt
KL_128 =d('bis 128 GB','up to 128 GB','έως 128 GB')
KL_1TB =d('bis 1 TB','up to 1 TB','έως 1 TB')
KL_2TB =d('bis 2 TB','up to 2 TB','έως 2 TB')
KL_UEB =d('über 2 TB','over 2 TB','άνω των 2 TB')

def schacht(n): return d('bis %d× 2,5"'%n, 'up to %d× 2.5"'%n, 'έως %d× 2,5"'%n)
def spmax(de,en,el): return d('bis '+de,'up to '+en,'έως '+el)

def merk(variante, gen, form, he, sockel, proz, sp, slots, schaechte, klasse):
    m={HERST:d('Fujitsu','Fujitsu','Fujitsu'), GEN:d(gen,gen,gen),
       LINIE:d('Fujitsu PRIMERGY','Fujitsu PRIMERGY','Fujitsu PRIMERGY'),
       VAR:d(variante,variante,variante), FORM:nur_en(form), SOCK:d(sockel,sockel,sockel),
       PROZ:proz, SPMAX:sp, SPSLOT:d(slots,slots,slots), SCHACHT:schaechte, SPKLASSE:klasse}
    if he: m[HE]=nur_en(he)
    return m

def namen(voll,b_de,b_en,b_el):
    return d('%s – %s (Refurbished)'%(voll,b_de),'%s – %s (Refurbished)'%(voll,b_en),
             '%s – %s (Refurbished)'%(voll,b_el))
def seo_t(voll,b_de,b_en,b_el):
    return d('%s – %s | Softano.eu'%(voll,b_de),'%s – %s | Softano.eu'%(voll,b_en),
             '%s – %s | Softano.eu'%(voll,b_el))
def seo_x(b_de,b_en,b_el,sock,sp_de,sp_en,sp_el,lw):
    return d('%s, refurbished, Zustandsklasse A, %s Sockel, bis %s Arbeitsspeicher, bis %d× 2,5". '
             'Bis 5 Jahre Garantie – Angebot anfragen.'%(b_de,sock,sp_de,lw),
             '%s, refurbished, condition class A, %s sockets, up to %s memory, up to %d× 2.5". '
             'Up to 5 years warranty – request a quotation.'%(b_en,sock,sp_en,lw),
             '%s, refurbished, κατηγορία κατάστασης A, %s υποδοχές, έως %s μνήμη, έως %d× 2,5". '
             'Εγγύηση έως 5 έτη – ζητήστε προσφορά.'%(b_el,sock,sp_el,lw))

R1=('1U Rack-Server','1U Rack Server','Διακομιστής rack 1U')
R2=('2U Rack-Server','2U Rack Server','Διακομιστής rack 2U')
R4=('4U Rack-Server','4U Rack Server','Διακομιστής rack 4U')
TW=('Tower-Server','Tower Server','Διακομιστής tower')

P_E2100=d('Intel Xeon E-2100 und E-2200','Intel Xeon E-2100 and E-2200','Intel Xeon E-2100 και E-2200')
P_E2300=d('Intel Xeon E-2300','Intel Xeon E-2300','Intel Xeon E-2300')
P_SP1  =d('Intel Xeon Scalable 1. Gen','Intel Xeon Scalable 1st Gen','Intel Xeon Scalable 1ης γενιάς')
P_SP12 =d('Intel Xeon Scalable 1. und 2. Gen','Intel Xeon Scalable 1st and 2nd Gen','Intel Xeon Scalable 1ης και 2ης γενιάς')
P_E5   =d('Intel Xeon E5-2600 v4','Intel Xeon E5-2600 v4','Intel Xeon E5-2600 v4')
P_GOLD =d('Intel Xeon Scalable Gold und Platinum','Intel Xeon Scalable Gold and Platinum','Intel Xeon Scalable Gold και Platinum')

SP128=spmax('128 GB','128 GB','128 GB'); SP3072=spmax('3.072 GB','3,072 GB','3.072 GB')
SP1536=spmax('1.536 GB','1,536 GB','1.536 GB'); SP6TB=spmax('6 TB','6 TB','6 TB')
SP768=spmax('768 GB','768 GB','768 GB')

V='Fujitsu PRIMERGY '
DATEN={
 '53101': dict(vorlage='50130', kat=PG_R, haupt=210536002, bau=R1,
   voll=V+'RX1330 M4', m=merk('RX1330 M4','M4','1U Rack','1U','1',P_E2100,SP128,'4',schacht(10),KL_128),
   sock='1', sp=('128 GB','128 GB','128 GB'), lw=10),
 '53102': dict(vorlage='50130', kat=PG_R, haupt=210536002, bau=R1,
   voll=V+'RX1330 M5', m=merk('RX1330 M5','M5','1U Rack','1U','1',P_E2300,SP128,'4',schacht(10),KL_128),
   sock='1', sp=('128 GB','128 GB','128 GB'), lw=10),
 '53103': dict(vorlage='50130', kat=PG_R, haupt=210536002, bau=R1,
   voll=V+'RX2530 M4', m=merk('RX2530 M4','M4','1U Rack','1U','2',P_SP1,SP3072,'24',schacht(10),KL_UEB),
   sock='2', sp=('3.072 GB','3,072 GB','3.072 GB'), lw=10),
 '53104': dict(vorlage='50116', kat=PG_R, haupt=210536002, bau=R1,
   voll=V+'RX2530 M5', m=merk('RX2530 M5','M5','1U Rack','1U','2',P_SP12,SP3072,'24',schacht(10),KL_UEB),
   sock='2', sp=('3.072 GB','3,072 GB','3.072 GB'), lw=10),
 '53105': dict(vorlage='50129', kat=PG_R, haupt=210536002, bau=R2,
   voll=V+'RX2540 M4', m=merk('RX2540 M4','M4','2U Rack','2U','2',P_SP1,SP3072,'24',schacht(24),KL_UEB),
   sock='2', sp=('3.072 GB','3,072 GB','3.072 GB'), lw=24),
 '53106': dict(vorlage='50117', kat=PG_R, haupt=210536002, bau=R2,
   voll=V+'RX2540 M5', m=merk('RX2540 M5','M5','2U Rack','2U','2',P_SP12,SP3072,'24',schacht(24),KL_UEB),
   sock='2', sp=('3.072 GB','3,072 GB','3.072 GB'), lw=24),
 '53107': dict(vorlage='51117', kat=PG_R, haupt=210536002, bau=R4,
   voll=V+'RX2560 M2', m=merk('RX2560 M2','M2','4U Rack','4U','2',P_E5,SP1536,'24',schacht(32),KL_2TB),
   sock='2', sp=('1.536 GB','1,536 GB','1.536 GB'), lw=32),
 '53108': dict(vorlage='50129', kat=PG_R, haupt=210536002, bau=R2,
   voll=V+'RX4770 M4', m=merk('RX4770 M4','M4','2U Rack','2U','4',P_SP1,SP6TB,'48',schacht(16),KL_UEB),
   sock='4', sp=('6 TB','6 TB','6 TB'), lw=16),
 '53109': dict(vorlage='50117', kat=PG_R, haupt=210536002, bau=R2,
   voll=V+'RX4770 M5', m=merk('RX4770 M5','M5','2U Rack','2U','4',P_GOLD,SP6TB,'48',schacht(16),KL_UEB),
   sock='4', sp=('6 TB','6 TB','6 TB'), lw=16),
 '53201': dict(vorlage='50210', kat=PG_T, haupt=210536003, bau=TW,
   voll=V+'TX1330 M4', m=merk('TX1330 M4','M4','Tower',None,'1',P_E2100,SP128,'4',schacht(24),KL_128),
   sock='1', sp=('128 GB','128 GB','128 GB'), lw=24),
 '53202': dict(vorlage='50210', kat=PG_T, haupt=210536003, bau=TW,
   voll=V+'TX1330 M5', m=merk('TX1330 M5','M5','Tower',None,'1',P_E2300,SP128,'4',schacht(24),KL_128),
   sock='1', sp=('128 GB','128 GB','128 GB'), lw=24),
 '53203': dict(vorlage='50210', kat=PG_T, haupt=210536003, bau=TW,
   voll=V+'TX2550 M4', m=merk('TX2550 M4','M4','Tower',None,'2',P_SP1,SP768,'12',schacht(32),KL_1TB),
   sock='2', sp=('768 GB','768 GB','768 GB'), lw=32),
 '53204': dict(vorlage='50210', kat=PG_T, haupt=210536003, bau=TW,
   voll=V+'TX2550 M5', m=merk('TX2550 M5','M5','Tower',None,'2',P_SP12,SP1536,'12',schacht(32),KL_2TB),
   sock='2', sp=('1.536 GB','1,536 GB','1.536 GB'), lw=32),
}
for _s,_e in DATEN.items():
    _e['name']=namen(_e['voll'], *_e['bau'])
    _e['seo_titel']=seo_t(_e['voll'], *_e['bau'])
    _e['seo_text']=seo_x(*_e['bau'], _e['sock'], *_e['sp'], _e['lw'])

if __name__ == '__main__':
    neu={}
    for sku, e in sorted(DATEN.items()):
        v=json.load(open('/home/claude/hw/vorlage_%s.json'%e['vorlage']))
        texte=json.load(open('/home/claude/hw/texte_%s.json'%sku))
        spec={'sku':sku,'merkmale':e['m'],'seo_titel':e['seo_titel'],'seo_text':e['seo_text'],
              'kategorien':e['kat'],'hauptkategorie':e['haupt']}
        a=A.anlegen(v, spec, texte, e['name'])
        print('%s %-44s -> %s' % (sku, e['name']['en'][:44], a))
        if a.get('id'): neu[sku]=a['id']
    json.dump(neu, open('/home/claude/hw/neue_ids_fujitsu.json','w'))
    print('IDs:', neu)
