---
name: Bereinigung von Branches und Deployments
description: "Führt die regelmäßige Bereinigung von Git-Branches und Vercel-Deployments
  durch, die älter als 7 Tage sind: löscht nur die sicheren, listet die zur
  Entscheidung stehenden und rapportiert Gelöschte und Übersprungene mit dem
  Grund. Nutze sie für die freigegebenen wöchentlichen Bereinigungen oder wenn
  veraltete Branches und Previews freigegeben werden müssen."
---

# Bereinigung von Git-Branches und Vercel-Deployments

## Vorgehen

1. **GitHub-Inventar.** Liste die Repos des Nutzers auf: schließe Forks, archivierte und ohne recente Pushes aus. Nutze den GitHub-MCP-Server; fehlt ein Tool, nutze den bereits autorisierten GitHub-Connector von Composio.
   - Umgehe ein fehlendes Tool nicht mit der Shell: Löschungen müssen über einen autorisierten und nachverfolgbaren Connector laufen.

2. **Daten pro Repo.** Notiere für jeden nicht-Default-Branch: Datum des letzten Commits, ob er geschützt ist, Status der verknüpften PR (offen/geschlossen/merged) und ob der Branch-Tip mit der PR-Head übereinstimmt.
   - Wenn die API kein Datum liefert, markiere den Branch als „undatiert": rate nicht und lösche ihn nicht.

3. **Entscheidung.** Lösche einen Branch nur, wenn alles zutrifft: letzter Commit >7 Tage, nicht geschützt, nicht Default, gemergte PR mit Tip gleich Head.
   - Niemals Default, geschützte oder Branches mit offener PR löschen.
   - Gemergte PR, aber mit Extra-Commits nach dem Merge (Tip ≠ Head): nicht löschen, melden.
   - Alte, nicht gemergte Branches: nur auflisten.

4. **Löschung.** Führe die Deletes mit dem verfügbaren Tool aus. Hat der GitHub-MCP-Server kein Delete, nutze den GitHub-Connector von Composio. Hat keines der beiden ein Delete, stoppe und rapportiere, welches Tool nötig ist.
   - Nicht die Shell als Ersatz nutzen, weil sie Berechtigungen und Nachvollziehbarkeit der Aktionen umgeht.

5. **Branch-Prüfung.** Zähle die Branches pro Repo vor und nach; bestätige die Anzahl der gelöschten Branches, die Fehler und dass Default und geschützte Branches noch existieren.

6. **Vercel.** Liste die Deployments pro Projekt. Nie anfassen: Produktions-Deployments, Deployments an benutzerdefinierte Domains, die 5 neuesten Deployments pro Projekt. Lösche nur Previews älter als 7 Tage.
   - Wenn der Vercel-Connector nicht verbunden ist oder das Delete-Tool fehlt, rapportiere und überspringe: nicht umgehen.
   - Alte Produktions-Deployments bleiben, auch wenn sie sehr alt sind.

7. **Report.** Liste die gelöschten Branches pro Repo, die übersprungenen mit Grund (nicht gemergt, offene PR, Tip ≠ Head, undatiert, geschützt) und die berührten Deployments. Schließe mit `✅ **Arbeit abgeschlossen**` oder `⏳ **Arbeit läuft**` mit dem Grund.

## Format des Ergebnisses

- Kurzer Report auf Deutsch, Aufzählung: zuerst die gelöschten, dann die übersprungenen mit Grund.
- Keine Bestätigung für das fragen, was die Routine bereits freigegeben hat; frage nur bei unklaren Fällen.
- Unveränderte Branches oder Deployments nicht auflisten, außer als „übersprungen mit Grund".

## Abschließende Kontrollen

- Branch-Zählung vor/nach konsistent mit der angegebenen Zahl.
- Default- und geschützte Branches noch vorhanden.
- Kein Produktions-Deployment oder Deployment mit benutzerdefinierter Domain gelöscht.
- Letzte Zeile exakt `✅ **Arbeit abgeschlossen**` oder `⏳ **Arbeit läuft**` mit dem Grund.