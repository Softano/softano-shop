# -*- coding: utf-8 -*-
"""Die acht weiteren Karten. Quellen: NVIDIA-Produktseiten und -Datenblaetter (19.12.2026),
   ergaenzend Datenblaetter der Boardpartner (PNY, Gigabyte, Leadtek). Lieber Luecke als Schaetzung."""
from hilfe import karte, sp, z

PASSIV = ('passiv, braucht den Luftstrom des Servers', 'passive, needs the server’s airflow', 'παθητική, απαιτεί τη ροή αέρα του διακομιστή')
AKTIV = ('aktiv, eigener Lüfter', 'active, own fan', 'ενεργή, με δικό της ανεμιστήρα')
KEINE = ('keine', 'none', 'καμία')
FLACH1 = ('1 Steckplatz, flache Bauhöhe', '1 slot, low profile', '1 υποδοχή, χαμηλό προφίλ')
K_FLACH1 = ('1 Slot, flach', '1 slot, low profile', '1 υποδοχή, χαμηλό προφίλ')
K_2VOLL = ('2 Slots, volle Höhe', '2 slots, full height', '2 υποδοχές, πλήρες ύψος')
NUR_SLOT = ('über den Steckplatz, kein Zusatzkabel', 'via the slot, no extra cable', 'μέσω της υποδοχής, χωρίς πρόσθετο καλώδιο')
PIN16 = ('1 × 16-polig (PCIe CEM5)', '1 × 16-pin (PCIe CEM5)', '1 × 16 ακίδων (PCIe CEM5)')
DP21 = ('4 × DisplayPort 2.1', '4 × DisplayPort 2.1', '4 × DisplayPort 2.1')
ECC96 = ('96 GB GDDR7 mit ECC', '96 GB GDDR7 with ECC', '96 GB GDDR7 με ECC')
MIG4 = ('bis zu 4 Instanzen mit je 24 GB', 'up to 4 instances of 24 GB each', 'έως 4 στιγμιότυπα των 24 GB')
G5 = ('752, fünfte Generation, mit FP4', '752, fifth generation, with FP4', '752, πέμπτης γενιάς, με FP4')
R4 = ('188, vierte Generation', '188, fourth generation', '188, τέταρτης γενιάς')
CUDA_BW = z('24.064', '24,064')
VID_BW = ('4 Encoder (9. Generation), 4 Decoder (6. Generation)', '4 encoders (9th generation), 4 decoders (6th generation)',
          '4 κωδικοποιητές (9ης γενιάς), 4 αποκωδικοποιητές (6ης γενιάς)')
GEN = lambda n, g: ((n + ', %s Generation' % ('dritte', 'zweite', 'vierte')[g]) , (n + ', %s generation' % ('third', 'second', 'fourth')[g]),
                    (n + ', %s γενιάς' % ('τρίτης', 'δεύτερης', 'τέταρτης')[g]))

def T(**kw):
    return kw

K = {}

# ------------------------------------------------------------------------ 59102 L4
K['59102'] = karte('59102', 'L4 24 GB', 'NVIDIA L4 24 GB', 'ref',
 'https://www.nvidia.com/de-de/data-center/l4/', 'https://www.nvidia.com/en-us/data-center/l4/', 'rb',
 [('k_arch', 'Ada Lovelace'), ('k_mem', '24 GB GDDR6'), ('k_if', 'PCIe 4.0 x16'), ('k_pow', '72 W'), ('k_form', K_FLACH1)],
 [('g_gpu', [('arch', 'NVIDIA Ada Lovelace'), ('tensor', ('vierte Generation, mit FP8', 'fourth generation, with FP8', 'τέταρτης γενιάς, με FP8')),
             ('rt', ('dritte Generation', 'third generation', 'τρίτης γενιάς'))]),
  ('g_leist', [('FP32', z('30,3 TFLOPS', '30.3 TFLOPS')), ('TF32 Tensor', sp('60 TFLOPS', '120 TFLOPS', '60 TFLOPS', '120 TFLOPS')),
               ('FP16 / BF16 Tensor', sp('121 TFLOPS', '242 TFLOPS', '121 TFLOPS', '242 TFLOPS')),
               ('FP8 Tensor', sp('242,5 TFLOPS', '485 TFLOPS', '242.5 TFLOPS', '485 TFLOPS')),
               ('INT8 Tensor', sp('242,5 TOPS', '485 TOPS', '242.5 TOPS', '485 TOPS'))]),
  ('g_sp', [('mem', '24 GB GDDR6'), ('bw', '300 GB/s'),
            ('video', ('2 Encoder, 4 Decoder, 4 JPEG-Decoder; AV1 kodieren und dekodieren', '2 encoders, 4 decoders, 4 JPEG decoders; AV1 encode and decode',
                       '2 κωδικοποιητές, 4 αποκωδικοποιητές, 4 αποκωδικοποιητές JPEG· κωδικοποίηση και αποκωδικοποίηση AV1'))]),
  ('g_bau', [('if', 'PCIe 4.0 x16'), ('form', FLACH1), ('cool', PASSIV), ('power', '72 W'), ('pconn', NUR_SLOT), ('out', KEINE)])],
 {'de': T(
   ueberblick='Die NVIDIA L4 gilt als Nachfolgerin der T4 und gehört zu den vielseitigsten Karten für Server. Auf einem flachen Steckplatz und mit nur 72 Watt bringt sie 24 GB Grafikspeicher, Tensor-Kerne der vierten Generation mit FP8 und eigene Videoeinheiten mit, die auch AV1 kodieren. Sie eignet sich für Inferenz, Videoverarbeitung und virtuelle Arbeitsplätze — und passt auch in kompakte Rack-Server.',
   einsatz=['KI-Inferenz mit FP8 für Sprach- und Bildmodelle', 'Videoverarbeitung: viele Datenströme gleichzeitig dekodieren und kodieren',
            'Virtuelle Arbeitsplätze und Desktops über NVIDIA vGPU', 'Ablösung von T4-Karten bei gleichem Platzbedarf'],
   auswahl=[('Steckplatz', 'Die L4 braucht einen freien Steckplatz PCIe x16 in flacher oder voller Bauhöhe. Nennen Sie uns Ihr Servermodell — wir prüfen vor dem Angebot, ob die Karte passt.'),
            ('Kühlung', 'Die Karte hat keinen eigenen Lüfter. Sie ist für den gerichteten Luftstrom eines Servers gebaut; in einem Arbeitsplatzrechner ohne passende Belüftung wird sie zu heiß.'),
            ('Strom', 'Mit 72 Watt versorgt der Steckplatz die Karte allein — ein zusätzliches Stromkabel ist nicht nötig.'),
            ('Software', 'Für Inferenz genügen der NVIDIA-Treiber und frei erhältliche Werkzeuge wie CUDA und TensorRT. Für virtuelle Arbeitsplätze (NVIDIA vGPU) braucht es eine eigene Softwarelizenz von NVIDIA.')]),
  'en': T(
   ueberblick='The NVIDIA L4 is regarded as the successor to the T4 and is one of the most versatile cards for servers. In a single low-profile slot and at only 72 watts, it brings 24 GB of graphics memory, fourth-generation Tensor Cores with FP8 and dedicated video engines that also encode AV1. It suits inference, video processing and virtual workstations — and fits compact rack servers too.',
   einsatz=['AI inference with FP8 for language and vision models', 'Video processing: decoding and encoding many streams at once',
            'Virtual workstations and desktops via NVIDIA vGPU', 'Replacing T4 cards in the same space'],
   auswahl=[('Slot', 'The L4 needs a free PCIe x16 slot, low profile or full height. Tell us your server model — we check before the quotation whether the card fits.'),
            ('Cooling', 'The card has no fan of its own. It is built for the directed airflow of a server; in a workstation without suitable ventilation it will overheat.'),
            ('Power', 'At 72 watts, the slot alone powers the card — no additional power cable is needed.'),
            ('Software', 'For inference, the NVIDIA driver and freely available tools such as CUDA and TensorRT are enough. Virtual workstations (NVIDIA vGPU) require a separate software license from NVIDIA.')]),
  'el': T(
   ueberblick='Η NVIDIA L4 θεωρείται διάδοχος της T4 και είναι από τις πιο ευέλικτες κάρτες για διακομιστές. Σε μία υποδοχή χαμηλού προφίλ και με μόλις 72 watt διαθέτει 24 GB μνήμη γραφικών, πυρήνες Tensor τέταρτης γενιάς με FP8 και δικές της μονάδες βίντεο που κωδικοποιούν και AV1. Είναι κατάλληλη για inference, επεξεργασία βίντεο και εικονικούς σταθμούς εργασίας — και χωράει και σε συμπαγείς διακομιστές rack.',
   einsatz=['AI inference με FP8 για γλωσσικά μοντέλα και μοντέλα εικόνας', 'Επεξεργασία βίντεο: αποκωδικοποίηση και κωδικοποίηση πολλών ροών ταυτόχρονα',
            'Εικονικοί σταθμοί εργασίας και desktops μέσω NVIDIA vGPU', 'Αντικατάσταση καρτών T4 στον ίδιο χώρο'],
   auswahl=[('Υποδοχή', 'Η L4 χρειάζεται μια ελεύθερη υποδοχή PCIe x16, χαμηλού ή πλήρους ύψους. Πείτε μας το μοντέλο του διακομιστή σας — ελέγχουμε πριν από την προσφορά αν η κάρτα ταιριάζει.'),
            ('Ψύξη', 'Η κάρτα δεν έχει δικό της ανεμιστήρα. Είναι σχεδιασμένη για την κατευθυνόμενη ροή αέρα ενός διακομιστή· σε σταθμό εργασίας χωρίς κατάλληλο αερισμό υπερθερμαίνεται.'),
            ('Τροφοδοσία', 'Με 72 watt, η υποδοχή τροφοδοτεί μόνη της την κάρτα — δεν χρειάζεται πρόσθετο καλώδιο ρεύματος.'),
            ('Λογισμικό', 'Για inference αρκούν ο οδηγός της NVIDIA και δωρεάν εργαλεία όπως CUDA και TensorRT. Για εικονικούς σταθμούς εργασίας (NVIDIA vGPU) απαιτείται ξεχωριστή άδεια λογισμικού της NVIDIA.')])})

