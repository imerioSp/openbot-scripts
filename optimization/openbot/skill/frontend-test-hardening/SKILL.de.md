---
name: Frontend test hardening
description: "Härtet Frontend-Tests in jsdom ab: Selektoren nach Rolle und
  accessiblem Label, Fake-Timer für Countdowns und Zeit-Tests, href unabhängig von
  Zeitzone und Locale, DOM und Init für jeden Test neu erstellt, Assertionen auf den
  realen Zustand (aria-busy, aria-invalid, focus). Nutze sie, wenn du fragile oder
  flaky jsdom-UI-Tests schreibst oder korrigierst."
---

# Frontend test hardening (jsdom)

## Verfahren

1. **Untersuche die bestehende Suite.** Öffne die Testdatei und ordne jeden Test nach Art der Fragilität zu: CSS-Selektoren, Zeitabhängigkeit, Zeitzone-/Locale-Abhängigkeit, geteilter Zustand, Assertionen auf Klassen. Entscheide pro Test, ob er neu geschrieben werden muss.

2. **Ersetze fragile Selektoren.** Nutze zuerst `getByRole` mit dem accessible name, dann `getByLabelText` für Felder, `getByText` für Inhalte; füge `data-testid` nur hinzu, wenn kein stabiler accessible name existiert.
   - Regel: keine Klassen oder `nth-child` verwenden, sie brechen bei jedem Markup-Refactoring.

3. **Isoliere die Zeit.** In `beforeEach`: `vi.useFakeTimers()`. Für Countdowns und Fristen: `vi.advanceTimersByTime(ms)` und assertiere den erwarteten Wert. In `afterEach`: `vi.useRealTimers()`.
   - Regel: ohne die Wiederherstellung in `afterEach` bleiben die folgenden Tests hängen oder schlagen zufällig fehl.

4. **Mache die href maskinenunabhängig.** Baue das Erwartete aus literalen Strings auf und assertiere die Link-Parameter einzeln (Datum, Titel, location mit festen Werten).
   - Regel: erzeuge das Erwartete nicht mit `new Date()` oder `toLocaleDateString()`, das Ergebnis ändert sich mit Zeitzone und Locale.

5. **Erstelle DOM und Init für jeden Test neu.** In `beforeEach`: setze `document.body.innerHTML` zurück, initialisiere das Modul mit seinen Listenern neu, stelle die Mocks wieder her (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Regel: ohne Zurücksetzen von Listenern und Init-Zustand sammeln sie sich an und die Tests werden flaky.

6. **Assertiere den realen Zustand, nicht die Klassen.** Prüfe `aria-busy`, `aria-invalid`, `disabled`, und wohin der focus geht (`document.activeElement` auf dem ersten fehlerhaften Feld oder auf der Zusammenfassung). Bei doppeltem Absenden: simuliere zwei Submits und prüfe, dass die Guard den zweiten blockiert (nur ein Aufruf des Handlers oder des fetch).
   - Regel: CSS-Klassen spiegeln den tatsächlichen accessible Zustand nicht wider.

7. **Bringe die Kommentare mit dem Verhalten in Übereinstimmung.** Wenn ein Kommentar in einer Produktionsdatei (z. B. `js/calendar.js`) vor/während des Init beschreibt, prüfe, was der Code tatsächlich tut, und korrigiere nur den Kommentar, wenn er falsch ist.
   - Regel: ändere die Produktionslogik nicht, um einen Test zum Bestehen zu bringen, außer dem Mindestmaß, das sie testbar macht.

8. **Führe die Prüfungen aus.** `npm test`, dann die Projekt-Validatoren (`validate-html`, `validate-ics` oder äquivalente). Wiederhole die Suite mit verschiedenen Zeitzonen, z. B. `TZ=UTC npm test` und `TZ=Europe/Rome npm test`.
   - Regel: gilt nur als erledigt, was mit allen probierten Zeitzonen besteht.

9. **Sauber abschließen.** Beende Previews und gestartete Prozesse; wenn du Loops oder Server gestartet hast, speichere die PIDs in einem Array (`pids+=($!)`) und tötet sie, dann prüfe mit `pgrep -af "..."`, dass nichts übrig bleibt. Kein Merge, kein Deploy.

## Was der Nutzer als Ergebnis will

- Grüne, nicht-flaky Tests, unabhängig von Maschine, Zeitzone und Locale.
- Minimale Produktionsänderungen und nur für Testbarkeit.
- Nur eine finale Nachricht mit: neue Änderungen, neuer Commit-SHA, Ergebnis der Tests (und der Validatoren).
- Kein Merge, kein Deploy, keine offene Issue ohne ausdrückliche Zustimmung.

## Wie man prüft

- `npm test` grün, mit angegebener Testanzahl.
- Projekt-Validatoren grün.
- Dieselbe Suite grün mit mindestens zwei verschiedenen `TZ`.
- `git log -1` zeigt den Commit-SHA auf dem richtigen Branch.
- `pgrep` findet keine verwaisten Prozesse.
