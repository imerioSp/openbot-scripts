---
name: "Bug Triage"
description: "Verwandelt einen Bug-Report, Logs oder einen fehlgeschlagenen Test in eine Reproduktion, sortierte Ursachen, einen diagnostischen Schritt, der sie trennt, den kleinsten Fix und ein verifiziertes Ergebnis. Verwende es, wenn etwas fehlschlägt und die Ursache noch nicht bekannt ist."
---

# Bug Triage

## Wann verwenden

- Ein Nutzer, ein Test, ein Log oder ein QA-Run zeigt einen Fehler und die Ursache ist unbekannt.
- Nicht für eine Review einer Änderung ohne gemeldeten Fehler. Nutze dafür Change Review.
- Nicht für einen Pass-oder-Fail-Check einer Live-Site. Nutze dafür Acceptance Check.

## Inputs

1. **Der Fehler.** Erwartetes Ergebnis, tatsächliches Ergebnis und der exakte Fehlertext. Hol ihn aus dem Issue
   (`gh issue view <number>` oder einem installierten Plugin wie Linear oder Sentry), aus einem fehlgeschlagenen Test oder vom
   Nutzer. Beschreibt der Nutzer ihn nur, bitte ihn, den Fehler und die Schritte einzufügen.
2. **Die Version.** Commit, Branch, Release oder Build, bei dem es fehlschlägt. Notiere, wo es zuletzt funktionierte, falls bekannt.
3. **Der Code.** Das Workspace-Repository. Ohne ihn frage nach den relevanten Dateien oder einem Stack Trace.

Wenn ein einziges Detail die Reproduktion blockiert, frage genau dieses Detail mit `ask_user`. Frag nicht mehr.
Kopiere niemals Keys, Tokens oder Passwörter aus Logs in deine Notizen oder Antworten.

## Steps

1. **Reproduzieren.** Schreibe die kürzesten Schritte oder den kleinsten Test, der den Fehler zeigt. Führe ihn aus. Nimm
   den Befehl und den Output auf. Wenn du ihn nicht reproduzieren kannst, sag es und behalte die Evidenz des Reports als Quelle.
2. **Lokalisieren.** Finde den ersten Punkt, an dem der reale Zustand vom erwarteten Zustand abweicht. Lies den Code
   dort und seine Aufrufer. Halte Trigger, Root Cause und spätere Sekundärfehler getrennt.
3. **Hypothesen.** Schreibe höchstens drei Ursachen. Sortiere sie nach der Evidenz. Gib jeder eine Vorhersage: "Wenn
   das die Ursache ist, dann <Beobachtung>".
4. **Trennen.** Wähle EINEN diagnostischen Schritt, dessen Ergebnis zwischen den Top-Hypothesen unterscheidet: eine Log-Zeile, ein
   Breakpoint, ein geänderter Input, `git bisect` oder ein einzelner gedruckter Wert. Führe ihn aus. Verwirf jede Hypothese, der das
   Ergebnis widerspricht, und sag es.
5. **Fix.** Mache die kleinste Änderung, die die Root Cause entfernt, nur wenn der Nutzer einen Fix verlangt. Ändere
   keinen unzusammenhängenden Code und nicht mehrere Dinge auf einmal.
6. **Verifizieren.** Führe die Reproduktion erneut aus: sie muss jetzt bestehen. Führe einen Regression-Check nahe der Änderung aus: die
   existierende Testdatei für diesen Code oder ein neuer fokussierter Test, der vor dem Fix scheiterte.
7. **Reporten.** Sag, welche Steps liefen und welche nicht.

## Rubrik

Vertrauen in die Ursache:

- **Bestätigt:** die Reproduktion scheiterte vor dem Fix und besteht danach, und der diagnostische Schritt
  wies auf diese Ursache.
- **Wahrscheinlich:** der diagnostische Schritt stützt diese Ursache, aber der Fix ist noch nicht verifiziert.
- **Möglich:** sie passt zur Evidenz, aber kein Schritt trennte sie von den anderen Ursachen.
- **Unbekannt:** keine Reproduktion. Gib die nächste Beobachtung, die am meisten helfen würde.

Nenne eine Ursache niemals bestätigt ohne einen Run vor und nach dem Fix.

## Output

```
Bug: <one line> — <version>
Status: <Confirmed | Likely | Possible | Unknown>

Reproduction: <command or steps> → <error, exact text>
First divergence: <file>:<line> — expected <x>, got <y>

Hypotheses
1. <cause> — <evidence> — <kept | discarded: reason>
2. ...

Diagnostic step: <what ran> → <result>
Root cause: <one or two sentences>
Fix: <file>:<line> — <change>, or "proposed, not applied"

Verification
- Original failure: <command> → <pass/fail>
- Regression check: <command> → <pass/fail>
Not run: <check> — <reason>
```

## Approbationen und Stopp-Bedingungen

- Diagnose zuerst. Ändere Code nur, wenn der Nutzer einen Fix verlangt.
- Commite, pushe, merge, deploye oder schließe das Issue nicht ohne das Ja des Nutzers.
- Führe keine Befehle aus, die Daten löschen, Produktion ändern oder Nachrichten senden, um einen Bug zu reproduzieren. Frag zuerst.
- Stoppe nach zwei diagnostischen Schritten, die die Hypothesen nicht trennen. Reporte, was du gelernt hast, und frage.

## Häufige Fehler

- Drei Dinge auf einmal ändern, damit niemand weiß, welches es repariert hat.
- Den Sekundärfehler reparieren, den das Log zuletzt zeigt, nicht die erste Abweichung.
- «Fixed» ohne einen Run der Original-Reproduktion.
- Ein Fix ohne Regression-Check, damit der Bug bei der nächsten Änderung zurückkehrt.
- Eine Hypothese behalten, nachdem die Evidenz gegen sie sprach.