# ------------------------------------------------------------------------ 59103 T4
K['59103'] = karte('59103', 'T4 16 GB', 'NVIDIA T4 16 GB', 'neu',
 'https://www.nvidia.com/en-eu/data-center/tesla-t4/', 'https://www.nvidia.com/en-eu/data-center/tesla-t4/', 'rb',
 [('k_arch', 'Turing'), ('k_mem', '16 GB GDDR6'), ('k_if', 'PCIe 3.0 x16'), ('k_pow', '70 W'), ('k_form', K_FLACH1)],
 [('g_gpu', [('arch', 'NVIDIA Turing'), ('cuda', z('2.560', '2,560')), ('tensor', '320'), ('rt', '40')]),
  ('g_leist', [('FP32', z('8,1 TFLOPS', '8.1 TFLOPS')), (('FP16 / FP32 gemischt', 'Mixed FP16 / FP32', 'Μικτή FP16 / FP32'), '65 TFLOPS'),
               ('INT8', '130 TOPS'), ('INT4', '260 TOPS')]),
  ('g_mem', [('mem', ('16 GB GDDR6 mit ECC', '16 GB GDDR6 with ECC', '16 GB GDDR6 με ECC')), ('busw', ('256 Bit', '256-bit', '256 bit')),
            ('bw', ('bis 320 GB/s', 'up to 320 GB/s', 'έως 320 GB/s'))]),
  ('g_bau', [('if', 'PCIe 3.0 x16'), ('form', FLACH1), ('cool', PASSIV), ('power', '70 W'), ('pconn', NUR_SLOT), ('out', KEINE)])],
 {'de': T(
   ueberblick='Die NVIDIA T4 ist eine bewährte Inferenzkarte der Turing-Generation: flach, ein Steckplatz, 70 Watt, passiv gekühlt. 16 GB Grafikspeicher mit ECC und 320 Tensor-Kerne machen sie zu einer wirtschaftlichen Wahl für Inferenz, Videoanalyse und virtuelle Desktops in bestehenden Servern.',
   einsatz=['KI-Inferenz mit INT8 und FP16', 'Videoanalyse mit vielen gleichzeitigen Datenströmen',
            'Virtuelle Desktops über NVIDIA vGPU, Profile von 1 bis 16 GB', 'Günstiger Einstieg in die GPU-Beschleunigung bestehender Server'],
   auswahl=[('Steckplatz', 'Die T4 braucht einen freien Steckplatz PCIe x16 in flacher oder voller Bauhöhe; PCIe 3.0 genügt. Nennen Sie uns Ihr Servermodell — wir prüfen vor dem Angebot, ob die Karte passt.'),
            ('Kühlung', 'Die Karte hat keinen eigenen Lüfter. Sie ist für den gerichteten Luftstrom eines Servers gebaut; in einem Arbeitsplatzrechner ohne passende Belüftung wird sie zu heiß.'),
            ('Strom', 'Mit 70 Watt versorgt der Steckplatz die Karte allein — ein zusätzliches Stromkabel ist nicht nötig.'),
            ('Einordnung', 'Neuere Formate wie BF16 oder FP8 beherrscht die T4 nicht. Brauchen Sie diese, ist die L4 die passende Karte im selben Format.')]),
  'en': T(
   ueberblick='The NVIDIA T4 is a proven inference card from the Turing generation: low profile, single slot, 70 watts, passively cooled. 16 GB of graphics memory with ECC and 320 Tensor Cores make it an economical choice for inference, video analytics and virtual desktops in existing servers.',
   einsatz=['AI inference with INT8 and FP16', 'Video analytics with many simultaneous streams',
            'Virtual desktops via NVIDIA vGPU, profiles from 1 to 16 GB', 'An affordable way to add GPU acceleration to existing servers'],
   auswahl=[('Slot', 'The T4 needs a free PCIe x16 slot, low profile or full height; PCIe 3.0 is sufficient. Tell us your server model — we check before the quotation whether the card fits.'),
            ('Cooling', 'The card has no fan of its own. It is built for the directed airflow of a server; in a workstation without suitable ventilation it will overheat.'),
            ('Power', 'At 70 watts, the slot alone powers the card — no additional power cable is needed.'),
            ('Positioning', 'The T4 does not support newer formats such as BF16 or FP8. If you need them, the L4 is the right card in the same form factor.')]),
  'el': T(
   ueberblick='Η NVIDIA T4 είναι μια δοκιμασμένη κάρτα inference της γενιάς Turing: χαμηλό προφίλ, μία υποδοχή, 70 watt, παθητική ψύξη. Τα 16 GB μνήμης γραφικών με ECC και οι 320 πυρήνες Tensor την κάνουν οικονομική επιλογή για inference, ανάλυση βίντεο και εικονικά desktops σε υπάρχοντες διακομιστές.',
   einsatz=['AI inference με INT8 και FP16', 'Ανάλυση βίντεο με πολλές ταυτόχρονες ροές',
            'Εικονικά desktops μέσω NVIDIA vGPU, προφίλ από 1 έως 16 GB', 'Οικονομική αφετηρία για επιτάχυνση GPU σε υπάρχοντες διακομιστές'],
   auswahl=[('Υποδοχή', 'Η T4 χρειάζεται μια ελεύθερη υποδοχή PCIe x16, χαμηλού ή πλήρους ύψους· αρκεί PCIe 3.0. Πείτε μας το μοντέλο του διακομιστή σας — ελέγχουμε πριν από την προσφορά αν η κάρτα ταιριάζει.'),
            ('Ψύξη', 'Η κάρτα δεν έχει δικό της ανεμιστήρα. Είναι σχεδιασμένη για την κατευθυνόμενη ροή αέρα ενός διακομιστή· σε σταθμό εργασίας χωρίς κατάλληλο αερισμό υπερθερμαίνεται.'),
            ('Τροφοδοσία', 'Με 70 watt, η υποδοχή τροφοδοτεί μόνη της την κάρτα — δεν χρειάζεται πρόσθετο καλώδιο ρεύματος.'),
            ('Κατάταξη', 'Η T4 δεν υποστηρίζει νεότερες μορφές όπως BF16 ή FP8. Αν τις χρειάζεστε, η L4 είναι η κατάλληλη κάρτα στην ίδια μορφή.')])})

