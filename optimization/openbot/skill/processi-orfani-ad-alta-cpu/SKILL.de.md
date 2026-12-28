---
name: Verwaiste Prozesse mit hoher CPU
description: Stoppt und verhindert verwaiste Prozesse, die die CPU saturieren, rekonstruiert deren Ursache aus den Session-Logs, bevor sie für nicht wiederherstellbar erklärt werden. Nutze es, wenn die CPU bei 100 % ist, die Load hoch ist oder nach einem Test aktive Loops übrig bleiben.
---

## Vorgehen

1. **Miss und identifiziere die Kandidaten.** Führe `ps -eo pid,ppid,pcpu,etimes,cmd --sort=-pcpu | head -20` und `pgrep -af 'while True'` aus. Betrachte als verdächtig einen Prozess mit hoher CPU, PPID 1 (von init adoptiert, also verwaist) und Loop-Kommando.
   - Regel: eine Endlosschleife endet nicht und erzeugt keine nützliche Arbeit, warte also nicht, bis sie sich selbst schließt.

2. **Rekonstruiere die Herkunft, bevor du sie für nicht wiederherstellbar erklärst.** Lies die Startzeit mit `ps -o lstart= -p <pid>`, suche dann Kommando und diesen Zeitpunkt in den OpenCode-Session-Logs (`/data/.config/OpenBot/logs`, Session-Verzeichnis unter `/tmp/opencode`), in der Shell-Historie und in der OpenCode-Datenbank. Vergleiche die Prozesszahl mit `nproc`: mehrere identische Prozesse deuten auf einen parallelen Test.
   - Regel: erkläre das Kommando erst nach Prüfung von Log, Historie und Datenbank als nicht wiederherstellbar und berichte, was du gefunden hast und was fehlt.

3. **Beende gezielt.** Nutze `kill -TERM <pid>` und, bleibt der Prozess nach einigen Sekunden am Leben, `kill -KILL <pid>`.
   - Regel: nutze nicht `kill %N`, denn in nicht-interaktiven Shells (`bash -c`) gibt es kein Job Control und das kill scheitert.
   - Regel: beende keine Prozesse, die du nicht als verwaiste Loops identifiziert hast.

4. **Verhindere in Tests.** Starte jeden Test mit langen Prozessen unter `timeout`, z. B. `timeout 20 python3 -c 'while True: pass'`; alternativ speichere die PID von `$!` in einem Array und schließe sie mit einem trap am Ende.
   - Regel: verberge den Schließfehler nicht mit `2>/dev/null`, sonst bleiben die Loops lautlos verwaist; prüfe immer den exit code.

5. **Prüfe die Bereinigung.** Führe `pgrep -af <pattern>` aus und prüfe, dass die geschlossenen PID nicht mehr auftauchen; prüfe `ps` und die Load erneut.
   - Regel: prüfe immer nach dem Schließen, denn ein fehlgeschlagenes kill erzeugt keinen sichtbaren Fehler.

6. **Automatisiere nur sichere Fälle.** Filtere in `scripts/cleanup-tmp.sh` mit `ps -eo pid=,ppid=,pcpu=,etimes=,cmd=`, wähle nur die exakten verwaisten Loops (PPID 1) über 80 % CPU seit mehr als einer Stunde aus und töte sie; melde alles andere mit PID und Kommando und frage Bestätigung.
   - Regel: ein weiter Filter riskiert, legitime Prozesse zu töten.

7. **Mache die Regel dauerhaft.** Füge in `AGENTS.md` die Pflicht ein, `timeout` oder die PID von `$!` zu nutzen, und das Verbot von `kill %N` in nicht-interaktiven Shells.

## Wie sie das Ergebnis will

Schreibe auf Italienisch, knapp: zuerst eine Zeile dazu, was du gleich änderst, dann was du getan und gefunden hast. Berichte, ob es ein Loop war, die rekonstruierte Herkunft, die angewandte Vorbeugung und die Prüfung. Fasse keine Daten oder Dateien ohne Notwendigkeit an und teile keine Schlüssel oder Secrets.

## Prüfung

- `pgrep -af` zeigt die geschlossenen Loops nicht mehr und kein anderer Prozess wurde angefasst.
- Load und CPU sinken wieder.
- Der automatische Filter, getestet mit zwei echten verwaisten Loops, tötet nur diese.