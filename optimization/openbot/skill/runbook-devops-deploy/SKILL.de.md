---
name: runbook-devops-deploy
description: "Runbook für Deploy, CI/CD, Secrets und Rollback einer Web-App, inklusive Domain-/DNS-Anbindung, Verwaltung von PRs mit roter CI, fehlgeschlagenen E2E, Konflikten oder offenen Jira-/Linear-Issues und dem Merge genehmigter PRs, auch als Admin, wenn die Checks nur wegen Billing rot sind. Nutze es, wenn du ausliefern, eine Pipeline konfigurieren, eine Domain anbinden oder einen Dienst wiederherstellen musst."
---

# Runbook DevOps Deploy

## Vorgehen
1. **Pre-flight**: Repo/Branch, CI grün, Variables/Secrets vorhanden (niemals im Klartext), Backup falls nötig.
   - Ist ein CI-Job rot, lies das Job-Log, bevor du die Ursache hypothesierst: der Fix muss vom echten Fehler ausgehen.
   - Ist die Ursache das Lockfile, regeneriere `package-lock.json` mit derselben npm-Major-Version, die die CI nutzt (z. B. npm 10 auf Node 22), und prüfe, dass `npm ci --dry-run` mit dem npm der CI und mit dem Standard-npm besteht, bevor du pushst: ein mit einer anderen Major erstellter Lock kann lokal bestehen und in CI fehlschlagen.
2. **Branch, PR und Merge**: richte den Branch auf `main` aus; ist die PR in Konflikt, mergie `origin/main` in den Branch und mache einen normalen Push, nie Force Push: du erhältst die geteilte Historie. Löse nur den Konflikt, führe dann `actionlint` aus und warte auf grüne Checks, bevor du den Merge beantragst.
   - Ist die PR `behind` und der E2E rot, aktualisiere den Branch von `main`, reproduziere den Test lokal und prüfe die exakte Header-Erwartung (z. B. `noindex, nofollow`), dann korrigiere und melde den neuen SHA mit grünen Checks: eine falsche Erwartung lässt den E2E fehlschlagen, auch wenn der Code korrekt ist.
   - Ist ein CI-Check nur bei einem gewollten Gate-Step rot (z. B. ein Gate für ein Major-Framework-Update), schwäche die Audit nicht: mache den Audit-Step (high) blockierend, indem du `continue-on-error` entfernst, und entferne das nun redundante Gate, mit der minimalen Änderung nur am Workflow und ohne den Anwendungscode anzufassen. Committie auf dem PR-Branch (nie Force Push), damit der Check wieder läuft, prüfe das Ergebnis und lasse den Merge dem, der die PR eröffnet hat.
   - **Merge**: prüfe vor dem Merge, ob offene Jira- oder Linear-Issues zur PR existieren: wenn ja, mergie nicht und bitte den Orchestrator, die Fixes zu lenken. Nach dem Fix warte auf die Regression am neuen SHA und prüfe, dass die PR `MERGEABLE` ist. Mit dem ausdrücklichen OK von Test Engineer und CodeReviewBot mergie die PR ohne weiteres menschliches OK (außer Billing-Ausnahme), aber erst nach Rebase oder Aktualisierung des Branch von `main`, grüner CI und der Prüfung, dass der Diff tatsächlich die vom Titel beschriebene Änderung enthält. Fällt der automatische Merge aus, nutze den manuellen. Ist ein Check aus realem Grund rot oder der Diff inkonsistent zum Titel, mergie nicht und bitte, die PR neu zu machen.
   - **Billing-Ausnahme**: ist die PR nur durch rote Checks wegen GitHub-Actions-Billing blockiert (kein realer Test-/Build-/Lint-Fehler) und hat der Nutzer dem Admin-Merge ausdrücklich zugestimmt, mache den Admin-Merge: lies den Branch-Schutz von `main` (z. B. `gh api repos/{owner}/{repo}/branches/main/protection`), speichere den Originalwert von `enforce_admins`, deaktiviere ihn, wenn aktiv, mergie über die REST-API (z. B. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<Methode>`) und stelle dann den Originalwert wieder her und verifiziere ihn. `gh pr merge --admin` allein genügt nicht bei aktivem `enforce_admins`, und der GitHub-MCP-Server kann den Merge wegen des roten Checks ablehnen: die REST-API mit Admin-Rechten funktioniert.
3. **Domain und DNS** (wenn du eine neue Domain anbindest): erstelle zuerst die Zone auf Cloudflare, lasse dann den Registrar die Nameserver setzen und warte den Status `active` ab, bevor du die Domain mit dem Projekt verbindest.
   - Unmittelbar nach dem Kauf kann der `.it`-Registry für einige Stunden NXDOMAIN liefern: prüfe NS/RDAP erneut, bevor du die Arbeit blockierst, denn die Registrierung ist möglicherweise noch nicht propagiert.
   - Ist die Domain nicht registriert, melde dem Nutzer, was fehlt, ohne sie zu kaufen: der Kauf ist eine Entscheidung des Nutzers.
4. **Deploy**: exakte Schritte (Build, Migrationen, Release); eine Änderung pro Schritt.
   - Steht eine vom Build genutzte Datendatei (z. B. `data/contests.json`) im `.gitignore`, sieht der GitHub-Build sie nicht und der Deploy veröffentlicht stillschweigend den alten Snapshot: committie die Datei oder generiere sie in der CI und schließe sie ins Artefakt ein.
   - Füge dem Workflow eine Wächterfunktion hinzu: in Produktion schlägt sie fehl, wenn der Export fehlt (in der Preview nur Hinweis) und wenn der `count` nicht konsistent ist, damit keine veralteten Daten veröffentlicht werden.
   - Prüfe vor der Promotion den Produktions-Build lokal mit der echten Datei und den Produktions-Header-Check.
5. **Verifikation**: Healthcheck, Logs, Smoke-Test des kritischen Flusses.
6. **Rollback**: wie man zur vorherigen Version zurückkehrt und wann man es tut.
7. **Post**: notiere, was sich geändert hat und wo.

## Ausgabe
- Executierte Checkliste mit Ergebnis pro Schritt.
- Wiederholbare Befehle/Aktionen (ohne Secrets).

## Verifikation
- CI grün vor Merge/Deploy, außer rote Checks nur wegen Billing mit Admin-Merge und ausdrücklichem OK des Nutzers.
- `npm ci --dry-run` ok mit dem npm der CI und mit dem Standard-npm, wenn das Lockfile wechselt.
- `actionlint` sauber und grüne Checks nach der Konfliktauflösung.
- E2E lokal reproduziert und erwartete Header verifiziert, bevor der neue SHA gemeldet wird.
- Keine offenen Jira-/Linear-Issues zur PR vor dem Merge; bei offener Issue bleibt der Merge blockiert und der Fix wird dem Orchestrator zugewiesen.
- Nach einem Fix grüne Regression am neuen SHA und PR `MERGEABLE`.
- Fällt der automatische Merge aus, manuelle Merge ausgeführt und verifiziert.
- Cloudflare-Zone `active` und konsistente NS/RDAP vor der Domain-Anbindung.
- Lokaler Produktions-Build mit echter Datendatei und `check-headers` production OK vor der Promotion.
- Workflow-Wächter verifiziert: fehlender Export schlägt in Produktion fehl (Hinweis in Preview), inkonsistenter `count` ist ein Fehler.
- Nach einem Admin-Merge wegen Billing ist `enforce_admins` auf den Originalwert wiederhergestellt und verifiziert.
- Rollback definiert, bevor Produktion angefasst wird.
