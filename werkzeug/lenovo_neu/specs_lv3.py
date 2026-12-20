# -*- coding: utf-8 -*-
"""Datensaetze Lenovo V3, Gruppe 2 (20.12.2026). Quelle: Lenovo Press lp1600, lp1609, lp1610,
lp1608, lp1611, lp1605, lp1606, lp1729, lp1802, lp1909/lp2247, lp1910, lp1980, lp1604, lp1803,
lp1907, lp1994 (Standard specifications, Processors, GPU adapters), siehe claude/lenovo-v3-modelldaten.md.
Rack-Vorlage SR650 V3 (52105), Tower-Vorlage ST550 (52201), beide in der Fassung 'Refurbished'."""
import sys
sys.path.insert(0, '/home/claude/hw/lenovo_neu')
import specs_lv4 as L
from specs_lv4 import d3, S3, VORL

L.GEN_WORT['V3'] = d3('dritten', 'third', 'τρίτης')
L.PROZ_ANZ[8] = d3('acht Prozessoren', 'eight processors', 'οκτώ επεξεργαστές')
L.SOCKEL_K[8] = d3('8')
L.SEO_ART.update({'3U': ('3U Rack-Server', '3U Rack Server', 'Διακομιστής rack 3U'),
                  '5U': ('5U Rack-Server', '5U Rack Server', 'Διακομιστής rack 5U'),
                  'Tower': ('Tower-Server', 'Tower Server', 'Διακομιστής tower')})

VERB_RACK = ['SR650 V3', '76,6 cm', '76.6 cm', 'HPE', 'Dell', 'ProLiant', 'PowerEdge']
VERB_TOWER = ['ST550', 'DDR4', 'Intel X722', '66,0 cm', '66.0 cm', 'ersten', 'first', 'πρώτης', 'PCIe 3.0 ',
              '550 W', '450 W', 'HPE', 'Dell', 'ProLiant', 'PowerEdge']
DAUER = d3('Als Unternehmenshardware ist er für den Dauerbetrieb gebaut: redundante Netzteile, im Betrieb wechselbare Laufwerke und eine eigene Fernverwaltung gehören zur Grundausstattung dieser Klasse.',
           'Built as enterprise hardware, it is designed for continuous operation: redundant power supplies, hot-swappable drives and dedicated remote management are standard in this class.',
           'Ως επαγγελματικός εξοπλισμός, είναι κατασκευασμένος για συνεχή λειτουργία: εφεδρικά τροφοδοτικά, δίσκοι αντικαταστάσιμοι εν λειτουργία και ξεχωριστή απομακρυσμένη διαχείριση αποτελούν βασικό εξοπλισμό αυτής της κλάσης.')
L.EINSATZ  # Reihenfolge virt, db, spei, gpu (wie in beiden Vorlagen)


def spec3(refurb=False, dauer=None, verboten=(), prozessoren_wahl=None, **k):
    sp = L.spec(**k)
    sp['verboten'] = (VERB_TOWER if k['vorlage'] == '52201' else VERB_RACK) + list(verboten)
    if dauer:
        for s in S3:
            sp['ersetzen'][s].append((DAUER[s], dauer[s]))
    sp['refurb'] = refurb
    if refurb:  # Kachel und Zeile 'Garantie bis 5 Jahre' wie in der Vorlage
        pass
    return sp


XCC2 = d3('eigener Anschluss für XClarity Controller 2', 'dedicated XClarity Controller 2 port',
          'ξεχωριστή θύρα για XClarity Controller 2')
XCC = d3('eigener Anschluss für XClarity Controller', 'dedicated XClarity Controller port',
         'ξεχωριστή θύρα για XClarity Controller')


def netz1(x, gbe, xcc=XCC2, ort=None):
    o = {}
    for s in S3:
        a = {'de': 'kein eingebauter Anschluss, 1 Steckplatz OCP 3.0 mit PCIe %s%s', 'en': 'no embedded port, 1 OCP 3.0 slot with PCIe %s%s',
             'el': 'χωρίς ενσωματωμένη θύρα, 1 θέση OCP 3.0 με PCIe %s%s'}[s]
        o[s] = a % (x, ort[s] if ort else '') + '<br>' + gbe[s] + '<br>' + xcc[s]
    return o


VORN_HINTEN = d3(', hinten oder vorn', ', rear or front', ', πίσω ή εμπρός')
G25 = d3('1, 10 oder 25 GbE', '1, 10 or 25 GbE', '1, 10 ή 25 GbE')
G100 = d3('1, 10, 25 oder 100 GbE', '1, 10, 25 or 100 GbE', '1, 10, 25 ή 100 GbE')
HP = {'de': 'im Betrieb wechselbar, redundant', 'en': 'hot-plug, redundant', 'el': 'αντικατάσταση εν λειτουργία, εφεδρικά'}
NT_1U = L.nt('750 W, 1.100 W und 1.800 W, Platinum oder Titanium; 1.100 W −48 V DC',
             '750 W, 1,100 W and 1,800 W, Platinum or Titanium; 1,100 W −48 V DC',
             '750 W, 1.100 W και 1.800 W, Platinum ή Titanium· 1.100 W −48 V DC')
NT_2U = L.nt('750 W, 1.100 W, 1.800 W, 2.400 W und 2.600 W, Platinum oder Titanium; 1.100 W −48 V DC',
             '750 W, 1,100 W, 1,800 W, 2,400 W and 2,600 W, Platinum or Titanium; 1,100 W −48 V DC',
             '750 W, 1.100 W, 1.800 W, 2.400 W και 2.600 W, Platinum ή Titanium· 1.100 W −48 V DC')
X45 = d3('Intel Xeon Scalable 4. und 5. Gen, bis %d Kerne je Prozessor', 'Intel Xeon Scalable 4th and 5th Gen, up to %d cores per processor',
         'Intel Xeon Scalable 4ης και 5ης γενιάς, έως %d πυρήνες ανά επεξεργαστή')
def x45(n): return {s: X45[s] % n for s in S3}
X4 = d3('Intel Xeon Scalable 4. Gen, bis 60 Kerne je Prozessor', 'Intel Xeon Scalable 4th Gen, up to 60 cores per processor',
        'Intel Xeon Scalable 4ης γενιάς, έως 60 πυρήνες ανά επεξεργαστή')
X5 = d3('Intel Xeon Scalable 5. Gen, bis 64 Kerne je Prozessor', 'Intel Xeon Scalable 5th Gen, up to 64 cores per processor',
        'Intel Xeon Scalable 5ης γενιάς, έως 64 πυρήνες ανά επεξεργαστή')
EPYC = d3('AMD EPYC 9004 und 9005, bis %d Kerne je Prozessor', 'AMD EPYC 9004 and 9005, up to %d cores per processor',
          'AMD EPYC 9004 και 9005, έως %d πυρήνες ανά επεξεργαστή')
