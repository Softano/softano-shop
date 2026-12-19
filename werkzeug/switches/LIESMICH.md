# Switch-Beschreibungen (55xxx)

Baut die Produktbeschreibung eines Switches aus der Server-Vorlage 51119 in DE/EN/EL,
mit denselben Bausteinen wie `werkzeug/bauteile/` (Karten 59xxx).

- `gemein_sw.py` – übernimmt die Bauteil-Ersetzungen und stellt sie auf Switches um:
  12 Monate Garantie, Ersatzgerät, kein Zielserver, Herstelleradresse je Marke (`ADR`)
- `sw_bau.py`    – `bauen(datensatz, sprache)`, prüft Treffer und verbotene Reste
- `k55101.py`    – Juniper EX4300-48P (Muster, 19.12.2026)

Quellen: Herstellerdatenblätter; Support-Ende aus den Lebenszyklusseiten der Hersteller.
Lücke statt Schätzung.
