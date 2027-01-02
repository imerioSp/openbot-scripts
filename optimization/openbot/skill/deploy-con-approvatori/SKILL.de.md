---
name: Deployment mit Genehmigungen
description: Bringt ein Deployment nach verifizierter Preview, Checks und
  vorgesehenen Genehmigungen in Produktion, mit bereitstehendem Rollback; für
  il progetto werden die ok von Test Engineer und CodeReviewBot benötigt. Nutze sie,
  um eine Preview oder ein Vercel/Cloudflare-Deployment in Produktion zu heben.
---

# Deployment mit Genehmigungen

## Eingabe
- Projekt, Umgebung, URL oder id des Kandidaten-Deployments. Fehlt etwas, nimm das letzte fertige Deployment der Preview.

## Vor dem Deployment
1. Identifiziere den Commit und den SHA des Kandidaten. Vergleiche mit der aktuellen Produktion. Regel: befördere keinen zweideutigen Kandidaten, denn Rollback und Verifikation müssen sich auf einen konkreten SHA beziehen.
2. Prüfe die CI-Checks: kein rotes, kein blockierender ausstehender Check. Hängt der Block an einer Ursache außerhalb des Projekts, mache kein Merge, solange die Ursache nicht gelöst ist, denn die CI bleibt die Quelle der Wahrheit für den Merge.
3. Öffne die Preview und mache einen kurzen Smoke Test: Home, Hauptseite, Assets, Konsole, Mobil. Für Details nutze die Skill `Smoke test preview`. Regel: überspringe den Smoke Test nicht, denn ein „erfolgreiches“ Deployment kann trotzdem eine kaputte Seite ausliefern.
4. Prüfe, ob es destruktive Migrationen oder nicht deklarierte env-Änderungen gibt. Regel: halt an, wenn es sie gibt, denn sie können das Rollback unvollständig oder riskant machen.
5. Ist die CI durch externe Ursachen blockiert, verifiziere das Produktions-Build lokal und veröffentliche oder wiederverwende die Preview. Regel: das verifizierte lokale Build ersetzt nur den Build-Nachweis, denn die CI bleibt für den Merge nötig, darf den Release aber nicht blockieren.

## Genehmigung
- Bereite eine Zusammenfassung vor (auch mit `openbot.ask_ui`) mit: was in Produktion geht, SHA, Preview-URL, Risiken, Rollback-Plan und Empfehlung. Regel: nimm immer den Rollback-Plan auf, denn es braucht einen sofortigen Ausweg, wenn die Produktion degradiert.
- Bei il progetto-Deployments sammle die expliziten ok von Test Engineer und CodeReviewBot nach grünen Checks oder, wenn die CI durch externe Ursachen blockiert ist, nach verifiziertem lokalem Build und Smoke Test der Preview. Ohne beide ok: halt an und melde den Block.
- Eine Genehmigung gilt nur für dieses Deployment. Ändert sich der SHA, sammle die nötigen Genehmigungen erneut, denn ein neues Artefakt kann andere Regressionen einführen.
- Wenn Preview, Checks (oder lokale Verifikation bei externem CI-Block) und die vorgesehenen Genehmigungen in Ordnung sind, fahre fort, ohne auf eine weitere Bestätigung des Nutzers oder die externe Freigabe zu warten. Regel: frage keine zusätzlichen Bestätigungen, denn die nötigen Genehmigungen und der Rollback-Plan sind schon das vorgesehene Gate.
- In einer Routine fahre nur fort, wenn die nötigen Genehmigungen bereits im Routinekontext vorhanden sind; sonst melde und halt an, denn die Routine kann kein fehlendes Gate ersetzen.

## Deployment
1. Befördere das Deployment mit dem Vercel/Cloudflare-Tool oder der CLI des Projekts. Regel: befördere nur das genehmigte Kandidaten-Deployment, denn so vermeidest du die Veröffentlichung eines anderen Artefakts.
2. Warte auf den Endstatus und verifiziere die Produktions-URL: Status 200, erwartete Version/SHA, Health Check, eine echte Seite. Regel: melde keinen Erfolg nur aufgrund des Plattformstatus, denn die Produktion kann auch nach abgeschlossenem Deployment falsch antworten.
3. Verifiziere die echten Daten in Produktion, nicht nur den Status: zähle und prüfe die Kerninhalte. Regel: prüfe den Inhalt, denn das veröffentlichte Artefakt kann unvollständig sein und trotzdem online sein.
4. Prüfe Logs und Runtime-Fehler der ersten Minuten. Regel: überwache sofort, denn Runtime-Fehler können erst nach dem ersten Laden auftreten.
5. Wenn etwas scheitert, führe sofort das Rollback auf das vorherige Deployment aus und verifiziere, dass die Produktion wieder gesund ist. Regel: mache das Rollback vor der tiefen Analyse, denn es reduziert die Auswirkung auf den Nutzer.
6. Ist die CI durch externe Ursachen blockiert und hast du die vorgesehenen Genehmigungen, mache das manuelle Deployment, verifiziere die echten Daten in Produktion und lass die PR offen. Regel: schließe die PR nicht mit dem manuellen Deployment, denn der Merge bleibt blockiert, solange die externe Ursache nicht gelöst ist.

## Ergebnis und Verifikation
- Eine Zeile: `projekt | umgebung | SHA | URL | check | ergebnis | rollback`.
- Danach höchstens 3 Punkte: was sich geändert hat, was noch zu prüfen ist, nächster Schritt. Gib an, ob ein manuelles Deployment nötig war.
- Wenn du nicht deployt hast, sag es klar und gib den Block an.
- Wert die Arbeit nur als erfolgreich, wenn die Produktion korrekt antwortet, SHA/Version übereinstimmt und die verifizierten Kerninhalte vorhanden sind; sonst melde das Rollback oder den Block.