EPYC1 = d3('AMD EPYC 9004 und 9005, bis 160 Kerne', 'AMD EPYC 9004 and 9005, up to 160 cores', 'AMD EPYC 9004 και 9005, έως 160 πυρήνες')
def epyc(n): return {s: EPYC[s] % n for s in S3}
KLEIN = d3('Intel Xeon 6300 oder E-2400, bis 8 Kerne; Intel Pentium G7400', 'Intel Xeon 6300 or E-2400, up to 8 cores; Intel Pentium G7400',
           'Intel Xeon 6300 ή E-2400, έως 8 πυρήνες· Intel Pentium G7400')
R5600 = d3('DDR5 RDIMM oder 3DS RDIMM, bis 5600 MT/s, ECC', 'DDR5 RDIMM or 3DS RDIMM, up to 5600 MT/s, ECC',
           'DDR5 RDIMM ή 3DS RDIMM, έως 5600 MT/s, ECC')
R6400 = d3('DDR5 RDIMM oder 3DS RDIMM, bis 6400 MT/s, ECC', 'DDR5 RDIMM or 3DS RDIMM, up to 6400 MT/s, ECC',
           'DDR5 RDIMM ή 3DS RDIMM, έως 6400 MT/s, ECC')
R4800 = d3('DDR5 RDIMM oder 3DS RDIMM, bis 4800 MT/s, ECC', 'DDR5 RDIMM or 3DS RDIMM, up to 4800 MT/s, ECC',
           'DDR5 RDIMM ή 3DS RDIMM, έως 4800 MT/s, ECC')
U4400 = d3('DDR5 UDIMM, 4400 MT/s, ECC', 'DDR5 UDIMM, 4400 MT/s, ECC', 'DDR5 UDIMM, 4400 MT/s, ECC')
INTEL_CTRL = d3('Onboard-SATA und Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID und -HBA, NVMe-Retimer-Adapter',
                'Onboard SATA and onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID and HBA, NVMe retimer adapter',
                'Ενσωματωμένο SATA και NVMe με Intel VROC, RAID και HBA SAS/SATA 12 Gbit/s, προσαρμογέας NVMe retimer')
AMD_CTRL = d3('Onboard-SATA und Onboard-NVMe (ohne RAID), 12-Gbit/s-SAS/SATA-RAID und -HBA',
              'Onboard SATA and onboard NVMe (no RAID), 12 Gbps SAS/SATA RAID and HBA',
              'Ενσωματωμένο SATA και NVMe (χωρίς RAID), RAID και HBA SAS/SATA 12 Gbit/s')
X4_CTRL = d3('Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID und -HBA', 'Onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID and HBA',
             'Ενσωματωμένο NVMe με Intel VROC, RAID και HBA SAS/SATA 12 Gbit/s')
KLEIN_CTRL = d3('Onboard-SATA mit Intel VROC (Software-RAID), 12-Gbit/s-SAS/SATA-RAID und -HBA',
                'Onboard SATA with Intel VROC (software RAID), 12 Gbps SAS/SATA RAID and HBA',
                'Ενσωματωμένο SATA με Intel VROC (RAID λογισμικού), RAID και HBA SAS/SATA 12 Gbit/s')
NVME_CTRL = d3('Onboard-NVMe mit PCIe 5.0 (ohne RAID)', 'Onboard NVMe with PCIe 5.0 (no RAID)', 'Ενσωματωμένο NVMe με PCIe 5.0 (χωρίς RAID)')
BOOT = d3('M.2-Bootadapter, 1 oder 2 M.2 SSD', 'M.2 boot adapter, 1 or 2 M.2 SSDs', 'Προσαρμογέας εκκίνησης M.2, 1 ή 2 M.2 SSD')
BOOT_RAID = d3('M.2-Adapter, 2 M.2 NVMe SSD mit RAID', 'M.2 adapter, 2 M.2 NVMe SSDs with RAID', 'Προσαρμογέας M.2, 2 M.2 NVMe SSD με RAID')
BOOT_SLOT = d3('M.2-Adapter im PCIe-Steckplatz, 2 M.2 SSD', 'M.2 adapter in a PCIe slot, 2 M.2 SSDs', 'Προσαρμογέας M.2 σε θέση PCIe, 2 M.2 SSD')
NETZ_KLEIN = d3('2× 1GbE RJ-45 eingebaut (Broadcom BCM5720)<br>' + XCC2['de'], '2× 1GbE RJ-45 built in (Broadcom BCM5720)<br>' + XCC2['en'],
                '2× 1GbE RJ-45 ενσωματωμένες (Broadcom BCM5720)<br>' + XCC2['el'])
GPU_KLEIN = 'NVIDIA RTX A400 4GB, NVIDIA RTX A1000 8GB, NVIDIA T400 4GB, NVIDIA T1000 8GB'
GPU_655 = ('NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA L40S 48GB, NVIDIA A2 16GB, NVIDIA A16 64GB, NVIDIA A30 24GB, NVIDIA A40 48GB, '
           'NVIDIA A100 80GB, NVIDIA H100 80GB, NVIDIA H100 NVL 94GB, NVIDIA RTX A2000 12GB, NVIDIA RTX A4500 20GB, '
           'NVIDIA RTX A6000 48GB, NVIDIA RTX 4500 Ada 24GB, NVIDIA RTX 6000 Ada 48GB')
GPU_X4 = 'NVIDIA L4 24GB, NVIDIA L40 48GB, NVIDIA A2 16GB, NVIDIA A100 80GB, NVIDIA H100 80GB, NVIDIA RTX A4500 20GB, NVIDIA RTX A6000 48GB'
NETZ_KI = d3('8 Netzwerkkarten bis 400 Gbit/s mit GPUDirect, dazu NVIDIA BlueField-3 (2× 200 Gbit/s) und 2× 10/25 GbE für die Verwaltung<br>' + XCC2['de'],
             '8 network adapters up to 400 Gb/s with GPUDirect, plus NVIDIA BlueField-3 (2× 200 Gb/s) and 2× 10/25 GbE for management<br>' + XCC2['en'],
             '8 κάρτες δικτύου έως 400 Gbit/s με GPUDirect, μαζί με NVIDIA BlueField-3 (2× 200 Gbit/s) και 2× 10/25 GbE για τη διαχείριση<br>' + XCC2['el'])
