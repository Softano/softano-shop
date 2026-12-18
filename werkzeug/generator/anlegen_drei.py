# -*- coding: utf-8 -*-
import json, sys
sys.path.insert(0,'/home/claude/hw')
import anlegen as A

def d(de,en,el): return {'de':de,'en':en,'el':el}
def nur_en(en):  return {'de':'','en':en,'el':''}

GEN   = 338995087; VAR = 338995089; FORM = 338995092; HE = 338995093
SOCK  = 338995094; PROZ = 338995095; SPMAX = 338995096; SPSLOT = 338995097
SCHACHT = 338995098; SPKLASSE = 339893507

DATEN = {
 '50134': dict(
   vorlage='50129', modell='R770',
   name=d('Dell PowerEdge R770 – 2U Rack-Server (Refurbished)',
          'Dell PowerEdge R770 – 2U Rack Server (Refurbished)',
          'Dell PowerEdge R770 – Διακομιστής rack 2U (Refurbished)'),
   merkmale={GEN:d('17G','17G','17G'), VAR:d('R770','R770','R770'),
             FORM:nur_en('2U Rack'), HE:nur_en('2U'), SOCK:d('2','2','2'),
             PROZ:d('Intel Xeon 6','Intel Xeon 6','Intel Xeon 6'),
             SPMAX:d('bis 8 TB (RDIMM)','up to 8 TB (RDIMM)','έως 8 TB (RDIMM)'),
             SPSLOT:d('32','32','32'),
             SCHACHT:d('bis 24× 2,5"','up to 24× 2.5"','έως 24× 2,5"'),
             SPKLASSE:d('über 2 TB','over 2 TB','άνω των 2 TB')},
   seo_titel=d('Dell PowerEdge R770 – 2U Rack-Server | Softano.eu',
               'Dell PowerEdge R770 – 2U Rack Server | Softano.eu',
               'Dell PowerEdge R770 – Διακομιστής rack 2U | Softano.eu'),
   seo_text=d('2U Rack-Server, refurbished, Zustandsklasse A, 2 Sockel, bis 8 TB '
              'Arbeitsspeicher, bis 24× 2,5". Bis 5 Jahre Garantie – Angebot anfragen.',
              '2U Rack Server, refurbished, condition class A, 2 sockets, up to 8 TB memory, '
              'up to 24× 2.5". Up to 5 years warranty – request a quotation.',
              'Διακομιστής rack 2U, refurbished, κατηγορία κατάστασης A, 2 υποδοχές, έως 8 TB '
              'μνήμη, έως 24× 2,5". Εγγύηση έως 5 έτη – ζητήστε προσφορά.')),
 '50135': dict(
   vorlage='50117', modell='R940',
   name=d('Dell PowerEdge R940 – 3U Rack-Server (Refurbished)',
          'Dell PowerEdge R940 – 3U Rack Server (Refurbished)',
          'Dell PowerEdge R940 – Διακομιστής rack 3U (Refurbished)'),
   merkmale={GEN:d('14G','14G','14G'), VAR:d('R940','R940','R940'),
             FORM:nur_en('3U Rack'), HE:nur_en('3U'), SOCK:d('4','4','4'),
             PROZ:d('Intel Xeon Scalable 2. Gen','Intel Xeon Scalable 2nd Gen',
                    'Intel Xeon Scalable 2ης γενιάς'),
             SPMAX:d('bis 3 TB (RDIMM) · 6 TB (LRDIMM)','up to 3 TB (RDIMM) · 6 TB (LRDIMM)',
                     'έως 3 TB (RDIMM) · 6 TB (LRDIMM)'),
             SPSLOT:d('48','48','48'),
             SCHACHT:d('bis 24× 2,5"','up to 24× 2.5"','έως 24× 2,5"'),
             SPKLASSE:d('über 2 TB','over 2 TB','άνω των 2 TB')},
   seo_titel=d('Dell PowerEdge R940 – 3U Rack-Server | Softano.eu',
               'Dell PowerEdge R940 – 3U Rack Server | Softano.eu',
               'Dell PowerEdge R940 – Διακομιστής rack 3U | Softano.eu'),
   seo_text=d('3U Rack-Server, refurbished, Zustandsklasse A, 4 Sockel, bis 6 TB '
              'Arbeitsspeicher, bis 24× 2,5". Bis 5 Jahre Garantie – Angebot anfragen.',
              '3U Rack Server, refurbished, condition class A, 4 sockets, up to 6 TB memory, '
              'up to 24× 2.5". Up to 5 years warranty – request a quotation.',
              'Διακομιστής rack 3U, refurbished, κατηγορία κατάστασης A, 4 υποδοχές, έως 6 TB '
              'μνήμη, έως 24× 2,5". Εγγύηση έως 5 έτη – ζητήστε προσφορά.')),
 '50136': dict(
   vorlage='50117', modell='R840',
   name=d('Dell PowerEdge R840 – 2U Rack-Server (Refurbished)',
          'Dell PowerEdge R840 – 2U Rack Server (Refurbished)',
          'Dell PowerEdge R840 – Διακομιστής rack 2U (Refurbished)'),
   merkmale={GEN:d('14G','14G','14G'), VAR:d('R840','R840','R840'),
             FORM:nur_en('2U Rack'), HE:nur_en('2U'), SOCK:d('4','4','4'),
             PROZ:d('Intel Xeon Scalable 2. Gen','Intel Xeon Scalable 2nd Gen',
                    'Intel Xeon Scalable 2ης γενιάς'),
             SPMAX:d('bis 3 TB (RDIMM) · 6 TB (LRDIMM)','up to 3 TB (RDIMM) · 6 TB (LRDIMM)',
                     'έως 3 TB (RDIMM) · 6 TB (LRDIMM)'),
             SPSLOT:d('48','48','48'),
             SCHACHT:d('bis 24× 2,5"','up to 24× 2.5"','έως 24× 2,5"'),
             SPKLASSE:d('über 2 TB','over 2 TB','άνω των 2 TB')},
   seo_titel=d('Dell PowerEdge R840 – 2U Rack-Server | Softano.eu',
               'Dell PowerEdge R840 – 2U Rack Server | Softano.eu',
               'Dell PowerEdge R840 – Διακομιστής rack 2U | Softano.eu'),
   seo_text=d('2U Rack-Server, refurbished, Zustandsklasse A, 4 Sockel, bis 6 TB '
              'Arbeitsspeicher, bis 24× 2,5". Bis 5 Jahre Garantie – Angebot anfragen.',
              '2U Rack Server, refurbished, condition class A, 4 sockets, up to 6 TB memory, '
              'up to 24× 2.5". Up to 5 years warranty – request a quotation.',
              'Διακομιστής rack 2U, refurbished, κατηγορία κατάστασης A, 4 υποδοχές, έως 6 TB '
              'μνήμη, έως 24× 2,5". Εγγύηση έως 5 έτη – ζητήστε προσφορά.')),
}

if __name__ == '__main__':
    neu={}
    for sku, e in DATEN.items():
        v=json.load(open('vorlage_%s.json'%e['vorlage']))
        texte=json.load(open('texte_%s.json'%sku))
        spec={'sku':sku,'merkmale':e['merkmale'],'seo_titel':e['seo_titel'],'seo_text':e['seo_text']}
        a=A.anlegen(v, spec, texte, e['name'])
        print('%s %s -> %s' % (sku, e['modell'], a))
        if a.get('id'): neu[sku]=a['id']
    json.dump(neu, open('neue_ids.json','w'))
    print('IDs:', neu)