# ------------------------------------------------------------ 59104 RTX PRO 6000 Server Edition
K['59104'] = karte('59104', 'RTX PRO 6000 Blackwell Server Edition', 'NVIDIA RTX PRO 6000 Blackwell Server Edition 96 GB', 'neu',
 'https://www.nvidia.com/en-in/data-center/rtx-pro-6000-blackwell-server-edition/',
 'https://www.nvidia.com/en-in/data-center/rtx-pro-6000-blackwell-server-edition/', 'rb',
 [('k_arch', 'Blackwell'), ('k_mem', '96 GB GDDR7'), ('k_if', 'PCIe 5.0 x16'), ('k_pow', '400–600 W'), ('k_form', K_2VOLL)],
 [('g_gpu', [('arch', 'NVIDIA Blackwell'), ('cuda', CUDA_BW), ('tensor', G5), ('rt', R4), ('mig', MIG4)]),
  ('g_leist', [('FP32', '120 TFLOPS')]),
  ('g_sp', [('mem', ECC96), ('busw', ('512 Bit', '512-bit', '512 bit')), ('bw', z('1.597 GB/s', '1,597 GB/s')),
            ('video', ('4 Encoder, 4 Decoder, 4 JPEG-Decoder', '4 encoders, 4 decoders, 4 JPEG decoders', '4 κωδικοποιητές, 4 αποκωδικοποιητές, 4 αποκωδικοποιητές JPEG'))]),
  ('g_bau', [('if', 'PCIe 5.0 x16'), ('form', ('2 Steckplätze, volle Höhe und Länge', '2 slots, full height and length', '2 υποδοχές, πλήρες ύψος και μήκος')),
             ('mass', z('11,2 × 26,7 cm', '11.2 × 26.7 cm')), ('cool', PASSIV),
             ('power', ('400–600 W, einstellbar', '400–600 W, configurable', '400–600 W, ρυθμιζόμενη')), ('pconn', PIN16)])],
 {'de': T(
   ueberblick='Die NVIDIA RTX PRO 6000 Blackwell Server Edition ist die stärkste Karte dieser Reihe für Rechenzentren. 96 GB GDDR7 mit ECC, 24.064 CUDA-Kerne und Tensor-Kerne der fünften Generation mit FP4 machen sie geeignet für große Sprachmodelle, generative KI, Simulation und Rendering. Sie ist passiv gekühlt und für Server mit starkem Luftstrom gebaut; ihre Leistungsaufnahme lässt sich zwischen 400 und 600 Watt einstellen. Per MIG lässt sie sich in bis zu vier getrennte Instanzen mit je 24 GB aufteilen.',
   einsatz=['Inferenz großer Sprachmodelle auf eigener Hardware', 'Feinabstimmung (Fine-Tuning) von KI-Modellen',
            'Rendering, Simulation und digitale Zwillinge', 'Mehrere Anwender oder Dienste auf einer Karte über MIG'],
   auswahl=[('Server', 'Die Karte braucht einen Server, der für passive Karten dieser Leistungsklasse ausgelegt ist: Steckplatz PCIe x16 in voller Höhe und Länge, zwei Steckplätze breit — PCIe 5.0 für die volle Bandbreite. Nennen Sie uns Ihr Servermodell — wir prüfen die Passung vor dem Angebot.'),
            ('Strom', 'Bis zu 600 Watt über einen 16-poligen Anschluss (PCIe CEM5). Netzteile und Stromkabel des Servers müssen dafür ausgelegt sein.'),
            ('Kühlung', 'Die Kühlung übernimmt der Luftstrom des Servers. In Arbeitsplatzrechnern ist die Karte nicht einsetzbar — dafür gibt es die Workstation Edition und die Max-Q Workstation Edition.'),
            ('Software', 'Treiber und CUDA nutzen Sie ohne Zusatzlizenz. Für den Betrieb im Rechenzentrum bietet NVIDIA die Software NVIDIA AI Enterprise an; sie wird gesondert lizenziert.')]),
  'en': T(
   ueberblick='The NVIDIA RTX PRO 6000 Blackwell Server Edition is the most powerful card in this range for data centres. 96 GB of GDDR7 with ECC, 24,064 CUDA cores and fifth-generation Tensor Cores with FP4 make it suitable for large language models, generative AI, simulation and rendering. It is passively cooled and built for servers with strong airflow; its power consumption can be set between 400 and 600 watts. With MIG it can be split into up to four isolated instances of 24 GB each.',
   einsatz=['Inference of large language models on your own hardware', 'Fine-tuning of AI models',
            'Rendering, simulation and digital twins', 'Several users or services on one card via MIG'],
   auswahl=[('Server', 'The card needs a server designed for passive cards of this power class: a full-height, full-length PCIe x16 slot, two slots wide — PCIe 5.0 for full bandwidth. Tell us your server model — we check the fit before the quotation.'),
            ('Power', 'Up to 600 watts via one 16-pin connector (PCIe CEM5). The server’s power supplies and cabling must be rated for this.'),
            ('Cooling', 'Cooling is provided by the server’s airflow. The card cannot be used in workstations — the Workstation Edition and the Max-Q Workstation Edition exist for that.'),
            ('Software', 'You use the driver and CUDA without an additional license. For data-centre operation NVIDIA offers NVIDIA AI Enterprise, which is licensed separately.')]),
  'el': T(
   ueberblick='Η NVIDIA RTX PRO 6000 Blackwell Server Edition είναι η ισχυρότερη κάρτα αυτής της σειράς για κέντρα δεδομένων. Τα 96 GB GDDR7 με ECC, οι 24.064 πυρήνες CUDA και οι πυρήνες Tensor πέμπτης γενιάς με FP4 την κάνουν κατάλληλη για μεγάλα γλωσσικά μοντέλα, παραγωγική τεχνητή νοημοσύνη, προσομοίωση και rendering. Έχει παθητική ψύξη και είναι σχεδιασμένη για διακομιστές με ισχυρή ροή αέρα· η κατανάλωσή της ρυθμίζεται μεταξύ 400 και 600 watt. Με MIG χωρίζεται σε έως τέσσερα απομονωμένα στιγμιότυπα των 24 GB.',
   einsatz=['Inference μεγάλων γλωσσικών μοντέλων σε δικό σας εξοπλισμό', 'Fine-tuning μοντέλων τεχνητής νοημοσύνης',
            'Rendering, προσομοίωση και ψηφιακά δίδυμα', 'Πολλοί χρήστες ή υπηρεσίες σε μία κάρτα μέσω MIG'],
   auswahl=[('Διακομιστής', 'Η κάρτα χρειάζεται διακομιστή σχεδιασμένο για παθητικές κάρτες αυτής της κατηγορίας ισχύος: υποδοχή PCIe x16 πλήρους ύψους και μήκους, πλάτους δύο υποδοχών — PCIe 5.0 για πλήρες εύρος ζώνης. Πείτε μας το μοντέλο του διακομιστή σας — ελέγχουμε τη συμβατότητα πριν από την προσφορά.'),
            ('Τροφοδοσία', 'Έως 600 watt μέσω ενός συνδέσμου 16 ακίδων (PCIe CEM5). Τα τροφοδοτικά και η καλωδίωση του διακομιστή πρέπει να είναι διαστασιολογημένα γι’ αυτό.'),
            ('Ψύξη', 'Την ψύξη αναλαμβάνει η ροή αέρα του διακομιστή. Σε σταθμούς εργασίας η κάρτα δεν χρησιμοποιείται — γι’ αυτό υπάρχουν η Workstation Edition και η Max-Q Workstation Edition.'),
            ('Λογισμικό', 'Τον οδηγό και το CUDA τα χρησιμοποιείτε χωρίς πρόσθετη άδεια. Για λειτουργία σε κέντρο δεδομένων η NVIDIA προσφέρει το NVIDIA AI Enterprise, που αδειοδοτείται χωριστά.')])})