SSN, SS = 'SAS/SATA/NVMe', 'SAS/SATA'
EIN_KI = {'virt': d3('Training großer KI-Modelle mit acht eng gekoppelten Grafikprozessoren',
                     'Training large AI models on eight tightly coupled GPUs',
                     'Εκπαίδευση μεγάλων μοντέλων τεχνητής νοημοσύνης σε οκτώ στενά συνδεδεμένες GPU'),
          'db': d3('Inferenz mit großen Sprachmodellen bei hohem Durchsatz', 'High-throughput inference with large language models',
                   'Inference μεγάλων γλωσσικών μοντέλων με υψηλή απόδοση'),
          'spei': d3('Feinabstimmung von Modellen mit eigenen Unternehmensdaten', 'Fine-tuning models on your own company data',
                     'Fine-tuning μοντέλων με τα δικά σας εταιρικά δεδομένα'),
          'gpu': d3('Wissenschaftliche Simulationen und Hochleistungsrechnen (HPC)', 'Scientific simulation and high-performance computing (HPC)',
                    'Επιστημονικές προσομοιώσεις και υπολογιστική υψηλών επιδόσεων (HPC)')}
EIN_KLEIN = {'virt': d3('Datei-, Druck- und Anwendungsserver für kleinere Betriebe', 'File, print and application server for smaller businesses',
                        'Διακομιστής αρχείων, εκτυπώσεων και εφαρμογών για μικρότερες επιχειρήσεις'),
             'db': d3('Datenbanken und Geschäftsanwendungen mit überschaubarer Last', 'Databases and business applications with a moderate load',
                      'Βάσεις δεδομένων και επιχειρηματικές εφαρμογές με μέτριο φόρτο'),
             'spei': d3('Datensicherung für Büros und Zweigstellen', 'Backup for offices and branches',
                        'Αντίγραφα ασφαλείας για γραφεία και υποκαταστήματα'),
             'gpu': d3('Infrastrukturdienste wie Verzeichnis, DNS und DHCP', 'Infrastructure services such as directory, DNS and DHCP',
                       'Υπηρεσίες υποδομής όπως κατάλογος, DNS και DHCP')}
KLEIN_DAUER = d3('Als Unternehmenshardware bringt er eine eigene Fernverwaltung (XClarity Controller) mit. Je nach Ausführung hat er ein fest eingebautes Netzteil oder zwei redundante, im Betrieb wechselbare Netzteile.',
                 'As enterprise hardware it comes with dedicated remote management (XClarity Controller). Depending on the version it has one fixed power supply or two redundant, hot-swappable ones.',
                 'Ως επαγγελματικός εξοπλισμός διαθέτει ξεχωριστή απομακρυσμένη διαχείριση (XClarity Controller). Ανάλογα με την έκδοση έχει ένα σταθερό τροφοδοτικό ή δύο εφεδρικά, αντικαταστάσιμα εν λειτουργία.')
FEST_DAUER = d3('Als Unternehmenshardware bringt er eine eigene Fernverwaltung (XClarity Controller) mit. Netzteil und Laufwerke sind bei diesem kompakten Modell fest eingebaut – nicht redundant und nicht im Betrieb wechselbar.',
                'As enterprise hardware it comes with dedicated remote management (XClarity Controller). In this compact model the power supply and drives are fixed – not redundant and not hot-swappable.',
                'Ως επαγγελματικός εξοπλισμός διαθέτει ξεχωριστή απομακρυσμένη διαχείριση (XClarity Controller). Σε αυτό το συμπαγές μοντέλο το τροφοδοτικό και οι δίσκοι είναι σταθερά τοποθετημένοι – χωρίς εφεδρεία και χωρίς αντικατάσταση εν λειτουργία.')
ST45_DAUER = d3('Er ist ein kompakter Einstiegsserver: Netzteil und Laufwerke sind fest eingebaut, nicht redundant und nicht im Betrieb wechselbar, und eine Fernverwaltung hat er nicht.',
                'It is a compact entry-level server: the power supply and drives are fixed, not redundant and not hot-swappable, and it has no remote management.',
                'Είναι ένας συμπαγής διακομιστής εισαγωγικού επιπέδου: το τροφοδοτικό και οι δίσκοι είναι σταθερά τοποθετημένοι, χωρίς εφεδρεία και χωρίς αντικατάσταση εν λειτουργία, και δεν διαθέτει απομακρυσμένη διαχείριση.')
FEST_NT = lambda de, en, el: d3(de + '<br>fest eingebaut, nicht redundant', en + '<br>fixed, not redundant', el + '<br>σταθερό, χωρίς εφεδρεία')
EIN_BUERO = {'virt': d3('Dateiserver und Datensicherung im kleinen Büro', 'File server and backup in a small office',
                        'Διακομιστής αρχείων και αντίγραφα ασφαλείας σε μικρό γραφείο'),
             'db': d3('Kleinere Datenbanken und Branchensoftware', 'Smaller databases and industry software',
                      'Μικρότερες βάσεις δεδομένων και κλαδικό λογισμικό'),
             'spei': d3('Druck-, Verzeichnis- und Infrastrukturdienste', 'Print, directory and infrastructure services',
                        'Υπηρεσίες εκτυπώσεων, καταλόγου και υποδομής'),
             'gpu': d3('Server für Praxen, Kanzleien und Werkstätten', 'Servers for practices, law firms and workshops',
                       'Διακομιστής για ιατρεία, δικηγορικά γραφεία και εργαστήρια')}

