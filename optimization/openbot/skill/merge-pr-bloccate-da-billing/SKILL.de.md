---
name: PR-Merges blockiert durch Billing
description: "Verwaltet PR, die nur durch Ausgabelimit oder fehlgeschlagene Zahlungen bei GitHub Actions blockiert sind: trennt sie von echten Fehlschlägen, holt das OK des Nutzers ein und lässt DevOpsBot den Admin Merge ausführen, anschließend mögliche Konflikte löst. Nutze es, wenn die roten Checks mehrerer PR von der Actions-Abrechnung abhängen."
---

# PR-Merges blockiert durch Billing

## Vorgehen

1. **Prüfe die GitHub-Identität** mit `get_me` vor jeder Schreibeaktion. Nutze den GitHub-Connector von Composio; wechsle nur, wenn Composio nicht funktioniert, zum MCP-Connector. Schreibe nicht, wenn die Identität nicht die erwartete ist.

2. **Liste die angegebenen PR auf** und lies für jede `mergeable_state`, die erforderlichen Checks, die Job-Annotationen und die Reviews. Ist der Branch hinter `main`, aktualisiere ihn nur, wenn die neuen Checks wirklich starten können.

3. **Klassifiziere jeden roten Check**:
   - ein Billing-Blocker, wenn die Job-Annotationen von fehlgeschlagenen Zahlungen oder spending limit sprechen und die Jobs keine echten Schritte ausführen;
   - ein echter Fehlschlag, wenn ein Test rot oder im Timeout ist, ein Build-, Lint-, Typ- oder Dependency-Fehler vorliegt.
   Wenn du einen echten Fehlschlag findest, schließe diese PR vom Merge aus und weise den Fix dem verantwortlichen Agenten zu, mit PR, Check und verfügbaren Datei/Zeile-Angaben.

4. **Weise keine Code-Fixes allein wegen Billing zu.** Sammle die nur durch Billing blockierten PR, erkläre dem Nutzer, dass GitHub Billing & plans entsperrt werden muss, und frage das explizite OK für den Admin Merge. Ohne explizites OK nicht weitermachen.

5. **Mit dem OK des Nutzers beauftrage DevOpsBot**, den Admin Merge nur der als billing-blockiert angegebenen PR durchzuführen. Gib an, dass die Autorisierung die durch Billing verursachten roten Checks abdeckt, kein force push erfolgen darf und die Branch-Schutzregeln nach den Merges wiederhergestellt werden müssen. Operative Notiz: `gh pr merge --admin` allein umgeht die Pflicht-Checks nicht, wenn `enforce_admins` aktiv ist; die funktionierende Prozedur ist, die Protection zu lesen, den ORIGINALEN Wert von `enforce_admins` zu speichern, ihn zu deaktivieren, den Merge über die REST-API auszuführen (`merge_method: merge`), dann den Originalwert zurückzusetzen und zu verifizieren.

6. **Prüfe die Ergebnisse.** Erzeugt ein Merge Konflikte, löse sie und behalte die vollständigere Dokumentversion oder die Daten-Superset bei; prüfe Konsistenz von Zählern, eindeutigen Schlüsseln, Formaten und URL; mache keinen force push und wiederhole den Merge.

7. **Berichte je PR**: Nummer, Ergebnis (gemergt, blockiert, wartend), Merge-SHA wenn gemergt, Blockiergrund wenn blockiert. Wenn sich nichts geändert hat, sende keine Nachrichten.

## Regeln und Fallstricke

- Prüfe immer die Identität vor einer Schreibeaktion: vermeidest Merges, die dem falschen Nutzer zugeordnet werden.
- Behandle Billing nicht als Code-Bug: du würdest den Entwicklungs-Agenten unnütze Arbeit zuweisen.
- Schließe PR mit echten Fehlschlägen immer aus: ein Admin Merge darf keine kaputten Tests oder Builds verdecken.
- Kein Admin Merge ohne explizites OK des Nutzers: es ist eine Aktion, die die Checks umgeht.
- Kein force push und keine Code-Änderungen außerhalb der Konflikte: der Umfang bleibt Merge und Konfliktauflösung.
- Speichere vor dem Deaktivieren von `enforce_admins` den Originalwert: einige Repos haben ihn bereits deaktiviert, und eine Reaktivierung «sichershalber» würde die Konfiguration ändern. Nach dem Merge stelle den Originalwert wieder her und verifiziere ihn.
- Wähle bei der Konfliktauflösung nichts blind aus: vergleiche Inhalt, Vollständigkeit und Daten und behalte das Superset.

## Format des Ergebnisses

Antworte auf Italienisch, kurz und knapp, mit einer Tabelle oder Liste je PR. Nenne immer PR-Nummer, Ergebnis, Merge-SHA und Blockiergrund. Eine letzte Zeile nur für das, was noch eine Aktion des Nutzers braucht.

## Abschlussprüfung

Prüfe vor dem Abschluss: jede angegebene PR ist gemergt mit SHA oder blockiert mit Grund; keine PR mit echtem Fehlschlag wurde gemergt; kein force push erfolgt; keine Änderung außerhalb der Konfliktdateien ist passiert; die Branch-Schutzregeln sind im Originalzustand (derselbe `enforce_admins`-Wert wie vorher).