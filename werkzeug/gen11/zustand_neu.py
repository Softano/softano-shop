# -*- coding: utf-8 -*-
"""Einheitliche Fassung 'Neu oder Refurbished' fuer Hardware-Artikel (19.12.2026).
   Ersetzt in einer fertigen Beschreibung die Stellen, die nur 'refurbished' sagen."""

ABZEICHEN = {'de': 'Neu oder Refurbished', 'en': 'New or Refurbished', 'el': 'Καινούριο ή Refurbished'}

ERSETZEN = {
 'de': [
  ('>bis 5 Jahre<', '>Hersteller oder bis 5 Jahre<'),
  ('>Bis zu 5 Jahre<', '>Neu: Herstellergarantie<br>Refurbished: bis zu 5 Jahre<'),
  ('✓ Bis 5 Jahre Garantie', '✓ Herstellergarantie oder bis 5 Jahre'),
  ('Sie wählen die Laufzeit selbst. Im Preis', 'Neugeräte haben die Garantie des Herstellers. Bei refurbished Geräten wählen Sie die Laufzeit selbst. Im Preis'),
  ('>Bis zu fünf Jahre Garantie<', '>Garantie je nach Zustand<'),
  ('Die Garantie läuft bis zu fünf Jahre auf das Gerät — die Laufzeit wählen Sie bei Ihrer Anfrage. Im Garantiefall melden Sie sich bei uns, auf Deutsch, Englisch oder Griechisch. Die technische Prüfung übernimmt unser Servicepartner, um die Abwicklung kümmern wir uns, bis der Fall gelöst ist.', 'Neugeräte haben die Garantie des Herstellers. Refurbished: bis zu fünf Jahre, die Laufzeit wählen Sie bei der Anfrage; im Garantiefall melden Sie sich bei uns, auf Deutsch, Englisch oder Griechisch – wir kümmern uns, bis der Fall gelöst ist.'),
  ('>Refurbished · Klasse A<', '>Neu oder Refurbished<'),
  ('>Refurbished, Klasse A<', '>Neu oder refurbished (Klasse A)<'),
  ('Dieses Gerät ist <strong>refurbished</strong>: geprüfte Unternehmenshardware, technisch instandgesetzt und gereinigt, mit Funktionsprüfung aller Komponenten. Gebrauchsspuren am Gehäuse sind möglich, die Funktion ist es nicht.',
   'Dieses Modell liefern wir <strong>neu</strong> oder <strong>refurbished</strong> — den Zustand wählen Sie bei Ihrer Anfrage. Neu heißt: fabrikneu und unbenutzt, mit Herstellergarantie. Refurbished heißt: geprüfte Unternehmenshardware, technisch instandgesetzt und gereinigt, mit Funktionsprüfung aller Komponenten. Gebrauchsspuren am Gehäuse sind möglich, die Funktion ist es nicht.'),
  ('Geliefert wird mindestens <a', 'Refurbished liefern wir mindestens in <a'),
 ],
 'en': [
  ('>up to 5 years<', '>Manufacturer or up to 5 years<'),
  ('>Up to 5 years<', '>New: manufacturer’s warranty<br>Refurbished: up to 5 years<'),
  ('✓ Up to 5 years warranty', '✓ Manufacturer’s warranty or up to 5 years'),
  ('You choose the term yourself. One year', 'New units carry the manufacturer’s warranty. For refurbished units you choose the term yourself. One year'),
  ('>Up to five years of warranty<', '>Warranty by condition<'),
  ('The warranty runs for up to five years on the unit — you choose the term when you enquire. If you have a warranty claim, contact us in English, German or Greek. Our service partner carries out the technical examination, and we handle everything else until the case is resolved.', 'New units carry the manufacturer’s warranty. Refurbished: up to five years, you choose the term when you enquire; for a warranty claim, contact us in English, German or Greek – we take care of it until the case is resolved.'),
  ('>Refurbished · class A<', '>New or Refurbished<'),
  ('>Refurbished, class A<', '>New or refurbished (class A)<'),
  ('This unit is <strong>refurbished</strong>: tested enterprise hardware, technically reconditioned and cleaned, with every component function-checked. Cosmetic marks on the chassis are possible; compromises on function are not.',
   'We supply this model <strong>new</strong> or <strong>refurbished</strong> — you choose the condition when you enquire. New means factory-new and unused, with the manufacturer’s warranty. Refurbished means tested enterprise hardware, technically reconditioned and cleaned, with every component function-checked. Cosmetic marks on the chassis are possible; compromises on function are not.'),
  ('Supplied in <a', 'Refurbished units are supplied in <a'),
 ],
 'el': [
  ('>έως 5 έτη<', '>Κατασκευαστή ή έως 5 έτη<'),
  ('>Έως 5 έτη<', '>Καινούριο: εγγύηση κατασκευαστή<br>Refurbished: έως 5 έτη<'),
  ('✓ Εγγύηση έως 5 έτη', '✓ Εγγύηση κατασκευαστή ή έως 5 έτη'),
  ('Επιλέγετε εσείς τη διάρκεια. Ένα έτος', 'Οι καινούριες συσκευές έχουν την εγγύηση του κατασκευαστή. Για τις refurbished επιλέγετε εσείς τη διάρκεια. Ένα έτος'),
  ('>Έως πέντε χρόνια εγγύηση<', '>Εγγύηση ανά κατάσταση<'),
  ('Η εγγύηση ισχύει έως πέντε χρόνια για τη συσκευή — τη διάρκεια την επιλέγετε κατά το αίτημά σας. Αν προκύψει θέμα εγγύησης, επικοινωνήστε μαζί μας στα ελληνικά, στα αγγλικά ή στα γερμανικά. Τον τεχνικό έλεγχο αναλαμβάνει ο συνεργάτης μας και εμείς φροντίζουμε για όλα τα υπόλοιπα, μέχρι να επιλυθεί η υπόθεση.', 'Οι καινούριες συσκευές έχουν την εγγύηση του κατασκευαστή. Refurbished: έως πέντε χρόνια, τη διάρκεια την επιλέγετε στο αίτημά σας· για θέμα εγγύησης επικοινωνήστε μαζί μας στα ελληνικά, στα αγγλικά ή στα γερμανικά – φροντίζουμε για όλα μέχρι να επιλυθεί η υπόθεση.'),
  ('>Refurbished · κατηγορία A<', '>Καινούριο ή Refurbished<'),
  ('>Refurbished, κατηγορία A<', '>Καινούριο ή refurbished (κατηγορία A)<'),
  ('Αυτή η συσκευή είναι <strong>refurbished</strong>: ελεγμένος επαγγελματικός εξοπλισμός, τεχνικά αποκατεστημένος και καθαρισμένος, με έλεγχο λειτουργίας σε όλα τα εξαρτήματα. Ίχνη χρήσης στο πλαίσιο είναι πιθανά — στη λειτουργία δεν γίνονται συμβιβασμοί.',
   'Αυτό το μοντέλο το παραδίδουμε <strong>καινούριο</strong> ή <strong>refurbished</strong> — την κατάσταση την επιλέγετε στο αίτημά σας. Καινούριο σημαίνει εργοστασιακά νέο και αχρησιμοποίητο, με εγγύηση του κατασκευαστή. Refurbished σημαίνει ελεγμένος επαγγελματικός εξοπλισμός, τεχνικά αποκατεστημένος και καθαρισμένος, με έλεγχο λειτουργίας σε όλα τα εξαρτήματα. Ίχνη χρήσης στο πλαίσιο είναι πιθανά — στη λειτουργία δεν γίνονται συμβιβασμοί.'),
  ('Παραδίδεται τουλάχιστον σε <a', 'Τα refurbished παραδίδονται τουλάχιστον σε <a'),
 ],
}

NAMENSZUSATZ = {'de': '(Neu oder Refurbished)', 'en': '(New or Refurbished)', 'el': '(Καινούριο ή Refurbished)'}
SEO_GARANTIE = {'de': 'Herstellergarantie oder bis 5 Jahre', 'en': 'Manufacturer’s warranty or up to 5 years', 'el': 'Εγγύηση κατασκευαστή ή έως 5 έτη'}
SEO_ZUSTAND = {'de': 'neu oder refurbished (Klasse A)', 'en': 'new or refurbished (class A)',
               'el': 'καινούριο ή refurbished (κατηγορία A)'}


def anwenden(html, spr):
    for alt, neu in ERSETZEN[spr]:
        n = html.count(alt)
        if n != 1:
            raise SystemExit('Zustand %s: %d Treffer fuer %r' % (spr, n, alt[:60]))
        html = html.replace(alt, neu)
    return html