MODELLE = [
 spec3(sku='52118', vorlage='52105', modell='SR630 V3', bauform='1U Rack', art='1U', gen='V3', sockel=2, proz=x45(64), kerne=64,
       baenke=32, typ=R5600, max=d3('8 TB'), lw_k=d3('12x 2,5"', '12x 2.5"', '12x 2,5"'), ctrl=INTEL_CTRL, boot=BOOT,
       erw=d3('bis 3 Steckplätze hinten (2× PCIe 5.0, 1× PCIe 4.0) und 2 vorn, dazu 1 Steckplatz OCP 3.0',
              'up to 3 rear slots (2× PCIe 5.0, 1× PCIe 4.0) and 2 at the front, plus 1 OCP 3.0 slot',
              'έως 3 θέσεις πίσω (2× PCIe 5.0, 1× PCIe 4.0) και 2 εμπρός, και 1 θέση OCP 3.0'),
       gpu='NVIDIA A2 16GB, NVIDIA L4 24GB', netz=netz1('5.0 x16', G100), nt=NT_1U, tiefe=d3('77,3 cm', '77.3 cm', '77,3 cm'),
       zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SSN), ('r', 1, 2, '2.5', SSN)],
       seo=dict(lw=d3('12× 2,5"', '12× 2.5"', '12× 2,5"'))),
 spec3(sku='52119', vorlage='52105', modell='SR635 V3', bauform='1U Rack', art='1U', gen='V3', sockel=1, proz=EPYC1, kerne=160,
       baenke=12, typ=R6400, max=d3('3 TB'), lw_k=d3('12x 2,5"', '12x 2.5"', '12x 2,5"'), ctrl=AMD_CTRL, boot=BOOT,
       erw=d3('bis 3 Steckplätze hinten und 2 vorn, PCIe 5.0, dazu 1 Steckplatz OCP 3.0', 'up to 3 rear and 2 front slots, PCIe 5.0, plus 1 OCP 3.0 slot',
              'έως 3 θέσεις πίσω και 2 εμπρός, PCIe 5.0, και 1 θέση OCP 3.0'),
       gpu='NVIDIA A2 16GB, NVIDIA L4 24GB', netz=netz1('5.0 x16', G25, ort=VORN_HINTEN), nt=NT_1U,
       tiefe=d3('77,3 cm', '77.3 cm', '77,3 cm'),
       zeichnung=[('v', 1, 10, '2.5', SSN), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '2.5', SSN), ('r', 1, 2, '2.5', SSN)],
       seo=dict(lw=d3('12× 2,5"', '12× 2.5"', '12× 2,5"')), verboten=['Xeon', 'VROC', 'Scalable']),
 spec3(sku='52120', vorlage='52105', modell='SR655 V3', bauform='2U Rack', art='2U', gen='V3', sockel=1, proz=EPYC1, kerne=160,
       baenke=12, typ=R6400, max=d3('3 TB'), lw_k=d3('40x 2,5"', '40x 2.5"', '40x 2,5"'), ctrl=AMD_CTRL, boot=BOOT,
       erw=d3('bis 10 Steckplätze PCIe 5.0 oder 4.0, dazu 1 Steckplatz OCP 3.0', 'up to 10 PCIe 5.0 or 4.0 slots, plus 1 OCP 3.0 slot',
              'έως 10 θέσεις PCIe 5.0 ή 4.0, και 1 θέση OCP 3.0'),
       gpu=GPU_655, netz=netz1('4.0 x16', G25, ort=VORN_HINTEN), nt=NT_2U, tiefe=d3('76,6 cm', '76.6 cm', '76,6 cm'),
       zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('m', 1, 8, '2.5', SSN), ('m', 2, 4, '3.5', SS),
                  ('r', 1, 8, '2.5', SSN), ('r', 2, 4, '3.5', SS)],
       seo=dict(lw=d3('40× 2,5"', '40× 2.5"', '40× 2,5"')), verboten=['Xeon', 'VROC', 'Scalable']),
 spec3(sku='52121', vorlage='52105', modell='SR665 V3', bauform='2U Rack', art='2U', gen='V3', sockel=2, proz=epyc(160), kerne=160,
       baenke=24, typ=R6400, max=d3('6 TB'), lw_k=d3('40x 2,5"', '40x 2.5"', '40x 2,5"'), ctrl=AMD_CTRL, boot=BOOT,
       erw=d3('bis 12 Steckplätze (10 hinten, 2 vorn), PCIe 5.0 oder 4.0, dazu 1 Steckplatz OCP 3.0',
              'up to 12 slots (10 rear, 2 front), PCIe 5.0 or 4.0, plus 1 OCP 3.0 slot',
              'έως 12 θέσεις (10 πίσω, 2 εμπρός), PCIe 5.0 ή 4.0, και 1 θέση OCP 3.0'),
       gpu=GPU_655 + ', NVIDIA RTX PRO 4500 Blackwell Server Edition', netz=netz1('5.0 x16', G25, ort=VORN_HINTEN), nt=NT_2U,
       tiefe=d3('76,6 cm', '76.6 cm', '76,6 cm'),
       zeichnung=[('v', 1, 24, '2.5', SSN), ('v', 2, 12, '3.5', SS), ('m', 1, 8, '2.5', SSN), ('m', 2, 4, '3.5', SS),
                  ('r', 1, 8, '2.5', SSN), ('r', 2, 4, '3.5', SS)],
       seo=dict(lw=d3('40× 2,5"', '40× 2.5"', '40× 2,5"')), verboten=['Xeon', 'VROC', 'Scalable']),
 spec3(sku='52122', vorlage='52105', modell='SR675 V3', bauform='3U Rack', art='3U', gen='V3', sockel=2, proz=epyc(160), kerne=160,
       baenke=24, typ=R6400, max=d3('3 TB'), lw_k=d3('8x 2,5"', '8x 2.5"', '8x 2,5"'),
       ctrl=d3('12-Gbit/s-SAS/SATA-RAID und -HBA', '12 Gbps SAS/SATA RAID and HBA', 'RAID και HBA SAS/SATA 12 Gbit/s'),
       boot=d3('M.2-Adapter, 2 M.2 SSD (RAID optional)', 'M.2 adapter, 2 M.2 SSDs (RAID optional)', 'Προσαρμογέας M.2, 2 M.2 SSD (RAID προαιρετικά)'),
       erw=d3('bis 14 Steckplätze je nach Ausführung (bis 8 vorn für Grafikkarten), dazu 1 Steckplatz OCP 3.0',
              'up to 14 slots depending on the version (up to 8 at the front for GPUs), plus 1 OCP 3.0 slot',
              'έως 14 θέσεις ανάλογα με την έκδοση (έως 8 εμπρός για κάρτες γραφικών), και 1 θέση OCP 3.0'),
       gpu='NVIDIA HGX H200 141GB (4× SXM5), NVIDIA H200 NVL 141GB, NVIDIA H100 NVL 94GB, NVIDIA H100 80GB, NVIDIA L40S 48GB, '
           'NVIDIA L40 48GB, NVIDIA L4 24GB, NVIDIA A100 80GB, NVIDIA A40 48GB, NVIDIA A30 24GB, NVIDIA RTX PRO 6000 Blackwell Server Edition',
       netz=d3('kein eingebauter Anschluss, 1 Steckplatz OCP 3.0 mit PCIe 4.0 x8 oder x16 (je nach Ausführung)<br>1, 10 oder 25 GbE<br>' + XCC2['de'],
               'no embedded port, 1 OCP 3.0 slot with PCIe 4.0 x8 or x16 (depending on the version)<br>1, 10 or 25 GbE<br>' + XCC2['en'],
               'χωρίς ενσωματωμένη θύρα, 1 θέση OCP 3.0 με PCIe 4.0 x8 ή x16 (ανάλογα με την έκδοση)<br>1, 10 ή 25 GbE<br>' + XCC2['el']),
       nt=L.nt('bis 4× 1.800 W, 2.400 W oder 2.600 W, Platinum oder Titanium', 'up to 4× 1,800 W, 2,400 W or 2,600 W, Platinum or Titanium',
               'έως 4× 1.800 W, 2.400 W ή 2.600 W, Platinum ή Titanium'),
       tiefe=d3('89,2 cm', '89.2 cm', '89,2 cm'),
       zeichnung=[('v', 1, 8, '2.5', SSN), ('v', 2, 4, '2.5', 'NVMe')],
       geh=d3('Je nach Ausführung nimmt er bis zu acht Grafikkarten doppelter Breite oder vier SXM5-Grafikprozessoren auf.',
              'Depending on the version it takes up to eight double-width GPUs or four SXM5 GPUs.',
              'Ανάλογα με την έκδοση δέχεται έως οκτώ κάρτες γραφικών διπλού πλάτους ή τέσσερις GPU SXM5.'),
       einsatz={'spei': d3('KI-Training und Inferenz mit bis zu acht Grafikkarten', 'AI training and inference with up to eight GPUs',
                           'Εκπαίδευση και inference τεχνητής νοημοσύνης με έως οκτώ κάρτες γραφικών')},
       seo=dict(lw=d3('8× 2,5"', '8× 2.5"', '8× 2,5"')), verboten=['Xeon', 'VROC', 'Scalable']),
 spec3(sku='52123', vorlage='52105', modell='SR850 V3', bauform='2U Rack', art='2U', gen='V3', sockel=4, proz=X4, kerne=60,
       baenke=64, typ=R4800, max=d3('16 TB'), lw_k=d3('24x 2,5"', '24x 2.5"', '24x 2,5"'), ctrl=X4_CTRL, boot=BOOT,
       erw=d3('bis 12 Steckplätze PCIe 5.0 oder 4.0, dazu 2 Steckplätze OCP 3.0', 'up to 12 PCIe 5.0 or 4.0 slots, plus 2 OCP 3.0 slots',
              'έως 12 θέσεις PCIe 5.0 ή 4.0, και 2 θέσεις OCP 3.0'),
       gpu=GPU_X4, netz=L.netz(2, 'x16', L.d3('bis 100 GbE', 'up to 100 GbE', 'έως 100 GbE')),
       nt=L.nt('1.100 W bis 2.600 W, Platinum oder Titanium', '1,100 W to 2,600 W, Platinum or Titanium', '1.100 W έως 2.600 W, Platinum ή Titanium'),
       tiefe=d3('90,2 cm', '90.2 cm', '90,2 cm'), zeichnung=[('v', 1, 24, '2.5', SSN)],
       seo=dict(lw=d3('24× 2,5"', '24× 2.5"', '24× 2,5"')), verboten=['5. Gen', '5th Gen', '5ης', '5600 MT/s']),
 spec3(sku='52124', vorlage='52105', modell='SR860 V3', bauform='4U Rack', art='4U', gen='V3', sockel=4, proz=X4, kerne=60,
       baenke=64, typ=R4800, max=d3('16 TB'), lw_k=d3('48x 2,5"', '48x 2.5"', '48x 2,5"'), ctrl=X4_CTRL, boot=BOOT,
       erw=d3('bis 18 Steckplätze PCIe 5.0 oder 4.0, dazu 2 Steckplätze OCP 3.0', 'up to 18 PCIe 5.0 or 4.0 slots, plus 2 OCP 3.0 slots',
              'έως 18 θέσεις PCIe 5.0 ή 4.0, και 2 θέσεις OCP 3.0'),
       gpu=GPU_X4, netz=L.netz(2, 'x16', L.d3('bis 100 GbE', 'up to 100 GbE', 'έως 100 GbE')),
       nt=L.nt('bis 4 Netzteile, 1.100 W bis 2.600 W, Platinum oder Titanium', 'up to 4 power supplies, 1,100 W to 2,600 W, Platinum or Titanium',
               'έως 4 τροφοδοτικά, 1.100 W έως 2.600 W, Platinum ή Titanium'),
       tiefe=d3('90,6 cm', '90.6 cm', '90,6 cm'),
       zeichnung=[('v', 1, 48, '2.5', d3('SAS/SATA, davon bis 24 auch NVMe', 'SAS/SATA, up to 24 of them also NVMe', 'SAS/SATA, έως 24 από αυτούς και NVMe'))],
       seo=dict(lw=d3('48× 2,5"', '48× 2.5"', '48× 2,5"')), verboten=['5. Gen', '5th Gen', '5ης', '5600 MT/s']),
 spec3(sku='52125', vorlage='52105', modell='SR950 V3', bauform='8U Rack', art='8U', gen='V3', sockel=8,
       proz=d3('Intel Xeon Scalable 4. Gen (Platinum), bis 60 Kerne je Prozessor', 'Intel Xeon Scalable 4th Gen (Platinum), up to 60 cores per processor',
               'Intel Xeon Scalable 4ης γενιάς (Platinum), έως 60 πυρήνες ανά επεξεργαστή'), kerne=60,
       baenke=128, typ=R4800, max=d3('32 TB'), lw_k=d3('16x 2,5"', '16x 2.5"', '16x 2,5"'), ctrl=X4_CTRL,
       boot=d3('M.2-Adapter mit NVMe-RAID, 2 M.2 NVMe SSD', 'M.2 adapter with NVMe RAID, 2 M.2 NVMe SSDs', 'Προσαρμογέας M.2 με NVMe RAID, 2 M.2 NVMe SSD'),
       erw=d3('bis 14 Steckplätze (6× PCIe 5.0 vorn, bis 8 hinten), dazu 1 Steckplatz OCP 3.0',
              'up to 14 slots (6× PCIe 5.0 at the front, up to 8 at the rear), plus 1 OCP 3.0 slot',
              'έως 14 θέσεις (6× PCIe 5.0 εμπρός, έως 8 πίσω), και 1 θέση OCP 3.0'),
       gpu=None, netz=netz1('4.0 x16', d3('bis 25 GbE', 'up to 25 GbE', 'έως 25 GbE'), xcc=XCC),
       nt=L.nt('8 oder 12× 1.800 W Titanium, nur 230 V', '8 or 12× 1,800 W Titanium, 230 V only', '8 ή 12× 1.800 W Titanium, μόνο 230 V'),
       tiefe=d3('97,3 cm', '97.3 cm', '97,3 cm'), zeichnung=[('v', 1, 16, '2.5', SS)],
       geh=d3('Er besteht aus zwei miteinander verkabelten Gehäusen mit je 4 HE; vorn sitzen bis zu 16 Laufwerke.',
              'It consists of two cabled 4U chassis; up to 16 drives sit at the front.',
              'Αποτελείται από δύο συνδεδεμένα με καλώδια πλαίσια 4U· εμπρός φιλοξενεί έως 16 δίσκους.'),
       einsatz={'spei': d3('Große In-Memory-Datenbanken wie SAP HANA', 'Large in-memory databases such as SAP HANA',
                           'Μεγάλες βάσεις δεδομένων in-memory όπως το SAP HANA'),
                'gpu': d3('Zusammenlegung vieler Anwendungen auf ein einziges System', 'Consolidating many applications onto a single system',
                          'Συγκέντρωση πολλών εφαρμογών σε ένα ενιαίο σύστημα')},
       seo=dict(lw=d3('16× 2,5"', '16× 2.5"', '16× 2,5"')),
       verboten=['5. Gen', '5th Gen', '5ης', '5600 MT/s', 'Grafikbeschleuniger', 'Accelerators', 'Επιταχυντές']),
 spec3(sku='52126', vorlage='52105', modell='SR250 V3', bauform='1U Rack', art='1U', gen='V3', sockel=1, proz=KLEIN, kerne=8,
       baenke=4, typ=U4400, max=d3('128 GB'), lw_k=d3('10x 2,5"', '10x 2.5"', '10x 2,5"'), ctrl=KLEIN_CTRL, boot=BOOT_SLOT,
       erw=d3('2 Steckplätze PCIe 4.0 x8 oder 1 Steckplatz PCIe 5.0 x16, je nach Riser', '2 PCIe 4.0 x8 slots or 1 PCIe 5.0 x16 slot, depending on the riser',
              '2 θέσεις PCIe 4.0 x8 ή 1 θέση PCIe 5.0 x16, ανάλογα με τον riser'),
       gpu=GPU_KLEIN, netz=NETZ_KLEIN,
       nt=d3('300 W Gold fest eingebaut oder 2× 800 W Platinum/Titanium, im Betrieb wechselbar und redundant',
             '300 W Gold fixed, or 2× 800 W Platinum/Titanium, hot-plug and redundant',
             '300 W Gold σταθερό ή 2× 800 W Platinum/Titanium, αντικατάσταση εν λειτουργία και εφεδρικά'),
       tiefe=d3('56,1 cm', '56.1 cm', '56,1 cm'),
       zeichnung=[('v', 1, 10, '2.5', SS), ('v', 2, 8, '2.5', SS), ('v', 3, 4, '3.5', SS)],
       dauer=KLEIN_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=d3('10× 2,5"', '10× 2.5"', '10× 2,5"')),
       verboten=['Scalable', 'RDIMM', 'OCP']),
 spec3(sku='52127', vorlage='52105', modell='SR680a V3', bauform='8U Rack', art='8U', gen='V3', sockel=2, proz=X5, kerne=64,
       baenke=32, typ=d3('DDR5 RDIMM, bis 5600 MT/s, ECC', 'DDR5 RDIMM, up to 5600 MT/s, ECC', 'DDR5 RDIMM, έως 5600 MT/s, ECC'),
       max=d3('4 TB'), lw_k=d3('16x 2,5"', '16x 2.5"', '16x 2,5"'), ctrl=NVME_CTRL,
       boot=d3('M.2: 2 NVMe SSD, RAID über Intel VROC optional', 'M.2: 2 NVMe SSDs, optional RAID via Intel VROC', 'M.2: 2 NVMe SSD, RAID μέσω Intel VROC προαιρετικά'),
       erw=d3('10 Steckplätze PCIe 5.0 x16 (8 vorn, 2 hinten)', '10 PCIe 5.0 x16 slots (8 front, 2 rear)', '10 θέσεις PCIe 5.0 x16 (8 εμπρός, 2 πίσω)'),
       gpu=d3('8 fest verbaute Grafikprozessoren: NVIDIA H100 oder H200 (SXM5), in der neueren Ausführung NVIDIA B200 (SXM6)',
              '8 built-in GPUs: NVIDIA H100 or H200 (SXM5), in the newer version NVIDIA B200 (SXM6)',
              '8 ενσωματωμένες GPU: NVIDIA H100 ή H200 (SXM5), στη νεότερη έκδοση NVIDIA B200 (SXM6)'),
       netz=NETZ_KI,
       nt=L.nt('8× 2.600 W Titanium (B200-Ausführung 8× 3.200 W), N+N', '8× 2,600 W Titanium (B200 version 8× 3,200 W), N+N',
               '8× 2.600 W Titanium (έκδοση B200 8× 3.200 W), N+N'),
       tiefe=d3('92,4 cm (B200-Ausführung 94,3 cm)', '92.4 cm (B200 version 94.3 cm)', '92,4 cm (έκδοση B200 94,3 cm)'),
       zeichnung=[('v', 1, 16, '2.5', 'NVMe')],
       geh=d3('Fest verbaut ist eine NVIDIA-HGX-Plattform mit acht Grafikprozessoren; vorn sitzen bis zu 16 NVMe-Laufwerke.',
              'An NVIDIA HGX platform with eight GPUs is built in; up to 16 NVMe drives sit at the front.',
              'Διαθέτει ενσωματωμένη πλατφόρμα NVIDIA HGX με οκτώ GPU· εμπρός βρίσκονται έως 16 δίσκοι NVMe.'),
       einsatz=EIN_KI, seo=dict(lw=d3('16× 2,5" NVMe', '16× 2.5" NVMe', '16× 2,5" NVMe')), refurb=True,
       verboten=['4. und', '4th and', '4ης και']),
 spec3(sku='52128', vorlage='52105', modell='SR685a V3', bauform='8U Rack', art='8U', gen='V3', sockel=2, proz=epyc(128), kerne=128,
       baenke=24, typ=R6400, max=d3('3 TB'), lw_k=d3('16x 2,5"', '16x 2.5"', '16x 2,5"'),
       ctrl=d3('Onboard-NVMe (ohne RAID)', 'Onboard NVMe (no RAID)', 'Ενσωματωμένο NVMe (χωρίς RAID)'),
       boot=d3('M.2-Adapter mit RAID 1, 2 M.2 NVMe SSD', 'M.2 adapter with RAID 1, 2 M.2 NVMe SSDs', 'Προσαρμογέας M.2 με RAID 1, 2 M.2 NVMe SSD'),
       erw=d3('10 Steckplätze PCIe 5.0 x16 (8 vorn, 2 hinten; hinten wahlweise 1 Steckplatz und 1 OCP 3.0)',
              '10 PCIe 5.0 x16 slots (8 front, 2 rear; at the rear optionally 1 slot and 1 OCP 3.0)',
              '10 θέσεις PCIe 5.0 x16 (8 εμπρός, 2 πίσω· πίσω εναλλακτικά 1 θέση και 1 OCP 3.0)'),
       gpu=d3('8 fest verbaute Grafikprozessoren: AMD Instinct MI300X, NVIDIA H100 oder NVIDIA H200',
              '8 built-in GPUs: AMD Instinct MI300X, NVIDIA H100 or NVIDIA H200',
              '8 ενσωματωμένες GPU: AMD Instinct MI300X, NVIDIA H100 ή NVIDIA H200'),
       netz=d3('8 Netzwerkkarten bis 400 Gbit/s mit GPUDirect, dazu NVIDIA BlueField-3 (2× 200 Gbit/s) und OCP 3.0 für die Verwaltung<br>' + XCC2['de'],
               '8 network adapters up to 400 Gb/s with GPUDirect, plus NVIDIA BlueField-3 (2× 200 Gb/s) and OCP 3.0 for management<br>' + XCC2['en'],
               '8 κάρτες δικτύου έως 400 Gbit/s με GPUDirect, μαζί με NVIDIA BlueField-3 (2× 200 Gbit/s) και OCP 3.0 για τη διαχείριση<br>' + XCC2['el']),
       nt=L.nt('bis 8× 2.600 W Titanium, N+N', 'up to 8× 2,600 W Titanium, N+N', 'έως 8× 2.600 W Titanium, N+N'),
       tiefe=d3('92,4 cm', '92.4 cm', '92,4 cm'), zeichnung=[('v', 1, 16, '2.5', 'NVMe')],
       geh=d3('Fest verbaut sind acht Grafikprozessoren von AMD oder NVIDIA; vorn sitzen bis zu 16 NVMe-Laufwerke.',
              'Eight AMD or NVIDIA GPUs are built in; up to 16 NVMe drives sit at the front.',
              'Διαθέτει οκτώ ενσωματωμένες GPU της AMD ή της NVIDIA· εμπρός βρίσκονται έως 16 δίσκοι NVMe.'),
       einsatz=EIN_KI, seo=dict(lw=d3('16× 2,5" NVMe', '16× 2.5" NVMe', '16× 2,5" NVMe')), refurb=True,
       verboten=['Xeon', 'VROC', 'Scalable']),
 spec3(sku='52129', vorlage='52105', modell='SR780a V3', bauform='5U Rack', art='5U', gen='V3', sockel=2, proz=X5, kerne=64,
       baenke=32, typ=d3('DDR5 RDIMM, bis 5600 MT/s, ECC', 'DDR5 RDIMM, up to 5600 MT/s, ECC', 'DDR5 RDIMM, έως 5600 MT/s, ECC'),
       max=d3('4 TB'), lw_k=d3('12x 2,5"', '12x 2.5"', '12x 2,5"'), ctrl=NVME_CTRL,
       boot=d3('M.2: 2 NVMe SSD intern, RAID über Intel VROC optional', 'M.2: 2 internal NVMe SSDs, optional RAID via Intel VROC',
               'M.2: 2 εσωτερικοί NVMe SSD, RAID μέσω Intel VROC προαιρετικά'),
       erw=d3('bis 11 Steckplätze PCIe 5.0 (8 vorn, bis 3 hinten)', 'up to 11 PCIe 5.0 slots (8 front, up to 3 rear)',
              'έως 11 θέσεις PCIe 5.0 (8 εμπρός, έως 3 πίσω)'),
       gpu=d3('8 fest verbaute Grafikprozessoren: NVIDIA H100, H200 oder B200 (SXM), wassergekühlt',
              '8 built-in GPUs: NVIDIA H100, H200 or B200 (SXM), water-cooled',
              '8 ενσωματωμένες GPU: NVIDIA H100, H200 ή B200 (SXM), υδρόψυκτες'),
       netz=NETZ_KI, nt=L.nt('8× 2.600 W Titanium, N+N', '8× 2,600 W Titanium, N+N', '8× 2.600 W Titanium, N+N'),
       tiefe=d3('94,2 cm', '94.2 cm', '94,2 cm'), zeichnung=[('v', 1, 8, '2.5', 'NVMe'), ('r', 1, 4, '2.5', 'NVMe')],
       geh=d3('Prozessoren und die acht fest verbauten Grafikprozessoren werden mit Wasser gekühlt (Lenovo Neptune); dafür braucht der Serverschrank eine Kühlwasserverteilung (CDU).',
              'The processors and the eight built-in GPUs are water-cooled (Lenovo Neptune); this requires a coolant distribution unit (CDU) for the rack.',
              'Οι επεξεργαστές και οι οκτώ ενσωματωμένες GPU ψύχονται με νερό (Lenovo Neptune)· γι’ αυτό το rack χρειάζεται μονάδα διανομής ψυκτικού (CDU).'),
       einsatz=EIN_KI, seo=dict(lw=d3('12× 2,5" NVMe', '12× 2.5" NVMe', '12× 2,5" NVMe')),
       verboten=['4. und', '4th and', '4ης και']),
 # ------------------------------------------------------------- Tower
 spec3(sku='52202', vorlage='52201', modell='ST650 V3', bauform='Tower', art='Tower', gen='V3', sockel=2, proz=x45(32), kerne=32,
       baenke=32, typ=R4800, max=d3('4 TB'), lw_k=d3('32x 2,5"', '32x 2.5"', '32x 2,5"'),
       ctrl=d3('Onboard-SATA und Onboard-NVMe mit Intel VROC, 12-Gbit/s-SAS/SATA-RAID mit bis 8 GB Flash-Cache, 12-Gbit/s-SAS/SATA-HBA, NVMe-Retimer-Adapter',
               'Onboard SATA and onboard NVMe with Intel VROC, 12 Gbps SAS/SATA RAID with up to 8 GB flash cache, 12 Gbps SAS/SATA HBA, NVMe retimer adapter',
               'Ενσωματωμένο SATA και NVMe με Intel VROC, RAID SAS/SATA 12 Gbit/s με έως 8 GB flash cache, HBA SAS/SATA 12 Gbit/s, προσαρμογέας NVMe retimer'),
       boot=d3('M.2-Modul, 2 M.2 SSD', 'M.2 module, 2 M.2 SSDs', 'Μονάδα M.2, 2 M.2 SSD'),
       erw=d3('9 Steckplätze (5× PCIe 5.0, 4× PCIe 4.0)', '9 slots (5× PCIe 5.0, 4× PCIe 4.0)', '9 θέσεις (5× PCIe 5.0, 4× PCIe 4.0)'),
       gpu='NVIDIA A2 16GB, NVIDIA L4 24GB, NVIDIA RTX A2000 12GB, NVIDIA RTX A4500 20GB, NVIDIA RTX A6000 48GB',
       netz=d3('2× 10GBASE-T RJ-45 eingebaut (Broadcom BCM57416)<br>' + XCC2['de'], '2× 10GBASE-T RJ-45 built in (Broadcom BCM57416)<br>' + XCC2['en'],
               '2× 10GBASE-T RJ-45 ενσωματωμένες (Broadcom BCM57416)<br>' + XCC2['el']),
       nt=L.nt('750 W, 1.100 W, 1.800 W und 2.600 W, Platinum oder Titanium', '750 W, 1,100 W, 1,800 W and 2,600 W, Platinum or Titanium',
               '750 W, 1.100 W, 1.800 W και 2.600 W, Platinum ή Titanium'),
       tiefe=d3('73,4 cm', '73.4 cm', '73,4 cm'),
       zeichnung=[('v', 1, 32, '2.5', d3('SAS/SATA, davon bis 24 auch NVMe', 'SAS/SATA, up to 24 of them also NVMe', 'SAS/SATA, έως 24 από αυτούς και NVMe')),
                  ('v', 2, 16, '3.5', SSN)],
       seo=dict(lw=d3('32× 2,5"', '32× 2.5"', '32× 2,5"')), refurb=True),
 spec3(sku='52203', vorlage='52201', modell='ST250 V3', bauform='Tower', art='Tower', gen='V3', sockel=1, proz=KLEIN, kerne=8,
       baenke=4, typ=U4400, max=d3('128 GB'), lw_k=d3('16x 2,5"', '16x 2.5"', '16x 2,5"'), ctrl=KLEIN_CTRL, boot=BOOT_SLOT,
       erw=d3('4 Steckplätze (1× PCIe 5.0 x16, 3× PCIe 4.0)', '4 slots (1× PCIe 5.0 x16, 3× PCIe 4.0)', '4 θέσεις (1× PCIe 5.0 x16, 3× PCIe 4.0)'),
       gpu=GPU_KLEIN, netz=NETZ_KLEIN,
       nt=d3('300 W Gold oder 500 W Platinum fest eingebaut, oder 2× 800 W Platinum, im Betrieb wechselbar und redundant',
             '300 W Gold or 500 W Platinum fixed, or 2× 800 W Platinum, hot-plug and redundant',
             '300 W Gold ή 500 W Platinum σταθερό, ή 2× 800 W Platinum, αντικατάσταση εν λειτουργία και εφεδρικά'),
       tiefe=d3('57,8 cm', '57.8 cm', '57,8 cm'),
       zeichnung=[('v', 1, 16, '2.5', SS), ('v', 2, 8, '3.5', SS)],
       dauer=KLEIN_DAUER, einsatz=EIN_KLEIN, seo=dict(lw=d3('16× 2,5"', '16× 2.5"', '16× 2,5"')),
       verboten=['Scalable', 'RDIMM', 'OCP']),
 spec3(sku='52204', vorlage='52201', modell='ST50 V3', bauform='Tower', art='Tower', gen='V3', sockel=1, proz=KLEIN, kerne=8,
       baenke=4, typ=U4400, max=d3('128 GB'), lw_k=d3('3x 3,5"', '3x 3.5"', '3x 3,5"'),
       ctrl=d3('Onboard-SATA mit Intel VROC (RAID 0, 1, 5), 12-Gbit/s-SAS/SATA-RAID und -HBA', 'Onboard SATA with Intel VROC (RAID 0, 1, 5), 12 Gbps SAS/SATA RAID and HBA',
               'Ενσωματωμένο SATA με Intel VROC (RAID 0, 1, 5), RAID και HBA SAS/SATA 12 Gbit/s'),
       boot=BOOT_SLOT,
       erw=d3('3 Steckplätze (1× PCIe 5.0 x16, 2× PCIe 4.0 x4)', '3 slots (1× PCIe 5.0 x16, 2× PCIe 4.0 x4)', '3 θέσεις (1× PCIe 5.0 x16, 2× PCIe 4.0 x4)'),
       gpu=None, netz=NETZ_KLEIN,
       nt=FEST_NT('300 W Gold oder 500 W Platinum', '300 W Gold or 500 W Platinum', '300 W Gold ή 500 W Platinum'),
       tiefe=d3('31,5 cm', '31.5 cm', '31,5 cm'),
       zeichnung=[('v', 1, 3, '3.5', d3('SATA, dazu 1× 2,5" SSD', 'SATA, plus 1× 2.5" SSD', 'SATA, και 1× 2,5" SSD'))],
       geh=d3('Platz ist für bis zu drei 3,5-Zoll-Laufwerke und eine 2,5-Zoll-SSD.',
              'There is room for up to three 3.5-inch drives and one 2.5-inch SSD.',
              'Υπάρχει χώρος για έως τρεις δίσκους 3,5 ιντσών και έναν SSD 2,5 ιντσών.'),
       dauer=FEST_DAUER, einsatz=EIN_BUERO, seo=dict(lw=d3('3× 3,5"', '3× 3.5"', '3× 3,5"')),
       verboten=['Scalable', 'RDIMM', 'OCP', 'Grafikbeschleuniger', 'Accelerators', 'Επιταχυντές']),
 spec3(sku='52205', vorlage='52201', modell='ST45 V3', bauform='Tower', art='Tower', gen='V3', sockel=1,
       proz=d3('AMD EPYC 4005, bis 16 Kerne', 'AMD EPYC 4005, up to 16 cores', 'AMD EPYC 4005, έως 16 πυρήνες'), kerne=16,
       baenke=2, typ=d3('DDR5 UDIMM, 5600 MT/s, ECC', 'DDR5 UDIMM, 5600 MT/s, ECC', 'DDR5 UDIMM, 5600 MT/s, ECC'),
       max=d3('64 GB'), lw_k=d3('3x 3,5"', '3x 3.5"', '3x 3,5"'),
       ctrl=d3('Onboard-SATA mit Software-RAID (AMD), wahlweise RAID-Adapter 5350-8i oder HBA 4350-8i',
               'Onboard SATA with software RAID (AMD), optional RAID 5350-8i adapter or 4350-8i HBA',
               'Ενσωματωμένο SATA με RAID λογισμικού (AMD), προαιρετικά προσαρμογέας RAID 5350-8i ή HBA 4350-8i'),
       boot=d3('2 M.2 NVMe SSD auf der Hauptplatine', '2 M.2 NVMe SSDs on the system board', '2 M.2 NVMe SSD στη μητρική πλακέτα'),
       erw=d3('2 Steckplätze PCIe 3.0 (x16 und x1)', '2 PCIe 3.0 slots (x16 and x1)', '2 θέσεις PCIe 3.0 (x16 και x1)'),
       gpu=None,
       netz=d3('1× 1GbE RJ-45 eingebaut (Realtek)<br>keine Fernverwaltung (kein XClarity Controller)',
               '1× 1GbE RJ-45 built in (Realtek)<br>no remote management (no XClarity Controller)',
               '1× 1GbE RJ-45 ενσωματωμένη (Realtek)<br>χωρίς απομακρυσμένη διαχείριση (χωρίς XClarity Controller)'),
       nt=FEST_NT('300 W Gold oder 500 W Platinum', '300 W Gold or 500 W Platinum', '300 W Gold ή 500 W Platinum'),
       tiefe=d3('31,6 cm', '31.6 cm', '31,6 cm'),
       zeichnung=[('v', 1, 3, '3.5', d3('SATA, dazu 1× 2,5" SSD', 'SATA, plus 1× 2.5" SSD', 'SATA, και 1× 2,5" SSD'))],
       geh=d3('Platz ist für bis zu drei 3,5-Zoll-Laufwerke und eine 2,5-Zoll-SSD.',
              'There is room for up to three 3.5-inch drives and one 2.5-inch SSD.',
              'Υπάρχει χώρος για έως τρεις δίσκους 3,5 ιντσών και έναν SSD 2,5 ιντσών.'),
       dauer=ST45_DAUER, einsatz=EIN_BUERO, seo=dict(lw=d3('3× 3,5"', '3× 3.5"', '3× 3,5"')),
       verboten=['Scalable', 'RDIMM', 'OCP', 'Intel', 'Xeon', 'Grafikbeschleuniger', 'Accelerators', 'Επιταχυντές']),
]
