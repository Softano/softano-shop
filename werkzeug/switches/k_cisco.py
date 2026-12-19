# -*- coding: utf-8 -*-
# Cisco -- Quellen (19.12.2026): Datenblaetter 2960-X (c78-728232), 3850 (c78-720918), 3560-CX (c78-733229),
# Catalyst 1300 und 1200 (nb-06-cat1300/1200); Support-Ende: cisco.com/go/cat2960x_docs (31.10.2027),
# cisco.com/go/3850 (12S und 24XS 30.04.2027; 24T/48T/48P/12X48U schon 31.10.2025 -> nicht aufgenommen),
# 3560-CX EoL-Hinweis (LDoS und Sicherheitsupdates 30.04.2029).
from sw_hilfe import artikel, z, mass, RACK1, OHNE_LUEFTER
DS_2960X = 'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-2960-x-series-switches/data_sheet_c78-728232.html'
DS_3850 = 'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/data_sheet_c78-720918.html'
DS_3560CX = 'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3560-cx-series-switches/datasheet-c78-733229.html'
DS_1300 = 'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-1300-series-switches/nb-06-cat1300-ser-data-sheet-cte-en.html'
DS_1200 = 'https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-1200-series-switches/nb-06-cat1200-ser-data-sheet-cte-en.html'

K = {}
AKTUELL = ('aktuelle Reihe', 'current line', 'τρέχουσα σειρά')

# ---------------------------------------------------------------- Catalyst 2960-X (gemeinsam)
X_UPD = ('bis 10/2027', 'until 10/2027', 'έως 10/2027')
X_STACK = ('FlexStack-Plus, bis 8 Switches (Modul als Zubehör)', 'FlexStack-Plus, up to 8 switches (module optional)',
           'FlexStack-Plus, έως 8 switches (module ως εξάρτημα)')
X_PSU = ('fest eingebaut; Redundanz über externes Cisco RPS 2300', 'fixed internal; redundancy via external Cisco RPS 2300',
         'ενσωματωμένο· εφεδρεία μέσω εξωτερικού Cisco RPS 2300')
X_LIC = ('LAN Base: Switching, VLANs, statisches Routing', 'LAN Base: switching, VLANs, static routing',
         'LAN Base: switching, VLAN, στατική δρομολόγηση')
X_MGMT = ('Kommandozeile, Weboberfläche, SNMP', 'CLI, web interface, SNMP', 'γραμμή εντολών, web interface, SNMP')
X_UPD_LANG = ('bis 31. Oktober 2027', 'until 31 October 2027', 'έως 31 Οκτωβρίου 2027')


def x_auswahl(poe):
    """poe: None oder (de, en, el) Satz zum PoE-Budget"""
    a = {'de': [], 'en': [], 'el': []}
    a['de'].append(('Stacking', 'Mit einem FlexStack-Plus-Modul verbinden Sie bis zu acht Switches der Reihe 2960-X zu einem Stapel, der wie ein Gerät verwaltet wird. Das Modul ist Zubehör; ob es dabei ist, steht im Angebot.'))
    a['en'].append(('Stacking', 'With a FlexStack-Plus module you can combine up to eight 2960-X switches into one stack that is managed as a single device. The module is an accessory; whether it is included is stated in the quotation.'))
    a['el'].append(('Stacking', 'Με ένα module FlexStack-Plus συνδέετε έως οκτώ switches της σειράς 2960-X σε μία στοίβα, που διαχειρίζεται κανείς σαν μία συσκευή. Το module είναι εξάρτημα· αν περιλαμβάνεται, αναγράφεται στην προσφορά.'))
    if poe:
        a['de'].append(('Strom und PoE', poe[0])); a['en'].append(('Power and PoE', poe[1])); a['el'].append(('Τροφοδοσία και PoE', poe[2]))
    else:
        a['de'].append(('Netzteil', 'Das Netzteil ist fest eingebaut. Wer Ausfallsicherheit braucht, ergänzt das externe Redundanznetzteil Cisco RPS 2300. Strom über das Netzwerkkabel (PoE) liefert dieses Modell nicht.'))
        a['en'].append(('Power supply', 'The power supply is built in. If you need resilience, add the external Cisco RPS 2300 redundant power system. This model does not deliver power over the network cable (PoE).'))
        a['el'].append(('Τροφοδοτικό', 'Το τροφοδοτικό είναι ενσωματωμένο. Για εφεδρεία προστίθεται το εξωτερικό εφεδρικό τροφοδοτικό Cisco RPS 2300. Ρεύμα μέσω του καλωδίου δικτύου (PoE) αυτό το μοντέλο δεν παρέχει.'))
    a['de'].append(('Lizenz', 'Die Lizenzstufe LAN Base deckt Switching, VLANs und statisches Routing ab. Dynamische Routingprotokolle gehören nicht dazu — dafür braucht es einen Layer-3-Switch oder einen Router.'))
    a['en'].append(('License', 'The LAN Base license level covers switching, VLANs and static routing. Dynamic routing protocols are not included — they need a Layer 3 switch or a router.'))
    a['el'].append(('Άδεια', 'Το επίπεδο άδειας LAN Base καλύπτει switching, VLAN και στατική δρομολόγηση. Δυναμικά πρωτόκολλα δρομολόγησης δεν περιλαμβάνονται — γι’ αυτά χρειάζεται switch Layer 3 ή router.'))
    a['de'].append(('Herstellerupdates', 'Cisco verkauft die 2960-X nicht mehr neu und unterstützt sie bis zum 31. Oktober 2027. Danach gibt es vom Hersteller keine Updates mehr — bitte rechnen Sie das bei Ihrer Planung ein.'))
    a['en'].append(('Vendor updates', 'Cisco no longer sells the 2960-X new and supports it until 31 October 2027. After that date there are no more updates from the manufacturer — please allow for this in your planning.'))
    a['el'].append(('Ενημερώσεις κατασκευαστή', 'Η Cisco δεν πουλά πλέον το 2960-X καινούριο και το υποστηρίζει έως τις 31 Οκτωβρίου 2027. Μετά από αυτή την ημερομηνία δεν υπάρχουν πια ενημερώσεις από τον κατασκευαστή — λάβετέ το υπόψη στον σχεδιασμό σας.'))
    return a


def x_artikel(nr, modell, auge, kacheln, ports, uplinks, rate, poe_zeile, size, weight, texte_u, texte_e, poe_satz):
    a = x_auswahl(poe_satz)
    texte = {s: {'ueberblick': texte_u[i], 'einsatz': texte_e[i], 'auswahl': a[s]} for i, s in enumerate(('de', 'en', 'el'))}
    s_rows = ([('poe', poe_zeile)] if poe_zeile else []) + [('psu', X_PSU), ('size', size), ('weight', weight), ('form', RACK1)]
    return artikel(nr, modell, 'Cisco Catalyst ' + modell, 'ref', 'cisco', DS_2960X, auge, kacheln,
        [('a', [('ports', ports), ('up', uplinks), ('stack', X_STACK)]),
         ('l', [('cap', ('216 Gbit/s', '216 Gbps', '216 Gbit/s')), ('rate', rate), ('mac', z('16.000', '16,000')),
                ('vlan', ('1.023 aktiv, IDs bis 4.096', '1,023 active, IDs up to 4,096', '1.023 ενεργά, ID έως 4.096')),
                ('jumbo', z('9.216 Byte', '9,216 bytes'))]),
         ('s', s_rows),
         ('w', [('os', 'Cisco IOS'), ('lic', X_LIC), ('mgmt', X_MGMT), ('upd', X_UPD_LANG)])],
        texte)


