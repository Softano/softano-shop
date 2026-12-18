# -*- coding: utf-8 -*-
"""Baut die Beschreibung des DL360 Gen11 aus dem Geruest des DL360 Gen10 Plus.
   Jedes Muster muss GENAU EINMAL passen, sonst Abbruch."""
import json, re, sys

Q = json.load(open('nachher/51109.json'))['descriptionTranslated']

RAID = {
 'de': ('HPE Smart Array E208i-a, HPE Smart Array E208i-p, HPE Smart Array E208e-p (extern), '
        'HPE Smart Array P408i-a, HPE Smart Array P408i-p, HPE Smart Array P408e-p (extern), '
        'HPE Smart Array P816i-a, HPE MR216i-p Gen10 Plus, HPE MR416i-a Gen10 Plus, HPE MR416i-p Gen10 Plus',
        'Intel VROC, HPE Smart Array E208e-p SR Gen10 (extern), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
 'en': ('HPE Smart Array E208i-a, HPE Smart Array E208i-p, HPE Smart Array E208e-p (external), '
        'HPE Smart Array P408i-a, HPE Smart Array P408i-p, HPE Smart Array P408e-p (external), '
        'HPE Smart Array P816i-a, HPE MR216i-p Gen10 Plus, HPE MR416i-a Gen10 Plus, HPE MR416i-p Gen10 Plus',
        'Intel VROC, HPE Smart Array E208e-p SR Gen10 (external), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
 'el': ('HPE Smart Array E208i-a, HPE Smart Array E208i-p, HPE Smart Array E208e-p (εξωτερικό), '
        'HPE Smart Array P408i-a, HPE Smart Array P408i-p, HPE Smart Array P408e-p (εξωτερικό), '
        'HPE Smart Array P816i-a, HPE MR216i-p Gen10 Plus, HPE MR416i-a Gen10 Plus, HPE MR416i-p Gen10 Plus',
        'Intel VROC, HPE Smart Array E208e-p SR Gen10 (εξωτερικό), HPE MR216i-o Gen11, '
        'HPE MR216i-p Gen11, HPE MR408i-o Gen11, HPE MR416i-o Gen11, HPE MR416i-p Gen11, '
        'HPE SR932i-p Gen11'),
}

R = {
 'de': [
  RAID['de'],
  ('500 W Platinum, 800 W Platinum, 1.600 W Platinum, 1.800–2.200 W Titanium (nutzbar bis 1.600 W)',
   '500 W Platinum, 800 W Platinum, 800 W Titanium, 1.000 W Titanium, 1.600 W Platinum, 1.800–2.200 W Titanium'),
  ('NS204i-r, 2x NVMe M.2 SSD mit 480 GB', 'NS204i-u, 2x NVMe M.2 SSD mit 480 GB'),
  ('>3 Steckplätze PCIe 4.0<', '>3 Steckplätze PCIe 5.0<'),
  ('74,2 cm; 77,3 cm mit 3,5"-Einschüben', '75,3 cm; 77,3 cm mit 3,5"- oder EDSFF-Einschüben'),
  ('DDR4 RDIMM oder LRDIMM, bis 3200 MT/s, ECC', 'DDR5 RDIMM, bis 5600 MT/s, ECC'),
  ('>bis 40 je CPU<', '>bis 64 je CPU<'),
  ('>bis 2 TB (RDIMM)<', '>bis 4 TB (RDIMM)<'),
  ('>2 TB (RDIMM) · 8 TB (LRDIMM)<', '>4 TB (RDIMM) · 8 TB (3DS RDIMM)<'),
  ('32 Speicherbänke für bis zu 2 TB mit RDIMM-Bausteinen und bis zu 8 TB mit LRDIMM.',
   '32 Speicherbänke für bis zu 4 TB mit RDIMM-Bausteinen und bis zu 8 TB mit 3DS-RDIMM.'),
  ('3rd Generation Intel Xeon Scalable Processor Family, bis 40 Kerne je Prozessor',
   '4th and 5th Generation Intel Xeon Scalable Processor Family, bis 64 Kerne je Prozessor'),
  ('8× 2,5"  ·  SAS/SATA/SSD  ·  bis 122,88 TB', '8× 2,5"  ·  SAS/SATA/NVMe/U.3  ·  bis 122,88 TB'),
  ('4× 3,5"  ·  SAS/SATA/SSD  ·  bis 96 TB', '4× 3,5"  ·  SAS/SATA/SSD  ·  bis 104 TB'),
 ],
 'en': [
  RAID['en'],
  ('500 W Platinum, 800 W Platinum, 1,600 W Platinum, 1,800–2,200 W Titanium (usable up to 1,600 W)',
   '500 W Platinum, 800 W Platinum, 800 W Titanium, 1,000 W Titanium, 1,600 W Platinum, 1,800–2,200 W Titanium'),
  ('NS204i-r, 2x NVMe M.2 SSD with 480 GB', 'NS204i-u, 2x NVMe M.2 SSD with 480 GB'),
  ('>3 slots PCIe 4.0<', '>3 slots PCIe 5.0<'),
  ('74.2 cm; 77.3 cm with 3.5" bays', '75.3 cm; 77.3 cm with 3.5" or EDSFF bays'),
  ('DDR4 RDIMM or LRDIMM, up to 3200 MT/s, ECC', 'DDR5 RDIMM, up to 5600 MT/s, ECC'),
  ('>up to 40 per CPU<', '>up to 64 per CPU<'),
  ('>up to 2 TB (RDIMM)<', '>up to 4 TB (RDIMM)<'),
  ('>2 TB (RDIMM) · 8 TB (LRDIMM)<', '>4 TB (RDIMM) · 8 TB (3DS RDIMM)<'),
  ('32 memory slots for up to 2 TB with RDIMM modules and up to 8 TB with LRDIMM.',
   '32 memory slots for up to 4 TB with RDIMM modules and up to 8 TB with 3DS RDIMM.'),
  ('3rd Generation Intel Xeon Scalable Processor Family, up to 40 cores per processor',
   '4th and 5th Generation Intel Xeon Scalable Processor Family, up to 64 cores per processor'),
  ('8× 2.5"  ·  SAS/SATA/SSD  ·  up to 122.88 TB', '8× 2.5"  ·  SAS/SATA/NVMe/U.3  ·  up to 122.88 TB'),
  ('4× 3.5"  ·  SAS/SATA/SSD  ·  up to 96 TB', '4× 3.5"  ·  SAS/SATA/SSD  ·  up to 104 TB'),
 ],
 'el': [
  RAID['el'],
  ('500 W Platinum, 800 W Platinum, 1.600 W Platinum, 1.800–2.200 W Titanium (αξιοποιήσιμα έως 1.600 W)',
   '500 W Platinum, 800 W Platinum, 800 W Titanium, 1.000 W Titanium, 1.600 W Platinum, 1.800–2.200 W Titanium'),
  ('NS204i-r, 2x NVMe M.2 SSD με 480 GB', 'NS204i-u, 2x NVMe M.2 SSD με 480 GB'),
  ('>3 υποδοχές PCIe 4.0<', '>3 υποδοχές PCIe 5.0<'),
  ('74,2 cm; 77,3 cm με θέσεις 3,5"', '75,3 cm; 77,3 cm με θέσεις 3,5" ή EDSFF'),
  ('DDR4 RDIMM ή LRDIMM, έως 3200 MT/s, ECC', 'DDR5 RDIMM, έως 5600 MT/s, ECC'),
  ('>έως 40 ανά CPU<', '>έως 64 ανά CPU<'),
  ('>έως 2 TB (RDIMM)<', '>έως 4 TB (RDIMM)<'),
  ('>2 TB (RDIMM) · 8 TB (LRDIMM)<', '>4 TB (RDIMM) · 8 TB (3DS RDIMM)<'),
  ('32 υποδοχές μνήμης για έως 2 TB με μονάδες RDIMM και έως 8 TB με LRDIMM.',
   '32 υποδοχές μνήμης για έως 4 TB με μονάδες RDIMM και έως 8 TB με 3DS RDIMM.'),
  ('3rd Generation Intel Xeon Scalable Processor Family, έως 40 πυρήνες ανά επεξεργαστή',
   '4th and 5th Generation Intel Xeon Scalable Processor Family, έως 64 πυρήνες ανά επεξεργαστή'),
  ('8× 2,5"  ·  SAS/SATA/SSD  ·  έως 122,88 TB', '8× 2,5"  ·  SAS/SATA/NVMe/U.3  ·  έως 122,88 TB'),
  ('4× 3,5"  ·  SAS/SATA/SSD  ·  έως 96 TB', '4× 3,5"  ·  SAS/SATA/SSD  ·  έως 104 TB'),
 ],
}

PMEM = {'de': 'Persistenter Speicher', 'en': 'Persistent memory', 'el': 'Μόνιμη μνήμη'}

fehler = 0
neu = {}
for spr in ('de', 'en', 'el'):
    t = Q[spr]
    for alt, n in R[spr]:
        c = t.count(alt)
        if c != 1:
            print('%s  >>> %d Treffer: %s' % (spr, c, alt[:70])); fehler += 1
        t = t.replace(alt, n)
    # PMem-Zeile entfernen
    muster = r'<div class="sof-zeile" style="[^"]*"><div[^>]*>' + re.escape(PMEM[spr]) + r'</div><div[^>]*>[^<]*</div></div>'
    c = len(re.findall(muster, t))
    if c != 1:
        print('%s  >>> PMem-Zeile %d Treffer' % (spr, c)); fehler += 1
    t = re.sub(muster, '', t, count=1)
    # zum Schluss: Generationsname ueberall
    c = t.count('Gen10 Plus')
    if c != 4:
        print('%s  >>> "Gen10 Plus" %d statt 4 Treffer' % (spr, c)); fehler += 1
    t = t.replace('Gen10 Plus', 'Gen11')
    neu[spr] = t
    print('%s fertig: %d → %d Zeichen' % (spr, len(Q[spr]), len(t)))

print()
print('Fehler:', fehler)
if fehler == 0:
    json.dump(neu, open('g11_text.json', 'w'), ensure_ascii=False)
    print('geschrieben nach g11_text.json')