# ------------------------------------------------------------ 59105 RTX PRO 6000 Workstation Edition
K['59105'] = karte('59105', 'RTX PRO 6000 Blackwell Workstation Edition', 'NVIDIA RTX PRO 6000 Blackwell Workstation Edition 96 GB', 'neu',
 'https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/',
 'https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/', 'pg',
 [('k_arch', 'Blackwell'), ('k_mem', '96 GB GDDR7'), ('k_if', 'PCIe 5.0 x16'), ('k_pow', '600 W'), ('k_form', K_2VOLL)],
 [('g_gpu', [('arch', 'NVIDIA Blackwell'), ('cuda', CUDA_BW), ('tensor', G5), ('rt', R4), ('mig', MIG4)]),
  ('g_leist', [(('KI-Leistung', 'AI performance', 'Απόδοση AI'), z('4.000 AI TOPS', '4,000 AI TOPS'))]),
  ('g_sp', [('mem', ECC96), ('busw', ('512 Bit', '512-bit', '512 bit')), ('bw', z('1.792 GB/s', '1,792 GB/s')), ('video', VID_BW)]),
  ('g_bau', [('if', 'PCIe 5.0 x16'), ('form', ('2 Steckplätze', '2 slots', '2 υποδοχές')), ('mass', z('13,7 × 30,5 cm', '13.7 × 30.5 cm')),
             ('cool', ('aktiv, „Double Flow-Through“', 'active, “double flow-through”', 'ενεργή, «double flow-through»')),
             ('power', '600 W'), ('pconn', ('1 × 16-polig', '1 × 16-pin', '1 × 16 ακίδων')), ('out', DP21)])],
 {'de': T(
   ueberblick='Die NVIDIA RTX PRO 6000 Blackwell Workstation Edition ist die leistungsstärkste Karte der Reihe für Arbeitsplatzrechner. Sie bringt 96 GB GDDR7 mit ECC, 1.792 GB/s Speicherbandbreite und Tensor-Kerne der fünften Generation mit und nutzt bis zu 600 Watt. Damit bearbeitet sie große KI-Modelle, Simulationen und anspruchsvolles Rendering direkt am Arbeitsplatz — ohne Umweg über die Cloud.',
   einsatz=['Entwicklung und lokale Ausführung großer KI-Modelle', 'Fotorealistisches Rendering und Visualisierung',
            'Simulation und Datenanalyse mit großen Datensätzen', 'Videoproduktion mit vier Encodern und vier Decodern'],
   auswahl=[('Gehäuse', 'Die Karte ist zwei Steckplätze breit, 13,7 cm hoch und 30,5 cm lang. Prüfen Sie den Platz im Gehäuse — oder nennen Sie uns Ihr Modell, wir prüfen die Passung vor dem Angebot.'),
            ('Kühlung', 'Die Lüfter führen die Luft durch die Karte hindurch („Double Flow-Through“), die warme Luft bleibt im Gehäuse. Das Gehäuse braucht deshalb eine gute Belüftung. Für mehrere Karten nebeneinander ist die Max-Q Workstation Edition gedacht.'),
            ('Strom', 'Bis zu 600 Watt über einen 16-poligen Anschluss. Planen Sie ein Netzteil mit ausreichender Reserve und passendem Kabel ein.'),
            ('Bildschirme', 'Vier DisplayPort-2.1-Anschlüsse für hochauflösende Bildschirme.')]),
  'en': T(
   ueberblick='The NVIDIA RTX PRO 6000 Blackwell Workstation Edition is the most powerful card in the range for workstations. It brings 96 GB of GDDR7 with ECC, 1,792 GB/s of memory bandwidth and fifth-generation Tensor Cores, and draws up to 600 watts. That lets it handle large AI models, simulations and demanding rendering right at the desk — without going through the cloud.',
   einsatz=['Developing and running large AI models locally', 'Photorealistic rendering and visualisation',
            'Simulation and data analysis with large data sets', 'Video production with four encoders and four decoders'],
   auswahl=[('Chassis', 'The card is two slots wide, 13.7 cm high and 30.5 cm long. Check the space in your chassis — or tell us your model and we check the fit before the quotation.'),
            ('Cooling', 'The fans move air through the card (“double flow-through”), and the warm air stays inside the chassis. The chassis therefore needs good ventilation. For several cards side by side, the Max-Q Workstation Edition is the intended choice.'),
            ('Power', 'Up to 600 watts via one 16-pin connector. Plan for a power supply with sufficient headroom and a matching cable.'),
            ('Displays', 'Four DisplayPort 2.1 connectors for high-resolution displays.')]),
  'el': T(
   ueberblick='Η NVIDIA RTX PRO 6000 Blackwell Workstation Edition είναι η ισχυρότερη κάρτα της σειράς για σταθμούς εργασίας. Διαθέτει 96 GB GDDR7 με ECC, εύρος ζώνης μνήμης 1.792 GB/s και πυρήνες Tensor πέμπτης γενιάς, με κατανάλωση έως 600 watt. Έτσι επεξεργάζεται μεγάλα μοντέλα AI, προσομοιώσεις και απαιτητικό rendering απευθείας στον σταθμό εργασίας — χωρίς παράκαμψη μέσω cloud.',
   einsatz=['Ανάπτυξη και τοπική εκτέλεση μεγάλων μοντέλων AI', 'Φωτορεαλιστικό rendering και οπτικοποίηση',
            'Προσομοίωση και ανάλυση δεδομένων με μεγάλα σύνολα δεδομένων', 'Παραγωγή βίντεο με τέσσερις κωδικοποιητές και τέσσερις αποκωδικοποιητές'],
   auswahl=[('Θήκη', 'Η κάρτα έχει πλάτος δύο υποδοχών, ύψος 13,7 cm και μήκος 30,5 cm. Ελέγξτε τον χώρο στη θήκη — ή πείτε μας το μοντέλο σας και ελέγχουμε τη συμβατότητα πριν από την προσφορά.'),
            ('Ψύξη', 'Οι ανεμιστήρες οδηγούν τον αέρα μέσα από την κάρτα («double flow-through») και ο ζεστός αέρας μένει μέσα στη θήκη. Γι’ αυτό η θήκη χρειάζεται καλό αερισμό. Για πολλές κάρτες δίπλα-δίπλα προορίζεται η Max-Q Workstation Edition.'),
            ('Τροφοδοσία', 'Έως 600 watt μέσω ενός συνδέσμου 16 ακίδων. Προβλέψτε τροφοδοτικό με επαρκές περιθώριο και κατάλληλο καλώδιο.'),
            ('Οθόνες', 'Τέσσερις υποδοχές DisplayPort 2.1 για οθόνες υψηλής ανάλυσης.')])})

