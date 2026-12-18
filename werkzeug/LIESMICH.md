# Werkzeuge

Arbeitsskripte, die nicht im Shop laufen, sondern den Shop bearbeiten und
prüfen.

## Warum das hier liegt

Der ursprüngliche Generator lag in `/home/claude/cards/hardware/` und ist
**zweimal verschwunden** — mit ihm die Datenblatt- und Technikdaten-Erzeuger.
Deshalb liegt der Nachbau im Repository. Am 18.12.2026 kamen die übrigen
Werkzeuge dazu, aus demselben Grund.

**Der Ecwid-Schlüssel liegt NICHT hier.** Jedes Skript liest ihn aus
`/home/claude/cards/zugang/token` (mode 600). Ohne diese Datei läuft keines.
Stergios gibt den Schlüssel in einer neuen Sitzung heraus.

---

## `beschreibungs_generator.py`

Zerlegt eine Produktbeschreibung in ihre Bauteile und setzt sie daraus wieder
zusammen. Geprüft am 13.12.2026 gegen **alle 249 vorhandenen Beschreibungen**
(83 Artikel × 3 Sprachen): **249 von 249 zeichengenau**, null Abweichungen.

    import beschreibungs_generator as G
    teile = G.beschreibung_zerlegen(html)      # vorhandene Beschreibung
    html2 = G.beschreibung_bauen(teile)        # == html

Für einen neuen Artikel: Teile einer Vorlage übernehmen, die variablen Werte
austauschen, neu bauen. Die Zeichnung wird dabei **neu gerechnet**, die Zahl
der Laufwerksvarianten darf sich also ändern.

### Die Geometrie der Laufwerkszeichnung

⚠ **Am 18.12.2026 geändert (Entwurf C).** Die Grundmaße unten gelten weiter,
aber `_masse()` in `generator/generator.py` rechnet jede Zeichnung auf
**höchstens 30 px Schachthöhe** herunter. Über alle 119 Artikel sparte das
16.583 px, im Schnitt 142 px je Artikel. Wer nach den rohen Werten baut,
erzeugt die doppelt so hohe alte Fassung.

| | 3,5 Zoll | 2,5 und 1,8 Zoll |
|---|---|---|
| Schachtmaß | 147 × 34 | 21 × 79 |
| Abstand x / y | 150 / 37 | 24 / 82 |
| je Reihe | 4 | 24 |

- Rahmen: `x=14`, `y=Überschrift+6`, Breite 600, Höhe `Reihen × Abstand + 3`
- Beschriftung: 11 Punkte unter dem Rahmen
- Notenzeile (wahlfrei, „n× davon NVMe"): 14 Punkte darunter; dann hebt die
  Zeichnung die **letzten n Schächte** türkis hervor
- nächste Überschrift: 29 Punkte unter der Beschriftung, 30 wenn eine
  Notenzeile dazwischen steht
- Fußtext „Schematische Darstellung": 19 bzw. 20 Punkte darunter
- Gesamthöhe: 29 bzw. 30 Punkte unter der letzten Beschriftung
- **Ohne Überschrift** (Dell-Tower) beginnt der Rahmen bei `y=0`

Seit Entwurf C außerdem: kräftigere Umrisse (`#94a3b8` statt der hellen
Linie), NVMe-Schächte in `#d3f0f5` mit `#23B8A6`, und mehrfach auftretende
Varianten werden durchnummeriert („Rückseite · zusätzlich 1 / 2").

## `felder_auslesen.py`

Liest aus den vorhandenen Beschreibungen die Felder heraus, die
`lizenzen/modellfelder.json` **nicht** enthält: Generation, Speicherbänke,
Speichertyp, Bootmodul, Erweiterung, Netzwerk, Einbautiefe.

---

## `generator/` — Beschreibungen und Zeichnungen

`generator.py` baut die dreisprachigen Beschreibungen samt Zeichnungen. Die
Modelldaten der vier Hersteller stehen in `spec_*.py`, `anlegen*.py` schreibt
sie in den Shop, `pruefung_hardware.py` liest zurück.

Dateien mit `SICHERUNG_` im Namen sind frühere Fassungen und nachweislich
nicht mehr aktuell — nie als Vorlage nehmen.

## `bildbau/` — Produktbilder

`freistellen.py` löst den Server vom Hintergrund (nimmt das gekachelte
Wasserzeichen mit, weil es nur auf dem weißen Grund liegt).
`softano_bild.py` setzt den türkisen Schein und das große Wasserzeichen.
`softano_bild3.py` ist die zuletzt gelaufene Fassung.

**Dauervereinbarung vom 17.12.:** Neue Serverbilder liefert Stergios, Claude
bearbeitet sie und nennt ihm die gewünschten Bezeichnungen.

## `test/` — Prüfung vor dem Livegang

`seite.html` ist eine nachgebaute Produktseite mit einem Minimal-Gerüst für
`Ecwid.OnAPILoaded`, `OnPageLoaded` und `OnPageSwitch`. **Ohne dieses Gerüst
läuft `softano_trust.js` gar nicht** — ein Test ohne es prüft nichts.

Die Seite bindet die echten Dateien aus dem Wurzelverzeichnis ein, nicht
Kopien: `node pruefen.js` prüft damit immer den tatsächlichen Stand. Ausgegeben
werden Konsolenfehler, die Reihenfolge der Abschnitte und die Knöpfe der
Sprungleiste. Braucht Puppeteer unter `/opt/npm-tools/node_modules/puppeteer`.

Vor jedem Push eines Shop-Skripts laufen lassen. Am 18.12. hat ein
Namenskonflikt (`anker`) die Produktseiten bei offenem Shop nach vier Sekunden
auf `/de/b2b` umgeleitet; der Testaufbau hätte das gefangen.

## `vorbereitet/` — fünf geschriebene, nicht ausgeführte Änderungen

Stand 18.12. abends. Was sie tun und warum, steht in
`claude/UEBERGABE-offene-schreibarbeit.md` im Projekt.

| Ordner | Inhalt |
|---|---|
| `k1/` | Hinweiskasten und Streichung von „verbindliche" |
| `texte3/` | die drei Karten, DE/EN/EL auf gleiche Länge |
| `empf/` | `empfehlungen.json` — vier Nachbarn je Artikel, für alle 119 berechnet |
| `durchsicht/` | Prüfskripte für Struktur und Sprachen |
| `oberbau/` | Vierer-Reihe und Unterlagen-Kasten (bereits live) |

Die großen JSON-Dateien dieser Ordner sind Kopien aus dem Shop und liegen
bewusst nicht hier; sie lassen sich jederzeit neu lesen.

---

## ⚠ Die Falle, die am meisten Zeit gekostet hat

Ein PUT auf `…/products/<id>?lang=de` mit `{"description": …}` antwortet mit
HTTP 200 und ändert **nichts**. Richtig ist ein PUT **ohne** `?lang` mit
`descriptionTranslated` für alle drei Sprachen — und danach `updateCount`
prüfen. Am 13.12. meldeten 348 Schreibvorgänge Erfolg, ohne dass sich etwas
geändert hatte.

Dazu: Die Storefront zeigt Änderungen erst nach bis zu fünf Minuten.
