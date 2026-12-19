# Bauteil-Beschreibungen (Karten, 59xxx)

Baut die Produktbeschreibung einer Komponente aus der Server-Vorlage 51119
(Apollo 4200 Gen10) in DE/EN/EL. Aufbau und CSS bleiben gleich, ausgetauscht wird:
Kopf/Kacheln, Technische Daten (ohne Zeichnung), Überblick, Zustand (neu/refurbished),
Auswahlhinweise, Garantie (6 Monate, Ersatzteil per Versand), Lieferumfang, Fußteil.

- `gemein.py` – Ersetzungen Server → Bauteil je Sprache (Abschnitte nach Stellung 0–9)
- `hilfe.py`  – Beschriftungen DE/EN/EL, `karte()` baut den Datensatz
- `k59101.py` – A2 (Muster, freigegeben 19.12.), `karten.py` – die übrigen acht
- `bau.py`    – `bauen(karte, sprache)`; prüft jede Ersetzung auf genau einen Treffer
  und bricht bei Resten der Vorlage ab (Apollo, HPE, Klasse A, 5 Jahre …)

Vorlage: `v51119.json` (Ecwid-Artikel 51119 als JSON) wird unter /home/claude/hw erwartet.
Quellen der Daten: NVIDIA-Produktseiten/-Datenblätter, ergänzend Boardpartner. Lücke statt Schätzung.