# ------------------------------------------------------------ 59109 RTX PRO 6000 Max-Q
K['59109'] = karte('59109', 'RTX PRO 6000 Blackwell Max-Q Workstation Edition', 'NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition 96 GB', 'neu',
 'https://www.nvidia.com/en-eu/products/workstations/professional-desktop-gpus/rtx-pro-6000-max-q/',
 'https://www.nvidia.com/en-eu/products/workstations/professional-desktop-gpus/rtx-pro-6000-max-q/', 'pg',
 [('k_arch', 'Blackwell'), ('k_mem', '96 GB GDDR7'), ('k_if', 'PCIe 5.0 x16'), ('k_pow', '300 W'), ('k_form', K_2VOLL)],
 [('g_gpu', [('arch', 'NVIDIA Blackwell'), ('cuda', CUDA_BW), ('tensor', G5), ('rt', R4), ('mig', MIG4)]),
  ('g_sp', [('mem', ECC96), ('bw', z('1.792 GB/s', '1,792 GB/s')),
            ('video', ('Encoder der 9. und Decoder der 6. Generation, mit 4:2:2', '9th-generation encoders and 6th-generation decoders, with 4:2:2',
                       'κωδικοποιητές 9ης και αποκωδικοποιητές 6ης γενιάς, με 4:2:2'))]),
  ('g_bau', [('if', 'PCIe 5.0 x16'), ('form', ('2 Steckplätze', '2 slots', '2 υποδοχές')), ('mass', z('11,2 × 26,7 cm', '11.2 × 26.7 cm')),
             ('cool', ('aktiv, Gebläse', 'active, blower', 'ενεργή, φυσητήρας')), ('power', '300 W'),
             ('pconn', ('1 × 16-polig', '1 × 16-pin', '1 × 16 ακίδων')), ('out', DP21)])],
 {'de': T(
   ueberblick='Die NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition hat denselben Grafikprozessor und dieselben 96 GB GDDR7 wie die Workstation Edition, begrenzt die Leistungsaufnahme aber auf 300 Watt. Ihr Gebläse führt die warme Luft hinten aus dem Gehäuse. So lassen sich bis zu vier Karten in einem Arbeitsplatzrechner betreiben — mit zusammen bis zu 384 GB Grafikspeicher.',
   einsatz=['Mehrere Karten in einem Rechner für große KI-Modelle', 'Verteiltes Rendering und Datenmodellierung',
            'KI-Training und Inferenz mit mehreren Instanzen (MIG)', 'Arbeitsplätze mit begrenzter Stromversorgung oder Kühlung'],
   auswahl=[('Mehrere Karten', 'Bis zu vier Karten passen in einen dafür ausgelegten Arbeitsplatzrechner. Prüfen Sie, ob genügend Steckplätze PCIe x16 frei sind — jede Karte belegt zwei Steckplatzbreiten.'),
            ('Gehäuse', 'Die Karte ist zwei Steckplätze breit, 11,2 cm hoch und 26,7 cm lang. Nennen Sie uns Ihr Modell — wir prüfen die Passung vor dem Angebot.'),
            ('Strom', 'Bis zu 300 Watt je Karte über einen 16-poligen Anschluss. Bei vier Karten braucht das Netzteil entsprechend Reserve.'),
            ('Bildschirme', 'Vier DisplayPort-2.1-Anschlüsse für hochauflösende Bildschirme.')]),
  'en': T(
   ueberblick='The NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition has the same graphics processor and the same 96 GB of GDDR7 as the Workstation Edition, but limits power consumption to 300 watts. Its blower exhausts the warm air out of the back of the chassis. This allows up to four cards in one workstation — with up to 384 GB of graphics memory combined.',
   einsatz=['Several cards in one system for large AI models', 'Distributed rendering and data modelling',
            'AI training and inference with multiple instances (MIG)', 'Workstations with limited power or cooling'],
   auswahl=[('Several cards', 'Up to four cards fit into a workstation designed for them. Check that enough PCIe x16 slots are free — each card takes up two slot widths.'),
            ('Chassis', 'The card is two slots wide, 11.2 cm high and 26.7 cm long. Tell us your model — we check the fit before the quotation.'),
            ('Power', 'Up to 300 watts per card via one 16-pin connector. With four cards, the power supply needs corresponding headroom.'),
            ('Displays', 'Four DisplayPort 2.1 connectors for high-resolution displays.')]),
  'el': T(
   ueberblick='Η NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition έχει τον ίδιο επεξεργαστή γραφικών και τα ίδια 96 GB GDDR7 με τη Workstation Edition, αλλά περιορίζει την κατανάλωση στα 300 watt. Ο φυσητήρας της βγάζει τον ζεστό αέρα από το πίσω μέρος της θήκης. Έτσι λειτουργούν έως τέσσερις κάρτες σε έναν σταθμό εργασίας — με συνολικά έως 384 GB μνήμης γραφικών.',
   einsatz=['Πολλές κάρτες σε ένα σύστημα για μεγάλα μοντέλα AI', 'Κατανεμημένο rendering και μοντελοποίηση δεδομένων',
            'Εκπαίδευση AI και inference με πολλά στιγμιότυπα (MIG)', 'Σταθμοί εργασίας με περιορισμένη τροφοδοσία ή ψύξη'],
   auswahl=[('Πολλές κάρτες', 'Έως τέσσερις κάρτες χωρούν σε σταθμό εργασίας σχεδιασμένο γι’ αυτό. Ελέγξτε ότι υπάρχουν αρκετές ελεύθερες υποδοχές PCIe x16 — κάθε κάρτα καταλαμβάνει πλάτος δύο υποδοχών.'),
            ('Θήκη', 'Η κάρτα έχει πλάτος δύο υποδοχών, ύψος 11,2 cm και μήκος 26,7 cm. Πείτε μας το μοντέλο σας — ελέγχουμε τη συμβατότητα πριν από την προσφορά.'),
            ('Τροφοδοσία', 'Έως 300 watt ανά κάρτα μέσω ενός συνδέσμου 16 ακίδων. Με τέσσερις κάρτες το τροφοδοτικό χρειάζεται αντίστοιχο περιθώριο.'),
            ('Οθόνες', 'Τέσσερις υποδοχές DisplayPort 2.1 για οθόνες υψηλής ανάλυσης.')])})

