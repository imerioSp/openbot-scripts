---
name: Diagnose des OpenCode-Datenbank-Locks
description: Diagnostiziert einen fehlgeschlagenen OpenCode-Turn mit
  Speicherfehler oder Lock auf der lokalen SQLite-Datenbank und unterscheidet
  Schreibkonkurrenz von einem Modellfehler. Nutze sie, wenn mehrere Agenten
  parallel verlorene Turns, Blockaden oder anomalische Abschließungen erzeugen.
---

# Diagnose des OpenCode-Datenbank-Locks

## Vorgehen

1. **Erkenne das Symptom**: Turn nicht im OpenCode-Speicher abgelegt oder Meldung über eine blockierte Datenbank. Regel: behandle es als SQLite-Konkurrenz, nicht als Modellfehler, denn der Turn wurde ausgeführt und nur das Schreiben ist fehlgeschlagen; versuche es nicht mit einem anderen Modell erneut.
2. **Identifiziere die Datenbank**: `/data/.local/share/opencode/opencode.db`. Regel: fasse `/data/.config/OpenBot/openbot.db` nicht an, sie enthält die Verbrauchswerte der Agenten und darf nur im Lese-Modus geöffnet werden (`mode=ro`).
3. **Untersuche Logs und Größe**: prüfe die Dateigröße (`ls -lh`, `du -h`), suche die Lock-Vorkommen im OpenCode-Log und zähle sie pro Zeitabschnitt. Regel: korreliere die Spitzen mit laufenden Routinen oder Loops, denn der Lock dauert bei langen und parallelen Turns länger.
4. **Starte `opencode stats` nicht** auf dieser Datenbank: sie ist langsam und hält den Server beschäftigt.
5. **Kartiere die Konkurrenz**: aktive Agenten, parallele Routinen, pro Agent geladene MCP-Server. Regel: jeder MCP schreibt bei jedem Turn Zeilen in das `kv`.
6. **Reduziere die parallelen Schreibvorgänge** nach Wirkung:
   - verlagere schwere Routinen auf Threads (`runIn: "thread"`), damit jeder Run bei einem kurzen Kontext startet;
   - pausiere oder entferne Loops, die ständig fehlschlagen, besonders die, die eine menschliche Aktion brauchen;
   - schneide ungenutzte MCP pro Agent weg und behalte nur die, die die Arbeit nutzt;
   - senke die Zahl parallel ausgeführter Agenten.
7. **Bei einer angehaltenen oder zu großen Datenbank**: stoppe den OpenCode-Server, führe `VACUUM` aus (und ggf. eine Bereinigung des Schemas-Cache der MCP), starte dann neu. Regel: mache es bei gestopptem Server, sonst verschlimmert sich der Lock; prüfe auch den freien Speicherplatz auf der Platte.
8. **Bewerte strukturelle Fixes**: Retry mit exponentiellem Backoff bei Lock-Timeouts, Sharding pro Session oder pro Session-Baum, OpenCode-Update. Regel: die installierte Version wiederholt Locks möglicherweise nicht, also prüfe die Version und zieh ein Update in Betracht.
9. **Wenn der Turn eines anderen Agenten blockiert ist**: wiederhole die Anfrage nicht; lies die bereits produzierten Schritte und Evidenzen, vervollständige den Rest und frage nur den fehlenden Teil.
10. **Verifiziere nach den Änderungen**: prüfe das Log erneut auf neue Lock-Vorkommen, vergleiche die fehlgeschlagenen Turns und messe die Tokens pro Aufruf der schweren Agenten.

## Format des Ergebnisses

- Kurze Nachricht auf Italienisch (maximal zehn Zeilen): Ursache (SQLite-Lock), was schon angewendet wurde, was noch zu tun ist.
- Tabelle für die anomalen Agenten: Agent | Tokens pro Aufruf | Ursache | Aktion.
- Unterscheibe immer Modellfehler und Speicherfehler und schreibe Blockaden nicht den Prompts zu.
- Für Ausgaben, Sendungen, Zugriffe oder irreversible Aktionen: bereite den Vorschlag vor und frage Bestätigung.

## Verifikation

- Keine neuen Lock-Vorkommen im Log nach den Änderungen.
- Weniger fehlgeschlagene Turns und weniger Tokens pro Aufruf bei den schweren Agenten.
- `opencode.db` in der Größe stabil und `openbot.db` unversehrt, nie verändert.
