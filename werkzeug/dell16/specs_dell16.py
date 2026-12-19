# -*- coding: utf-8 -*-
"""Datensaetze der 13 Dell-PowerEdge-16G-Modelle (19.12.2026).
   Quelle: Dell-Spezifikationsblaetter, siehe claude/dell-16g-modelldaten.md.
   Aufbau wie hw/gen11/specs_g11.py (HPE Gen11), Marke und Wortlaut Dell."""
import re, json
S3 = ('de', 'en', 'el')
def d3(de, en=None, el=None):
    return {'de': de, 'en': en if en is not None else de, 'el': el if el is not None else de}

P_SP = d3('Intel Xeon Scalable 4. und 5. Gen', 'Intel Xeon Scalable 4th and 5th Gen', 'Intel Xeon Scalable 4ης και 5ης γενιάς')
P_SP4 = d3('Intel Xeon Scalable 4. Gen', 'Intel Xeon Scalable 4th Gen', 'Intel Xeon Scalable 4ης γενιάς')
P_AMD = d3('AMD EPYC 9004')
P_KL = d3('Intel Xeon E-2400, Intel Xeon 6300, Intel Pentium')
KERN = d3('bis %d Kerne je Prozessor', 'up to %d cores per processor', 'έως %d πυρήνες ανά επεξεργαστή')
KERN_K = d3('bis %d je CPU', 'up to %d per CPU', 'έως %d ανά CPU')
ECC = d3('%s, bis %s MT/s, ECC', '%s, up to %s MT/s, ECC', '%s, έως %s MT/s, ECC')
HOT = d3('im Betrieb wechselbar, redundant', 'hot-plug, redundant', 'αντικατάσταση εν λειτουργία, εφεδρικά')
LAB = {'de': ['Erweiterung', 'Grafikbeschleuniger', 'Netzwerk', 'Netzteile', 'Einbautiefe'],
       'en': ['Expansion', 'Accelerators', 'Networking', 'Power supplies', 'Chassis depth'],
       'el': ['Επέκταση', 'Επιταχυντές', 'Δίκτυο', 'Τροφοδοτικά', 'Βάθος πλαισίου']}
LAB2 = {'de': ['Prozessorsockel', 'Prozessoren', 'Speicherbänke', 'Speichertyp', 'Speicher maximal', 'RAID und HBA', 'Bootmodul'],
        'en': ['Processor sockets', 'Processors', 'Memory slots', 'Memory type', 'Maximum memory', 'RAID and HBA', 'Boot module'],
        'el': ['Υποδοχές επεξεργαστή', 'Επεξεργαστές', 'Υποδοχές μνήμης', 'Τύπος μνήμης', 'Μέγιστη μνήμη', 'RAID και HBA', 'Μονάδα εκκίνησης']}
