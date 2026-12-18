# -*- coding: utf-8 -*-
import json, subprocess
B='https://app.ecwid.com/api/v3/123703327'
def tok(): return open('/home/claude/cards/zugang/token').read().strip()
def ruf(m, p, rumpf=None):
    b=['curl','-s','-X',m,B+p,'-H','Authorization: Bearer '+tok(),'-H','Content-Type: application/json']
    if rumpf is not None: b+=['--data-binary','@-']
    r=subprocess.run(b, input=(json.dumps(rumpf, ensure_ascii=False).encode() if rumpf is not None else None),
                     capture_output=True)
    return json.loads(r.stdout.decode() or '{}')

KOPF=('<div style="max-width:760px;margin:18px 0 6px;padding:4px 0 4px 16px;'
      'border-left:3px solid #23b8a6;font-family:Roboto,Arial,sans-serif;font-size:15px;'
      'line-height:1.65;color:#243734;text-align:justify;">\n')
def kasten(p1, p2):
    return (KOPF + '\t<p style="margin:0 0 10px;">' + p1 + '\n\t</p>\n'
            '\t<p style="margin:0;">' + p2 + '\n\t</p>\n</div>')

SCHLUSS={
 'de': ('Alle Geräte sind refurbished in <strong style="color:#23b8a6;">Zustandsklasse A</strong>: '
        'technisch geprüft und gereinigt, mit Rechnung und Herstellerunterlagen, Garantie bis zu 5 Jahre. '
        'Versand aus unserem Lager in der Europäischen Union. Konfiguration nach Ihren Vorgaben — '
        'Lieferzeit und Preis auf Anfrage.'),
 'en': ('All units are refurbished in <strong style="color:#23b8a6;">condition grade A</strong>: '
        'technically tested and cleaned, supplied with invoice and manufacturer documentation, warranty '
        'up to 5 years. Shipped from our warehouse in the European Union. Configured to your requirements '
        '— lead time and price on request.'),
 'el': ('Όλα τα μηχανήματα είναι refurbished, <strong style="color:#23b8a6;">κατηγορία κατάστασης A</strong>: '
        'ελεγμένα τεχνικά και καθαρισμένα, με τιμολόγιο και τεκμηρίωση κατασκευαστή, εγγύηση έως 5 έτη. '
        'Αποστολή από την αποθήκη μας στην Ευρωπαϊκή Ένωση. Διαμόρφωση σύμφωνα με τις απαιτήσεις σας — '
        'χρόνος παράδοσης και τιμή κατόπιν αιτήματος.')}

B1='<strong style="color:#1e3a8a;">Lenovo ThinkSystem</strong>'
B2='<strong style="color:#1e3a8a;">Lenovo System x</strong>'

