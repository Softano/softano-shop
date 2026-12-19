# -*- coding: utf-8 -*-
"""Datensaetze der 4 HPE-ProLiant-Compute-Gen12-Modelle (20.12.2026).
   Quelle: HPE QuickSpecs (PDF, Stand Nov. 2026), siehe claude/hpe-gen12-modelldaten.md.
   Baut auf specs_g11 auf (gleiche Bausteine); Vorlagen wie bei den Gen11-Geschwistern."""
import json, re
_src = open('/home/claude/hw/gen11/specs_g11.py').read().split('MODELLE = [', 1)[0]
exec(_src)
X6 = 'Intel Xeon 6 (E-Core/P-Core)'
X6P = 'Intel Xeon 6700P/6500P (P-Core)'
SATZ = r'((?:Der|The|Ο) HPE ProLiant \S+.*?\.\s(?=[A-ZÄÖÜΑ-ΩΆ-Ώ]).*?\.)(?=\s|<)'
def ueb_auto(v):
    d = json.load(open('/home/claude/hw/gen11/vorlage_%s.json' % v))['descriptionTranslated']
    return {s: re.search(SATZ, d[s]).group(1) for s in S3}
NETZ12 = {s: {'de': 'kein eingebauter Anschluss, OCP 3.0 nach Wahl (%s)<br>eigener Anschluss für iLO 7',
              'en': 'no embedded port, OCP 3.0 of your choice (%s)<br>dedicated port for iLO 7',
              'el': 'χωρίς ενσωματωμένη θύρα, OCP 3.0 κατ’ επιλογή (%s)<br>ξεχωριστή θύρα για iLO 7'}[s] for s in S3}
def netz12(de, en, el): return {s: NETZ12[s] % x for s, x in zip(S3, (de, en, el))}
NT_FLEX = dreisp('800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, 1.800–2.200 W Titanium<br>' + T['hotplug']['de'],
                 '800 W Platinum, 1,000 W Titanium, 1,600 W Platinum, 1,600 W −48 V DC, 1,800–2,200 W Titanium<br>' + T['hotplug']['en'],
                 '800 W Platinum, 1.000 W Titanium, 1.600 W Platinum, 1.600 W −48 V DC, 1.800–2.200 W Titanium<br>' + T['hotplug']['el'])
MR12 = ['HPE MR216i-o Gen11', 'HPE MR216i-p Gen11', 'HPE MR408i-o Gen11', 'HPE MR416i-o Gen11', 'HPE MR416i-p Gen11', 'HPE MR932i-p']
MR12P = MR12[:3] + ['HPE MR408i-p Gen11'] + MR12[3:]
VERB = ['Xeon Scalable', 'Scalable', 'E208', '3DS', '2x 1GbE', '4x 1GbE', 'Generation Gen11', 'της γενιάς Gen11', 'Gen11 generation']

def spec12(**k):
    k['ueb_alt'] = ueb_auto(k['vorlage']); k['gen'] = 'Gen12'
    sp = spec(**k)
    for s in S3:
        sp['ueberblick'][s] = sp['ueberblick'][s].replace('Gen11', 'Gen12')
        sp['zeilen'][s][0] = [('Generation' if s != 'el' else 'Γενιά', 'Gen12')]
    sp['verboten'] = sp['verboten'] + VERB
    return sp