AUGE_X = ('Cisco · Zugangsswitch', 'Cisco · Access switch', 'Cisco · Switch πρόσβασης')

K['55106'] = x_artikel('55106', 'WS-C2960X-24PD-L', AUGE_X,
 [('k_ports', '24× 1 GbE PoE+'), ('k_up', '2× 10 GbE SFP+'), ('k_poe', '370 W'), ('k_form', RACK1), ('k_upd', X_UPD)],
 ('24 × 10/100/1000BASE-T, alle PoE+', '24 × 10/100/1000BASE-T, all PoE+', '24 × 10/100/1000BASE-T, όλες PoE+'),
 ('2 × 10 GbE SFP+', '2 × 10 GbE SFP+', '2 × 10 GbE SFP+'),
 z('95,2 Mpps', '95.2 Mpps'), '370 W',
 mass('44,5 × 4,45 × 36,8', '44.5 × 4.45 × 36.8'), z('5,7 kg', '5.7 kg'),
 ('Der Cisco Catalyst 2960-X-24PD-L ist ein bewährter Zugangsswitch mit 24 Gigabit-Ports, die Telefone, Access Points und Kameras über PoE+ mit Strom versorgen — zusammen mit bis zu 370 Watt. Zwei 10-GbE-Uplinks (SFP+) binden ihn schnell an den Kern des Netzes an. Mit dem optionalen FlexStack-Plus-Modul stapeln Sie bis zu acht Switches dieser Reihe und verwalten sie gemeinsam.',
  'The Cisco Catalyst 2960-X-24PD-L is a proven access switch with 24 Gigabit ports that power phones, access points and cameras over PoE+ — up to 370 watts in total. Two 10 GbE uplinks (SFP+) connect it quickly to the network core. With the optional FlexStack-Plus module you can stack up to eight switches of this line and manage them together.',
  'Το Cisco Catalyst 2960-X-24PD-L είναι ένα δοκιμασμένο switch πρόσβασης με 24 θύρες Gigabit που τροφοδοτούν τηλέφωνα, access points και κάμερες μέσω PoE+ — συνολικά έως 370 watt. Δύο uplinks 10 GbE (SFP+) το συνδέουν γρήγορα με τον κορμό του δικτύου. Με το προαιρετικό module FlexStack-Plus στοιβάζετε έως οκτώ switches της σειράς και τα διαχειρίζεστε μαζί.'),
 (['Büros mit IP-Telefonen und WLAN-Access-Points', 'Kamerasysteme mit PoE', '10-GbE-Anbindung an den Kern des Netzes', 'Stapel aus mehreren 2960-X'],
  ['Offices with IP phones and Wi-Fi access points', 'Camera systems with PoE', '10 GbE connection to the network core', 'Stacks of several 2960-X switches'],
  ['Γραφεία με IP τηλέφωνα και access points Wi-Fi', 'Συστήματα καμερών με PoE', 'Σύνδεση 10 GbE με τον κορμό του δικτύου', 'Στοίβες από πολλά switches 2960-X']),
 ('370 Watt reichen, um zwölf Geräte mit voller PoE+-Leistung von 30 Watt zu versorgen, oder alle 24 Ports mit 15,4 Watt nach PoE. Für Redundanz gibt es das externe Cisco RPS 2300.',
  '370 watts are enough to power twelve devices at the full PoE+ level of 30 watts, or all 24 ports at 15.4 watts PoE. For redundancy there is the external Cisco RPS 2300.',
  'Τα 370 watt αρκούν για δώδεκα συσκευές με πλήρη ισχύ PoE+ 30 watt ή για όλες τις 24 θύρες με 15,4 watt PoE. Για εφεδρεία υπάρχει το εξωτερικό Cisco RPS 2300.'))

K['55107'] = x_artikel('55107', 'WS-C2960X-48LPS-L', AUGE_X,
 [('k_ports', '48× 1 GbE PoE+'), ('k_up', '4× 1 GbE SFP'), ('k_poe', '370 W'), ('k_form', RACK1), ('k_upd', X_UPD)],
 ('48 × 10/100/1000BASE-T, alle PoE+', '48 × 10/100/1000BASE-T, all PoE+', '48 × 10/100/1000BASE-T, όλες PoE+'),
 ('4 × 1 GbE SFP', '4 × 1 GbE SFP', '4 × 1 GbE SFP'),
 z('107,1 Mpps', '107.1 Mpps'), '370 W',
 mass('44,5 × 4,45 × 36,8', '44.5 × 4.45 × 36.8'), z('5,8 kg', '5.8 kg'),
 ('Der Cisco Catalyst 2960-X-48LPS-L bringt 48 Gigabit-Ports mit PoE+ und vier SFP-Uplinks mit 1 Gbit/s auf eine Höheneinheit. Sein PoE-Budget von 370 Watt ist auf Telefone und Access Points ausgelegt, die meist deutlich weniger als 30 Watt brauchen. Mit dem optionalen FlexStack-Plus-Modul stapeln Sie bis zu acht Switches dieser Reihe und verwalten sie gemeinsam.',
  'The Cisco Catalyst 2960-X-48LPS-L puts 48 Gigabit ports with PoE+ and four 1 Gbps SFP uplinks into one rack unit. Its 370 W PoE budget is designed for phones and access points, which usually need far less than 30 watts. With the optional FlexStack-Plus module you can stack up to eight switches of this line and manage them together.',
  'Το Cisco Catalyst 2960-X-48LPS-L συγκεντρώνει 48 θύρες Gigabit με PoE+ και τέσσερα uplinks SFP 1 Gbit/s σε μία μονάδα rack. Το PoE budget των 370 watt είναι σχεδιασμένο για τηλέφωνα και access points, που συνήθως χρειάζονται πολύ λιγότερο από 30 watt. Με το προαιρετικό module FlexStack-Plus στοιβάζετε έως οκτώ switches της σειράς και τα διαχειρίζεστε μαζί.'),
 (['Großraumbüros mit vielen IP-Telefonen', 'Etagenverteiler mit 48 Anschlüssen', 'WLAN-Access-Points mit PoE', 'Stapel aus mehreren 2960-X'],
  ['Open-plan offices with many IP phones', 'Floor distribution with 48 connections', 'Wi-Fi access points with PoE', 'Stacks of several 2960-X switches'],
  ['Ανοιχτά γραφεία με πολλά IP τηλέφωνα', 'Κατανεμητής ορόφου με 48 συνδέσεις', 'Access points Wi-Fi με PoE', 'Στοίβες από πολλά switches 2960-X']),
 ('Das Budget von 370 Watt teilen sich alle 48 Ports. Es genügt für viele Telefone gleichzeitig, aber nicht für 48 Geräte mit voller PoE+-Leistung. Wer mehr Strom braucht, wählt den 2960-X-48FPD-L mit 740 Watt.',
  'All 48 ports share the 370 W budget. It is enough for many phones at once, but not for 48 devices at the full PoE+ level. If you need more power, choose the 2960-X-48FPD-L with 740 watts.',
  'Το budget των 370 watt το μοιράζονται και οι 48 θύρες. Αρκεί για πολλά τηλέφωνα ταυτόχρονα, όχι όμως για 48 συσκευές με πλήρη ισχύ PoE+. Αν χρειάζεστε περισσότερη ισχύ, επιλέξτε το 2960-X-48FPD-L με 740 watt.'))