TEXTE={
 'thinksystem': {
  'de': B1+' ist die Serverlinie von Lenovo für den professionellen Dauerbetrieb. Unser Bestand umfasst '
        'Rack-Server in 1 und 2 Höheneinheiten der ersten ThinkSystem-Fassung — mit zwei Prozessorfassungen, '
        'Intel-Xeon-Scalable-Prozessoren der 1. und 2. Generation und bis zu 3 TB Arbeitsspeicher.',
  'en': B1+' is Lenovo’s server line for continuous professional operation. Our stock covers 1U and 2U rack '
        'servers of the first ThinkSystem generation — with two processor sockets, 1st and 2nd generation '
        'Intel Xeon Scalable processors, and up to 3 TB of memory.',
  'el': 'Η σειρά '+B1+' είναι η γραμμή διακομιστών της Lenovo για επαγγελματική συνεχή λειτουργία. Το απόθεμά '
        'μας περιλαμβάνει διακομιστές rack 1U και 2U της πρώτης γενιάς ThinkSystem — με δύο υποδοχές '
        'επεξεργαστή, επεξεργαστές Intel Xeon Scalable 1ης και 2ης γενιάς και έως 3 TB μνήμης.'},
 'thinksystem_rack': {
  'de': B1+' Rack-Server werden liegend in ein 19-Zoll-Gestell montiert und in Höheneinheiten gemessen. '
        'Wir führen sie in 1U und 2U, mit zwei Prozessorfassungen, Intel-Xeon-Scalable-Prozessoren der 1. und '
        '2. Generation, bis zu 3 TB Arbeitsspeicher und je nach Modell bis zu 24 Laufwerksschächten.',
  'en': B1+' rack servers are mounted horizontally in a 19-inch rack and measured in rack units. We stock '
        'them in 1U and 2U, with two processor sockets, 1st and 2nd generation Intel Xeon Scalable processors, '
        'up to 3 TB of memory and, depending on the model, up to 24 drive bays.',
  'el': 'Οι διακομιστές rack '+B1+' τοποθετούνται οριζόντια σε ικρίωμα 19 ιντσών και μετρώνται σε μονάδες '
        'ύψους. Τους διαθέτουμε σε 1U και 2U, με δύο υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon Scalable '
        '1ης και 2ης γενιάς, έως 3 TB μνήμης και, ανάλογα με το μοντέλο, έως 24 θέσεις δίσκων.'},
 'systemx': {
  'de': B2+' ist die aus IBM hervorgegangene und von Lenovo weitergeführte Serverlinie. Unser Bestand umfasst '
        'Rack-Server in 1 und 2 Höheneinheiten der Reihe M5 — mit zwei Prozessorfassungen, '
        'Intel-Xeon-Prozessoren der Reihen E5-2600 v3 und v4 und bis zu 1,5 TB Arbeitsspeicher.',
  'en': B2+' is the server line that came from IBM and is continued by Lenovo. Our stock covers 1U and 2U rack '
        'servers of the M5 generation — with two processor sockets, Intel Xeon E5-2600 v3 and v4 processors, '
        'and up to 1.5 TB of memory.',
  'el': 'Η σειρά '+B2+' προέρχεται από την IBM και συνεχίζεται από τη Lenovo. Το απόθεμά μας περιλαμβάνει '
        'διακομιστές rack 1U και 2U της γενιάς M5 — με δύο υποδοχές επεξεργαστή, επεξεργαστές Intel Xeon '
        'E5-2600 v3 και v4 και έως 1,5 TB μνήμης.'},
 'systemx_rack': {
  'de': B2+' Rack-Server werden liegend in ein 19-Zoll-Gestell montiert und in Höheneinheiten gemessen. '
        'Wir führen sie in 1U und 2U der Reihe M5, mit zwei Prozessorfassungen, Intel-Xeon-Prozessoren der '
        'Reihen E5-2600 v3 und v4, bis zu 1,5 TB Arbeitsspeicher und je nach Modell bis zu 24 Laufwerksschächten.',
  'en': B2+' rack servers are mounted horizontally in a 19-inch rack and measured in rack units. We stock them '
        'in 1U and 2U of the M5 generation, with two processor sockets, Intel Xeon E5-2600 v3 and v4 processors, '
        'up to 1.5 TB of memory and, depending on the model, up to 24 drive bays.',
  'el': 'Οι διακομιστές rack '+B2+' τοποθετούνται οριζόντια σε ικρίωμα 19 ιντσών και μετρώνται σε μονάδες '
        'ύψους. Τους διαθέτουμε σε 1U και 2U της γενιάς M5, με δύο υποδοχές επεξεργαστή, επεξεργαστές Intel '
        'Xeon E5-2600 v3 και v4, έως 1,5 TB μνήμης και, ανάλογα με το μοντέλο, έως 24 θέσεις δίσκων.'}}

def beschr(schluessel):
    t=TEXTE[schluessel]
    return {s: kasten(t[s], SCHLUSS[s]) for s in ('de','en','el')}

LENOVO=210433551
def anlegen(name, eltern, ordnung, schluessel, namen=None):
    d=beschr(schluessel)
    p={'name': name, 'nameTranslated': namen or {'de':'','el':'','en':name},
       'parentId': eltern, 'orderBy': ordnung, 'enabled': True,
       'description': d['en'], 'descriptionTranslated': d}
    return ruf('POST','/categories', p)

if __name__ == '__main__':
    neu={}
    a=anlegen('Lenovo ThinkSystem', LENOVO, 10, 'thinksystem'); neu['thinksystem']=a
    print('Lenovo ThinkSystem ->', a)
    if a.get('id'):
        RACK={'de':'Rack-Server','el':'Rack Servers (διακομιστές)','en':'Rack Servers'}
        b=anlegen('Rack Servers', a['id'], 10, 'thinksystem_rack', RACK); neu['thinksystem_rack']=b
        print('  Rack Servers ->', b)
    c=anlegen('Lenovo System x', LENOVO, 20, 'systemx'); neu['systemx']=c
    print('Lenovo System x ->', c)
    if c.get('id'):
        RACK={'de':'Rack-Server','el':'Rack Servers (διακομιστές)','en':'Rack Servers'}
        d=anlegen('Rack Servers', c['id'], 10, 'systemx_rack', RACK); neu['systemx_rack']=d
        print('  Rack Servers ->', d)
    json.dump({k:(v or {}).get('id') for k,v in neu.items()}, open('kat_lenovo_ids.json','w'))
