---
name: backend-api-konventionen
description: Konventionen für Backend-Entwicklung (API, DB, Fehler, Sicherheit,
  Migrationen). Verwende sie, wenn du Backend-Endpoints, Datenmodelle oder Jobs
  schreibst oder änderst.
---

# Backend-/API-Konventionen

## Ziel
Vorhersehbarer, sicherer, leicht änderbarer Backend-Code.

## Verfahren
1. **Vertrag**: validierte Eingabe (Schema), typisierte Ausgabe, konsistente Fehler (Code/Meldung).
2. **Daten**: reversible Migrationen, sichere Abfragen (parametrisiert), Transaktionen bei Bedarf.
3. **Sicherheit**: Authn/Authz auf jedem sensiblen Endpoint, keine Secrets in Code/Logs, Rate Limiting bei Bedarf.
   - Verlasse dich für externe URL-Allowlists nicht nur auf `urlparse`: lehne Backslashes, Userinfo und nicht standardmäßige Ports ab, vergleiche den kanonischen netloc und normalisiere die URL vor der Nutzung, weil requests/urllib3 sich mit einem anderen Host verbinden kann, als `urlparse` meldet.
   - Verweigere bei fehlenden Webhook-Secrets standardmäßig; erlaube Opt-out nur in expliziter lokaler Entwicklung, nie in Produktion oder auf Vercel-Previews.
4. **Zuverlässigkeit**: Idempotenz für wiederholbare Operationen, sinnvolle Timeouts/Retries, nützliche Logs.
5. **Tests**: Happy Path + Grenzfälle/Fehlerfälle.

## Ausgabe
- Notizen zu Vertrag, Migrationen, Risiken, hinzugefügten Tests.

## Überprüfung
- Eingabevalidierung vorhanden.
- Keine hardcodierten Secrets; Fehler legen keine internen Details offen.
- URL-Allowlist durch Tests mit externem Host, Redirects und URLs mit Userinfo oder Backslashes abgedeckt.
- Webhook ohne Secret auch außerhalb der Produktion abgelehnt.