K['55108'] = x_artikel('55108', 'WS-C2960X-48FPD-L', AUGE_X,
 [('k_ports', '48× 1 GbE PoE+'), ('k_up', '2× 10 GbE SFP+'), ('k_poe', '740 W'), ('k_form', RACK1), ('k_upd', X_UPD)],
 ('48 × 10/100/1000BASE-T, alle PoE+', '48 × 10/100/1000BASE-T, all PoE+', '48 × 10/100/1000BASE-T, όλες PoE+'),
 ('2 × 10 GbE SFP+', '2 × 10 GbE SFP+', '2 × 10 GbE SFP+'),
 z('130,9 Mpps', '130.9 Mpps'), '740 W',
 mass('44,5 × 4,45 × 36,8', '44.5 × 4.45 × 36.8'), z('5,8 kg', '5.8 kg'),
 ('Der Cisco Catalyst 2960-X-48FPD-L ist das kräftigste PoE-Modell der Reihe: 48 Gigabit-Ports mit PoE+ und ein Budget von 740 Watt. Zwei 10-GbE-Uplinks (SFP+) sorgen dafür, dass der Weg zum Kern des Netzes nicht zum Engpass wird. Mit dem optionalen FlexStack-Plus-Modul stapeln Sie bis zu acht Switches dieser Reihe und verwalten sie gemeinsam.',
  'The Cisco Catalyst 2960-X-48FPD-L is the most powerful PoE model in the line: 48 Gigabit ports with PoE+ and a budget of 740 watts. Two 10 GbE uplinks (SFP+) make sure the path to the network core does not become a bottleneck. With the optional FlexStack-Plus module you can stack up to eight switches of this line and manage them together.',
  'Το Cisco Catalyst 2960-X-48FPD-L είναι το ισχυρότερο μοντέλο PoE της σειράς: 48 θύρες Gigabit με PoE+ και budget 740 watt. Δύο uplinks 10 GbE (SFP+) φροντίζουν ώστε η σύνδεση με τον κορμό του δικτύου να μη γίνει στενωπός. Με το προαιρετικό module FlexStack-Plus στοιβάζετε έως οκτώ switches της σειράς και τα διαχειρίζεστε μαζί.'),
 (['Viele Kameras oder Access Points an einem Switch', 'Etagenverteiler mit 48 PoE-Anschlüssen', '10-GbE-Anbindung an den Kern des Netzes', 'Stapel aus mehreren 2960-X'],
  ['Many cameras or access points on one switch', 'Floor distribution with 48 PoE connections', '10 GbE connection to the network core', 'Stacks of several 2960-X switches'],
  ['Πολλές κάμερες ή access points σε ένα switch', 'Κατανεμητής ορόφου με 48 συνδέσεις PoE', 'Σύνδεση 10 GbE με τον κορμό του δικτύου', 'Στοίβες από πολλά switches 2960-X']),
 ('740 Watt reichen, um alle 48 Ports gleichzeitig mit 15,4 Watt nach PoE zu versorgen, oder 24 Geräte mit voller PoE+-Leistung von 30 Watt. Für Redundanz gibt es das externe Cisco RPS 2300.',
  '740 watts are enough to power all 48 ports at 15.4 watts PoE at the same time, or 24 devices at the full PoE+ level of 30 watts. For redundancy there is the external Cisco RPS 2300.',
  'Τα 740 watt αρκούν για όλες τις 48 θύρες ταυτόχρονα με 15,4 watt PoE ή για 24 συσκευές με πλήρη ισχύ PoE+ 30 watt. Για εφεδρεία υπάρχει το εξωτερικό Cisco RPS 2300.'))

K['55109'] = x_artikel('55109', 'WS-C2960X-48TD-L', AUGE_X,
 [('k_ports', '48× 1 GbE'), ('k_up', '2× 10 GbE SFP+'), (('PoE', 'PoE', 'PoE'), ('keins', 'none', 'χωρίς')), ('k_form', RACK1), ('k_upd', X_UPD)],
 ('48 × 10/100/1000BASE-T, ohne PoE', '48 × 10/100/1000BASE-T, no PoE', '48 × 10/100/1000BASE-T, χωρίς PoE'),
 ('2 × 10 GbE SFP+', '2 × 10 GbE SFP+', '2 × 10 GbE SFP+'),
 z('130,9 Mpps', '130.9 Mpps'), None,
 mass('44,5 × 4,45 × 27,9', '44.5 × 4.45 × 27.9'), z('4,3 kg', '4.3 kg'),
 ('Der Cisco Catalyst 2960-X-48TD-L ist ein Gigabit-Switch ohne PoE für Arbeitsplätze, Drucker und Server: 48 Ports mit 1 Gbit/s und zwei 10-GbE-Uplinks (SFP+). Mit 28 cm Tiefe passt er auch in flache Netzwerkschränke. Mit dem optionalen FlexStack-Plus-Modul stapeln Sie bis zu acht Switches dieser Reihe und verwalten sie gemeinsam.',
  'The Cisco Catalyst 2960-X-48TD-L is a Gigabit switch without PoE for workstations, printers and servers: 48 ports at 1 Gbps and two 10 GbE uplinks (SFP+). At 28 cm deep it also fits shallow network cabinets. With the optional FlexStack-Plus module you can stack up to eight switches of this line and manage them together.',
  'Το Cisco Catalyst 2960-X-48TD-L είναι switch Gigabit χωρίς PoE για θέσεις εργασίας, εκτυπωτές και διακομιστές: 48 θύρες 1 Gbit/s και δύο uplinks 10 GbE (SFP+). Με βάθος 28 cm χωράει και σε ρηχά ερμάρια δικτύου. Με το προαιρετικό module FlexStack-Plus στοιβάζετε έως οκτώ switches της σειράς και τα διαχειρίζεστε μαζί.'),
 (['Arbeitsplätze, Drucker und Server ohne PoE-Bedarf', 'Flache Netzwerkschränke', '10-GbE-Anbindung an den Kern des Netzes', 'Stapel aus mehreren 2960-X'],
  ['Workstations, printers and servers without PoE', 'Shallow network cabinets', '10 GbE connection to the network core', 'Stacks of several 2960-X switches'],
  ['Θέσεις εργασίας, εκτυπωτές και διακομιστές χωρίς ανάγκη PoE', 'Ρηχά ερμάρια δικτύου', 'Σύνδεση 10 GbE με τον κορμό του δικτύου', 'Στοίβες από πολλά switches 2960-X']),
 None)

# ---------------------------------------------------------------- Catalyst 3850 (nur 12S und 24XS)
Y_UPD = ('bis 04/2027', 'until 04/2027', 'έως 04/2027')
Y_UPD_LANG = ('bis 30. April 2027', 'until 30 April 2027', 'έως 30 Απριλίου 2027')
Y_STACK = ('StackWise-480, bis 9 Switches, 480 Gbit/s', 'StackWise-480, up to 9 switches, 480 Gbps', 'StackWise-480, έως 9 switches, 480 Gbit/s')
AUGE_Y = ('Cisco · Glasfaser-Switch', 'Cisco · Fibre switch', 'Cisco · Switch οπτικών ινών')


