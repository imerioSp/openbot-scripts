---
name: OpenRouter als Fallback
description: Konfigurieren Sie kostenlose OpenRouter-Modelle als Fallback in OpenCode über einen lokalen Proxy, der /v1 in /api/v1 umschreibt und einen benutzerdefinierten Provider in der Oberfläche, ohne das Runtime zu ändern oder Kosten zu verursachen.
---

# OpenRouter als Fallback

## Verfahren

1. Direkten Zugriff auf die OpenRouter-API überprüfen, mit dem Schlüssel, der bereits im Vault (`OPENROUTER_API_KEY`) vorhanden ist, ohne ihn anzuzeigen. Jedes `:free`-Kandidat-Modell mit einem echten Aufruf testen und nur behalten, die korrekt antworten.
   - Regel: Entestierte Modelle oder solche mit 429, Timeout, 400-Fehler oder leerer Antwort niemals einbeziehen.

2. Einen persistenten lokalen Proxy unter `127.0.0.1:8788` starten.
   - Muss an `https://openrouter.ai` weiterleiten.
   - Muss den Pfadpräfix `/v1` in `/api/v1` umschreiben.
   - Muss das `Authorization`-Header und sonstige Anfrage-Header beibehalten.
   - Regel: Das OpenCode-Runtime oder -Binary nicht ändern; der Proxy ist die einzige Routing-Korrektur.

3. Proxy vor Konfigurationsänderung prüfen.
   - Prozess-Status prüfen.
- Testaufruf am Proxy starten und HTTP 200 bestätigen.
   - Regel: Wenn der Proxy nicht antwortet, abbrechen und vorherigen Zustand wiederherstellen; keine nicht funktionierenden Provider hinzufügen.

4. OpenRouter als benutzerdefinierten Provider über die OpenCode-Oberfläche hinzufügen, nicht manuell `opencode.json` ändern.
   - UI-Weg: Server-Einstellungen > Provider > Benutzerdefinierter Provider > Hinzufügen.
   - Name: `openrouter-proxy`.
   - Typ: OpenAI-kompatibel.
   - Base URL: `http://127.0.0.1:8788/v1`.
   - API Key: `OPENROUTER_API_KEY` aus dem Vault auswählen; nicht cleartext einfügen.

5. Elemente im kopierbaren Format präsentieren: Provider-Name, Typ, Base URL, Bezug auf den Schlüssel im Vault und exakte Modell-Liste.
   - Regel: Die Schlüsselwerte niemals offenlegen.

6. Prüfen, ob der Provider im Katalog (`list_models`) sichtbar ist.
   - Wenn nicht, lädt das Runtime Provider beim Start und aktualisiert nicht dynamisch.
   - Regel: Hauptprozess nicht ohne ausdrückliche Benutzer-Zurücksetzung neustarten, da laufende Agenten unterbrochen würden.

7. Jedes Modell durch das Runtime testen, nicht nur per curl oder Proxy.
   - Format `openrouter-proxy/<Modell>` verwenden.
   - Nur Modelle mit gültiger Antwort akzeptieren.
   - Regel: Modelle mit Rate-Limit, Timeout oder 400-Fehler ausschließen, selbst wenn sie über direkte API funktionieren.

8. Agentenketten nur nach Runtime-Überprüfung aktualisieren.
   - Funktionsfähige Modelle als Fallbacks hinzufügen.
   - Bestehende operative Ketten unverändert lassen, bis der neue Provider im Katalog bestätigt ist.
   - Regel: Keine Kosten; nur `:free` Modelle verwenden.

9. Proxy am Laufen halten.
   - Periodisch prüfen, ob Prozess läuft und HTTP 200 zurückgibt.
   - Regel: Wenn Proxy anhören, werden `openrouter-proxy` Modelle unbrauchbar; keine bestehenden Fallbacks löschen, bevor Wiederherstellung bestätigt ist.