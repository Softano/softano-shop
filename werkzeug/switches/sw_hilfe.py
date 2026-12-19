# -*- coding: utf-8 -*-
"""Bausteine fuer Switch-Datensaetze: Beschriftungen DE/EN/EL, artikel() baut den Datensatz."""
SPR = ('de', 'en', 'el')
L = {
 'ports': ('Zugangsports', 'Access ports', 'Θύρες πρόσβασης'),
 'up': ('Uplinks', 'Uplinks', 'Uplinks'),
 'rear': ('Rückseite', 'Rear', 'Πίσω πλευρά'),
 'extra': ('Zusatzports', 'Additional ports', 'Πρόσθετες θύρες'),
 'exp': ('Erweiterung', 'Expansion', 'Επέκταση'),
 'mgmtp': ('Verwaltungsports', 'Management ports', 'Θύρες διαχείρισης'),
 'stack': ('Stacking', 'Stacking', 'Stacking'),
 'poe': ('PoE-Budget', 'PoE budget', 'PoE budget'),
 'cap': ('Switching-Kapazität', 'Switching capacity', 'Χωρητικότητα μεταγωγής'),
 'rate': ('Durchsatz', 'Throughput', 'Ρυθμός διέλευσης'),
 'lat': ('Latenz', 'Latency', 'Καθυστέρηση'),
 'buf': ('Paketpuffer', 'Packet buffer', 'Buffer πακέτων'),
 'mac': ('MAC-Adressen', 'MAC addresses', 'Διευθύνσεις MAC'),
 'vlan': ('VLANs', 'VLANs', 'VLAN'),
 'jumbo': ('Jumbo Frames', 'Jumbo frames', 'Jumbo frames'),
 'l3': ('Routing', 'Routing', 'Δρομολόγηση'),
 'funk': ('Funktionen', 'Features', 'Λειτουργίες'),
 'vc': ('Virtual Chassis', 'Virtual Chassis', 'Virtual Chassis'),
 'macsec': ('Verschlüsselung', 'Encryption', 'Κρυπτογράφηση'),
 'psu': ('Netzteil', 'Power supply', 'Τροφοδοτικό'),
 'psus': ('Netzteile', 'Power supplies', 'Τροφοδοτικά'),
 'strom': ('Leistungsaufnahme', 'Power consumption', 'Κατανάλωση'),
 'cool': ('Kühlung', 'Cooling', 'Ψύξη'),
 'form': ('Bauform', 'Form factor', 'Μορφή'),
 'mont': ('Montage', 'Mounting', 'Τοποθέτηση'),
 'size': ('Maße', 'Dimensions', 'Διαστάσεις'),
 'weight': ('Gewicht', 'Weight', 'Βάρος'),
 'os': ('Betriebssystem', 'Operating system', 'Λειτουργικό σύστημα'),
 'lic': ('Lizenzstufe', 'License level', 'Επίπεδο άδειας'),
 'mgmt': ('Verwaltung', 'Management', 'Διαχείριση'),
 'upd': ('Herstellerupdates', 'Vendor updates', 'Ενημερώσεις κατασκευαστή'),
 # Kacheln
 'k_ports': ('Anschlüsse', 'Ports', 'Θύρες'),
 'k_up': ('Uplinks', 'Uplinks', 'Uplinks'),
 'k_poe': ('PoE-Budget', 'PoE budget', 'PoE budget'),
 'k_form': ('Bauform', 'Form factor', 'Μορφή'),
 'k_upd': ('Herstellerupdates', 'Vendor updates', 'Ενημερώσεις κατασκευαστή'),
 'k_cool': ('Kühlung', 'Cooling', 'Ψύξη'),
 'k_cap': ('Kapazität', 'Capacity', 'Χωρητικότητα'),
 'k_os': ('Betriebssystem', 'Operating system', 'Λειτουργικό σύστημα'),
 'k_mgmt': ('Verwaltung', 'Management', 'Διαχείριση'),
 'k_l3': ('Routing', 'Routing', 'Δρομολόγηση'),
 'k_lat': ('Latenz', 'Latency', 'Καθυστέρηση'),
 'k_extra': ('Zusatzports', 'Additional ports', 'Πρόσθετες θύρες'),
}
GR = {'a': ('Anschlüsse', 'Ports', 'Θύρες'), 'l': ('Leistung', 'Performance', 'Απόδοση'),
      's': ('Strom und Bauform', 'Power and form factor', 'Τροφοδοσία και μορφή'),
      'w': ('Software', 'Software', 'Λογισμικό')}
GAR = ('12 Monate', '12 months', '12 μήνες')
RACK1 = ('1 HE, Rack', '1U, rack', '1U, rack')
OHNE_LUEFTER = ('lüfterlos', 'fanless', 'χωρίς ανεμιστήρα')


def v(x, i):
    return x if isinstance(x, str) else x[i]


def lab(k, i):
    return L[k][i] if isinstance(k, str) else k[i]


def z(de, en):
    """Zahl: deutsche Schreibweise auch fuer Griechisch"""
    return (de, en, de)


def mass(de, en):
    """Masse: B x H x T / W x H x D / Π x Υ x Β"""
    return ('%s cm (B × H × T)' % de, '%s cm (W × H × D)' % en, '%s cm (Π × Υ × Β)' % de)


def artikel(nr, modell, karte, zustand, marke, link, auge, kacheln, technik, texte, **extra):
    S = {'nr': nr, 'modell': modell, 'karte': karte, 'zustand': zustand, 'marke': marke,
         'link_de': link, 'link_en': link}
    S.update(extra)
    for i, s in enumerate(SPR):
        S[s] = {'augenbraue': v(auge, i),
                'kacheln': [(lab(k, i), v(w, i)) for k, w in kacheln] + [(('Garantie', 'Warranty', 'Εγγύηση')[i], GAR[i])],
                'technik': [(GR[g][i], [(lab(k, i), v(w, i)) for k, w in rows]) for g, rows in technik]}
        S[s].update(texte[s])
        assert len(S[s]['einsatz']) == 4 and len(S[s]['auswahl']) == 4, (nr, s)
    return S