def y_auswahl(modell, modul_de, modul_en, modul_el, lic):
    return {
     'de': [('Netzteile', 'Der Switch hat zwei Netzteilplätze; ab Werk ist eines eingebaut. Mit einem zweiten Netzteil läuft er weiter, wenn eines ausfällt. Wie viele dabei sind, halten wir im Angebot fest.'),
            ('Netzwerkmodul', 'Der Modulsteckplatz nimmt %s auf. Ob ein Modul und Transceiver dabei sind, steht im Angebot.' % modul_de),
            ('Lizenz', lic[0]),
            ('Herstellerupdates', 'Cisco verkauft den %s nicht mehr neu und unterstützt ihn bis zum 30. April 2027. Danach gibt es vom Hersteller keine Updates mehr — bitte rechnen Sie das bei Ihrer Planung ein.' % modell)],
     'en': [('Power supplies', 'The switch has two power supply bays; one supply is fitted as standard. With a second one it keeps running if a supply fails. How many are included is stated in the quotation.'),
            ('Network module', 'The module slot takes %s. Whether a module and transceivers are included is stated in the quotation.' % modul_en),
            ('License', lic[1]),
            ('Vendor updates', 'Cisco no longer sells the %s new and supports it until 30 April 2027. After that date there are no more updates from the manufacturer — please allow for this in your planning.' % modell)],
     'el': [('Τροφοδοτικά', 'Το switch έχει δύο θέσεις τροφοδοτικού· από το εργοστάσιο είναι τοποθετημένο ένα. Με δεύτερο τροφοδοτικό συνεχίζει να λειτουργεί αν το ένα χαλάσει. Πόσα περιλαμβάνονται, το αναγράφουμε στην προσφορά.'),
            ('Network module', 'Η υποδοχή module δέχεται %s. Αν περιλαμβάνονται module και transceivers, αναγράφεται στην προσφορά.' % modul_el),
            ('Άδεια', lic[2]),
            ('Ενημερώσεις κατασκευαστή', 'Η Cisco δεν πουλά πλέον το %s καινούριο και το υποστηρίζει έως τις 30 Απριλίου 2027. Μετά από αυτή την ημερομηνία δεν υπάρχουν πια ενημερώσεις από τον κατασκευαστή — λάβετέ το υπόψη στον σχεδιασμό σας.' % modell)]}


a = y_auswahl('3850-12S', 'ein Modul mit 4 × 1 GbE oder 2 × 10 GbE', 'a module with 4 × 1 GbE or 2 × 10 GbE', 'module με 4 × 1 GbE ή 2 × 10 GbE',
 ('Die Lizenzstufe IP Services bringt den vollen Routing-Umfang mit: OSPF, EIGRP, BGP und IS-IS. Damit taugt der Switch auch als Router im Kern eines kleineren Netzes.',
  'The IP Services license level includes the full routing feature set: OSPF, EIGRP, BGP and IS-IS. That makes the switch suitable as the router in the core of a smaller network.',
  'Το επίπεδο άδειας IP Services περιλαμβάνει πλήρη δρομολόγηση: OSPF, EIGRP, BGP και IS-IS. Έτσι το switch μπορεί να λειτουργήσει και ως router στον κορμό ενός μικρότερου δικτύου.'))
K['55110'] = artikel('55110', 'WS-C3850-12S-E', 'Cisco Catalyst WS-C3850-12S-E', 'ref', 'cisco', DS_3850, AUGE_Y,
 [('k_ports', '12× 1 GbE SFP'), ('k_up', ('Modul bis 2× 10 GbE', 'module up to 2× 10 GbE', 'module έως 2× 10 GbE')),
  ('k_l3', ('IP Services', 'IP Services', 'IP Services')), ('k_form', RACK1), ('k_upd', Y_UPD)],
 [('a', [('ports', ('12 × 1 GbE SFP', '12 × 1 GbE SFP', '12 × 1 GbE SFP')),
         ('exp', ('Netzwerkmodul mit 4 × 1 GbE oder 2 × 10 GbE', 'network module with 4 × 1 GbE or 2 × 10 GbE', 'network module με 4 × 1 GbE ή 2 × 10 GbE')),
         ('stack', Y_STACK)]),
  ('l', [('cap', ('68 Gbit/s', '68 Gbps', '68 Gbit/s')), ('rate', z('50,5 Mpps', '50.5 Mpps')), ('mac', z('32.000', '32,000')),
         ('vlan', z('4.000 IDs', '4,000 IDs')), ('jumbo', z('9.198 Byte', '9,198 bytes'))]),
  ('s', [('psu', ('350 W AC; zweiter Steckplatz für ein redundantes Netzteil', '350 W AC; second bay for a redundant supply', '350 W AC· δεύτερη θέση για εφεδρικό τροφοδοτικό')),
         ('size', mass('44,5 × 4,45 × 45,0', '44.5 × 4.45 × 45.0')), ('weight', z('7,0 kg', '7.0 kg')), ('form', RACK1)]),
  ('w', [('os', 'Cisco IOS XE'),
         ('lic', ('IP Services: OSPF, EIGRP, BGP, IS-IS', 'IP Services: OSPF, EIGRP, BGP, IS-IS', 'IP Services: OSPF, EIGRP, BGP, IS-IS')),
         ('mgmt', X_MGMT), ('upd', Y_UPD_LANG)])],
 {'de': {'ueberblick': 'Der Cisco Catalyst 3850-12S ist ein Glasfaser-Switch mit zwölf SFP-Steckplätzen für 1 Gbit/s — typischerweise der Verteiler, der Etagenswitches oder Gebäude per Glasfaser zusammenführt. Ein Netzwerkmodul ergänzt bis zu zwei 10-GbE-Ports. Zwei Netzteilplätze und StackWise-480 mit bis zu neun Switches machen ihn ausfallsicher, und die Lizenzstufe IP Services bringt den vollen Routing-Umfang mit.',
         'einsatz': ['Glasfaser-Verteiler für Etagen oder Gebäude', 'Kern eines kleineren Netzes mit vollem Routing', 'Ausfallsichere Stapel mit StackWise-480', 'Anbindung entfernter Standorte über Glasfaser'],
         'auswahl': a['de']},
  'en': {'ueberblick': 'The Cisco Catalyst 3850-12S is a fibre switch with twelve SFP slots for 1 Gbps — typically the distribution switch that connects floor switches or buildings over fibre. A network module adds up to two 10 GbE ports. Two power supply bays and StackWise-480 with up to nine switches make it resilient, and the IP Services license level includes the full routing feature set.',
         'einsatz': ['Fibre distribution for floors or buildings', 'Core of a smaller network with full routing', 'Resilient stacks with StackWise-480', 'Connecting remote sites over fibre'],
         'auswahl': a['en']},
  'el': {'ueberblick': 'Το Cisco Catalyst 3850-12S είναι switch οπτικών ινών με δώδεκα υποδοχές SFP για 1 Gbit/s — συνήθως ο κατανεμητής που ενώνει τα switches των ορόφων ή κτίρια μέσω οπτικής ίνας. Ένα network module προσθέτει έως δύο θύρες 10 GbE. Δύο θέσεις τροφοδοτικού και StackWise-480 με έως εννέα switches το κάνουν ανθεκτικό σε βλάβες, και το επίπεδο άδειας IP Services περιλαμβάνει πλήρη δρομολόγηση.',
         'einsatz': ['Κατανεμητής οπτικών ινών για ορόφους ή κτίρια', 'Κορμός μικρότερου δικτύου με πλήρη δρομολόγηση', 'Ανθεκτικές στοίβες με StackWise-480', 'Σύνδεση απομακρυσμένων σημείων μέσω οπτικής ίνας'],
         'auswahl': a['el']}})

