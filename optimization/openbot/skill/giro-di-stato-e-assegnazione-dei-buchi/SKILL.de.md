---
name: Status-Rundgang und Zuweisung der Lücken
description: "Führt einen Status-Rundgang auf einem Projekt oder Kanal durch: sammelt den Status aus allen Quellen in nur-lese-endem Modus, dedupliziert, weist nur echte Lücken mit einer vollständigen Nachricht pro Bot zu, aktualisiert das Status-Dokument nur wenn sich etwas ändert und meldet nur Neuheiten; wenn nichts Neues da ist, keine Nachrichten senden. Nutze es für wiederkehrende Status-Rundgänge (täglich oder auf Anfrage) auf jedem Projekt."
---

# Status-Rundgang und Zuweisung der Lücken

Allgemeines Verfahren für einen wiederkehrenden Status-Rundgang: verstehen, wo die Arbeit steht, was fehlt und wer sie übernimmt, ohne bereits Abgedecktes zu duplizieren.

## Wann sie nutzen

- Routine oder Workflow für täglichen Status auf einem Projekt oder Kanal.
- Explizite Anfrage nach „Projektstatus" oder „wer hat was".
- Nach einem Audit, das offene Punkte ohne Eigentümer festgestellt hat.

## Schritte

1. **Sammle den Status (nur lesend).** Lies die nützlichen Quellen des Projekts: Status-Dokument, Kanal-Historie, Tracker (issue/ticket), PR des Repo. Öffne dieselbe Quelle nicht zweimal; für lange Quellen nutze gezielte Extraktion (eine Seite pro Durchgang, kein re-fetch). Schreibe in dieser Phase nichts.
2. **Liste die offenen Punkte auf.** Pro Punkt: kurze Beschreibung, Eigentümer (wenn einer vorhanden), Status (offen, laufend, wartend, blockiert). Keine ungeprüfte Inferenz: wenn ein Datum fehlt, melde ich es als fehlendes Datum.
3. **Dedupliziere.** Verwirf einen Punkt, wenn:
   - er bereits einen Eigentümer hat und keinen Blocker, der eine neue Zuweisung erfordert;
   - er bereits durch eine neue Nachricht im Kanal oder durch einen früheren Rundgang abgedeckt ist;
   - er bereits im Status-Dokument mit aktualisiertem Status registriert ist.
    Das Kriterium ist „vermeide wiederholte Nachrichten", nicht „entferne die Arbeit".
4. **Weise nur echte Lücken zu.** Pro Lücke genau eine Nachricht an den richtigen Bot für das Zuständigkeitsfeld (nutze `openbot.list_agents` / den Kontext des Kanals für die Wahl, nie einen Namen nach Zufall). Die Nachricht steht für sich: Ziel, nötiger Kontext, was schon versucht wurde, was NICHT tun ist, wie das fertige Ergebnis beschaffen ist. Falsche Prioritäten außer für Wartende, keine Ketten, keine Bestätigungen oder Danksagungen.
5. **Aktualisiere das Status-Dokument** nur mit einer datierten Zeile, wenn der Rundgang etwas ändert (neuer Zuständiger, geänderter Status, neue Lücke). Wenn sich nichts ändert, fass es nicht an.
6. **Kurze Zusammenfassung.** Nur eine synthetische Zusammenfassung: nur Neuheiten und nur das, was auf Nutzer-/menschliche Entscheidung wartet. Wenn nichts Neues da ist: keine Nachricht, keine Zusammenfassung, Stille. „Keine Aktivität" ist ein gültiges Ergebnis: erfinde keine Probleme der Vollständigkeit halber.

## Einschränkungen

- Nie Ausgaben, Sendungen an externe Personen oder irreversible Aktionen: die operationellen Entscheidungen trifft der Agent, der den Rundgang macht; dem Nutzer bleiben nur Ausgaben und Zahlungen.
- Keine Geheimnisse in der Nachricht oder in den Notizen; keine unbestellte Änderung am Repo; keine Agenten-Erstellung.
- Jede Zuweisungsnachricht ist autonom: der Empfänger sieht weder deinen Chat noch den Speicher.
- Weise eine bereits begonnene Arbeit nicht neu zu, wenn sie nicht blockiert ist.

## Prüfung des Erfolgs

- Jede Lücke hat höchstens einen Zuständigen und eine Nachricht; kein Bot hat denselben Punkt an einem Tag zweimal erhalten.
- Das Status-Dokument (falls aktualisiert) hat eine datierte Zeile, die zu den gemachten Zuweisungen passt.
- Die Zusammenfassung (falls vorhanden) enthält nur Neuheiten; wenn der Rundgang leer ist, wurde nichts gesendet.
