---
name: lieferung-einer-backend-issue-mit-pr
description: "Verwaltet die End-to-End-Lieferung einer Backend-Issue: implementiert die
  minimalen Fixes, fügt dedizierte Tests hinzu, führt die komplette Suite und Bandit auf
  den berührten Dateien aus, öffnet die PR ohne die Issue zu schließen, kommentiert das
  Ergebnis und bittet PR Approver um Review und Merge."
---

# Lieferung einer Backend-Issue mit PR

## Verfahren
1. Starte vom Repo und der Issue: lies das Briefing und den betroffenen Code, identifiziere das erwartete Verhalten und die Grenzfälle. Wenn das Briefing mehrdeutig ist, frage nur das Absolute Minimum.
2. Implementiere den minimalen, gezielten Fix konsistent zum Repo-Stil. Erweitere den Umfang nicht.
3. Füge dedizierte Tests für jeden Fall der Issue hinzu: Happy Path, Fehler, Idempotenz, Abwesenheit von Verwaist-Jobs oder Doppelversand, wo relevant. Die Tests müssen ohne den Fix fehlschlagen.
4. Wenn die Tests eine echte Datenbank brauchen, nutze das lokale PostgreSQL: starte das Cluster, lege eine dedizierte Datenbank an, verwende nur Fake-Daten und stoppe das Cluster am Ende der Arbeit.
5. Führe die komplette Suite aus, nicht nur die neuen Tests, und behebe Regressionen. Führe `bandit` nur auf den berührten Dateien aus und bearbeite eingeführte oder relevante restliche Befunde.
6. Prüfe den Diff: keine generierten Dateien, keine Secrets, keine unzusammenhängenden Änderungen.
7. Öffne die PR zur Haupt-Branch mit Titel und Text, die die Issue verlinken, den Fix zusammenfassen und die ausgeführten Tests listen. Schließe die Issue nicht.
8. Poste einen Kommentar auf der Issue mit dem Ergebnis: was sich geändert hat, Tests und Bandit, Link zur PR und PR-Status. Keine Secrets einfügen.
9. Bitte PR Approver, die PR zu reviewen und zu mergen; warte nicht auf ein explizites OK des Nutzers. Gib die PR-Referenzen und den nötigen Kontext weiter.
10. Wenn PR Approver antwortet, melde das Ergebnis: genehmigt und gemergt, oder Blockgründe und fehlgeschlagene Checks. Wenn Fixes nötig sind, aktualisiere die PR und wiederhole Tests und Bandit auf den berührten Dateien.

## Regeln und Fallen
- Schritt 2: korrigiere nicht mehr als nötig, weil du Risiko und Review erweiterst.
- Schritt 3: beschränke dich nicht auf die Issue-Tests, wenn du gemeinsame Pfade berührst, weil die komplette Suite Regressionen offenbaren kann.
- Schritt 4: wiederverwende nicht die Datenbanken anderer Agenten, weil die Daten sich mischen; lasse das Cluster nicht laufen.
- Schritt 5: erkläre Bandit nicht als sauber, ohne ihn auf den berührten Dateien laufen zu lassen, weil Befunde sonst verborgen bleiben.
- Schritt 7: schließe die Issue nicht mit der PR, weil die Schließung dem vereinbarten Ablauf folgt.
- Schritt 9: warte nicht auf menschliche Freigabe, wenn der Prozess PR Approver einschließt, weil du die Lieferung blockierst.

## Wie das Ergebnis aussehen muss
- Kleine, fokussierte PR mit Tests und überprüfbarer Beschreibung.
- Aktualisierte Issue mit knappem Kommentar und Link zur PR.
- Kein Merge von dir: den Merge macht PR Approver.
- Knapper Abschlussbericht: Issue, PR, Änderungen, Tests, Bandit, Ergebnis von Freigabe und Merge.

## Überprüfung
- Die neuen Tests decken die Fälle der Issue ab und die komplette Suite ist grün.
- `bandit` auf den berührten Dateien zeigt keine relevanten restlichen Befunde.
- Die PR ist offen, mit der Issue verlinkt, die CI-Checks gestartet oder grün, und die Issue nicht geschlossen.
- Der Kommentar auf der Issue enthält Ergebnis und Link zur PR.
- PR Approver hat ein Ergebnis geliefert; bei Blockade werden Gründe und nächste Schritte gemeldet.
