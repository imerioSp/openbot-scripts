---
name: OpenBot-Workflow-Audit
description: "Führt das Audit der OpenBot-Workflows durch: inventarisiert aktive Workflows,
  erkennt lange Ketten, nicht propagierte Guards, inaktive Output-Kanäle und
  irreversibile Aktionen ohne Genehmigung, und schlägt Aufteilungen,
  Zusammenlegungen, Eliminiierungen oder neue Routinen vor. Verwende es, wenn du die
  OpenBot-Workflows prüfen und optimieren musst, auch als periodisches Audit."
---

# OpenBot-Workflow-Audit

## Vor dem Start
- Zähle die aktiven Workflows auf, indem du für jeden Titel, Beschreibung, Instruktionen, Steps, Trigger und Output liest.
- Hole für jeden Workflow die letzten Runs und deren Ergebnis.
- Prüfe, jeder Output-Kanal noch aktiv existiert: ein archivierter Kanal lässt den Run scheitern, auch wenn die Arbeit Erfolg hatte.
- Hole die aktualisierten OpenBot-Guidelines (GitHub-Repo, Discord, offizielle Doku). Zitiere nur, was du verifiziert hast; ist eine Quelle nicht erreichbar, erkläre es und erfinde nichts.

## Inventar
- Baue eine Tabelle: Workflow, Frequenz, Agent-Steps (seriell/parallel), Output, letzter Run, Urteil.
- Berechne, wo die Kosten konzentrieren: wenige Workflows mit vielen Steps sind mehr wert als Titel-Retuschen.
- Markiere Workflows ohne registrierte Runs: du weißt nicht, ob sie funktionieren; erkläre es, statt es anzunehmen.

## Analyse jedes Workflows
1. Zähle die Steps in Serie. Teile lange Ketten: ein gescheiterter Step stoppt alle nachgelagerten Knoten, und es gibt keinen automatischen Retry.
2. Prüfe die Propagation der "no work"-Guards. Jeder Step sieht nur den Output des vorherigen Steps, also propagiert die Guard nicht von allein: setze direkt nach dem Pre-Check einen bedingten Zweig, der den Flow mit einer kurzen Nachricht schließt, wenn keine Arbeit ansteht.
3. Prüfe die verwendeten Tools. `routine_no_update` und `routine_report_failure` gelten nur in Routinen: in einem Workflow nutze `[[no-update]]`, um still zu bleiben, und schreibe das Ergebnis ins Report.
4. Identifiziere irreversible Aktionen (Merge, Löschungen, Deploy). Setze vor jeder einen Approbations-Knoten und einheitliche Policy: wenn ein Workflow Genehmigung verlangt und ein anderer nicht, angleichen.
5. Suche versteifte Kontexte, die altern (Referenznummern, vergangene Zustände). Ersetze sie durch die Lesung des aktuellen Zustands.
6. Suche Redundanzen: doppelte Bereiche zwischen Workflows, duplizierte Issues aus parallelen Steps. Fasse Bereiche zusammen oder reduziere sie und lasse Duplikate im Summary-Step schließen oder vereinigen.
7. Prüfe Zeitkonflikte: rücke benachbarte Runs auseinander und verschiebe Anker, wenn zwei Arbeiten mit wenigen Minuten Abstand starten.
8. Bewerte neue Workflows oder Routinen nur, wenn sie eine echte Lücke decken; keine zusätzlichen Kontroll-Routinen.
9. Revidiere Titel, Beschreibung, Instruktionen und Steps: unklare oder ambiguierte Titel klarstellen; wiederholte oder widersprüchliche Instruktionen reduzieren, ohne Funktionierendes umzuschreiben.

## Entscheidungen
- Teile auf, wenn die Kette lang ist und die Steps unabhängig sind.
- Fasse zusammen, wenn zwei Workflows dieselbe Arbeit machen oder sich überschneiden.
- Eliminiere nur, wenn die Arbeit bereits gedeckt ist und kein Output von diesem Workflow abhängt; im Zweifel fragen.
- Wende Verbesserungen ohne warten an, außer Ausgaben, Sendungen an Personen, Zugriffe oder irreversible Aktionen: dafür Genehmigung mit den exakten Worten des Nutzers anfragen.
- Eine Routine darf die Workflows nicht ändern: kommt die Anfrage von einer Routine oder müssen die Änderungen von jemand anderem angewendet werden, wende sie nicht selbst an.

## Ausgabe
- Gibt es nichts Neues oder Relevantes, sende keine Nachricht.
- Wenn du die Änderungen angewendet hast: eine einzige Nachricht mit Zusammenfassung oben, Inventar-Tabelle, relevanten Problemen, angewendeten Änderungen. Beschreibe jede Änderung mit messbarer Wirkung (gesparte Steps, Tokens, robustere Runs), nicht mit generischen Urteilen. Erkläre, was du nicht verifiziert hast (z. B. ein noch nicht ausgeführter bedingter Zweig) und wann du es sehen wirst. Schließe mit der nächsten nützlichen Frist (nächster Run oder nächstes Audit) ohne Tests zu versprechen, die du nicht gemacht hast.
- Müssen die Änderungen von jemand anderem angewendet werden: das Ergebnis ist nur die fertige Nachricht zum Einfügen für diese Person. Gib für jede Änderung an, was zu ändern ist, wo (Workflow/Knoten/Routine), was gleich bleibt, und frage eine Bestätigung nach erlediger Arbeit (Elementname und aktualisierte Revision/Status). Nimm für jede Änderung die erwartete messbare Wirkung auf. Füge keinen anderen Text außerhalb der Nachricht hinzu.

## Endverifikation
- Revidiere jeden geänderten Workflow: Trigger, Step-Reihenfolge, Output, Guards.
- Bestätige, dass die Output-Kanäle aktiv sind und Genehmigungen irreversiblen Aktionen vorausgehen.
- Bestätige, dass keine Routine-Tools oder festen Zahlen übrig bleiben.
- Wenn du das vollständige Report gesendet hast, bestätige, dass es die nächste nützliche Frist und die Verifikationsgrenzen enthält.