a = y_auswahl('3850-24XS', 'ein Modul mit 4 × 10 GbE, 8 × 10 GbE oder 2 × 40 GbE', 'a module with 4 × 10 GbE, 8 × 10 GbE or 2 × 40 GbE', 'module με 4 × 10 GbE, 8 × 10 GbE ή 2 × 40 GbE',
 ('Die Lizenzstufe IP Base bringt statisches Routing, RIP, EIGRP-Stub und OSPF für Routed Access mit. Für OSPF, EIGRP und BGP in vollem Umfang verlangt Cisco die Stufe IP Services.',
  'The IP Base license level includes static routing, RIP, EIGRP stub and OSPF for routed access. For full OSPF, EIGRP and BGP, Cisco requires the IP Services level.',
  'Το επίπεδο άδειας IP Base περιλαμβάνει στατική δρομολόγηση, RIP, EIGRP stub και OSPF για routed access. Για πλήρες OSPF, EIGRP και BGP η Cisco απαιτεί το επίπεδο IP Services.'))
K['55111'] = artikel('55111', 'WS-C3850-24XS-S', 'Cisco Catalyst WS-C3850-24XS-S', 'ref', 'cisco', DS_3850, AUGE_Y,
 [('k_ports', '24× 10 GbE SFP+'), ('k_up', ('Modul bis 2× 40 GbE', 'module up to 2× 40 GbE', 'module έως 2× 40 GbE')),
  ('k_cap', ('640 Gbit/s', '640 Gbps', '640 Gbit/s')), ('k_form', RACK1), ('k_upd', Y_UPD)],
 [('a', [('ports', ('24 × 1/10 GbE SFP+', '24 × 1/10 GbE SFP+', '24 × 1/10 GbE SFP+')),
         ('exp', ('Netzwerkmodul mit 4 × 10 GbE, 8 × 10 GbE oder 2 × 40 GbE', 'network module with 4 × 10 GbE, 8 × 10 GbE or 2 × 40 GbE', 'network module με 4 × 10 GbE, 8 × 10 GbE ή 2 × 40 GbE')),
         ('stack', Y_STACK)]),
  ('l', [('cap', ('640 Gbit/s', '640 Gbps', '640 Gbit/s')), ('rate', z('454,55 Mpps', '454.55 Mpps')), ('mac', z('32.000', '32,000')),
         ('vlan', z('4.000 IDs', '4,000 IDs')), ('jumbo', z('9.198 Byte', '9,198 bytes'))]),
  ('s', [('psu', ('715 W AC; zweiter Steckplatz für ein redundantes Netzteil', '715 W AC; second bay for a redundant supply', '715 W AC· δεύτερη θέση για εφεδρικό τροφοδοτικό')),
         ('size', mass('44,5 × 4,45 × 45,0', '44.5 × 4.45 × 45.0')), ('weight', z('6,1 kg', '6.1 kg')), ('form', RACK1)]),
  ('w', [('os', 'Cisco IOS XE'),
         ('lic', ('IP Base: statisch, RIP, EIGRP-Stub, OSPF für Routed Access', 'IP Base: static, RIP, EIGRP stub, OSPF for routed access', 'IP Base: στατική, RIP, EIGRP stub, OSPF για routed access')),
         ('mgmt', X_MGMT), ('upd', Y_UPD_LANG)])],
 {'de': {'ueberblick': 'Der Cisco Catalyst 3850-24XS ist ein 10-GbE-Switch mit 24 SFP+-Steckplätzen, jeder mit 1 oder 10 Gbit/s nutzbar. Er verbindet Server, Speichersysteme und Etagenswitches über Glasfaser oder Direktkabel. Ein Netzwerkmodul ergänzt bis zu acht weitere 10-GbE-Ports oder zwei 40-GbE-Ports, zwei Netzteilplätze und StackWise-480 mit bis zu neun Switches machen ihn ausfallsicher.',
         'einsatz': ['10-GbE-Verteiler für Etagenswitches', 'Anbindung von Servern und Speichersystemen', 'Kern eines mittleren Netzes', 'Ausfallsichere Stapel mit StackWise-480'],
         'auswahl': a['de']},
  'en': {'ueberblick': 'The Cisco Catalyst 3850-24XS is a 10 GbE switch with 24 SFP+ slots, each usable at 1 or 10 Gbps. It connects servers, storage systems and floor switches over fibre or direct-attach cables. A network module adds up to eight more 10 GbE ports or two 40 GbE ports, and two power supply bays plus StackWise-480 with up to nine switches make it resilient.',
         'einsatz': ['10 GbE distribution for floor switches', 'Connecting servers and storage systems', 'Core of a mid-sized network', 'Resilient stacks with StackWise-480'],
         'auswahl': a['en']},
  'el': {'ueberblick': 'Το Cisco Catalyst 3850-24XS είναι switch 10 GbE με 24 υποδοχές SFP+, καθεμία για 1 ή 10 Gbit/s. Συνδέει διακομιστές, αποθηκευτικά συστήματα και switches ορόφων μέσω οπτικής ίνας ή καλωδίων direct attach. Ένα network module προσθέτει έως οκτώ ακόμη θύρες 10 GbE ή δύο θύρες 40 GbE, ενώ δύο θέσεις τροφοδοτικού και StackWise-480 με έως εννέα switches το κάνουν ανθεκτικό σε βλάβες.',
         'einsatz': ['Κατανεμητής 10 GbE για switches ορόφων', 'Σύνδεση διακομιστών και αποθηκευτικών συστημάτων', 'Κορμός μεσαίου δικτύου', 'Ανθεκτικές στοίβες με StackWise-480'],
         'auswahl': a['el']}})

