# -*- coding: utf-8 -*-
"""Bausteine fuer Kartendaten: Beschriftungen in drei Sprachen."""
SPR = ('de', 'en', 'el')
B = {  # Beschriftungen
 'g_gpu': ('Grafikprozessor', 'Graphics processor', 'Επεξεργαστής γραφικών'),
 'g_leist': ('Rechenleistung (Spitze)', 'Compute performance (peak)', 'Υπολογιστική ισχύς (μέγιστη)'),
 'g_sp': ('Speicher und Video', 'Memory and video', 'Μνήμη και βίντεο'),
 'g_mem': ('Speicher', 'Memory', 'Μνήμη'),
 'g_bau': ('Bauform und Anschluss', 'Form factor and interface', 'Μορφή και σύνδεση'),
 'arch': ('Architektur', 'Architecture', 'Αρχιτεκτονική'),
 'cuda': ('CUDA-Kerne', 'CUDA cores', 'Πυρήνες CUDA'),
 'tensor': ('Tensor-Kerne', 'Tensor Cores', 'Πυρήνες Tensor'),
 'rt': ('RT-Kerne', 'RT Cores', 'Πυρήνες RT'),
 'mig': ('Aufteilung (MIG)', 'Partitioning (MIG)', 'Διαμερισμός (MIG)'),
 'mem': ('Grafikspeicher', 'Graphics memory', 'Μνήμη γραφικών'),
 'busw': ('Speicheranbindung', 'Memory interface', 'Διεπαφή μνήμης'),
 'bw': ('Bandbreite', 'Bandwidth', 'Εύρος ζώνης'),
 'video': ('Videoeinheiten', 'Video engines', 'Μονάδες βίντεο'),
 'if': ('Schnittstelle', 'Interface', 'Διασύνδεση'),
 'form': ('Bauform', 'Form factor', 'Μορφή'),
 'mass': ('Maße', 'Dimensions', 'Διαστάσεις'),
 'cool': ('Kühlung', 'Cooling', 'Ψύξη'),
 'power': ('Leistungsaufnahme', 'Power consumption', 'Κατανάλωση'),
 'pconn': ('Stromanschluss', 'Power connector', 'Σύνδεση τροφοδοσίας'),
 'out': ('Bildschirmausgänge', 'Display outputs', 'Έξοδοι οθόνης'),
 'nvlink': ('NVLink', 'NVLink', 'NVLink'),
 'k_arch': ('Architektur', 'Architecture', 'Αρχιτεκτονική'),
 'k_mem': ('Grafikspeicher', 'Graphics memory', 'Μνήμη γραφικών'),
 'k_if': ('Anschluss', 'Interface', 'Σύνδεση'),
 'k_pow': ('Leistung', 'Power', 'Ισχύς'),
 'k_form': ('Bauform', 'Form factor', 'Μορφή'),
}
AUGE = {'rb': ('NVIDIA · Rechenbeschleuniger', 'NVIDIA · Compute accelerator', 'NVIDIA · Επιταχυντής υπολογισμών'),
        'pg': ('NVIDIA · Profi-Grafikkarte', 'NVIDIA · Professional graphics card', 'NVIDIA · Επαγγελματική κάρτα γραφικών')}
GAR = ('6 Monate', '6 months', '6 μήνες')

def v(x, i):
    return x if isinstance(x, str) else x[i]

def b(k, i):
    return B[k][i] if isinstance(k, str) and k in B else v(k, i)

def karte(nr, modell, kartenname, zustand, link_de, link_en, auge, kacheln, technik, texte):
    """kacheln: [(schluessel, wert)] ; technik: [(gruppe, [(schluessel, wert)])] ;
       texte[spr] = dict(ueberblick, einsatz[4], auswahl[4 Paare])"""
    S = {'nr': nr, 'modell': modell, 'karte': kartenname, 'zustand': zustand,
         'link_de': link_de, 'link_en': link_en}
    for i, s in enumerate(SPR):
        S[s] = {'augenbraue': AUGE[auge][i],
                'kacheln': [(b(k, i), v(w, i)) for k, w in kacheln] + [(('Garantie', 'Warranty', 'Εγγύηση')[i], GAR[i])],
                'technik': [(b(g, i), [(b(k, i), v(w, i)) for k, w in z]) for g, z in technik]}
        S[s].update(texte[s])
    return S

SPARS = ('mit Sparsity', 'with sparsity', 'με sparsity')
def sp(a_de, b_de, a_en, b_en):
    """Wert ohne / mit Sparsity: deutsche und englische Zahlschreibweise"""
    return ('%s · %s %s' % (a_de, b_de, SPARS[0]), '%s · %s %s' % (a_en, b_en, SPARS[1]), '%s · %s %s' % (a_de, b_de, SPARS[2]))
def z(de, en):
    """Zahl: deutsche Schreibweise auch fuer Griechisch"""
    return (de, en, de)