GEN = d3('Generation', 'Generation', 'Γενιά')
TITEL = {'v': d3('VORDERSEITE · VARIANTE %d', 'FRONT · VARIANT %d', 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΠΑΡΑΛΛΑΓΗ %d'),
         'z': d3('VORDERSEITE · ZUSÄTZLICH %d', 'FRONT · ADDITIONAL %d', 'ΕΜΠΡΟΣ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ %d'),
         'm': d3('MITTE · ZUSÄTZLICH %d', 'MID-CHASSIS · ADDITIONAL %d', 'ΜΕΣΟ · ΕΠΙΠΛΕΟΝ %d'),
         'r': d3('RÜCKSEITE · ZUSÄTZLICH %d', 'REAR · ADDITIONAL %d', 'ΠΙΣΩ ΠΛΕΥΡΑ · ΕΠΙΠΛΕΟΝ %d')}
NUR = d3('nur mit Vorderseite %s', 'only with front %s', 'μόνο με εμπρός παραλλαγή %s')

def zoll(n, g, s): return '%d× %s"' % (n, g.replace('.', ',') if s != 'en' else g)
def zeichnung(reihen):
    return {s: [(TITEL[a][s] % nr, n, g, zoll(n, g, s) + '  ·  ' + sch + ('  ·  ' + NUR[s] % nur if nur else ''), None)
                for a, nr, n, g, sch, nur in reihen] for s in S3}

def tausend(w, s):  # 1100 -> 1.100 / 1,100
    return w if w < 1000 else ('{:,}'.format(w).replace(',', ',' if s == 'en' else '.'))
def nt(liste, s, zusatz=None):
    t = []
    for e in liste:
        w, rest = e
        t.append('%s W %s' % (tausend(w, s), rest))
    return ', '.join(t) + '<br>' + (zusatz or HOT)[s]
DC = '−48–60 V DC'; T277 = 'Titanium (277 V)'

def ctrl(intern, extern, sw, s):
    ex = {'de': 'extern', 'en': 'external', 'el': 'εξωτερικό'}[s]
    swt = {'de': 'Software', 'en': 'software', 'el': 'λογισμικού'}[s]
    t = [x + ' (HBA)' if x.startswith('HBA') else x for x in intern]
    t += [x + (' (%s, HBA)' % ex if x.startswith('HBA') else ' (%s)' % ex) for x in extern]
    if sw: t.append('S160 (%s)' % swt)
    return ', '.join(t)

KARTEN = {'de': ('Karte', 'Karten', 'bis %d %s mit %d W', 'alternativ', 'nicht unterstützt'),
          'en': ('card', 'cards', 'up to %d %s with %d W', 'alternatively', 'not supported'),
          'el': ('κάρτα', 'κάρτες', 'έως %d %s με %d W', 'εναλλακτικά', 'δεν υποστηρίζεται')}
def gpu(teile, s):
    if teile is None: return None
    if not teile: return KARTEN[s][4]
    k = KARTEN[s]; out = []
    for n, w in teile:
        if n == 1 and len(teile) == 1:
            out.append({'de': '1 Karte mit %d W', 'en': '1 card with %d W', 'el': '1 κάρτα με %d W'}[s] % w)
        else:
            out.append(k[2] % (n, k[0] if n == 1 else k[1], w))
    t = out[0]
    for x in out[1:]:
        x = re.sub(r'^(bis|up to|έως) ', '', x)
        t += ', %s %s' % (k[3], x)
    return t

NETZ = {True: d3('2x 1GbE<br>Träger LOM oder OCP 3.0<br>eigener Anschluss für iDRAC',
                 '2x 1GbE<br>carrier LOM or OCP 3.0<br>dedicated port for iDRAC',
                 '2x 1GbE<br>υποδοχή LOM ή OCP 3.0<br>ξεχωριστή θύρα για iDRAC'),
        False: d3('2x 1GbE<br>Träger LOM<br>eigener Anschluss für iDRAC', '2x 1GbE<br>carrier LOM<br>dedicated port for iDRAC',
                  '2x 1GbE<br>υποδοχή LOM<br>ξεχωριστή θύρα για iDRAC')}
def tiefe(a, b=None):
    if b is None: return d3(a + ' cm', a.replace(',', '.') + ' cm', a + ' cm')
    return d3('%s cm; %s cm mit Blende' % (a, b), '%s cm; %s cm with bezel' % (a.replace(',', '.'), b.replace(',', '.')),
              '%s cm; %s cm με πρόσοψη' % (a, b))
def erw(n, gens, extra=None):
    g = ' und '.join(gens); ge = ' and '.join(gens); gl = ' και '.join(gens)
    ne = n.replace('bis ', 'up to '); nl = n.replace('bis ', 'έως ')
    o = d3('%s Steckplätze %s' % (n, g), '%s slots %s' % (ne, ge), '%s υποδοχές %s' % (nl, gl))
    if extra:
        for s in S3: o[s] += extra[s]
    return o

EIN = {1: d3('einen Prozessor', 'one processor', 'έναν επεξεργαστή'), 2: d3('zwei Prozessoren', 'two processors', 'δύο επεξεργαστές'),
       4: d3('vier Prozessoren', 'four processors', 'τέσσερις επεξεργαστές')}
UEB = {'de': 'Der Dell PowerEdge %s ist ein Server im Format %s aus der Generation 16G. Er nimmt %s auf und bietet %d Speicherbänke für bis zu %s.',
       'en': 'The Dell PowerEdge %s is a %s server from the 16G generation. It takes %s and offers %d memory slots for up to %s.',
       'el': 'Ο Dell PowerEdge %s είναι διακομιστής σε μορφή %s της γενιάς 16G. Δέχεται %s και διαθέτει %d υποδοχές μνήμης για έως %s.'}
SATZ = r'((?:Der|The|Ο) Dell PowerEdge \S+ .*?\.\s(?=[A-ZÄÖÜΑ-ΩΆ-Ώ]).*?\.)(?=\s|<)'

SEO_ART = {'1U': ('1U Rack-Server', '1U Rack Server', 'Διακομιστής rack 1U'),
           '2U': ('2U Rack-Server', '2U Rack Server', 'Διακομιστής rack 2U'),
           '4U': ('4U Rack-Server', '4U Rack Server', 'Διακομιστής rack 4U'),
           'Tower': ('Tower-Server', 'Tower Server', 'Διακομιστής tower')}

def spec(sku, vorlage, modell, bauform, art, sockel, proz, kerne, baenke, typ, mts, mx, mx_k, ueb_max,
         lw_k, c_int, c_ext, c_sw, boot, erweiterung, karten, ocp, netzteile, tf, zeich, verboten, seo,
         nt_zusatz=None, ersetzen=None):
    v = json.load(open('/home/claude/hw/gen11/vorlage_%s.json' % vorlage))
    z = {}
    for s in S3:
        g4 = [(LAB[s][0], erweiterung[s])]
        gt = gpu(karten, s)
        if gt is not None: g4.append((LAB[s][1], gt))
        g4.append((LAB[s][2], NETZ[ocp][s]))
        z[s] = [[(GEN[s], '16G')],
                list(zip(LAB2[s][:5], [str(sockel), proz[s] + ', ' + KERN[s] % kerne, str(baenke), ECC[s] % (typ, mts), mx[s]])),
                [(LAB2[s][5], ctrl(c_int, c_ext, c_sw, s)), (LAB2[s][6], boot)],
                g4,
                [(LAB[s][3], nt(netzteile, s, nt_zusatz)), (LAB[s][4], tf[s])]]
    ueb_alt = {s: re.search(SATZ, v['descriptionTranslated'][s]).group(1) for s in S3}
    return {'sku': sku, 'vorlage': vorlage, 'modellname': modell,
            'augenbraue': {s: 'Dell PowerEdge · ' + bauform for s in S3},
            'kacheln': {'de': [('Sockel', str(sockel)), ('Kerne', KERN_K['de'] % kerne), ('Speicher', 'bis ' + mx_k['de']),
                               ('Laufwerke', 'bis ' + lw_k['de']), ('Bauform', bauform), ('Garantie', 'bis 5 Jahre')],
                        'en': [('Sockets', str(sockel)), ('Cores', KERN_K['en'] % kerne), ('Memory', 'up to ' + mx_k['en']),
                               ('Drives', 'up to ' + lw_k['en']), ('Form factor', bauform), ('Warranty', 'up to 5 years')],
                        'el': [('Υποδοχές', str(sockel)), ('Πυρήνες', KERN_K['el'] % kerne), ('Μνήμη', 'έως ' + mx_k['el']),
                               ('Δίσκοι', 'έως ' + lw_k['el']), ('Μορφή', bauform), ('Εγγύηση', 'έως 5 έτη')]},
            'zeilen': z, 'zeichnung': zeichnung(zeich), 'ueberblick_alt': ueb_alt,
            'ueberblick': {s: UEB[s] % (modell, bauform, EIN[sockel][s], baenke, ueb_max[s]) for s in S3},
            'verboten': verboten + ['DDR4', 'PCIe 3.0', 'LRDIMM', 'BOSS-S', '15G', '14G'],
            'art': SEO_ART[art], 'seo': seo, 'ersetzen': ersetzen or {}}

TB = lambda x: d3(x + ' TB', x.replace(',', '.') + ' TB', x + ' TB')
TBR = lambda x: d3(x + ' TB (RDIMM)', x.replace(',', '.') + ' TB (RDIMM)', x + ' TB (RDIMM)')
LW = lambda n, g: d3('%dx %s"' % (n, g.replace('.', ',')), '%dx %s"' % (n, g), '%dx %s"' % (n, g.replace('.', ',')))
LWS = lambda n, g: d3('%d× %s"' % (n, g.replace('.', ',')), '%d× %s"' % (n, g), '%d× %s"' % (n, g.replace('.', ',')))
def seo(sockel, mx, lw): return dict(sockel=sockel, max=mx, lw=lw)

I_2S = ['HBA355i', 'HBA465i', 'PERC H355', 'PERC H755', 'PERC H755N', 'PERC H965i']
I_AMD = ['HBA355i', 'PERC H355', 'PERC H755', 'PERC H755N', 'PERC H965i']
I_KL = ['PERC H355', 'PERC H755', 'HBA355i']
BOOT = 'BOSS-N1, 2x NVMe M.2 SSD'; BOOT_KL = 'BOSS-N1, 2x M.2 SSD'
NT_XS = [(600, 'Platinum'), (700, 'Titanium'), (800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'),
         (1400, 'Titanium'), (1400, T277), (1800, 'Titanium')]
G45 = ['PCIe 5.0', 'PCIe 4.0']
SSN, SS, NV = 'SAS/SATA/NVMe', 'SAS/SATA', 'NVMe'
T160_SATZ = {
 'de': ('Als Unternehmenshardware ist er für den Dauerbetrieb gebaut: redundante Netzteile, im Betrieb wechselbare Laufwerke und eine eigene Fernverwaltung gehören zur Grundausstattung dieser Klasse.',
        'Als Unternehmenshardware bringt er eine eigene Fernverwaltung (iDRAC) mit. Netzteil und Laufwerke sind bei diesem kompakten Modell fest verkabelt – nicht redundant und nicht im Betrieb wechselbar.'),
 'en': ('Built as enterprise hardware, it is designed for continuous operation: redundant power supplies, hot-swappable drives and dedicated remote management are standard in this class.',
        'As enterprise hardware it comes with dedicated remote management (iDRAC). In this compact model the power supply and drives are cabled – not redundant and not hot-swappable.'),
 'el': ('Ως επαγγελματικός εξοπλισμός, είναι κατασκευασμένος για συνεχή λειτουργία: εφεδρικά τροφοδοτικά, δίσκοι αντικαταστάσιμοι εν λειτουργία και ξεχωριστή απομακρυσμένη διαχείριση αποτελούν βασικό εξοπλισμό αυτής της κλάσης.',
        'Ως επαγγελματικός εξοπλισμός διαθέτει ξεχωριστή απομακρυσμένη διαχείριση (iDRAC). Σε αυτό το συμπαγές μοντέλο το τροφοδοτικό και οι δίσκοι είναι καλωδιωμένοι – χωρίς εφεδρεία και χωρίς αντικατάσταση εν λειτουργία.')}

MODELLE = [
 spec('50137', '50133', 'R360', '1U Rack', '1U', 1, P_KL, 8, 4, 'DDR5 UDIMM', '4400', d3('128 GB'), d3('128 GB'), d3('128 GB'),
      LW(8, '2.5'), I_KL, ['HBA355e'], True, BOOT_KL,
      d3('2 Steckplätze PCIe 4.0, dazu ein Steckplatz für den Controller', '2 slots PCIe 4.0, plus one slot for the controller',
         '2 υποδοχές PCIe 4.0, και μία για τον ελεγκτή'), [(1, 60)], False,
      [(600, 'Platinum'), (700, 'Titanium')], tiefe('58,5', '59,9'),
      [('v', 1, 8, '2.5', SS, None), ('v', 2, 4, '3.5', SS, None)], ['R260', '450 W'],
      seo(1, d3('128 GB'), LWS(8, '2.5'))),
 spec('50138', '50130', 'R660xs', '1U Rack', '1U', 2, P_SP, 32, 16, 'DDR5 RDIMM', '5200', TBR('1,5'), TBR('1,5'), TB('1,5'),
      LW(12, '2.5'), I_2S, ['HBA355e'], True, BOOT, erw('bis 3', G45), None, True, NT_XS, tiefe('71,3', '74,9'),
      [('v', 1, 10, '2.5', SSN, None), ('v', 2, 8, '2.5', SSN, None), ('v', 3, 4, '3.5', SS, None), ('r', 1, 2, '2.5', SSN, None)],
      ['R660 ', 'R660<', '3DS'], seo(2, TB('1,5'), LWS(12, '2.5'))),
 spec('50139', '50132', 'R6615', '1U Rack', '1U', 1, P_AMD, 128, 12, 'DDR5 RDIMM', '4800', TBR('3'), TBR('3'), TB('3'),
      LW(12, '2.5'), I_AMD, ['HBA355e'], True, BOOT, erw('3', G45), [(2, 75)], True,
      [(700, 'Titanium'), (800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, T277), (1800, 'Titanium')],
      tiefe('80,9', '82,3'),
      [('v', 1, 10, '2.5', SSN, None), ('v', 2, 8, '2.5', NV, None), ('v', 3, 4, '3.5', SS, None), ('r', 1, 2, '2.5', SS, None)],
      ['R6515', 'EPYC 7', '3DS'], seo(1, TB('3'), LWS(12, '2.5'))),
 spec('50140', '50132', 'R6625', '1U Rack', '1U', 2, P_AMD, 128, 24, 'DDR5 RDIMM', '4800', TBR('6'), TBR('6'), TB('6'),
      LW(12, '2.5'), I_AMD, ['HBA355e'], True, BOOT, erw('3', G45), [(3, 75)], True,
      [(800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, T277), (1800, 'Titanium')],
      tiefe('80,9', '82,3'),
      [('v', 1, 10, '2.5', SSN, None), ('v', 2, 8, '2.5', NV, None), ('v', 3, 4, '3.5', SS, None), ('r', 1, 2, '2.5', SS, None)],
      ['R6515', 'EPYC 7', '3DS'], seo(2, TB('6'), LWS(12, '2.5'))),
 spec('50141', '50131', 'R760xa', '2U Rack', '2U', 2, P_SP, 64, 32, 'DDR5 RDIMM', '5600', TBR('8'), TBR('8'), TB('8'),
      LW(8, '2.5'), I_2S, ['HBA355e', 'HBA465e', 'PERC H965e'], True, BOOT,
      d3('bis 12 Steckplätze (x16)', 'up to 12 slots (x16)', 'έως 12 υποδοχές (x16)'), [(4, 400), (12, 75)], True,
      [(2400, 'Platinum'), (2800, 'Titanium'), (3200, T277)], d3('93,3 bis 94,7 cm', '93.3 to 94.7 cm', '93,3 έως 94,7 cm'),
      [('v', 1, 8, '2.5', SSN, None), ('v', 2, 6, '2.5', NV, None)], ['R750xa', 'A100', 'Ampere'], seo(2, TB('8'), LWS(8, '2.5'))),
 spec('50142', '50129', 'R760xd2', '2U Rack', '2U', 2, P_SP, 32, 16, 'DDR5 RDIMM', '4800', TBR('1,5'), TBR('1,5'), TB('1,5'),
      LW(28, '3.5'), ['HBA355i', 'HBA465i', 'PERC H355', 'PERC H755', 'PERC H965i'], ['HBA355e', 'HBA465e', 'PERC H965e'], False, BOOT,
      erw('5', ['PCIe 4.0'], d3(', einer davon für den Controller', ', one of them for the controller', ', η μία για τον ελεγκτή')),
      [(2, 75), (1, 180)], True,
      [(700, 'Titanium'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, 'Titanium'), (1400, T277), (1800, 'Titanium')],
      tiefe('90,8'),
      [('v', 1, 12, '3.5', SS, None), ('m', 1, 12, '3.5', SS, None), ('r', 1, 4, '3.5', SS, None), ('r', 2, 2, '2.5', NV, None)],
      ['R760 ', 'R760<', '3DS', 'H755N'], seo(2, TB('1,5'), LWS(28, '3.5'))),
 spec('50143', '50129', 'R760xs', '2U Rack', '2U', 2, P_SP, 32, 16, 'DDR5 RDIMM', '5200', TBR('1,5'), TBR('1,5'), TB('1,5'),
      LW(24, '2.5'), I_2S, ['HBA355e'], True, BOOT, erw('bis 6', G45), [(2, 75)], True, NT_XS, tiefe('70,8', '72,2'),
      [('v', 1, 24, '2.5', '16× SAS/SATA + 8× NVMe', None), ('v', 2, 16, '2.5', SS, None), ('v', 3, 8, '2.5', SSN, None),
       ('v', 4, 12, '3.5', SS, None), ('v', 5, 8, '3.5', SS, None), ('r', 1, 2, '2.5', SSN, '4')],
      ['R760 ', 'R760<', '3DS'], seo(2, TB('1,5'), LWS(24, '2.5'))),
 spec('50144', '50127', 'R7615', '2U Rack', '2U', 1, P_AMD, 128, 12, 'DDR5 RDIMM', '4800', TBR('3'), TBR('3'), TB('3'),
      LW(28, '2.5'), I_AMD, ['HBA355e'], True, BOOT, erw('bis 8', G45), [(3, 300), (6, 75)], True,
      [(700, 'Titanium'), (800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, T277), (1800, 'Titanium'), (2400, 'Platinum')],
      tiefe('75,8', '77,2'),
      [('v', 1, 24, '2.5', SSN, None), ('v', 2, 16, '2.5', SSN, None), ('v', 3, 8, '2.5', SSN, None), ('v', 4, 12, '3.5', SS, None),
       ('v', 5, 8, '3.5', SS, None), ('r', 1, 4, '2.5', SSN, None), ('r', 2, 2, '2.5', SSN, None)],
      ['R7515', 'EPYC 7'], seo(1, TB('3'), LWS(28, '2.5'))),
 spec('50145', '50128', 'R7625', '2U Rack', '2U', 2, P_AMD, 128, 24, 'DDR5 RDIMM', '4800', TBR('6'), TBR('6'), TB('6'),
      LW(28, '2.5'), I_AMD, ['HBA355e'], True, BOOT, erw('bis 8', G45), [(2, 300), (6, 75)], True,
      [(800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, T277), (1800, 'Titanium'), (2400, 'Platinum'),
       (2800, 'Titanium'), (3200, T277)],
      tiefe('75,8', '77,2'),
      [('v', 1, 24, '2.5', SSN, None), ('v', 2, 16, '2.5', SSN, None), ('v', 3, 8, '2.5', SSN, None), ('v', 4, 12, '3.5', SS, None),
       ('v', 5, 8, '3.5', SS, None), ('r', 1, 4, '2.5', SSN, None), ('r', 2, 2, '2.5', SSN, None)],
      ['R7525', 'EPYC 7'], seo(2, TB('6'), LWS(28, '2.5'))),
 spec('50146', '50136', 'R860', '2U Rack', '2U', 4, P_SP4, 60, 64, 'DDR5 RDIMM', '4800', TBR('16'), TBR('16'), TB('16'),
      LW(26, '2.5'), ['HBA355i', 'HBA465i', 'PERC H355', 'PERC H755', 'PERC H965i'], ['HBA355e', 'HBA465e', 'PERC H965e'], True, BOOT,
      erw('bis 8', G45), [], True,
      [(1100, 'Titanium'), (1400, 'Platinum'), (1800, 'Titanium'), (2400, 'Platinum'), (2800, 'Titanium')], tiefe('86,9', '88,3'),
      [('v', 1, 24, '2.5', SSN, None), ('v', 2, 16, '2.5', SSN, None), ('v', 3, 8, '2.5', SS, None), ('r', 1, 2, '2.5', SS, None)],
      ['R840', 'Xeon Scalable 1', 'Xeon Scalable 2', '1st', '2nd'], seo(4, TB('16'), LWS(26, '2.5'))),
 spec('50147', '50135', 'R960', '4U Rack', '4U', 4, P_SP4, 60, 64, 'DDR5 RDIMM', '4800', TBR('16'), TBR('16'), TB('16'),
      LW(32, '2.5'), ['HBA355i', 'HBA465i', 'PERC H355', 'PERC H755', 'PERC H965i'], ['HBA355e', 'HBA465e'], True, BOOT,
      erw('bis 12', ['PCIe 5.0']), [(4, 400)], True,
      [(1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1800, 'Titanium'), (2400, 'Platinum'), (2800, 'Titanium')], tiefe('86,9', '88,3'),
      [('v', 1, 32, '2.5', SS, None), ('v', 2, 24, '2.5', NV, None), ('v', 3, 16, '2.5', SS, None), ('v', 4, 8, '2.5', SS, None)],
      ['R940', '3U', 'Xeon Scalable 1', 'Xeon Scalable 2', '1st', '2nd'], seo(4, TB('16'), LWS(32, '2.5'))),
 spec('50216', '50212', 'T160', 'Tower', 'Tower', 1, P_KL, 8, 4, 'DDR5 UDIMM', '4400', d3('128 GB'), d3('128 GB'), d3('128 GB'),
      d3('5 Laufwerke', '5 drives', '5 δίσκοι'), I_KL, ['HBA355e'], True, BOOT_KL,
      d3('2 Steckplätze: 1x x16, 1x x8 (x4 angebunden)', '2 slots: 1x x16, 1x x8 (x4 lanes)', '2 υποδοχές: 1x x16, 1x x8 (σύνδεση x4)'),
      [], False, [(300, 'Bronze'), (500, 'Platinum')], d3('40,9 cm mit Blende', '40.9 cm with bezel', '40,9 cm με πρόσοψη'),
      [('v', 1, 3, '3.5', SS, None), ('z', 1, 2, '2.5', SS, None)], ['T150', 'E-2300', 'H345', 'S150'],
      seo(1, d3('128 GB'), d3('5 Laufwerke', '5 drives', '5 δίσκους')),
      nt_zusatz=d3('fest verkabelt, nicht redundant', 'cabled, non-redundant', 'καλωδιωμένο, χωρίς εφεδρεία'),
      ersetzen={s: [T160_SATZ[s]] for s in S3}),
 spec('50217', '50214', 'T560', 'Tower', 'Tower', 2, P_SP, 32, 16, 'DDR5 RDIMM', '5200', TBR('1,5'), TBR('1,5'), TB('1,5'),
      LW(24, '2.5'), I_2S, ['HBA355e'], True, BOOT, erw('6', G45), [(2, 300), (6, 75)], True,
      [(600, 'Platinum'), (700, 'Titanium'), (800, 'Platinum'), (1100, 'Titanium'), (1100, DC), (1400, 'Platinum'), (1400, 'Titanium'),
       (1400, T277), (1800, 'Titanium'), (2400, 'Platinum'), (2800, 'Titanium')], tiefe('66,1', '67,8'),
      [('v', 1, 24, '2.5', SS, None), ('v', 2, 16, '2.5', SS, None), ('v', 3, 8, '2.5', SS, None), ('v', 4, 12, '3.5', SS, None),
       ('v', 5, 8, '3.5', SS, None), ('z', 1, 8, '2.5', NV, '5')], ['T550'], seo(2, TB('1,5'), LWS(24, '2.5'))),
]