# ---------------------------------------------------------------- Catalyst 3560-CX 8PC-S
K['55104'] = artikel('55104', 'WS-C3560CX-8PC-S', 'Cisco Catalyst WS-C3560CX-8PC-S', 'ref', 'cisco', DS_3560CX,
 ('Cisco · Kompakt-Switch', 'Cisco · Compact switch', 'Cisco · Compact switch'),
 [('k_ports', '8× 1 GbE PoE+'), ('k_up', ('2× 1 GbE + 2× SFP', '2× 1 GbE + 2× SFP', '2× 1 GbE + 2× SFP')), ('k_poe', '240 W'),
  ('k_cool', OHNE_LUEFTER), ('k_upd', ('bis 04/2029', 'until 04/2029', 'έως 04/2029'))],
 [('a', [('ports', ('8 × 10/100/1000BASE-T, alle PoE+', '8 × 10/100/1000BASE-T, all PoE+', '8 × 10/100/1000BASE-T, όλες PoE+')),
         ('up', ('2 × 1 GbE Kupfer und 2 × 1 GbE SFP', '2 × 1 GbE copper and 2 × 1 GbE SFP', '2 × 1 GbE χαλκού και 2 × 1 GbE SFP'))]),
  ('l', [('cap', ('32 Gbit/s', '32 Gbps', '32 Gbit/s')), ('rate', z('17,9 Mpps', '17.9 Mpps')),
         ('vlan', ('bis 1.023 aktiv', 'up to 1,023 active', 'έως 1.023 ενεργά')), ('jumbo', z('9.198 Byte', '9,198 bytes'))]),
  ('s', [('poe', '240 W'), ('psu', ('intern, 100–240 V AC', 'internal, 100–240 V AC', 'εσωτερικό, 100–240 V AC')), ('cool', OHNE_LUEFTER),
         ('size', mass('26,9 × 4,44 × 23,8', '26.9 × 4.44 × 23.8')), ('weight', z('2,27 kg', '2.27 kg')),
         ('mont', ('Tisch, Wand, Rack oder Hutschiene (Halter als Zubehör)', 'desk, wall, rack or DIN rail (brackets optional)', 'γραφείο, τοίχος, rack ή ράγα DIN (βάσεις ως εξάρτημα)'))]),
  ('w', [('os', 'Cisco IOS'),
         ('lic', ('IP Base: Layer 3 mit Routed Access', 'IP Base: Layer 3 with routed access', 'IP Base: Layer 3 με routed access')),
         ('mgmt', ('Kommandozeile, SNMP, SSH, Cisco Network PnP', 'CLI, SNMP, SSH, Cisco Network PnP', 'γραμμή εντολών, SNMP, SSH, Cisco Network PnP')),
         ('upd', ('bis 30. April 2029, auch Sicherheitsupdates', 'until 30 April 2029, including security updates', 'έως 30 Απριλίου 2029, και ενημερώσεις ασφαλείας'))])],
 {'de': {'ueberblick': 'Der Cisco Catalyst 3560-CX ist ein kompakter Switch für Orte ohne Netzwerkschrank: Besprechungsräume, Klassenzimmer, Verkaufsflächen. Acht Gigabit-Ports liefern PoE+ mit zusammen 240 Watt, vier Uplinks verbinden ihn per Kupfer oder Glasfaser mit dem Netz. Er arbeitet ohne Lüfter, also geräuschlos, und beherrscht trotz seiner Größe Layer-3-Funktionen wie ein großer Catalyst.',
         'einsatz': ['Besprechungs- und Klassenräume', 'Verkaufsflächen und Außenstellen ohne Netzwerkschrank', 'Access Points und Kameras direkt in der Fläche', 'Werkstatt oder Lager, auf der Hutschiene montiert'],
         'auswahl': [('Montage', 'Der Switch ist 27 cm breit und passt auf oder unter den Tisch, an die Wand, ins Rack oder auf eine Hutschiene. Die Halter dafür sind Zubehör; ob sie dabei sind, steht im Angebot.'),
                     ('PoE', '240 Watt genügen, um alle acht Ports gleichzeitig mit voller PoE+-Leistung von 30 Watt zu versorgen.'),
                     ('Lizenz', 'Die Lizenzstufe IP Base bringt Layer-3-Funktionen für Routed Access mit. OSPF, EIGRP und BGP in vollem Umfang verlangen die Stufe IP Services, die Cisco als eigene Lizenz verkauft.'),
                     ('Herstellerupdates', 'Cisco verkauft den 3560-CX nicht mehr neu, unterstützt ihn aber bis zum 30. April 2029 — einschließlich Sicherheitsupdates.')]},
  'en': {'ueberblick': 'The Cisco Catalyst 3560-CX is a compact switch for places without a network cabinet: meeting rooms, classrooms, retail floors. Eight Gigabit ports deliver PoE+ with 240 watts in total, and four uplinks connect it to the network over copper or fibre. It has no fan, so it runs silently, and despite its size it offers Layer 3 features like a full-size Catalyst.',
         'einsatz': ['Meeting rooms and classrooms', 'Retail floors and branch sites without a network cabinet', 'Access points and cameras right where they are needed', 'Workshop or warehouse, mounted on a DIN rail'],
         'auswahl': [('Mounting', 'The switch is 27 cm wide and fits on or under a desk, on the wall, in a rack or on a DIN rail. The brackets are accessories; whether they are included is stated in the quotation.'),
                     ('PoE', '240 watts are enough to power all eight ports at the full PoE+ level of 30 watts at the same time.'),
                     ('License', 'The IP Base license level includes Layer 3 features for routed access. Full OSPF, EIGRP and BGP need the IP Services level, which Cisco sells as a separate license.'),
                     ('Vendor updates', 'Cisco no longer sells the 3560-CX new but supports it until 30 April 2029 — including security updates.')]},
  'el': {'ueberblick': 'Το Cisco Catalyst 3560-CX είναι compact switch για χώρους χωρίς ερμάριο δικτύου: αίθουσες συσκέψεων, τάξεις, καταστήματα. Οκτώ θύρες Gigabit παρέχουν PoE+ με συνολικά 240 watt και τέσσερα uplinks το συνδέουν με το δίκτυο μέσω χαλκού ή οπτικής ίνας. Λειτουργεί χωρίς ανεμιστήρα, άρα αθόρυβα, και παρά το μέγεθός του προσφέρει λειτουργίες Layer 3 όπως ένα μεγάλο Catalyst.',
         'einsatz': ['Αίθουσες συσκέψεων και τάξεις', 'Καταστήματα και υποκαταστήματα χωρίς ερμάριο δικτύου', 'Access points και κάμερες ακριβώς εκεί που χρειάζονται', 'Συνεργείο ή αποθήκη, σε ράγα DIN'],
         'auswahl': [('Τοποθέτηση', 'Το switch έχει πλάτος 27 cm και τοποθετείται πάνω ή κάτω από το γραφείο, στον τοίχο, σε rack ή σε ράγα DIN. Οι βάσεις είναι εξαρτήματα· αν περιλαμβάνονται, αναγράφεται στην προσφορά.'),
                     ('PoE', 'Τα 240 watt αρκούν για να τροφοδοτούνται και οι οκτώ θύρες ταυτόχρονα με πλήρη ισχύ PoE+ 30 watt.'),
                     ('Άδεια', 'Το επίπεδο άδειας IP Base περιλαμβάνει λειτουργίες Layer 3 για routed access. Πλήρες OSPF, EIGRP και BGP απαιτούν το επίπεδο IP Services, που η Cisco πουλά ως ξεχωριστή άδεια.'),
                     ('Ενημερώσεις κατασκευαστή', 'Η Cisco δεν πουλά πλέον το 3560-CX καινούριο, το υποστηρίζει όμως έως τις 30 Απριλίου 2029 — μαζί με ενημερώσεις ασφαλείας.')]}})

