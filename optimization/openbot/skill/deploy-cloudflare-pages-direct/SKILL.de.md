---
name: Cloudflare Pages Deploy (Direkt-Upload)
description: Veröffentlicht eine statische Website auf Cloudflare Pages per Direkt-Upload (wrangler), im Terminal oder über GitHub Actions nach einem Push. Nutzen, wenn das Pages-Projekt nicht mit Git verbunden ist oder ein manueller/automatischer Deploy eines fertigen statischen Ordners nötig ist, mit Prüfung und Rollback.
---

# Cloudflare Pages Deploy (Direkt-Upload)

## Wann verwenden
- Das Cloudflare-Pages-Projekt ist nicht mit dem Repository verbunden (oder die Verbindung funktioniert nicht) und du willst den statischen Ordner veröffentlichen.
- Du willst einen automatischen Post-Push-Deploy auf `main` über GitHub Actions.
- Du willst einen wiederholbaren manuellen Deploy im Terminal.

## Eingaben
- Zu veröffentlichender Ordner (z. B. `website/`).
- Pages-Projektname und Cloudflare-Account.
- Cloudflare-Token mit Pages:Edit-Recht (niemals im Repo: Umgebungsvariable oder Vault-Datei).

## Ablauf
1. **Pre-flight**: Prüfen, dass der Ordner existiert und die fertige Seite enthält; Branch/Commit prüfen (`git status`, `git log -1`). Keine Secrets im veröffentlichten Ordner.
2. **Secrets**: `CLOUDFLARE_API_TOKEN` und `CLOUDFLARE_ACCOUNT_ID` exportieren (oder `CLOUDFLARE_API_TOKEN_FILE`). Tokens niemals committen oder in Dateien schreiben.
3. **Manueller Deploy** (im Repo-Root):
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<Name> ./scripts/deploy-cloudflare-pages.sh`
   - Test ohne Veröffentlichung: `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Automatischer Post-Push-Deploy** (GitHub Actions): Workflow `.github/workflows/deploy-cloudflare-pages.yml` bei Push auf `main`.
   - Repo-Secrets `CLOUDFLARE_API_TOKEN` und `CLOUDFLARE_ACCOUNT_ID` setzen (Settings > Secrets and variables > Actions).
   - Der Workflow führt das Skript aus und veröffentlicht `website/`.
5. **Prüfung**: Pages-URL öffnen (`https://<projekt>.pages.dev/`) und Status 200, wichtige Inhalte, Browser-Konsole und Assets prüfen.
6. **Rollback**: Cloudflare Dashboard > Workers & Pages > Projekt > Deployments > vorheriges Deployment > Rollback to this deployment. Danach URL erneut prüfen.

## Ergebnis
- Eine Zeile: `Projekt | Umgebung | Commit | URL | Ergebnis | Rollback`.
- Wenn nicht deployt: genauer Blocker (fehlendes Secret, Berechtigung, Wrangler-Fehler) und nächster Schritt.

## Regeln
- Keine Secrets im Repo, in Logs oder geteilten Argumenten.
- Keine Kosten: vorhandenen Plan/Ressourcen nutzen.
- Kein Commit/Push ohne ausdrückliche Anfrage.
