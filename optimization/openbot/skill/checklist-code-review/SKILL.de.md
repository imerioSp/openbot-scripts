---
name: checklist-code-review
description: "Checklist für Code-Review von PR/diff (Korrektheit, Sicherheit, Tests,
  Lesbarkeit) mit Standard-Report ohne vage Zeilen und Issue-Anlage zu den
  Befunden. Nutze sie, wenn du Code oder eine Pull Request reviewen und wenn du
  abnehmen oder mergen musst, wobei du einen instabilen Check von einem echten Fehler unterscheidest."
---

# Checklist Code-Review

## Ziel
Echte Bugs und Risiken finden, mit minimalem, konkretem Fix.

## Verfahren
1. **Kontext**: was sich ändert, risikoreicher Bereich, betroffene Dateien.
2. **Korrektheit**: Grenzfälle, Fehler, null/leer, Nebenläufigkeit, Regressionen.
3. **Sicherheit**: nicht vertrauenswürdige Inputs, Authz, Secrets, Injection, Abhängigkeiten.
4. **Tests**: Abdeckung des neuen Falls/Bugs, fragile Tests.
5. **Einfachheit**: toter Code, unnötige Komplexität, klare Namen.
6. **SHA des Fix**: bevor du eine PR als bereit oder mergebar erklärst, vergleiche den SHA des Fix-Commits mit dem Head der PR: ein Fix, der auf einen neuen Branch gepusht wurde, aktualisiert die PR nicht, also muss er auf den richtigen Branch gebracht werden (ohne Force Push) und die neue CI auf diesem SHA muss abgewartet werden.
7. **Pflicht-Checks**: bevor du den Fix eines roten Pflicht-Checks einem anderen Agenten zuweist, prüfe, ob er instabil ist: starte den fehlgeschlagenen Job neu und, wenn er besteht und `mergeable_state` `clean` ist, nimmt ab und merge. Ein Timeout eines E2E-Tests ist nicht per se ein Fehler der PR, weil er vom Environment abhängen kann; bleibt der Rerun rot, nicht mergen und den Fix dem verantwortlichen Agenten zuweisen, mit Angabe von PR, Check, Test und Zeile. Wenn `Audit (high)` für ein transitive Paket fehlschlägt, prüfe, ob die Schwachstelle bereits auf main vorhanden ist: wenn ja, kein breaking Downgrade verlangen, sondern einen npm-Override im nächsten Patch der selben Major.
8. **Befunde**: wenn die Review Anomalien, Verbesserungen oder Optimierungen findet, immer eine Issue öffnen und Orchestratore mit dem Link informieren, nicht beim Report stehen bleiben; wenn Linear wegen des Issue-Limits ablehnt, auf Jira öffnen (`ispbot.atlassian.net`, Projekt `MYP`) statt die Anlage aufzuschieben.

## Output
- Liste der Findings: `severità | file:linea | problema | fix minimo`.
- Danach: was ok ist / was für die Abnahme fehlt.

## Standard-Report für eine PR
Eine Zeile pro PR, ohne Placeholder:
`PR #<numero> | <titolo> | stato: <aperta/mergiata> | check: <verdi/rossi/pendenti> | mergeable: <sì/no/conflitto> | SHA rivisto: <sha> | azione: <approvata/mergiata/in attesa/bloccata> | motivo o blocco`

Regeln:
- Schreibe kein "(corretto sotto)" ohne explizite Korrektur in derselben Zeile.
- Wenn du merge, melde den SHA des Merges und den anschließenden Check.
- Wenn du nicht merge, gib in einer Zeile an, wer was tun muss.
- Erkläre keinen Check als grün, ohne ihn gelesen zu haben.

## Verifikation
- Jeder Finding zeigt auf eine reale Zeile/Datei.
- Keine Falschalarme als Gewissheit verkauft.
- Jede Zeile des Reports hat konsistente PR-Nummer, SHA und Aktion.