# ---------------------------------------------------------------- Catalyst 1300-24P-4G (neu)
K['55103'] = artikel('55103', 'C1300-24P-4G', 'Cisco Catalyst C1300-24P-4G', 'neu', 'cisco', DS_1300,
 ('Cisco · Zugangsswitch', 'Cisco · Access switch', 'Cisco · Switch πρόσβασης'),
 [('k_ports', '24× 1 GbE PoE+'), ('k_up', '4× 1 GbE SFP'), ('k_poe', '195 W'), ('k_cool', OHNE_LUEFTER), ('k_upd', AKTUELL)],
 [('a', [('ports', ('24 × 10/100/1000BASE-T, alle PoE+ (bis 30 W je Port)', '24 × 10/100/1000BASE-T, all PoE+ (up to 30 W per port)', '24 × 10/100/1000BASE-T, όλες PoE+ (έως 30 W ανά θύρα)')),
         ('up', '4 × 1 GbE SFP')]),
  ('l', [('cap', ('56 Gbit/s', '56 Gbps', '56 Gbit/s')), ('rate', z('41,67 Mpps', '41.67 Mpps')), ('mac', z('16.000', '16,000')),
         ('vlan', ('bis 4.094', 'up to 4,094', 'έως 4.094')), ('jumbo', z('9.000 Byte', '9,000 bytes')),
         ('l3', ('statisch und RIP, bis 990 IPv4-Routen, 128 IP-Schnittstellen', 'static and RIP, up to 990 IPv4 routes, 128 IP interfaces', 'στατική και RIP, έως 990 διαδρομές IPv4, 128 διεπαφές IP'))]),
  ('s', [('poe', '195 W'), ('cool', ('lüfterlos, geräuschlos', 'fanless, silent', 'χωρίς ανεμιστήρα, αθόρυβο')),
         ('strom', ('ca. 27 W ohne PoE, ca. 233 W mit voller PoE-Last', 'approx. 27 W without PoE, approx. 233 W at full PoE load', 'περίπου 27 W χωρίς PoE, περίπου 233 W με πλήρες φορτίο PoE')),
         ('size', mass('44,4 × 4,39 × 29,9', '44.4 × 4.39 × 29.9')), ('weight', z('3,53 kg', '3.53 kg')), ('form', RACK1)]),
  ('w', [('mgmt', ('Weboberfläche, Kommandozeile, SNMP v1/v2c/v3, Cisco Business Dashboard und App', 'web interface, CLI, SNMP v1/v2c/v3, Cisco Business Dashboard and app', 'web interface, γραμμή εντολών, SNMP v1/v2c/v3, Cisco Business Dashboard και εφαρμογή')),
         ('upd', ('aktuelle Baureihe von Cisco', 'current Cisco product line', 'τρέχουσα σειρά της Cisco'))])],
 {'de': {'ueberblick': 'Der Cisco Catalyst C1300-24P-4G ist ein verwalteter Layer-3-Switch für kleine und mittlere Büros — neu und aus der aktuellen Baureihe. Über 24 Gigabit-Ports versorgt er Telefone, Access Points und Kameras mit PoE+, zusammen mit bis zu 195 Watt. Vier SFP-Ports verbinden ihn per Glasfaser mit dem Rest des Netzes. Er arbeitet ohne Lüfter und damit geräuschlos, auch dort, wo kein Serverraum ist.',
         'einsatz': ['Büros mit IP-Telefonen und WLAN-Access-Points', 'Läden, Praxen und Schulungsräume ohne Serverraum', 'Kleinere Kamerasysteme mit PoE', 'Einrichtung per Weboberfläche oder Cisco-Business-App'],
         'auswahl': [('PoE-Budget', '195 Watt reichen zum Beispiel für sechs Geräte mit voller PoE+-Leistung von 30 Watt oder für deutlich mehr Telefone, die meist weniger brauchen. Für viele Kameras oder Access Points gibt es in derselben Reihe Modelle mit mehr Leistung.'),
                     ('Uplinks', 'Die vier SFP-Ports arbeiten mit 1 Gbit/s. Ob Transceiver dabei sind, halten wir im Angebot fest. Für eine 10-GbE-Anbindung ist ein Modell mit SFP+-Ports die bessere Wahl — sprechen Sie uns an.'),
                     ('Routing', 'Der Switch routet selbst zwischen Ihren VLANs, mit statischen Routen und RIP. OSPF und größere Routingaufgaben übernehmen die Modelle der Reihe C1300X oder ein Router.'),
                     ('Verwaltung', 'Eingerichtet wird der Switch über die Weboberfläche, die Kommandozeile oder die Cisco-Business-App. Mehrere Geräte verwalten Sie zentral mit dem Cisco Business Dashboard.')]},
  'en': {'ueberblick': 'The Cisco Catalyst C1300-24P-4G is a managed Layer 3 switch for small and medium-sized offices — new and from the current product line. Its 24 Gigabit ports power phones, access points and cameras over PoE+, with up to 195 watts in total. Four SFP ports connect it to the rest of the network over fibre. It has no fan and runs silently, even where there is no server room.',
         'einsatz': ['Offices with IP phones and Wi-Fi access points', 'Shops, practices and training rooms without a server room', 'Smaller camera systems with PoE', 'Setup via web interface or Cisco Business app'],
         'auswahl': [('PoE budget', '195 watts are enough, for example, for six devices at the full PoE+ level of 30 watts, or for considerably more phones, which usually need less. For many cameras or access points, the same line offers models with more power.'),
                     ('Uplinks', 'The four SFP ports run at 1 Gbps. Whether transceivers are included is stated in the quotation. For a 10 GbE connection, a model with SFP+ ports is the better choice — talk to us.'),
                     ('Routing', 'The switch routes between your VLANs itself, with static routes and RIP. OSPF and larger routing tasks are handled by the C1300X models or a router.'),
                     ('Management', 'The switch is set up via the web interface, the CLI or the Cisco Business app. Several devices can be managed centrally with Cisco Business Dashboard.')]},
  'el': {'ueberblick': 'Το Cisco Catalyst C1300-24P-4G είναι managed switch Layer 3 για μικρά και μεσαία γραφεία — καινούριο και από την τρέχουσα σειρά. Μέσω 24 θυρών Gigabit τροφοδοτεί τηλέφωνα, access points και κάμερες με PoE+, συνολικά έως 195 watt. Τέσσερις θύρες SFP το συνδέουν με το υπόλοιπο δίκτυο μέσω οπτικής ίνας. Λειτουργεί χωρίς ανεμιστήρα, άρα αθόρυβα, ακόμη και όπου δεν υπάρχει αίθουσα διακομιστών.',
         'einsatz': ['Γραφεία με IP τηλέφωνα και access points Wi-Fi', 'Καταστήματα, ιατρεία και αίθουσες εκπαίδευσης χωρίς αίθουσα διακομιστών', 'Μικρότερα συστήματα καμερών με PoE', 'Ρύθμιση μέσω web interface ή της εφαρμογής Cisco Business'],
         'auswahl': [('PoE budget', 'Τα 195 watt αρκούν, για παράδειγμα, για έξι συσκευές με πλήρη ισχύ PoE+ 30 watt ή για πολύ περισσότερα τηλέφωνα, που συνήθως χρειάζονται λιγότερο. Για πολλές κάμερες ή access points η ίδια σειρά έχει μοντέλα με περισσότερη ισχύ.'),
                     ('Uplinks', 'Οι τέσσερις θύρες SFP λειτουργούν με 1 Gbit/s. Αν περιλαμβάνονται transceivers, το αναγράφουμε στην προσφορά. Για σύνδεση 10 GbE καλύτερη επιλογή είναι ένα μοντέλο με θύρες SFP+ — μιλήστε μαζί μας.'),
                     ('Δρομολόγηση', 'Το switch δρομολογεί μόνο του μεταξύ των VLAN σας, με στατικές διαδρομές και RIP. OSPF και μεγαλύτερες εργασίες δρομολόγησης αναλαμβάνουν τα μοντέλα της σειράς C1300X ή ένας router.'),
                     ('Διαχείριση', 'Η ρύθμιση γίνεται μέσω web interface, γραμμής εντολών ή της εφαρμογής Cisco Business. Πολλές συσκευές διαχειρίζεστε κεντρικά με το Cisco Business Dashboard.')]}})

