---
name: checklist-rimozione-provider
description: "Entfernt einen AI-Provider von allen Stellen, nicht nur von den
  Konfigurationsdateien, und prüft, bevor er als entfernt erklärt wird. Nutze sie,
  wenn ein Provider aus OpenBot/OpenCode deaktiviert oder entfernt werden soll."
---

# Checklist Provider-Entfernung

## Erwartetes Ergebnis
Der Provider ist von jeder Stelle verschwunden, nicht nur aus den Dateien, und die Erklärung "entfernt" ist geprüft.

## Verfahren
1. Suche den Provider überall: `opencode.json`, provider-runtimes, OpenBot-Katalog, gespeicherte API-Keys, MCP-Server, Umgebungsvariablen und Primär-/Fallback-Modelle jedes Agenten.
2. Prüfe auch die App-Einstellungen, nicht nur die Dateien: Provider, Modelle und Keys können in der UI bleiben.
3. Notiere vor jeder Änderung jeden gefundenen Pfad und lege eine Kopie der Einträge beiseite.
4. Entferne in dieser Reihenfolge: Agenten (primär und fallback), Katalog/Runtime, Keys, Restdateien.
5. Prüfe danach: kein Agent nutzt ihn, der Katalog listet ihn nicht, kein Key bleibt.
6. Erst dann erkläre "entfernt", und zähle die geprüften Stellen und die auf, die du nicht kontrollieren konntest.

## Auflagen
- Lösche keine Daten, die du nicht wiederaufbauen kannst: verschiebe sie in ein Backup.
- Wenn ein Punkt nicht prüfbar ist, sag es, statt die Operation als komplett zu erklären.
- Teile niemals Keys oder Secrets im Chat.

## Verifikation
Eine abschließende Suche nach dem Namen oder der Id des Providers liefert in den geprüften Pfaden nichts.