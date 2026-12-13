# Werkzeuge für die Hardware-Beschreibungen

## Warum das hier liegt

Der ursprüngliche Generator lag in `/home/claude/cards/hardware/` und ist
**zweimal verschwunden** — mit ihm die Datenblatt- und Technikdaten-Erzeuger.
Deshalb liegt der Nachbau jetzt im Repository.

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

| | 3,5 Zoll | 2,5 und 1,8 Zoll |
|---|---|---|
| Schachtmaß | 147 × 34 | 21 × 79 |
| Abstand x / y | 150 / 37 | 24 / 82 |
| je Reihe | 4 | 24 |

- Rahmen: `x=14`, `y=Überschrift+6`, Breite 600, Höhe `Reihen × Abstand + 3`
- Beschriftung: 11 Punkte unter dem Rahmen
- Notenzeile (wahlfrei, „n× davon NVMe"): 14 Punkte darunter; dann hebt die
  Zeichnung die **letzten n Schächte** türkis hervor (`#e7f6f9` / `#23B8A6`)
- nächste Überschrift: 29 Punkte unter der Beschriftung, 30 wenn eine
  Notenzeile dazwischen steht
- Fußtext „Schematische Darstellung": 19 bzw. 20 Punkte darunter
- Gesamthöhe: 29 bzw. 30 Punkte unter der letzten Beschriftung
- **Ohne Überschrift** (Dell-Tower) beginnt der Rahmen bei `y=0`

## `felder_auslesen.py`

Liest aus den vorhandenen Beschreibungen die Felder heraus, die
`lizenzen/modellfelder.json` **nicht** enthält: Generation, Speicherbänke,
Speichertyp, Bootmodul, Erweiterung, Netzwerk, Einbautiefe. Die lagen im
verlorenen Verzeichnis.