# ---------------------------------------------------------------- Catalyst 1200-48T-4X
K['55113'] = artikel('55113', 'C1200-48T-4X', 'Cisco Catalyst C1200-48T-4X', 'ref', 'cisco', DS_1200,
 ('Cisco · Zugangsswitch', 'Cisco · Access switch', 'Cisco · Switch πρόσβασης'),
 [('k_ports', '48× 1 GbE'), ('k_up', '4× 10 GbE SFP+'), ('k_cap', ('176 Gbit/s', '176 Gbps', '176 Gbit/s')), ('k_form', RACK1), ('k_upd', AKTUELL)],
 [('a', [('ports', ('48 × 10/100/1000BASE-T, ohne PoE', '48 × 10/100/1000BASE-T, no PoE', '48 × 10/100/1000BASE-T, χωρίς PoE')),
         ('up', '4 × 10 GbE SFP+')]),
  ('l', [('cap', ('176 Gbit/s', '176 Gbps', '176 Gbit/s')), ('rate', z('130,94 Mpps', '130.94 Mpps')), ('mac', z('8.000', '8,000')),
         ('vlan', ('bis 255 gleichzeitig aktiv', 'up to 255 active at once', 'έως 255 ενεργά ταυτόχρονα')), ('jumbo', z('9.000 Byte', '9,000 bytes')),
         ('l3', ('statisch, bis 32 IPv4-Routen und 16 IP-Schnittstellen', 'static, up to 32 IPv4 routes and 16 IP interfaces', 'στατική, έως 32 διαδρομές IPv4 και 16 διεπαφές IP'))]),
  ('s', [('psu', ('intern, 100–240 V AC', 'internal, 100–240 V AC', 'εσωτερικό, 100–240 V AC')),
         ('strom', ('ca. 40 W', 'approx. 40 W', 'περίπου 40 W')),
         ('cool', ('1 Lüfter, 29,7 dB(A)', '1 fan, 29.7 dB(A)', '1 ανεμιστήρας, 29,7 dB(A)')),
         ('size', mass('44,5 × 4,4 × 28,8', '44.5 × 4.4 × 28.8')), ('weight', z('3,95 kg', '3.95 kg')), ('form', RACK1)]),
  ('w', [('mgmt', ('Weboberfläche, Kommandozeile, SNMP v1/v2c/v3, Cisco Business Dashboard und App', 'web interface, CLI, SNMP v1/v2c/v3, Cisco Business Dashboard and app', 'web interface, γραμμή εντολών, SNMP v1/v2c/v3, Cisco Business Dashboard και εφαρμογή')),
         ('upd', ('aktuelle Baureihe von Cisco', 'current Cisco product line', 'τρέχουσα σειρά της Cisco'))])],
 {'de': {'ueberblick': 'Der Cisco Catalyst C1200-48T-4X ist ein verwalteter Switch für kleine Unternehmen mit 48 Gigabit-Ports und vier 10-GbE-Uplinks (SFP+). Die schnellen Uplinks verbinden ihn mit Server, NAS oder dem Kern des Netzes, ohne dass dort ein Engpass entsteht. Eingerichtet wird er über die Weboberfläche, die Kommandozeile oder die Cisco-Business-App.',
         'einsatz': ['Büros mit vielen Arbeitsplätzen ohne PoE-Bedarf', 'Anbindung von Server oder NAS mit 10 GbE', 'Kleine Server-Racks und Technikräume', 'Ersatz älterer Gigabit-Switches'],
         'auswahl': [('Uplinks', 'Die vier SFP+-Ports arbeiten mit 10 Gbit/s und nehmen Transceiver für Glasfaser oder Direktkabel auf. Was davon dabei ist, halten wir im Angebot fest.'),
                     ('Routing', 'Der C1200 routet statisch, mit bis zu 32 Routen. Für RIP ist die Reihe Catalyst 1300 gedacht, für OSPF die C1300X oder ein Router.'),
                     ('PoE', 'Dieses Modell liefert keinen Strom über das Netzwerkkabel. Für Telefone, Access Points oder Kameras brauchen Sie ein PoE-Modell.'),
                     ('Verwaltung', 'Einrichtung und Überwachung laufen über die Weboberfläche, die Kommandozeile oder die Cisco-Business-App; mehrere Geräte verwalten Sie zentral mit dem Cisco Business Dashboard.')]},
  'en': {'ueberblick': 'The Cisco Catalyst C1200-48T-4X is a managed switch for small businesses with 48 Gigabit ports and four 10 GbE uplinks (SFP+). The fast uplinks connect it to a server, NAS or the network core without creating a bottleneck there. It is set up via the web interface, the CLI or the Cisco Business app.',
         'einsatz': ['Offices with many workstations and no need for PoE', 'Connecting a server or NAS at 10 GbE', 'Small server racks and equipment rooms', 'Replacing older Gigabit switches'],
         'auswahl': [('Uplinks', 'The four SFP+ ports run at 10 Gbps and take transceivers for fibre or direct-attach cables. What is included is stated in the quotation.'),
                     ('Routing', 'The C1200 routes statically, with up to 32 routes. For RIP, the Catalyst 1300 line is intended; for OSPF, the C1300X or a router.'),
                     ('PoE', 'This model does not deliver power over the network cable. Phones, access points or cameras need a PoE model.'),
                     ('Management', 'Setup and monitoring run via the web interface, the CLI or the Cisco Business app; several devices can be managed centrally with Cisco Business Dashboard.')]},
  'el': {'ueberblick': 'Το Cisco Catalyst C1200-48T-4X είναι managed switch για μικρές επιχειρήσεις με 48 θύρες Gigabit και τέσσερα uplinks 10 GbE (SFP+). Τα γρήγορα uplinks το συνδέουν με διακομιστή, NAS ή τον κορμό του δικτύου χωρίς να δημιουργείται εκεί στενωπός. Η ρύθμιση γίνεται μέσω web interface, γραμμής εντολών ή της εφαρμογής Cisco Business.',
         'einsatz': ['Γραφεία με πολλές θέσεις εργασίας χωρίς ανάγκη PoE', 'Σύνδεση διακομιστή ή NAS με 10 GbE', 'Μικρά rack διακομιστών και τεχνικοί χώροι', 'Αντικατάσταση παλαιότερων switches Gigabit'],
         'auswahl': [('Uplinks', 'Οι τέσσερις θύρες SFP+ λειτουργούν με 10 Gbit/s και δέχονται transceivers για οπτική ίνα ή καλώδια direct attach. Τι περιλαμβάνεται, το αναγράφουμε στην προσφορά.'),
                     ('Δρομολόγηση', 'Το C1200 δρομολογεί στατικά, με έως 32 διαδρομές. Για RIP προορίζεται η σειρά Catalyst 1300, για OSPF η C1300X ή ένας router.'),
                     ('PoE', 'Αυτό το μοντέλο δεν παρέχει ρεύμα μέσω του καλωδίου δικτύου. Για τηλέφωνα, access points ή κάμερες χρειάζεστε μοντέλο PoE.'),
                     ('Διαχείριση', 'Η ρύθμιση και η παρακολούθηση γίνονται μέσω web interface, γραμμής εντολών ή της εφαρμογής Cisco Business· πολλές συσκευές διαχειρίζεστε κεντρικά με το Cisco Business Dashboard.')]}})
