# -*- coding: utf-8 -*-
import json, sys
sys.path.insert(0,'/home/claude/hw')
import anlegen as A

def d(de,en,el): return {'de':de,'en':en,'el':el}
def nur_en(en):  return {'de':'','en':en,'el':''}
HERST=294459818; GEN=338995087; LINIE=338995088; VAR=338995089
FORM=338995092; HE=338995093; SOCK=338995094; PROZ=338995095
SPMAX=338995096; SPSLOT=338995097; SCHACHT=338995098; SPKLASSE=339893507

TS_R=[193565024, 210502252, 210503501]; TS_T=[193565024, 210502252, 210503503]
SX_R=[193565024, 210503502, 210503751]
KL_UEBER=d('über 2 TB','over 2 TB','άνω των 2 TB'); KL_1TB=d('bis 1 TB','up to 1 TB','έως 1 TB')
def schacht(n): return d('bis %d× 2,5"'%n, 'up to %d× 2.5"'%n, 'έως %d× 2,5"'%n)

def merk(linie, variante, gen, form, he, sockel, proz, spmax, slots, schaechte, klasse):
    m={HERST:d('Lenovo','Lenovo','Lenovo'), GEN:d(gen,gen,gen), LINIE:d(linie,linie,linie),
       VAR:d(variante,variante,variante), FORM:nur_en(form), SOCK:d(sockel,sockel,sockel),
       PROZ:proz, SPMAX:spmax, SPSLOT:d(slots,slots,slots), SCHACHT:schaechte, SPKLASSE:klasse}
    if he: m[HE]=nur_en(he)
    return m

def namen(voll, bau_de, bau_en, bau_el):
    return d('%s – %s (Refurbished)'%(voll,bau_de), '%s – %s (Refurbished)'%(voll,bau_en),
             '%s – %s (Refurbished)'%(voll,bau_el))
def seo_t(voll, bau_de, bau_en, bau_el):
    return d('%s – %s | Softano.eu'%(voll,bau_de), '%s – %s | Softano.eu'%(voll,bau_en),
             '%s – %s | Softano.eu'%(voll,bau_el))
def seo_x(bau_de, bau_en, bau_el, sockel_de, sockel_en, sockel_el, sp_de, sp_en, sp_el, lw):
    return d('%s, refurbished, Zustandsklasse A, %s Sockel, bis %s Arbeitsspeicher, bis %d× 2,5". '
             'Bis 5 Jahre Garantie – Angebot anfragen.'%(bau_de,sockel_de,sp_de,lw),
             '%s, refurbished, condition class A, %s sockets, up to %s memory, up to %d× 2.5". '
             'Up to 5 years warranty – request a quotation.'%(bau_en,sockel_en,sp_en,lw),
             '%s, refurbished, κατηγορία κατάστασης A, %s υποδοχές, έως %s μνήμη, έως %d× 2,5". '
             'Εγγύηση έως 5 έτη – ζητήστε προσφορά.'%(bau_el,sockel_el,sp_el,lw))

RB=('2U Rack-Server','2U Rack Server','Διακομιστής rack 2U')
RB1=('1U Rack-Server','1U Rack Server','Διακομιστής rack 1U')
RB4=('4U Rack-Server','4U Rack Server','Διακομιστής rack 4U')
TB=('Tower-Server','Tower Server','Διακομιστής tower')

PROZ_SR_V3=d('Intel Xeon Scalable 4. und 5. Gen','Intel Xeon Scalable 4th and 5th Gen','Intel Xeon Scalable 4ης και 5ης γενιάς')
PROZ_EPYC =d('AMD EPYC 7002 und 7003','AMD EPYC 7002 and 7003','AMD EPYC 7002 και 7003')
PROZ_EPYC3=d('AMD EPYC 9004 und 9005','AMD EPYC 9004 and 9005','AMD EPYC 9004 και 9005')
PROZ_SP2  =d('Intel Xeon Scalable 2. Gen','Intel Xeon Scalable 2nd Gen','Intel Xeon Scalable 2ης γενιάς')
PROZ_SP12 =d('Intel Xeon Scalable 1. und 2. Gen','Intel Xeon Scalable 1st and 2nd Gen','Intel Xeon Scalable 1ης και 2ης γενιάς')
PROZ_E7   =d('Intel Xeon E7-4800 v4 und E7-8800 v4','Intel Xeon E7-4800 v4 and E7-8800 v4','Intel Xeon E7-4800 v4 και E7-8800 v4')

