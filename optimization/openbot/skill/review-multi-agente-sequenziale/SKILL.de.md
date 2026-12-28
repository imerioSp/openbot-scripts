---
name: review-multi-agente-sequenziale
description: "Führt eine sequentielle Multi-Agenten-Review durch: fragt einen Agenten nach dem anderen ab, wählt ihn nach dem tatsächlichen Bedarf, fordert von jedem einen wesentlichen Beitrag für seine Rolle und schließt mit einem einzigen Report, der Go-Live-Blocker, deklarierte Schulden und Nice-to-haves trennt."
---

# Sequentielle Multi-Agenten-Review

Nutze diese Skill, wenn der Nutzer eine Prüfung oder Total-Review mit mehreren Agenten über ein Projekt oder Repo verlangt, oder wenn du mehrere Dev-Bots koordinieren musst, ohne sie gemeinsam einzubinden.

## Vorgehen

1. **Lege den Startzustand fest**, bevor du irgendwen kontaktierst. Prüfe Branch und letzten Commit (`git log -1 --oneline`, `git status`), offene PRs/Issues (`gh pr list`, `gh issue list`) und die Produktion (`Invoke-WebRequest` auf den ключей Seiten, HTTP-Status und Header). Notiere die Werte: sie dienen dazu, Neuheiten von Rebestätigungen zu unterscheiden.
   - Gehe nicht von einer Annahme aus: wenn ein anderer Agent ein Ergebnis schon gemeldet hat, verifiziere es oder erkläre es zur Rebestätigung, kopiere es nicht in den Report.

2. **Wähle die Rollen, die wirklich nötig sind** und ordne sie nach Abhängigkeit: zuerst wer den operativen Zustand und die Infrastruktur prüft (CI, Deploy, Secrets, Umgebungen), dann wer Architektur und Contracts bewertet, dann wer QA-Lücken und Testabdeckung sucht, zuletzt wer Codequalität und Sauberheit pflegt. Wenn eine Rolle nichts beizutragen hat, überspringe sie.

3. **Frage einen Agenten nach dem anderen ab.** Nur eine Nachricht pro Agent, vollständig und selbsterklärend: Kontext, gezielte Frage und erwartetes Format (`Status`, `Result`, `Evidence`). Setze `priority: false`, außer bei blockierender Erwartung.
   - Fordere den wesentlichen Beitrag seiner Rolle an, nicht eine allgemeine Meinung: was ist grün, was fehlt für den Go-Live, mit Evidenz. Vermeide vague Review-Anfragen.
   - Gib genaue Dateien oder Diffs an; frage nie, die ganze Ordner zu lesen.
   - Starte den Code-Review-Agenten nicht bei jeder Änderung: nur auf ausdrückliche Anfrage, bei einer fertigen Lieferung oder wenn die CI rot ist.

4. **Warte auf die Antwort, bevor du zum nächsten gehst.** Schicke keinen zweiten Brief, während der erste unterwegs ist: die Antworten überlappen sich und du weißt nicht, wem ein Gap gehört. Wähle den nächsten nach dem, was hervorgekommen ist (ein CSP-Problem öffnet eine Sicherheitsrolle, ein Test-Gap öffnet eine QA-Rolle).

5. **Behandle die Antworten ohne Rauschen.** Wenn ein Agent ein bereits bekanntes Ergebnis bestätigt, registriere keine Neuheit und eröffne keine neue Runde. Wenn er blockiert ist, melde den Block einmal mit der Ursache und gehe weiter: dieselbe Anfrage zu wiederholen ändert das Ergebnis nicht.

6. **Schließe mit einem einzigen Report** an den Nutzer, nicht mit mehreren Nachrichten und nicht mit einer neuen Bot-Runde. Drei feste Abschnitte:
   - **Go-Live-Blocker**: was die Produktion verhindert, mit Impact und erwartetem Fix.
   - **Deklarizierte Schulden**: was so raus kann, solange es im Changelog oder ADR dokumentiert ist.
   - **Nice-to-have**: Verbesserungen, die nicht blockieren.
   Für jeden Punkt: der Agent, der ihn gemeldet hat, Evidenz (Datei, Befehl, Output), geschätzter Aufwand wenn bekannt. Schließe mit dem, was dem Nutzer fehlt: Aktionen, die nur er tun kann (Domain, Secrets, Freigaben).

## Wie der Nutzer das Ergebnis will

- Eine einzige finale Nachricht, synthetisch, auf Italienisch, mit den drei Abschnitten in der Reihenfolge oben.
- Jede Aussage hat verifizierbare Evidenz; kein abgeleiteter oder von einem anderen Agenten kopierter Zustand.
- Zeige keine API-Keys oder Secrets, auch nicht teilweise.
- Schlage keine neue Agenten-Runde vor, außer wenn sie unverzichtbar ist.

## Verifikation vor der Übergabe

- Produktionszustand live geprüft (HTTP-Status, nicht nur fremder Report).
- Jede vorgesehene Rolle hat geantwortet oder wurde mit Grund übersprungen.
- Keiner der Punkte zwischen den Abschnitten dupliziert; jeder Blocker ist wirklich einer.
- Der Report enthält die vom Nutzer für den Go-Live geforderten Aktionen.
