# Alle Vorkommnisse der Lizenz-Zentrale. Baut den Reiter "Alle Faelle" in index.html und die Projektnotiz. Status: p = geht in der Probe, e = kommt in der echten Version
import html, re, sys
F = [
('Bestellung und Zahlung', [
 ('Eine Bestellung ist noch nicht bezahlt.', 'Sie erscheint nicht zum Ausliefern. Erinnerung nach 5 Tagen, Stornierung nach 14 Tagen.', 'e'),
 ('Der Kunde zahlt zu wenig, zu viel oder doppelt.', 'Status „Zahlung prüfen“, Ausliefern bleibt gesperrt, bis du freigibst.', 'e'),
 ('Der Kunde storniert vor der Lieferung.', 'Die Bestellung verschwindet aus „Offen“ und bleibt im Archiv.', 'e'),
 ('Der Kunde ändert vor der Lieferung Menge oder Produkt.', 'Du änderst die Bestellung in Ecwid, die Zentrale übernimmt den neuen Stand.', 'e'),
 ('Eine Bestellung wirkt verdächtig.', 'Knopf „Anhalten“ mit Notiz. Es geht nichts raus, bis du sie wieder freigibst.', 'e'),
 ('Software und Server stehen in einer Bestellung.', 'Hier erscheinen nur die Lizenzen, die Hardware läuft getrennt weiter.', 'e'),
 ('Eine Position ist schon da, die andere fehlt noch.', 'Teillieferung: Jede Position lässt sich einzeln ausliefern.', 'e'),
 ('Der Lieferant hat gerade keinen Key.', 'Status „Wartet auf Lieferant“ und auf Wunsch eine kurze Mail an den Kunden.', 'e')]),
('Keys und Aktivierungen', [
 ('Ein Volumen-Key gehört zu mehreren Kunden.', 'Erlaubt. Das System zeigt, wer ihn hat und wie viele Aktivierungen frei sind.', 'p'),
 ('Ein Key hat nicht mehr genug Aktivierungen.', 'Das System nimmt den Rest und fragt nach einem weiteren Key. Beide stehen mit Stückzahl im Zertifikat.', 'p'),
 ('Von 10 Lizenzen laufen 4, dann schlägt die Aktivierung fehl.', 'Teilweiser Ersatz: 4 behalten den alten Key, 6 bekommen einen neuen. Neues Zertifikat über 10.', 'p'),
 ('Ein Key funktioniert gar nicht.', 'Vollständiger Ersatz mit neuem Zertifikat und neuem Passwort.', 'p'),
 ('Auch der Ersatz-Key fällt aus.', 'Beliebig oft wiederholbar. „Weg der Keys“ zeigt jeden Schritt.', 'p'),
 ('Du möchtest einen Key schließen und einen neuen anlegen.', 'Unter „Volumen-Keys“, mit Grund und Verlauf. Er lässt sich wieder öffnen.', 'p'),
 ('Der Hersteller sperrt einen Key, den mehrere Kunden haben.', 'Key schließen. Du siehst alle betroffenen Kunden und ersetzt ihn dort. In der echten Version auch für alle in einem Schritt.', 'p'),
 ('Ein Kunde installiert neu und verbraucht eine weitere Aktivierung.', 'Beim Key unter „Anderweitig verbraucht“ eintragen, dann stimmt der Rest wieder.', 'p'),
 ('Ein Key wurde schon früher oder woanders verkauft.', 'Ebenfalls unter „Anderweitig verbraucht“ eintragen.', 'p'),
 ('Ein OEM- oder Retail-Key kommt versehentlich ein zweites Mal.', 'Wird erkannt und gesperrt, solche Keys gelten nur einmal.', 'p'),
 ('Der Key ist unvollständig oder gehört zu einem anderen Produkt.', 'Unvollständige Keys werden abgelehnt, falsche Produkte, sobald der Key bekannt ist.', 'p'),
 ('Der falsche Key ging an einen Kunden.', 'Ersetzen mit Grund „Falscher Key geliefert“.', 'p'),
 ('Eine Laufzeit endet (Acronis, Veeam, Proxmox, HPE Aruba).', 'Erinnerung an dich und auf Wunsch an den Kunden, 60 und 30 Tage vorher.', 'e')]),
('Kunde und Dokumente', [
 ('Mail oder SMS ist verloren gegangen.', 'In der Akte mit einem Klick noch einmal senden.', 'p'),
 ('Die E-Mail-Adresse ist falsch oder die Mail kommt zurück.', 'Du bekommst einen Hinweis, änderst die Adresse in der Akte und sendest neu.', 'e'),
 ('Die Handynummer ist falsch oder ein Festnetzanschluss.', 'Nummer in der Akte ändern. Das PDF bekommt ein neues Passwort und geht neu raus.', 'e'),
 ('Firmenname oder Adresse im Zertifikat stimmt nicht.', '„Zertifikat berichtigen“: gleicher Key, neues Zertifikat, das alte gilt als ersetzt.', 'e'),
 ('Der Kunde braucht die Dokumente in einer anderen Sprache.', 'Neu ausstellen auf Deutsch, Englisch oder Griechisch.', 'e'),
 ('Ein IT-Dienstleister kauft für seinen Kunden.', 'Abweichender Lizenznehmer: Das Zertifikat lautet auf den Endkunden, die Rechnung auf den Käufer.', 'e'),
 ('Der Kunde möchte einzelne Zertifikate je Lizenz.', 'Auswahl beim Ausliefern, auch bei gleichem Key.', 'p'),
 ('Die Firma wird verkauft oder umbenannt.', 'Zertifikat auf den neuen Lizenznehmer ausstellen, der alte bleibt im Verlauf.', 'e')]),
('Rückgabe und Geld zurück', [
 ('Der Kunde gibt eine Lizenz zurück.', '„Zurücknehmen“: Das Zertifikat wird ungültig, auch auf der Prüfseite. Was mit dem Key passiert, entscheidest du dabei.', 'e'),
 ('Er gibt nur einen Teil zurück, zum Beispiel 3 von 10.', 'Neues Zertifikat über 7, die 3 stehen im Verlauf.', 'e'),
 ('Er möchte ein anderes Produkt.', 'Tausch: alte Lizenz zurück, neue liefern, beides miteinander verknüpft.', 'e'),
 ('Die Zahlung wird nach der Lieferung zurückgeholt.', 'Zertifikat ungültig, Key geschlossen, Fall als offen markiert.', 'e')]),
('Einkauf und Herkunft', [
 ('Bei einer Pre-Owned-Lizenz fehlt eine Unterlage.', 'Ausliefern bleibt gesperrt.', 'p'),
 ('Bei einer neuen Lizenz fehlt der Einkauf.', 'Nicht gesperrt. Das Register erinnert dich mit „Ohne Einkauf“.', 'p'),
 ('Du möchtest einen fehlerhaften Key beim Lieferanten reklamieren.', 'Beim Einkauf steht, was ersetzt wurde. Dort hältst du fest: gemeldet, Ersatz oder Gutschrift erhalten.', 'p'),
 ('Du kaufst gebrauchte CALs ohne Key, zum Beispiel 100 Stück.', 'Auch sie bekommen einen Bestand, damit nie mehr verkauft wird, als du gekauft hast.', 'e'),
 ('Ein Einkauf stellt sich als fehlerhaft heraus.', '„Einkauf sperren“: alle Keys daraus geschlossen, Liste aller betroffenen Kunden.', 'e'),
 ('Microsoft prüft einen Kunden (Audit).', 'Die unterschriebenen Unterlagen bleiben sonst immer intern. Nur bei einem Audit gibst du oder Antonios sie für genau diese Lizenz frei. Anlass, Name und Uhrzeit stehen im Verlauf.', 'e')]),
('Technik und Sicherheit', [
 ('Mail- oder SMS-Dienst fällt aus.', 'Das System versucht es weiter und zeigt es rot an. „Geliefert“ steht erst da, wenn die Mail angenommen ist.', 'e'),
 ('Du und Antonios bearbeitet dieselbe Bestellung.', 'Nur einer kann ausliefern, ein Doppelversand ist ausgeschlossen.', 'e'),
 ('Das SMS-Guthaben geht zu Ende.', 'Warnung, bevor es leer ist.', 'e'),
 ('Jemand hat einen Key angesehen.', 'Jedes Anzeigen steht mit Uhrzeit im Verlauf, in der echten Version auch mit Namen.', 'p'),
 ('Ein Gerät geht verloren oder jemand verlässt die Firma.', 'Zugang mit einem Klick entziehen.', 'e'),
 ('Daten gehen verloren.', 'Tägliche Sicherung, vor dem Start einmal zurückgespielt und geprüft.', 'e'),
 ('Ein Kunde verlangt die Löschung seiner Daten.', 'Der Anwalt legt fest, was wegen der Aufbewahrungspflicht bleiben muss. Der Rest wird gelöscht.', 'e')])]
