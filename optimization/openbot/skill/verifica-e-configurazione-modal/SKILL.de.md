---
name: Modal-Prüfung und -Konfiguration
description: "Prüft und konfiguriert Modal, wenn das CLI nicht kompatibel ist:
  prüft den Key im Vault, nutzt die Web-Oberfläche für Endpoints und Tests und
  validiert Inference und Batch Processing."
---

# Modal-Prüfung und -Konfiguration

## Wann verwenden
Nutze dieses Vorgehen, wenn das Modal-CLI-Deployment auf Kompatibilitätsprobleme stößt
(z. B. Python 3.12, FastAPI-Entrypoints) oder wenn Modelle für Inference und Batch
Processing getestet werden sollen, ohne sich auf das CLI zu verlassen.

## Vorgehen

1. **Prüfe den Modal-Key im Vault**
   - Kontrolliere, dass der Modal-Schlüssel im Vault des Nutzerprofils liegt.
   - Fehlt er, bitte den Nutzer darum oder lasse ihn auf modal.com einloggen.
   - Stelle den Schlüssel niemals im Chat offen.

2. **Prüfe den Zustand des Modal-Accounts**
   - Greife auf das Modal-Web-Dashboard mit dem verifizierten Key zu.
   - Bestätige, dass keine Apps oder Endpoints in Konflikt stehen oder schon deployt sind.

3. **Wähle CLI oder Web-Oberfläche**
   - Funktioniert das CLI `modal` ohne Entrypoint- oder Python-Versionsfehler, nutze
     `modal deploy` oder `modal serve`.
   - Meldet das CLI Kompatibilitätsfehler (z. B. « no entrypoints », Python 3.12, FastAPI),
     wechsle zur Modal-Web-Oberfläche (modal.com), um Endpoints zu erstellen und Modelle zu testen.

4. **Erstelle Endpoint oder Funktion über die Web-Oberfläche**
   - Erstelle im Modal-Dashboard den Endpoint für Modell-Inferenz, Batch-Job oder
     gemeinsames Embedding.
   - Konfiguriere Runtime und nötige Abhängigkeiten.

5. **Teste den End-to-End-Fluss**
   - Rufe den erstellten Endpoint auf und prüfe, dass er korrekt antwortet.
   - Enthält der Fluss OpenBot, prüfe, dass das Payload ankommt und die Signatur (HMAC oder
     « Use the sender's secret ») konfiguriert ist.

6. **Dokumentiere die Ergebnisse und werte Kosten/Nutzen aus**
   - Vergleiche Verbrauch und Kosten von Modal mit den aktuellen Free-Tier-Providern.
   - Entscheide, ob Modal auf neue Abläufe angewendet wird oder beim bereits funktionierenden
     Webhook bleibt.

## Regeln
- Prüfe den Modal-Key im Vault immer vor dem Weitermachen → vermeidet
  Authentifizierungsfehler und versehentliche Preisgabe von Geheimnissen.
- Nutze das CLI nicht, wenn es Entrypoint- oder Python-Versionsfehler meldet → das
  Deployment würde scheitern und komplexe Workarounds verlangen.
- Bevorzuge die Web-Oberfläche, wenn das CLI nicht kompatibel ist → ermöglicht Tests für
  Inference und Batch auch ohne CLI-Deployment.
- Stelle niemals Token oder Schlüssel im Chat offen → schützt die Zugangsdaten des Accounts.
- Vergleiche Kosten und Integration mit den Free-Tier-Providern, bevor du die Modal-Nutzung
  ausbaust → vermeidet unnötige Ausgaben ohne messbaren Nutzen.

## Erwartetes Ergebnis und Überprüfung
- Der Modal-Key ist verifiziert und auf dem richtigen Profil aktiv.
- Der Modal-Endpoint oder die Funktion ist erstellt (per CLI, wenn kompatibel, sonst über
  Web-Interface).
- Ein Testaufruf an den Endpoint liefert Antwort 200 und das Payload erreicht das Ziel.
- Die geschätzten Kosten werden mit den Free-Tier-Providern verglichen und dokumentiert.