# ------------------------------------------------------------ 59106 RTX A5000
K['59106'] = karte('59106', 'RTX A5000 24 GB', 'NVIDIA RTX A5000 24 GB', 'neu',
 'https://www.nvidia.com/en-us/products/workstations/rtx-a5000/', 'https://www.nvidia.com/en-us/products/workstations/rtx-a5000/', 'pg',
 [('k_arch', 'Ampere'), ('k_mem', '24 GB GDDR6'), ('k_if', 'PCIe 4.0 x16'), ('k_pow', '230 W'), ('k_form', K_2VOLL)],
 [('g_gpu', [('arch', 'NVIDIA Ampere'), ('cuda', z('8.192', '8,192')), ('tensor', GEN('256', 0)), ('rt', GEN('64', 1))]),
  ('g_leist', [('FP32', z('27,8 TFLOPS', '27.8 TFLOPS')), (('RT-Kerne', 'RT Cores', 'Πυρήνες RT'), z('54,2 TFLOPS', '54.2 TFLOPS')),
               (('Tensor', 'Tensor', 'Tensor'), z('222,2 TFLOPS mit Sparsity', '222.2 TFLOPS with sparsity') if False else
                ('222,2 TFLOPS mit Sparsity', '222.2 TFLOPS with sparsity', '222,2 TFLOPS με sparsity'))]),
  ('g_sp', [('mem', ('24 GB GDDR6 mit ECC', '24 GB GDDR6 with ECC', '24 GB GDDR6 με ECC')), ('busw', ('384 Bit', '384-bit', '384 bit')), ('bw', '768 GB/s'),
            ('video', ('mit AV1-Dekodierung', 'with AV1 decode', 'με αποκωδικοποίηση AV1'))]),
  ('g_bau', [('if', 'PCIe 4.0 x16'), ('form', ('2 Steckplätze, volle Höhe', '2 slots, full height', '2 υποδοχές, πλήρες ύψος')),
             ('mass', z('11,2 × 26,7 cm', '11.2 × 26.7 cm')), ('cool', AKTIV), ('power', '230 W'),
             ('pconn', ('1 × 8-polig PCIe', '1 × 8-pin PCIe', '1 × 8 ακίδων PCIe')),
             ('nvlink', ('2 Karten koppelbar, Brücke separat', 'two cards can be linked, bridge sold separately', 'σύνδεση 2 καρτών, γέφυρα χωριστά')),
             ('out', ('4 × DisplayPort 1.4a', '4 × DisplayPort 1.4a', '4 × DisplayPort 1.4a'))])],
 {'de': T(
   ueberblick='Die NVIDIA RTX A5000 ist eine Profi-Grafikkarte der Ampere-Generation für anspruchsvolle Arbeitsplätze. 24 GB GDDR6 mit ECC, 8.192 CUDA-Kerne sowie RT- und Tensor-Kerne beschleunigen Konstruktion, Rendering und KI-Aufgaben. Mit 230 Watt bleibt sie im üblichen Rahmen für Arbeitsplatzrechner; zwei Karten lassen sich per NVLink koppeln.',
   einsatz=['CAD, Konstruktion und Simulation', 'Rendering und Visualisierung mit Raytracing',
            'KI-Entwicklung und Inferenz am Arbeitsplatz', 'Virtuelle Arbeitsplätze über NVIDIA vGPU'],
   auswahl=[('Gehäuse', 'Die Karte ist zwei Steckplätze breit, 11,2 cm hoch und 26,7 cm lang und braucht einen Steckplatz PCIe x16. Nennen Sie uns Ihr Modell — wir prüfen die Passung vor dem Angebot.'),
            ('Strom', 'Bis zu 230 Watt; neben dem Steckplatz braucht die Karte einen 8-poligen PCIe-Stromanschluss vom Netzteil.'),
            ('NVLink', 'Zwei A5000 lassen sich über eine NVLink-Brücke koppeln. Das lohnt sich nur, wenn Ihre Anwendung NVLink unterstützt; die Brücke ist nicht im Lieferumfang.'),
            ('Bildschirme', 'Vier DisplayPort-1.4a-Anschlüsse. Wird die Karte mit NVIDIA vGPU betrieben, sind die Bildschirmausgänge abgeschaltet.')]),
  'en': T(
   ueberblick='The NVIDIA RTX A5000 is an Ampere-generation professional graphics card for demanding workstations. 24 GB of GDDR6 with ECC, 8,192 CUDA cores plus RT and Tensor Cores accelerate design, rendering and AI tasks. At 230 watts it stays within the usual range for workstations; two cards can be linked via NVLink.',
   einsatz=['CAD, design engineering and simulation', 'Rendering and visualisation with ray tracing',
            'AI development and inference at the desk', 'Virtual workstations via NVIDIA vGPU'],
   auswahl=[('Chassis', 'The card is two slots wide, 11.2 cm high and 26.7 cm long and needs a PCIe x16 slot. Tell us your model — we check the fit before the quotation.'),
            ('Power', 'Up to 230 watts; in addition to the slot, the card needs an 8-pin PCIe power connector from the power supply.'),
            ('NVLink', 'Two A5000 cards can be linked with an NVLink bridge. This only pays off if your application supports NVLink; the bridge is not included.'),
            ('Displays', 'Four DisplayPort 1.4a connectors. When the card runs with NVIDIA vGPU, the display outputs are disabled.')]),
  'el': T(
   ueberblick='Η NVIDIA RTX A5000 είναι επαγγελματική κάρτα γραφικών της γενιάς Ampere για απαιτητικούς σταθμούς εργασίας. Τα 24 GB GDDR6 με ECC, οι 8.192 πυρήνες CUDA και οι πυρήνες RT και Tensor επιταχύνουν σχεδιασμό, rendering και εργασίες AI. Με 230 watt μένει στο συνηθισμένο εύρος για σταθμούς εργασίας· δύο κάρτες συνδέονται μέσω NVLink.',
   einsatz=['CAD, μηχανολογικός σχεδιασμός και προσομοίωση', 'Rendering και οπτικοποίηση με ray tracing',
            'Ανάπτυξη AI και inference στον σταθμό εργασίας', 'Εικονικοί σταθμοί εργασίας μέσω NVIDIA vGPU'],
   auswahl=[('Θήκη', 'Η κάρτα έχει πλάτος δύο υποδοχών, ύψος 11,2 cm και μήκος 26,7 cm και χρειάζεται υποδοχή PCIe x16. Πείτε μας το μοντέλο σας — ελέγχουμε τη συμβατότητα πριν από την προσφορά.'),
            ('Τροφοδοσία', 'Έως 230 watt· εκτός από την υποδοχή, η κάρτα χρειάζεται σύνδεσμο τροφοδοσίας PCIe 8 ακίδων από το τροφοδοτικό.'),
            ('NVLink', 'Δύο A5000 συνδέονται με γέφυρα NVLink. Αξίζει μόνο αν η εφαρμογή σας υποστηρίζει NVLink· η γέφυρα δεν περιλαμβάνεται.'),
            ('Οθόνες', 'Τέσσερις υποδοχές DisplayPort 1.4a. Όταν η κάρτα λειτουργεί με NVIDIA vGPU, οι έξοδοι οθόνης είναι απενεργοποιημένες.')])})

