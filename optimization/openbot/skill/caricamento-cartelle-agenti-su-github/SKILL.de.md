---
name: Hochladen von Agent-Ordnern auf GitHub
description: "Lädt Agent-Script-Ordner sicher auf GitHub hoch:
  prüft Secrets und Git-Tracking vor Commit und Push."
---

# Hochladen von Agent-Ordnern auf GitHub

## Verfahren

1. **Prüfe jeden Ordner und jede Datei, die hinzugefügt werden soll** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`): suche echte Secrets (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, OAuth-Keys, Account-IDs) und persönliche Daten, auch in großem JSON-Sidecars.
   - Regel: prüfe zuerst jeden Ordner und jede Datei auf echte Secrets — ein committetes Secret bleibt auch nach der Entfernung im Repo-Verlauf.
2. **Prüfe, ob die Ignore-Regeln alle sensiblen Dateien abdecken**: aktualisiere `.gitignore` lokal (z. B. `client_secret*.json`, `*embeddings*.json`, ergänzt um `.env*`, `*secrets*.json`, `*token*.json`), ohne sensible Dateien jemals zu committen.
3. **Checke, was bereits getrackt wird** (`git ls-files`, `git status`): Dateien mit Secrets könnten von früheren Commits getrackt worden sein, und Ignore-Regeln schließen sie nicht rückwirkend aus.
   - Regel: prüfe immer, was im Tracking ist, bevor du committest und pushst — eine bereits getrackte Datei entgeht den Ignore-Regeln.
4. **Nimm sensible Dateien aus dem Tracking** (`git rm --cached <file>`), bevor du committest und pushst, und behalte sie nur lokal, **ohne sie vom Datenträger zu löschen**.
   - Regel: `--cached` entfernt nur aus dem Index; ohne ihn löschst du Daten, die lokal bleiben sollen.
5. **Füge die sicheren Ordner hinzu** (nur `SKILL.md` + `.py`-Scripts, keine hardcodierten Secrets in den Scripts): `git add <Ordner>`, Commit pro logischer Gruppe (Ignore, Ordner, Entfernungen), Push auf den angegebenen Branch.
   - Regel: separate Commits für Sicherheitsänderungen, Added und Removed — macht die Historie verifizierbar.
6. **Nicht ohne explizite Nutzer-Anfrage committen** bei geteilten Repos: bereite die lokalen Änderungen vor, erkläre, welche Ordner generisch/sicher sind, und warte auf das Ja.
   - Regel: bei geteilten Repos erfordert der Commit ausdrückliche Erlaubnis — vermeidet unabsprochene Pushes.

## Ergebnis und Verifikation

- Gepushte Commits, die nur sichere Agent-Ordner enthalten, mit einem `.gitignore`, das die sensiblen Muster abdeckt, und sensiblen Secret-Dateien außerhalb des Trackings.
- Endverifikation: `git ls-files | grep -E 'env|secret|token|embed'` zeigt keine sensiblen Dateien im Tracking; die sensiblen Dateien existieren weiterhin lokal (`ls` findet sie) und sind nicht vom Datenträger gelöscht; keine hardcodierten Secrets in den hinzugefügten Scripts.