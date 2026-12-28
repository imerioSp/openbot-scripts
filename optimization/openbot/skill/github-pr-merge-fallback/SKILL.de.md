---
name: GitHub PR merge fallback
description: "Führt den Merge einer Pull Request durch, wenn die GitHub-Integration 403 zurückgibt, mit den REST-APIs und einem Token aus der Vault. Nutze sie, wenn der automatische Merge wegen der Integrationsrechte auf einer PR mit grünem CI fehlschlägt."
---

# GitHub PR merge fallback

## Wann sie nutzen
- Automatischer Merge fehlgeschlagen mit `403 Resource not accessible by integration` auf einer PR mit grünem CI.
- Nicht nutzen, um eine nicht mergebare PR oder eine PR mit rotem CI zu erzwingen.

## Vorgehen
1. **CI prüfen** (GitHub Actions/Vercel oder andere Checks). Nur fortfahren, wenn alle erforderlichen Checks grün sind und die PR mergebar ist.
   - Roter/lafender CI oder Konflikte: stoppen und melden (der Merge über die API umgeht die Checks nicht).
2. **Normalen Merge versuchen** über die GitHub-Integration.
   - `403 Resource not accessible by integration` → zum Fallback übergehen.
   - `405` nicht mergebar → Konflikte/Check-Status prüfen, nicht wild erneut versuchen.
3. **Token aus der Vault** (Secret Manager), nie aus dem Chat. Wees ihn einer Umgebungsvariable zu (`$TOKEN`) und gib ihn niemals aus (weder im Output, noch im Log, noch in der finalen Nachricht).
4. **Merge über REST** (Methode `merge` als Standard; `squash` oder `rebase` nur, wenn Repo oder Nutzer es verlangen):
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - Wenn ein MCP-Tool nicht im Katalog ist, lade es zuerst mit `tool_search` und nutze den exakten qualifizierten Namen.
5. **Bestätigung**: lies die JSON-Antwort (`merged: true` und `sha`). Wenn `merged: false`, lies die Meldung und behebe die Ursache, bevor du erneut versuchst (einmal).
6. **Nachverfolgung**: setze die verknüpfte Issue/Task auf Done; lege bei Bedarf eine Rest-Issue an.
7. **Report**: eine einzige Nachricht an den Nutzer (Italienisch) mit gemergter PR, SHA, grünem CI und was noch bleibt.

## Prüfung
- `merged: true` und SHA in der API-Antwort vorhanden.
- PR auf GitHub geschlossen und gemergt.
- CI auf dem Ziel-Branch nach dem Merge grün.
- Verknüpfte Issue auf Done.
- Keine Secrets im Chat/Log.