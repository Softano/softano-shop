# -*- coding: utf-8 -*-
import json, sys
sys.path.insert(0,'/home/claude/hw')
import anlegen as A

def d(de,en,el): return {'de':de,'en':en,'el':el}
def nur_en(en):  return {'de':'','en':en,'el':''}

HERST=294459818; GEN=338995087; LINIE=338995088; VAR=338995089
FORM=338995092; HE=338995093; SOCK=338995094; PROZ=338995095
SPMAX=338995096; SPSLOT=338995097; SCHACHT=338995098; SPKLASSE=339893507

TS=[193565024, 210502252, 210503501]   # Lenovo ThinkSystem / Rack Servers
SX=[193565024, 210503502, 210503751]   # Lenovo System x / Rack Servers

PROZ_SR=d('Intel Xeon Scalable 1. und 2. Gen','Intel Xeon Scalable 1st and 2nd Gen',
          'Intel Xeon Scalable 1ης και 2ης γενιάς')
PROZ_M5=d('Intel Xeon E5-2600 v3 und v4','Intel Xeon E5-2600 v3 and v4',
          'Intel Xeon E5-2600 v3 και v4')
MAX_SR=d('bis 1,5 TB (RDIMM) · 3 TB (3DS RDIMM)','up to 1.5 TB (RDIMM) · 3 TB (3DS RDIMM)',
         'έως 1,5 TB (RDIMM) · 3 TB (3DS RDIMM)')
MAX_M5=d('bis 768 GB (RDIMM) · 1,5 TB (LRDIMM)','up to 768 GB (RDIMM) · 1.5 TB (LRDIMM)',
         'έως 768 GB (RDIMM) · 1,5 TB (LRDIMM)')
KL_2TB=d('bis 2 TB','up to 2 TB','έως 2 TB')
KL_1TB=d('bis 1 TB','up to 1 TB','έως 1 TB')
def schacht(n): return d('bis %d× 2,5"'%n, 'up to %d× 2.5"'%n, 'έως %d× 2,5"'%n)

def grund(linie, variante, gen, he, proz, spmax, schaechte, klasse):
    return {HERST:d('Lenovo','Lenovo','Lenovo'), GEN:d(gen,gen,gen),
            LINIE:d(linie,linie,linie), VAR:d(variante,variante,variante),
            FORM:nur_en('%dU Rack'%he), HE:nur_en('%dU'%he), SOCK:d('2','2','2'),
            PROZ:proz, SPMAX:spmax, SPSLOT:d('24','24','24'),
            SCHACHT:schaechte, SPKLASSE:klasse}

def namen(voll, he):
    return d('%s – %dU Rack-Server (Refurbished)'%(voll,he),
             '%s – %dU Rack Server (Refurbished)'%(voll,he),
             '%s – Διακομιστής rack %dU (Refurbished)'%(voll,he))
def seo_t(voll, he):
    return d('%s – %dU Rack-Server | Softano.eu'%(voll,he),
             '%s – %dU Rack Server | Softano.eu'%(voll,he),
             '%s – Διακομιστής rack %dU | Softano.eu'%(voll,he))
def seo_x(he, sp_de, sp_en, sp_el, lw):
    return d('%dU Rack-Server, refurbished, Zustandsklasse A, 2 Sockel, bis %s Arbeitsspeicher, '
             'bis %d× 2,5". Bis 5 Jahre Garantie – Angebot anfragen.'%(he,sp_de,lw),
             '%dU Rack Server, refurbished, condition class A, 2 sockets, up to %s memory, '
             'up to %d× 2.5". Up to 5 years warranty – request a quotation.'%(he,sp_en,lw),
             'Διακομιστής rack %dU, refurbished, κατηγορία κατάστασης A, 2 υποδοχές, έως %s μνήμη, '
             'έως %d× 2,5". Εγγύηση έως 5 έτη – ζητήστε προσφορά.'%(he,sp_el,lw))

DATEN={
 '52101': dict(vorlage='50116', kategorien=TS, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR630',1),
   merkmale=grund('Lenovo ThinkSystem','SR630','V1',1,PROZ_SR,MAX_SR,schacht(10),KL_2TB),
   seo_titel=seo_t('Lenovo ThinkSystem SR630',1),
   seo_text=seo_x(1,'3 TB','3 TB','3 TB',10)),
 '52102': dict(vorlage='50117', kategorien=TS, haupt=210503501,
   name=namen('Lenovo ThinkSystem SR650',2),
   merkmale=grund('Lenovo ThinkSystem','SR650','V1',2,PROZ_SR,MAX_SR,schacht(24),KL_2TB),
   seo_titel=seo_t('Lenovo ThinkSystem SR650',2),
   seo_text=seo_x(2,'3 TB','3 TB','3 TB',24)),
 '52103': dict(vorlage='50116', kategorien=SX, haupt=210503751,
   name=namen('Lenovo System x3550 M5',1),
   merkmale=grund('Lenovo System x','x3550 M5','M5',1,PROZ_M5,MAX_M5,schacht(10),KL_1TB),
   seo_titel=seo_t('Lenovo System x3550 M5',1),
   seo_text=seo_x(1,'1,5 TB','1.5 TB','1,5 TB',10)),
 '52104': dict(vorlage='50117', kategorien=SX, haupt=210503751,
   name=namen('Lenovo System x3650 M5',2),
   merkmale=grund('Lenovo System x','x3650 M5','M5',2,PROZ_M5,MAX_M5,schacht(24),KL_1TB),
   seo_titel=seo_t('Lenovo System x3650 M5',2),
   seo_text=seo_x(2,'1,5 TB','1.5 TB','1,5 TB',24)),
}

if __name__ == '__main__':
    neu={}
    for sku, e in DATEN.items():
        v=json.load(open('vorlage_%s.json'%e['vorlage']))
        texte=json.load(open('texte_%s.json'%sku))
        spec={'sku':sku,'merkmale':e['merkmale'],'seo_titel':e['seo_titel'],
              'seo_text':e['seo_text'],'kategorien':e['kategorien'],'hauptkategorie':e['haupt']}
        a=A.anlegen(v, spec, texte, e['name'])
        print('%s %-34s -> %s' % (sku, e['name']['en'][:34], a))
        if a.get('id'): neu[sku]=a['id']
    json.dump(neu, open('neue_ids_lenovo.json','w'))
    print('IDs:', neu)
