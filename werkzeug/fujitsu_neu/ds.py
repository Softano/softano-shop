"""Liest die Zeilen 'Beschriftung  Wert' aus den Fsas-Datenblaettern (pdftotext -layout)."""
import re, sys, json
def lesen(f):
    rows = []; cur = None
    for z in open(f, encoding='utf-8', errors='ignore'):
        z = z.rstrip('\n').replace('\ufeff', '')
        if not z.strip() or z.startswith('Page ') or 'Data Sheet PRIMERGY' in z or 'https://' in z and len(z.strip()) < 120 and z.strip().startswith('Page'):
            continue
        m = re.match(r'^(\S[^ ].{0,46}?)\s{2,}(\S.*)$', z)
        if m and not z.startswith(' '):
            cur = [m.group(1).strip(), [m.group(2).strip()]]; rows.append(cur)
        elif z.startswith(' ') and cur and len(z) - len(z.lstrip()) >= 20:
            cur[1].append(z.strip())
        elif not z.startswith(' '):
            cur = [z.strip(), []]; rows.append(cur)
    return [(k, ' | '.join(v)) for k, v in rows]
if __name__ == '__main__':
    want = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    for k, v in lesen(sys.argv[1]):
        if not want or any(w.lower() in k.lower() for w in want):
            print('##', k, '::', v[:900])
