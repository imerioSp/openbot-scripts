---
name: Gate fix, test, merge
description: "Erzwingen die Reihenfolge Fix, Test, Review, Merge auf einer Pull
  Request: kein Merge, solange die Regression auf dem neuen Commit nicht grün ist und
  die positive Review nicht auf der PR veröffentlicht ist. Nutze sie, wenn du Review,
  Fix, Test und Merge einer PR koordinierst, oder wenn eine PR zu früh gemergt wurde."
---

# Gate fix, test, merge

Ziel: Eine PR erreicht den Merge erst, wenn die Fix drin sind, die Regression auf dem definitiven Commit läuft und die positive Review auf der PR veröffentlicht ist.

## Das Gate

1. **Fix**: alle angeforderten Korrekturen sind gepusht. Zähle die Fix-Commits auf und wer sie gemacht hat.
2. **Test**: die CI und die Regression laufen auf dem SHA des letzten Commits des Branch. Ein grüner Run auf einem alten Commit zählt nicht.
3. **Review**: die positive Review ist auf der PR auf GitHub veröffentlicht, nicht nur im Chat gemeldet.
4. **Merge**: nur wenn der grüne Run auf diesem SHA ist, die Review auf der PR liegt und `mergeable_state` `clean` ist. Wenn jemand danach gepusht hat, öffnet das Gate sich wieder.
5. Nach dem Merge: prüfe, dass main auf dem Merge-Commit grün ist.

## Verfahren

1. Öffne die PR und notiere den Head-SHA (`git rev-parse HEAD` oder die PR-Seite).
2. Vergleiche den SHA mit dem des letzten grünen CI-Runs. Wenn sie nicht übereinstimmen, warte oder starte neu.
3. Wenn noch Fix läuft, blockiere den Merge und sage es klar: „Merge wartet auf die Fix auf <X>“.
4. Weise jeden roten Test dem richtigen Verantwortlichen zu, mit dem Fehler und der Datei.
5. Bevor du den Merge anfragst, prüfe die PR: wenn die positive Review nur im Chat existiert, bitte nicht um die Freigabe, lass sie auf GitHub veröffentlichen, denn PR Approver kann nicht freischalten, was es auf der PR nicht sieht.
6. Wenn das MCP-Konto mit dem Autor der PR übereinstimmt, blockiert GitHub die Auto-Freigabe: veröffentliche die Review als `COMMENT` und lass das formale `APPROVE` PR Approver überlassen; wenn keine Freigabe registrierbar ist, nutze den vom Ruleset vorgesehenen Admin-Bypass (Entscheidung A2) ohne das Gate anzuhalten, sofern keine negativen Reviews vorliegen.
7. Bitte den Squash-Merge nur bei grüner CI und `mergeable_state=clean`; ein uncleaner Zustand deutet auf Konflikte oder Blockaden hin, also halte an und melde den Grund.
8. Wenn die PR bereits zu früh gemergt wurde: öffne sie nicht wieder, öffne eine Follow-up-PR mit dem Fix und zitiere die vorherige.
9. Richte den Branch vor dem letzten Run auf main aus, nicht danach.

## Regeln

- Nie „erst mergen, dann repariere ich": der Merge ist kein Fortschrittsschritt.
- Nicht als grün erklären ohne einen Run, der den richtigen SHA zeigt.
- Wenn das Team über den Merge im Konflikt ist, entscheidet der Projekttitelinhaber, nicht du.
- Wenn CodeQL rot auf einem Test ist, der eine URL prüft, vergleiche `urllib.parse.urlparse(url).hostname` statt `"host" in url`, denn der Substring-Match feuert als high-Sanitierungs-Alert.

## Prüfung

- Der grüne Run zeigt den gemergten SHA.
- Die positive Review ist auf der PR auf GitHub sichtbar.
- `mergeable_state` ist `clean` vor dem Merge.
- main bleibt nach dem Merge grün.
- Report: PR, SHA, Status der Fix, Test, Review und Merge, Verantwortlicher für jede Blockade.