# ------------------------------------------------------------ 59107 RTX A400
K['59107'] = karte('59107', 'RTX A400 4 GB', 'NVIDIA RTX A400 4 GB', 'neu',
 'https://www.nvidia.com/en-us/products/workstations/rtx-a400/', 'https://www.nvidia.com/en-us/products/workstations/rtx-a400/', 'pg',
 [('k_arch', 'Ampere'), ('k_mem', '4 GB GDDR6'), ('k_if', 'PCIe 4.0 x8'), ('k_pow', '50 W'), ('k_form', K_FLACH1)],
 [('g_gpu', [('arch', 'NVIDIA Ampere'), ('cuda', '768'), ('tensor', GEN('24', 0)), ('rt', GEN('6', 1))]),
  ('g_leist', [('FP32', z('2,7 TFLOPS', '2.7 TFLOPS')), ('FP16 Tensor', ('21,7 TFLOPS mit Sparsity', '21.7 TFLOPS with sparsity', '21,7 TFLOPS με sparsity')),
               ('INT8 Tensor', ('43,3 TOPS mit Sparsity', '43.3 TOPS with sparsity', '43,3 TOPS με sparsity'))]),
  ('g_sp', [('mem', '4 GB GDDR6'), ('busw', ('64 Bit', '64-bit', '64 bit')), ('bw', '96 GB/s'),
            ('video', ('mit AV1-Dekodierung', 'with AV1 decode', 'με αποκωδικοποίηση AV1'))]),
  ('g_bau', [('if', ('PCIe 4.0 x8, Kontaktleiste in voller Länge', 'PCIe 4.0 x8, full-length connector', 'PCIe 4.0 x8, πλήρους μήκους')),
             ('form', FLACH1), ('mass', z('6,9 × 16,3 cm', '6.9 × 16.3 cm')), ('cool', AKTIV), ('power', '50 W'), ('pconn', NUR_SLOT),
             ('out', ('4 × Mini-DisplayPort 1.4a', '4 × Mini DisplayPort 1.4a', '4 × Mini DisplayPort 1.4a'))])],
 {'de': T(
   ueberblick='Die NVIDIA RTX A400 ist der Einstieg in die RTX-Profigrafik. Flach, auf einem Steckplatz und mit nur 50 Watt bringt sie Raytracing- und Tensor-Kerne in kompakte Arbeitsplatzrechner. Vier Mini-DisplayPort-Anschlüsse steuern bis zu vier Bildschirme an.',
   einsatz=['CAD und Konstruktion im Einstiegsbereich', 'Arbeitsplätze mit bis zu vier Bildschirmen',
            'Kompakte Rechner mit wenig Platz und Strom', 'KI-gestützte Funktionen in Grafikanwendungen'],
   auswahl=[('Steckplatz', 'Die Karte ist mit PCIe 4.0 x8 angebunden, hat aber eine Kontaktleiste in voller Länge — sie braucht deshalb einen Steckplatz in x16-Länge.'),
            ('Bauform', 'Flach und einen Steckplatz breit. Ob das Slotblech in flacher oder voller Höhe geliefert wird, bestätigen wir im Angebot.'),
            ('Strom', 'Mit 50 Watt versorgt der Steckplatz die Karte allein — ein zusätzliches Stromkabel ist nicht nötig.'),
            ('Bildschirme', 'Vier Mini-DisplayPort-1.4a-Anschlüsse. Ob Adapter auf normale DisplayPort-Stecker beiliegen, bestätigen wir im Angebot.')]),
  'en': T(
   ueberblick='The NVIDIA RTX A400 is the entry point to RTX professional graphics. Low profile, single slot and at only 50 watts, it brings ray tracing and Tensor Cores to compact workstations. Four Mini DisplayPort connectors drive up to four displays.',
   einsatz=['Entry-level CAD and design engineering', 'Workstations with up to four displays',
            'Compact systems with little space and power', 'AI-assisted features in graphics applications'],
   auswahl=[('Slot', 'The card is connected via PCIe 4.0 x8 but has a full-length connector — so it needs a slot of x16 length.'),
            ('Form factor', 'Low profile and one slot wide. Whether the bracket is supplied in low-profile or full height, we confirm in the quotation.'),
            ('Power', 'At 50 watts, the slot alone powers the card — no additional power cable is needed.'),
            ('Displays', 'Four Mini DisplayPort 1.4a connectors. Whether adapters to standard DisplayPort are included, we confirm in the quotation.')]),
  'el': T(
   ueberblick='Η NVIDIA RTX A400 είναι η αφετηρία στα επαγγελματικά γραφικά RTX. Χαμηλού προφίλ, μίας υποδοχής και με μόλις 50 watt, φέρνει πυρήνες ray tracing και Tensor σε συμπαγείς σταθμούς εργασίας. Τέσσερις υποδοχές Mini DisplayPort οδηγούν έως τέσσερις οθόνες.',
   einsatz=['CAD και σχεδιασμός σε επίπεδο εισαγωγής', 'Σταθμοί εργασίας με έως τέσσερις οθόνες',
            'Συμπαγή συστήματα με λίγο χώρο και ισχύ', 'Λειτουργίες με υποστήριξη AI σε εφαρμογές γραφικών'],
   auswahl=[('Υποδοχή', 'Η κάρτα συνδέεται με PCIe 4.0 x8, αλλά έχει σύνδεσμο πλήρους μήκους — γι’ αυτό χρειάζεται υποδοχή μήκους x16.'),
            ('Μορφή', 'Χαμηλού προφίλ και πλάτους μίας υποδοχής. Αν το έλασμα στήριξης παραδίδεται χαμηλού ή πλήρους ύψους, το επιβεβαιώνουμε στην προσφορά.'),
            ('Τροφοδοσία', 'Με 50 watt, η υποδοχή τροφοδοτεί μόνη της την κάρτα — δεν χρειάζεται πρόσθετο καλώδιο ρεύματος.'),
            ('Οθόνες', 'Τέσσερις υποδοχές Mini DisplayPort 1.4a. Αν περιλαμβάνονται αντάπτορες για κανονικό DisplayPort, το επιβεβαιώνουμε στην προσφορά.')])})

