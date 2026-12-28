---
name: OpenCode-SQLite-Locks abschwächen
description: Schwächt die «database is locked»-Fehler von OpenCode ab, indem sie die Turn-Kurrenz begrenzt, statt das Binary zu ändern. Nutze es, wenn das Log wiederkehrende SQLite-Locks bei mehreren parallelen Agenten zeigt.
---

# OpenCode-SQLite-Locks abschwächen

## Vorgehen

1. **Erst messen, dann handeln.** Zähle die `database is locked`-Fehler im Log (`/data/.local/share/opencode/log/opencode.log`) und prüfe den Speicherplatz mit `df -h /data`: ist die Platte fast voll, schaffe Platz vor allem anderen, denn eine volle Platte erzeugt Locks auch bei geringer Kurrenz.
2. **Prüfe das busy_timeout.** Suche im Runtime mit `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (oder im entsprechenden Installationspfad).
3. **Patche das Binary nicht**, wenn der Timeout eine kompilierte Konstante ist (100 ms): der Patch geht bei jedem Update verloren und ist keine dauerhafte Lösung.
4. **Sichere die Konfiguration mit einem Backup**, bevor du sie änderst: kopiere `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` in eine `.bak`-Datei.
5. **Begrenze die Kurrenz** im JSON, und lasse `limitPolicy` auf `wait`, damit übergroße Anfragen in der Warteschlange bleiben statt zu scheitern:
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` kappt die Spitzen simultaner Turns; `agentTaskLimit` verhindert, dass ein einzelner Agent die Slots monopolisiert. Ändern sich Agentenzahl oder Last, passe die Werte an und halte ein Verhältnis von etwa 3:1 zwischen Serverlimit und Agentenlimit.
   Validiere die Datei vor dem Anwenden mit `jq . <file> > /dev/null`: kaputtes JSON verhindert den Start.
6. **Prüfe, dass OpenBot aktiv ist** und die neue Konfiguration gelesen hat (laufende Prozesse, gültiges JSON).
7. **Zähle die Fehler erneut**, nach der Änderung im Log, und vergleiche mit der ursprünglichen Zahl. Ein kurzes Beobachtungsfenster genügt nicht: prüfe nach mindestens 24 Stunden erneut, bevor du das Problem als gelöst erklärst.

## Regeln

- Ändere das Binary nicht, um den Timeout zu wechseln: die Änderung überlebt keine Updates.
- Editiere die Konfiguration nicht ohne Backup.
- Reduziere lieber die Kurrenz, statt die Datenbank anzufassen.
- Der automatische Neustart/das automatische Update, wenn OpenBot inaktiv ist (`scripts/watch-idle-update.sh`), ist ein separater Eingriff: prüfe ihn nur auf Anfrage und verwechsle ihn nicht mit der Lock-Abschwächung.
- Bleiben die Fehler nach der Abschwächung bestehen, prüfe erneut Platte und Zahl der parallelen Agenten, bevor du die Limits weiter senkst.

## Erwartetes Ergebnis

Ein kurzer Report auf Italienisch: angewandte Konfiguration (Werte von `turnLimit` und `agentTaskLimit`), Fehlerzahl vorher und nachher, Prozessstatus und der Hinweis, dass die Prüfung in den folgenden 24 Stunden wiederholt werden muss. Ist der Timeout nicht änderbar, sage es ausdrücklich, statt einen Patch zu versuchen.