DATEN={
 '52105': dict(vorlage='50129', kategorien=TS_R, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR650 V3',*RB),
   merkmale=merk('Lenovo ThinkSystem','SR650 V3','V3','2U Rack','2U','2',PROZ_SR_V3,
                 d('bis 8 TB','up to 8 TB','έως 8 TB'),'32',schacht(24),KL_UEBER),
   seo_titel=seo_t('Lenovo ThinkSystem SR650 V3',*RB),
   seo_text=seo_x(*RB,'2','2','2','8 TB','8 TB','8 TB',24)),
 '52106': dict(vorlage='50130', kategorien=TS_R, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR645',*RB1),
   merkmale=merk('Lenovo ThinkSystem','SR645','V1','1U Rack','1U','2',PROZ_EPYC,
                 d('bis 8 TB','up to 8 TB','έως 8 TB'),'32',schacht(10),KL_UEBER),
   seo_titel=seo_t('Lenovo ThinkSystem SR645',*RB1),
   seo_text=seo_x(*RB1,'2','2','2','8 TB','8 TB','8 TB',10)),
 '52107': dict(vorlage='50130', kategorien=TS_R, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR645 V3',*RB1),
   merkmale=merk('Lenovo ThinkSystem','SR645 V3','V3','1U Rack','1U','2',PROZ_EPYC3,
                 d('bis 6 TB','up to 6 TB','έως 6 TB'),'24',schacht(10),KL_UEBER),
   seo_titel=seo_t('Lenovo ThinkSystem SR645 V3',*RB1),
   seo_text=seo_x(*RB1,'2','2','2','6 TB','6 TB','6 TB',10)),
 '52108': dict(vorlage='51117', kategorien=TS_R, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR950',*RB4),
   merkmale=merk('Lenovo ThinkSystem','SR950','V1','4U Rack','4U','bis 8',PROZ_SP2,
                 d('bis 24 TB','up to 24 TB','έως 24 TB'),'96',schacht(24),KL_UEBER),
   seo_titel=seo_t('Lenovo ThinkSystem SR950',*RB4),
   seo_text=seo_x(*RB4,'bis 8','up to 8','έως 8','24 TB','24 TB','24 TB',24)),
 '52109': dict(vorlage='51117', kategorien=SX_R, haupt=210503751,
   name=namen('Lenovo System x3850 X6',*RB4),
   merkmale=merk('Lenovo System x','x3850 X6','X6','4U Rack','4U','bis 4',PROZ_E7,
                 d('bis 3 TB (RDIMM) · 12 TB (3DS RDIMM)','up to 3 TB (RDIMM) · 12 TB (3DS RDIMM)',
                   'έως 3 TB (RDIMM) · 12 TB (3DS RDIMM)'),'96',schacht(8),KL_UEBER),
   seo_titel=seo_t('Lenovo System x3850 X6',*RB4),
   seo_text=seo_x(*RB4,'bis 4','up to 4','έως 4','12 TB','12 TB','12 TB',8)),
 '52201': dict(vorlage='50210', kategorien=TS_T, haupt=210503503,
   name=namen('Lenovo ThinkSystem ST550',*TB),
   merkmale=merk('Lenovo ThinkSystem','ST550','V1','Tower',None,'2',PROZ_SP12,
                 d('bis 768 GB','up to 768 GB','έως 768 GB'),'12',schacht(20),KL_1TB),
   seo_titel=seo_t('Lenovo ThinkSystem ST550',*TB),
   seo_text=seo_x(*TB,'2','2','2','768 GB','768 GB','768 GB',20)),
}

if __name__ == '__main__':
    neu={}
    for sku, e in sorted(DATEN.items()):
        v=json.load(open('vorlage_%s.json'%e['vorlage']))
        texte=json.load(open('texte_%s.json'%sku))
        spec={'sku':sku,'merkmale':e['merkmale'],'seo_titel':e['seo_titel'],'seo_text':e['seo_text'],
              'kategorien':e['kategorien'],'hauptkategorie':e['haupt']}
        a=A.anlegen(v, spec, texte, e['name'])
        print('%s %-36s -> %s' % (sku, e['name']['en'][:36], a))
        if a.get('id'): neu[sku]=a['id']
    json.dump(neu, open('neue_ids_lenovo2.json','w'))
    print('IDs:', neu)