# ------------------------------------------------------------ 59108 Quadro P620
K['59108'] = karte('59108', 'Quadro P620 2 GB', 'NVIDIA Quadro P620 2 GB', 'neu',
 'https://www.nvidia.com/content/dam/en-zz/Solutions/design-visualization/productspage/quadro/quadro-desktop/quadro-pascal-p620-data-sheet-a4-nv-704415-r1.pdf',
 'https://www.nvidia.com/content/dam/en-zz/Solutions/design-visualization/productspage/quadro/quadro-desktop/quadro-pascal-p620-data-sheet-a4-nv-704415-r1.pdf', 'pg',
 [('k_arch', 'Pascal'), ('k_mem', '2 GB GDDR5'), ('k_if', 'PCIe 3.0 x16'), ('k_pow', '40 W'), ('k_form', K_FLACH1)],
 [('g_gpu', [('arch', 'NVIDIA Pascal'), ('cuda', '512')]),
  ('g_leist', [('FP32', z('1,39 TFLOPS', '1.39 TFLOPS'))]),
  ('g_mem', [('mem', '2 GB GDDR5'), ('busw', ('128 Bit', '128-bit', '128 bit')), ('bw', ('bis 80 GB/s', 'up to 80 GB/s', 'έως 80 GB/s'))]),
  ('g_bau', [('if', 'PCIe 3.0 x16'), ('form', FLACH1), ('mass', z('6,9 × 14,5 cm', '6.9 × 14.5 cm')), ('cool', AKTIV), ('power', '40 W'),
             ('pconn', NUR_SLOT), ('out', ('4 × Mini-DisplayPort 1.4', '4 × Mini DisplayPort 1.4', '4 × Mini DisplayPort 1.4'))])],
 {'de': T(
   ueberblick='Die NVIDIA Quadro P620 ist eine kompakte Profi-Grafikkarte der Pascal-Generation für Büro- und Konstruktionsarbeitsplätze. Mit 512 CUDA-Kernen, 2 GB GDDR5 und nur 40 Watt steuert sie bis zu vier Bildschirme an, auch in 4K. Sie ist flach, belegt einen Steckplatz und braucht kein zusätzliches Stromkabel.',
   einsatz=['Büroarbeitsplätze mit mehreren Bildschirmen', '2D-CAD und einfache 3D-Konstruktion',
            'Leitstände und Anzeigetafeln', 'Kompakte Rechner mit wenig Platz und Strom'],
   auswahl=[('Steckplatz', 'Die P620 braucht einen freien Steckplatz PCIe x16. Ob das Slotblech in flacher oder voller Höhe geliefert wird, bestätigen wir im Angebot.'),
            ('Strom', 'Mit 40 Watt versorgt der Steckplatz die Karte allein — ein zusätzliches Stromkabel ist nicht nötig.'),
            ('Bildschirme', 'Vier Mini-DisplayPort-1.4-Anschlüsse, bis zu vier Bildschirme mit 4K bei 60 Hz. Ob Adapter beiliegen, bestätigen wir im Angebot.'),
            ('Einordnung', 'Für KI-Aufgaben oder Raytracing ist die P620 nicht gedacht — sie hat weder Tensor- noch RT-Kerne. Dafür eignen sich die RTX A400 oder größere Karten.')]),
  'en': T(
   ueberblick='The NVIDIA Quadro P620 is a compact Pascal-generation professional graphics card for office and design workstations. With 512 CUDA cores, 2 GB of GDDR5 and only 40 watts, it drives up to four displays, including 4K. It is low profile, occupies one slot and needs no additional power cable.',
   einsatz=['Office desks with several displays', '2D CAD and simple 3D design',
            'Control rooms and display boards', 'Compact systems with little space and power'],
   auswahl=[('Slot', 'The P620 needs a free PCIe x16 slot. Whether the bracket is supplied in low-profile or full height, we confirm in the quotation.'),
            ('Power', 'At 40 watts, the slot alone powers the card — no additional power cable is needed.'),
            ('Displays', 'Four Mini DisplayPort 1.4 connectors, up to four displays at 4K and 60 Hz. Whether adapters are included, we confirm in the quotation.'),
            ('Positioning', 'The P620 is not intended for AI tasks or ray tracing — it has neither Tensor nor RT Cores. The RTX A400 or larger cards suit those.')]),
  'el': T(
   ueberblick='Η NVIDIA Quadro P620 είναι συμπαγής επαγγελματική κάρτα γραφικών της γενιάς Pascal για σταθμούς γραφείου και σχεδιασμού. Με 512 πυρήνες CUDA, 2 GB GDDR5 και μόλις 40 watt οδηγεί έως τέσσερις οθόνες, και σε 4K. Είναι χαμηλού προφίλ, καταλαμβάνει μία υποδοχή και δεν χρειάζεται πρόσθετο καλώδιο ρεύματος.',
   einsatz=['Θέσεις γραφείου με πολλές οθόνες', '2D CAD και απλός 3D σχεδιασμός',
            'Αίθουσες ελέγχου και πίνακες προβολής', 'Συμπαγή συστήματα με λίγο χώρο και ισχύ'],
   auswahl=[('Υποδοχή', 'Η P620 χρειάζεται μια ελεύθερη υποδοχή PCIe x16. Αν το έλασμα στήριξης παραδίδεται χαμηλού ή πλήρους ύψους, το επιβεβαιώνουμε στην προσφορά.'),
            ('Τροφοδοσία', 'Με 40 watt, η υποδοχή τροφοδοτεί μόνη της την κάρτα — δεν χρειάζεται πρόσθετο καλώδιο ρεύματος.'),
            ('Οθόνες', 'Τέσσερις υποδοχές Mini DisplayPort 1.4, έως τέσσερις οθόνες 4K στα 60 Hz. Αν περιλαμβάνονται αντάπτορες, το επιβεβαιώνουμε στην προσφορά.'),
            ('Κατάταξη', 'Η P620 δεν προορίζεται για εργασίες AI ή ray tracing — δεν έχει ούτε πυρήνες Tensor ούτε RT. Γι’ αυτά ταιριάζουν η RTX A400 ή μεγαλύτερες κάρτες.')])})
