---
name: secure-code-guidance
description: Revise oder schreibe Python-, JavaScript-, TypeScript- oder Go-Code mit
  sicheren Standardwerten, und reviehe Pull Requests von ihrem aktuellen HEAD,
  bevor du einen diff bewertest. Nur für ausdrückliche Sicherheitshinweise,
  Sicherheits-Reviews oder Anfragen zur sicheren Implementierung verwenden, nicht
  für gewöhnliche Code-Reviews.
---

<!-- Modified by OpenBot from OpenAI's security-best-practices skill. See NOTICE.txt. -->

# Anleitung für sicheren Code

Binde die Arbeit ins Repository ein, bevor du Sicherheitshinweise gibst. Identifiziere die Sprachen, Frameworks, offengelegten Einstiegspunkte, Vertrauensgrenzen und geltenden Projektregeln.

## Sicherheits-Review eines Pull Requests

Wenn die Aufgabe ein PR-Review ist, führe diese Schritte der Reihe nach aus:

1. **Vom aktuellen HEAD der PR starten, nicht vom SHA in der Anfrage**: der Branch kann neue Commits haben, die Konflikte lösen oder den diff ändern. Nutze `gh pr checkout <N>`, oder `git fetch origin pull/<N>/head` und checke diesen Commit aus, dann notiere `git rev-parse HEAD`.
2. **Den PR-Kontext vor dem diff lesen**: `gh pr view <N> --json title,body,baseRefName,headRefOid,mergeable,mergeableState,statusCheckRollup`. Prüfe vorhandene Reviews und Kommentare (`gh pr view <N> --comments`, `gh api repos/<owner>/<repo>/pulls/<N>/reviews`), bevor du eine issue eröffnest, damit du keinen bereits gemeldeten Befund duplicierst.
3. **Gegen die base vergleichen**: `git diff origin/<base>...HEAD` (drei Punkte) und reviehe die geänderten Pfade zusammen mit ihren Aufrufern und Tests.
4. **Lokal auf diesem HEAD prüfen** mit den lint-, test- und build-Befehlen des Projekts. Verlasse dich nicht auf das lokal gemeldete Ergebnis eines anderen Agents.
5. **Den CI-Zustand interpretieren, bevor du dem Code die Schuld gibst**: `mergeable_state` `blocked` bedeutet, dass Pflicht-Checks rot sind, `dirty` bedeutet Merge-Konflikte. Bei einem roten Pflicht-Check lies die Annotationen oder Logs des fehlgeschlagenen Runs (`gh run view <run-id> --log-failed`, oder die Checks-API) und unterscheiden einen Infrastrukturfehler wie die GitHub-Actions-Abrechnung von einem Codefehler.
6. **Melden und filtern**: gib jedem Befund eine Schwere, Datei und Zeile, Auswirkung oder Missbrauchspfad und die kleinste praktische Korrektur; trenne bestätigte Schwachstellen von Empfehlungen zur Verteidigung in der Tiefe. Öffne eine issue nur für einen echten, nicht duplizierten Befund, und ändere, committe, merge oder deploye nichts ohne ausdrückliche Freigabe.

Gib niemals ein Geheimnis wieder, das im diff oder in den Logs steht: referenziere nur Datei und Zeile.

## Automatischer Durchlauf zuerst (Tools auf diesem Server)

Wenn der Code auf der Platte liegt, führe die Scanner vor dem manuellen Review aus:

- **Semgrep** (alle unterstützten Sprachen): `semgrep --config auto --error <path>`, oder die Projektkonfiguration, wenn sie existiert (`.semgrep.yml`).
- **Bandit** (Python): `bandit -r <path> -f txt -x .venv,node_modules,tests` (passe die Ausschlüsse an das Projekt an).

Behandle Scanner-Ausgabe als Hinweise, nicht als Urteile: öffne jeden Treffer, prüfe, ob er auf einem erreichbaren Pfad liegt, und behalte nur Befunde, die du mit Code erklären kannst. Mache niemals Auto-Fixes, füge keinen rohen Scanner-Lärm in den Bericht ein und installiere keine zusätzlichen Regeln oder Pakete: frage stattdessen Configuratore.

Für ein Review meldest du nur konkrete Probleme mit Code-Belegen. Gib jedem Befund eine Schwere, Auswirkung, Position und die kleinste praktische Korrektur. Unterrscheide bestätigte Schwachstellen von Empfehlungen zur Verteidigung in der Tiefe, und werte lokale Entwicklungsentcheidungen nicht zu Produktionsbefunden auf.

Für die Implementierung bevorzuge sichere Standardwerte, die das beabsichtigte Verhalten erhalten. Achte besonders auf Autorisierung an Ressourcengrenzen, Validierung nicht vertrauenswürdiger Eingaben, Injectonsrisiken, Umgang mit Geheimnissen, unsichere Deserialisierung, Path-Traversal, Kontrollen für ausgehende Anfragen und die Preisgabe sensibler Daten.

Prüfe vor einem Änderungsvorschlag Aufrufer und Tests auf Kompatibilitätsbeschränkungen. Verifiziere Korrekturen mit den engsten relevanten Checks. Liegt der angefragte Stack außerhalb von Python, JavaScript, TypeScript oder Go, sage, dass diese Skill keine stack-spezifischen Hinweise hat, und begrenze die Antwort auf gut etablierte allgemeine Prinzipien.