MODELLE = [
 spec12(sku='51128', vorlage='51113', modell='DL320 Gen12', bauform='1U Rack', art=SEO_ART['1U'],
        sockel=1, proz=X6, kerne=144, baenke=16, typ='DDR5 RDIMM', mts='6400',
        max=dreisp('4 TB (RDIMM)'), max_k=dreisp('4 TB (RDIMM)'), ueb_max=TB('4'),
        lw_k=dreisp('12x 3,5"', '12x 3.5"', '12x 3,5"'),
        ctrl=['Intel VROC'] + MR12,
        erw=dreisp('2 Steckplätze PCIe 5.0, dazu bis 4 Träger OCP 3.0 (2 hinten, 2 vorn)',
                   '2 slots PCIe 5.0, plus up to 4 OCP 3.0 carriers (2 rear, 2 front)',
                   '2 υποδοχές PCIe 5.0, και έως 4 φορείς OCP 3.0 (2 πίσω, 2 εμπρός)'),
        gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB',
        netz=netz12('bis 4 Träger', 'up to 4 carriers', 'έως 4 φορείς'),
        nt=dreisp('1.000 W, 1.500 W und 2.400 W Titanium (M-CRPS)<br>' + T['hotplug']['de'],
                  '1,000 W, 1,500 W and 2,400 W Titanium (M-CRPS)<br>' + T['hotplug']['en'],
                  '1.000 W, 1.500 W και 2.400 W Titanium (M-CRPS)<br>' + T['hotplug']['el']),
        tiefe=dreisp('60,8 cm mit 2,5"-Einschüben; 66,7 cm mit 4× 3,5" oder EDSFF; 99,7 cm mit 12× 3,5"',
                     '60.8 cm with 2.5" bays; 66.7 cm with 4× 3.5" or EDSFF; 99.7 cm with 12× 3.5"',
                     '60,8 cm με θέσεις 2,5"· 66,7 cm με 4× 3,5" ή EDSFF· 99,7 cm με 12× 3,5"'),
        zeichnung=[('v', 1, 10, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 12, '3.5', 'SAS/SATA', None),
                   ('v', 3, 4, '3.5', 'SAS/SATA', None)],
        verboten=['DL325', 'Gen10', 'AMD', 'EPYC', '2x 1GbE'],
        seo=dict(sockel=1, max=TB('4'), lw=dreisp('12× 3,5"', '12× 3.5"', '12× 3,5"'))),
 spec12(sku='51129', vorlage='51116', modell='DL360 Gen12', bauform='1U Rack', art=SEO_ART['1U'],
        sockel=2, proz=X6, kerne=144, baenke=32, typ='DDR5 RDIMM', mts='6400',
        max=dreisp('8 TB (RDIMM)'), max_k=dreisp('8 TB (RDIMM)'), ueb_max=TB('8'),
        lw_k=dreisp('10x 2,5"', '10x 2.5"', '10x 2,5"'),
        ctrl=['Intel VROC'] + MR12P,
        erw=dreisp('bis 3 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0', 'up to 3 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
                   'έως 3 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0'),
        gpu='NVIDIA L4 24GB',
        netz=netz12('2 Träger hinten', '2 rear carriers', '2 φορείς πίσω'),
        nt=NT_FLEX,
        tiefe=dreisp('75,3 cm mit 8+2× 2,5"; 77,3 cm mit 3,5" oder EDSFF', '75.3 cm with 8+2× 2.5"; 77.3 cm with 3.5" or EDSFF',
                     '75,3 cm με 8+2× 2,5"· 77,3 cm με 3,5" ή EDSFF'),
        zeichnung=[('v', 1, 10, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 4, '3.5', 'SAS/SATA/NVMe', None)],
        verboten=['DL360 Gen11'],
        seo=dict(sockel=2, max=TB('8'), lw=dreisp('10× 2,5"', '10× 2.5"', '10× 2,5"'))),
 spec12(sku='51130', vorlage='51116', modell='DL380 Gen12', bauform='2U Rack', art=SEO_ART['2U'],
        sockel=2, proz=X6, kerne=144, baenke=32, typ='DDR5 RDIMM', mts='6400',
        max=dreisp('8 TB (RDIMM)'), max_k=dreisp('8 TB (RDIMM)'), ueb_max=TB('8'),
        lw_k=dreisp('30x 2,5"', '30x 2.5"', '30x 2,5"'),
        ctrl=MR12P,
        erw=dreisp('bis 8 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0', 'up to 8 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
                   'έως 8 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0'),
        gpu='NVIDIA L4 24GB, NVIDIA L40S 48GB, NVIDIA RTX A1000 8GB, NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB, '
            'NVIDIA RTX PRO 6000 Blackwell Server Edition 96GB, NVIDIA RTX PRO 6000D 84GB, NVIDIA H200 NVL 141GB',
        netz=netz12('2 Träger hinten oder vorn', '2 carriers at the rear or front', '2 φορείς πίσω ή εμπρός'),
        nt=NT_FLEX,
        tiefe=dreisp('72,7 cm mit 2,5"/EDSFF; 73,3 cm mit 3,5"', '72.7 cm with 2.5"/EDSFF; 73.3 cm with 3.5"',
                     '72,7 cm με 2,5"/EDSFF· 73,3 cm με 3,5"'),
        zeichnung=[('v', 1, 24, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 12, '3.5', 'SAS/SATA', None),
                   ('v', 3, 8, '3.5', 'SAS/SATA', None), ('m', 1, 4, '3.5', 'SAS/SATA', '2 / 3'),
                   ('r', 1, 6, '2.5', 'SAS/SATA/NVMe', '1'), ('r', 2, 4, '3.5', 'SAS/SATA', '2 / 3')],
        verboten=['DL360', '1U', '75,3', '75.3'],
        seo=dict(sockel=2, max=TB('8'), lw=dreisp('30× 2,5"', '30× 2.5"', '30× 2,5"'))),
 spec12(sku='51209', vorlage='51206', modell='ML350 Gen12', bauform='Tower', art=SEO_ART['Tower'],
        sockel=2, proz=X6P, kerne=86, baenke=32, typ='DDR5 RDIMM', mts='6400',
        max=dreisp('8 TB (RDIMM)'), max_k=dreisp('8 TB (RDIMM)'), ueb_max=TB('8'),
        lw_k=dreisp('24x 2,5"', '24x 2.5"', '24x 2,5"'),
        ctrl=MR12P,
        erw=dreisp('bis 10 Steckplätze PCIe 5.0, dazu 2 Träger OCP 3.0', 'up to 10 slots PCIe 5.0, plus 2 OCP 3.0 carriers',
                   'έως 10 υποδοχές PCIe 5.0, και 2 φορείς OCP 3.0'),
        gpu='NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA RTX A1000 8GB, NVIDIA RTX PRO 4500 Blackwell Server Edition 32GB',
        netz=netz12('2 Träger', '2 carriers', '2 φορείς'),
        nt=NT_FLEX,
        tiefe=dreisp('71,2 cm als Tower; 64,8 cm als Rack (4U)', '71.2 cm as tower; 64.8 cm as rack (4U)',
                     '71,2 cm ως tower· 64,8 cm ως rack (4U)'),
        zeichnung=[('v', 1, 24, '2.5', 'SAS/SATA/NVMe', None), ('v', 2, 12, '3.5', 'SAS/SATA', None)],
        verboten=['ML350 Gen11'],
        seo=dict(sockel=2, max=TB('8'), lw=dreisp('24× 2,5"', '24× 2.5"', '24× 2,5"'))),
]
