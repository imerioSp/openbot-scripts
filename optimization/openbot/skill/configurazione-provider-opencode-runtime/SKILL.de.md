---
name: Konfiguration des Anbieters in der OpenCode-Runtime
description: Konfiguriert und prüft einen Provider in der OpenCode-Runtime und im
  OpenBot-Katalog, fügt die Server-Zugangsdaten hinzu und testet den Zugriff mit
  einem Modell. Verwende sie, wenn ein Provider aktiviert, für Agenten sichtbar
  oder in der Runtime nicht verfügbar sein soll.
---

## Verfahren

1. **Kündige die Aktion an**
   - Erkläre vor einer Änderung in einem Satz, was du tun wirst und welche Datei oder Oberfläche du berühren wirst.
   - Regel: Ändere die Konfiguration nicht ohne Vorwarnung, damit der Nutzer die Auswirkung bestätigen kann.

2. **Rufe die Zugangsdaten sicher ab**
   - Besorge den Schlüssel oder das Token des Providers aus einer sicheren Quelle (Vault oder Secrets-Modul). Kopiere ihn nicht in Chat, Logs, Commits oder Output.
   - Für einen eigenen Provider aus dem OpenBot-Katalog lass den Schlüssel in Server settings → Providers eintragen: frage ihn nicht im Chat an.
   - Regel: Stelle die Zugangsdaten niemals offen dar, denn Zugangsdaten dürfen nicht weitergegeben werden.

3. **Konfiguriere den Provider in der OpenCode-Runtime**
   - Ändere `/data/.config/opencode/opencode.json` und füge die Provider-Sektion mit den erforderlichen Server-Zugangsdaten hinzu oder aktualisiere sie. Wende eine minimale Änderung an und erhalte die vorhandene JSON-Struktur.
   - Regel: Trage die Zugangsdaten in die Server-Konfigurationsdatei der Runtime ein, nicht nur in das agentenbezogene Vault, weil die OpenCode-Runtime die Zugangsdaten aus der Server-Konfigurationsdatei liest.

4. **Stelle den Provider im OpenBot-Katalog bereit**
   - Schreibe `openbot-custom-providers-v1.json` nicht aus der Shell: die Schlüssel werden vom Secure Storage verschlüsselt, und man riskiert, vorhandene Provider zu zerlegen.
   - Lass den Provider über Server settings → Providers (nur owner/admin) mit Basis-URL und Modellen hinzufügen und hänge den Schlüssel aus dem Vault an.
   - Regel: Gehe über die Oberfläche, weil nur die App den Schlüssel korrekt verschlüsselt und die anderen Provider behält.

5. **Starte die OpenCode-Runtime neu**
   - Starte OpenBot/OpenCode nach jeder Änderung des Endpoints neu.
   - Regel: Bis zum Neustart zeigt `openbot.list_models` `models: []` und der Provider ist den Agenten nicht zuweisbar, weil OpenCode die letzte Änderung erst beim Neustart oder Ende des laufenden Turns lädt.

6. **Prüfe die Sichtbarkeit des Providers**
   - Führe `opencode models` aus und kontrolliere, dass der Provider und seine Modelle gelistet sind. Filtriere bei Bedarf: `opencode models | grep <provider>`.
   - Prüfe auch `openbot.list_models`: der eigene Provider muss mit seinen Modellen erscheinen, nicht `models: []`.
   - Entscheidung: Wenn der Provider nicht erscheint, prüfe Syntax und Struktur des JSON und die erforderlichen Felder, bevor du den Test wiederholst, denn eine missgestaltete Konfiguration verhindert, dass die Runtime den Provider lädt.

7. **Weise den Agenten erst nach dem Laden zu**
   - Weise den Provider erst zu, wenn die Modelle sichtbar sind; prüfe vorher, wie viele Modelle die Kette des Agenten schon hat.
   - Regel: füge keinen temporären oder befristeten Provider in eine volle Kette ein, ohne ausdrückliche Anfrage, denn man muss ein bereits getestetes Modell ersetzen und die Entfernung vor dem Ablauf programmieren.

8. **Teste mit einem echten Aufruf**
   - Führe einen echten Aufruf an ein kleines/günstiges Modell des Providers (vorzugsweise kostenlos) mit einem minimalen Prompt aus.
   - Entscheidung: Wenn der Provider sichtbar ist, das Modell aber einen Provider-Fehler liefert, versuche es mit einem anderen kleinen Modell desselben Providers erneut, weil der Fehler vom einzelnen Modell und nicht von der Gültigkeit des Schlüssels abhängen kann.
   - Regel: Erkläre den Schlüssel nicht nach einem einzigen Fehlschlag an einem bestimmten Modell als ungültig, sondern brauche einen zweiten Nachweis am selben Provider.

## Erwartetes Ergebnis
- Melde nur eine Zeile mit: Testergebnis (Provider in Runtime und Katalog sichtbar/nicht sichtbar, getestetes Modell, Antwort OK oder Fehler) und Pfad der aktualisierten Konfiguration, ohne den Wert der Zugangsdaten zu zeigen.

## Kontrolle
- `opencode models` listet den erwarteten Provider.
- `openbot.list_models` zeigt den eigenen Provider mit den geladenen Modellen.
- Ein echter Aufruf an ein kleines Modell des Providers liefert eine gültige Antwort.
- Kein Zugangsdatenwert erscheint in Chat, Logs oder Output.
