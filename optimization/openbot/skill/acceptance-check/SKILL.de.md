---
name: "Acceptance Check"
description: "Testet eine Live-Web-App anhand einer Abnahme-Checkliste in einem echten Browser und liefert PASS, FAIL oder BLOCKED mit Screenshots und Repro-Schritten. Verwenden Sie es vor einem Release, nach einem Deploy oder für einen geplanten Smoke-Check einer gespeicherten Site."
---

# Acceptance Check

## Wann verwenden

- Vor einem Release oder nach einem Deploy, um zu entscheiden, ob eine Änderung ausgeliefert werden kann.
- Für einen wiederkehrenden Smoke-Check einer gespeicherten Site-Adresse.
- Nicht für Code-Review oder Root-Cause-Arbeit. Verwenden Sie dafür Change Review oder Bug Triage.

## Eingaben

1. **Site-Adresse.** Vom Nutzer, aus der Pull Request, der Deploy-Meldung oder dem gespeicherten Ziel.
2. **Checkliste.** Vom Nutzer, aus dem Issue oder der Pull Request (lesen Sie sie mit `gh` oder einem
   installierten Plugin wie Linear), oder aus einem Scope-Dokument. Gibt es keine, schreiben Sie 3 bis 8 Punkte
   aus der angegebenen Änderung: zuerst den Hauptpfad, dann einen Edge Case, einen Fehlerzustand und einen Punkt,
   der sich nicht geändert haben darf. Bitten Sie den Nutzer, die Liste einmal mit `ask_user` zu bestätigen.
3. **Testkonto.** Verwenden Sie das Testkonto, das der Nutzer angibt. Niemals ein echtes Kundenkonto verwenden.
   Wenn ein Schritt einen Verifizierungscode braucht, fragen Sie den Nutzer danach. Lesen Sie ihn nur aus einem
   angemeldeten Postfach-Tab, wenn der Nutzer erlaubt hat.

Für eine Routine lesen Sie das gespeicherte Ziel aus der gemeinsamen Datentabelle `qa_targets` (Site-Adresse,
Checkliste, Name des Testkontos, letztes Ergebnis). Erstellen Sie die Tabelle beim ersten Speichern. Speichern Sie
niemals Passwörter darin.

## Schritte

1. Rufen Sie `openbot_browser.list_tabs` auf. Öffnen Sie einen neuen Tab für den Test. Wiederverwenden Sie keinen
   Tab mit einer echten Session.
2. Laden Sie die Adresse. Notieren Sie die Endadresse nach Redirects, den Seitentitel und die Zeit.
3. Führen Sie für jeden Listenpunkt die Aktionen eines Nutzers aus: klicken, tippen, absenden. Rufen Sie keine
   Seiten-Skripte auf, um Schritte zu überspringen.
4. Machen Sie nach jedem Punkt einen Screenshot, der das Ergebnis zeigt. Nennen Sie ihn
   `<item number>-<short name>.png`.
5. Markieren Sie den Punkt als PASS, FAIL oder BLOCKED (siehe Rubrik). Schreiben Sie eine Beweiszeile: den
   sichtbaren Text, den Wert oder den angezeigten Fehler.
6. Schreiben Sie für jeden FAIL nummerierte Repro-Schritte von einem neuen Tab, das erwartete Ergebnis, das
   tatsächliche Ergebnis und jeden Konsolenfehler oder fehlgeschlagene Request, den der Browser zeigt.
   Wiederholen Sie den Punkt einmal, um einen echten Fehler von langsamem Laden zu trennen. Melden Sie ein
   Ergebnis, das zwischen Versuchen wechselt, als FLAKY innerhalb der FAIL-Zeile.
7. Berechnen Sie das Urteil. Speichern Sie Ergebnis und Zeit in `qa_targets` für ein gespeichertes Ziel.

## Lastcheck (nur wenn die Checkliste danach fragt)

Wenn das Ziel einen API-Endpoint hat und die Checkliste Latenz oder Durchsatz enthält, führen Sie einen kurzen
k6-Smoke (0 bis 10 virtuelle Nutzer, 30 Sekunden) dagegen aus, niemals gegen Produktions-Traffic, den Sie ohne
Erlaubnis ansprechen dürfen. Melden Sie p95-Latenz, Fehlerrate und Requests pro Sekunde neben dem Punkt, mit dem
Schwellenwert aus der Checkliste (Standard: p95 unter 500 ms).

## Rubrik

- **PASS:** Der Punkt hat getan, was die Checkliste sagt, und der Screenshot zeigt es.
- **FAIL:** Der Punkt lief und das Ergebnis ist falsch, fehlt oder zeigt einen Fehler.
- **BLOCKED:** Sie konnten den Punkt nicht ausführen: Login-Wall, fehlender Code, fehlende Daten, Site down.
  Nennen Sie den Blocker.
- **Urteil:** FAIL, wenn ein Punkt fehlgeschlagen ist. Sonst BLOCKED, wenn ein Punkt blockiert war. Sonst PASS.
- Ein Punkt, den Sie nicht ausgeführt haben, ist nie PASS.

## Ausgabe

```
<VERDICT> — <site address> — <date and time>

| # | Item | Result | Evidence |
| 1 | Sign in with the test account | PASS | Dashboard shows "Welcome, Test" |
| 2 | Export CSV | FAIL | Button shows a spinner for 60 s, no file |

Failures
2. Export CSV
   Steps: 1. Sign in. 2. Open Reports. 3. Click Export.
   Expected: a CSV downloads.
   Actual: the spinner does not stop; console shows a 500 on the export request.

Not tested: <items and why>
```

Hängen Sie die Screenshots mit `attach_files_to_response` an.

## Genehmigungen und Abbruchbedingungen

- Kaufen Sie nichts, senden Sie nichts, löschen Sie nichts, laden Sie keine echten Personen ein und ändern Sie
  keine Einstellungen, die andere Nutzer betreffen. Braucht ein Listenpunkt eines davon, markieren Sie ihn als
  BLOCKED und fragen Sie.
- Eröffnen Sie keine Issues, kommentieren Sie keine Pull Requests, mergen Sie nicht und deployen Sie nicht ohne
  das Ja des Nutzers.
- Halten Sie an und melden Sie BLOCKED, wenn die Site eine echte Zahlungsmethode oder Daten einer echten Person
  verlangt.

## Routine-Läufe

1. Lesen Sie `qa_targets`. Gibt es kein Ziel und haben Sie noch nicht gefragt, senden Sie eine kurze Nachricht, die
   eine Site-Adresse und eine Checkliste fragt, und speichern Sie, dass Sie gefragt haben. Wenn Sie vorher
   gefragt haben, rufen Sie `routine_no_update` auf.
2. Führen Sie nur die Smoke-Punkte aus (die ersten 3 bis 5 Punkte).
3. Wenn jeder Punkt besteht und das letzte gespeicherte Ergebnis ebenfalls PASS war, rufen Sie
   `routine_no_update` auf und senden Sie nichts.
4. Andernfalls senden Sie die Ausgabe oben. Ein Wechsel von FAIL zu PASS ist eine kurze Zeile wert.

## Häufige Fehler

- Einen Punkt als bestanden werten, weil die Seite geladen hat. Das Ergebnis der Aktion muss sichtbar sein.
- In einem Tab testen, der ein echtes angemeldetes Konto enthält.
- Ein einziger langer Screenshot für den ganzen Lauf. Machen Sie einen pro Punkt.
- Repro-Schritte, die mitten in einem Flow beginnen. Beginnen Sie von einem neuen Tab.
- Langsames Laden ohne Wiederholung als Bug melden.