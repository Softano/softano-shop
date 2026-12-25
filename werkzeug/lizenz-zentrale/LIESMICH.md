# Lizenz-Zentrale (Probefassung, 25.12.2026)
- `dokumente.js`: baut Lizenzzertifikat, Bereitstellungsbestätigung und Löschungszertifikat (DE/EN/EL, AES-256). Browser, Node, Cloudflare.
- `index.html`, `zentrale.js`: Eingabeseite mit erfundenen Bestellungen.
- `artikel.json`: alle 295 Software-Artikel mit Lieferart A bis G, aus den Shop-Merkmalen erzeugt.
- `test.js`: `NODE_PATH=<node_modules> node test.js <ausgabe>`; Pakete: @cantoo/pdf-lib 2.11.1, @cantoo/fontkit 2.0.12, qrcode-generator 2.0.4, hyphen 1.14.1; dazu qpdf und poppler.
- Echte Keys, Kundendaten und Zugänge gehören nie in dieses Repo.