n = sum(len(g[1]) for g in F); p = sum(x[2] == 'p' for g in F for x in g[1])
if __name__ == '__main__':
    e = html.escape
    h = '<!--FAELLE--><p>%d Fälle: <b>%d</b> kannst du hier schon ausprobieren, <b>%d</b> kommen mit der echten Version. Fehlt dir einer, sag mir Bescheid.</p>' % (n, p, n - p)
    for t, l in F: h += '<h3>%s</h3><table class="stack fa"><thead><tr><th>Was passiert</th><th>Was das System macht</th><th>Stand</th></tr></thead><tbody>' % t + ''.join('<tr><td data-l="Fall"><b>%s</b></td><td data-l="Lösung">%s</td><td data-l="Stand"><span class="st %s" style="float:none">%s</span></td></tr>' % (e(a), e(b), 'ok' if s == 'p' else '', 'in der Probe' if s == 'p' else 'echte Version') for a, b, s in l) + '</tbody></table>'
    s = open('index.html').read(); s, k = re.subn('<!--FAELLE-->.*?<!--ENDE-->', lambda m: h + '<!--ENDE-->', s, flags=re.S); assert k == 1; open('index.html', 'w').write(s)
    m = '# Lizenz-Zentrale: alle Vorkommnisse\n\n**Auftrag Stergios (25.12.2026, 21:50):** „wir müssen alle vorkommnisse im vorfeld kennen und abbilden.“\n\n%d Fälle, %d in der Probefassung 4, %d für die echte Version. Quelle: `werkzeug/lizenz-zentrale/faelle.py` (baut auch den Reiter „Alle Fälle“). Neue Fälle dort ergänzen. **Jeder Fall braucht vor dem Livegang einen Test.**\n' % (n, p, n - p)
    for t, l in F: m += '\n## %s\n\n| Fall | Lösung | Stand |\n|---|---|---|\n' % t + ''.join('| %s | %s | %s |\n' % (a, b, 'Probe' if s == 'p' else 'echte Version') for a, b, s in l)
    open(sys.argv[1], 'w').write(m); print(n, p)
