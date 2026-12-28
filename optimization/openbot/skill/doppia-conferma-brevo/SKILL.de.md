---
name: Brevo Doppelbestätigung
description: "Konfiguriert die Doppelbestätigung (DOI) von Brevo für die
  Anmeldungen der Website: erstellt das Template mit dem Bestätigungslink,
  bindet den DOI-Endpoint an den Code, setzt die Variablen in Produktion und
  prüft den Ablauf. Nutze sie, wenn der Nutzer die Doppelbestätigung aktivieren
  möchte oder eine Anmeldung per E-Mail bestätigt werden muss."
---

# Brevo Doppelbestätigung

## Vorgehen
1. Prüfe den Zugriff auf das Brevo-Konto. Nutze die bereits geöffnete Session; fehlt sie, bitte den Nutzer, sich einzuloggen (auch mit Google), und fordere keine Zugangsdaten im Chat. Prüfe, ob die Absender-Domain verifiziert ist; wenn nicht, halte an und melde, was fehlt. Beziehe den Configurador nicht ein: das ist eine Kontokonfiguration, keine PC-Konfiguration.
2. Such keinen Schalter „Doppelbestätigung“ in der UI: es gibt keinen. Erstelle stattdessen ein Brevo-Template für die DOI mit klarer Betreffzeile und Klartext und dem Bestätigungslink exakt `{{ params.DOIurl }}`.
   - Regel: Nutze für den Link nur diesen Platzhalter, sonst wird der Kontakt nicht wirklich bestätigt.
3. Notiere die numerische Template-ID und gib sie der Anwendung über die Umgebungsvariable `BREVO_DOI_TEMPLATE_ID` weiter; setze außerdem `SITE_URL` auf die öffentliche URL der Umgebung.
   - Regel: Hardcode keine ID oder URL im Code, denn sie ändern sich pro Umgebung und werden ohne neues Code-Deploy aktualisiert.
4. Rufe im Anmelde-Code den offiziellen DOI-Endpoint von Brevo auf (API v3, `POST /v3/contacts/doubleOptinConfirmation`) und übergib E-Mail, `templateId`, Zielliste und Redirect-URL. Lies den API-Schlüssel aus einem Umgebungs-Secret.
   - Regel: Committe den API-Schlüssel niemals und schreibe ihn nicht in die Logs.
   - Regel: Fehlen `templateId` oder URL, antwortet der Endpoint mit einem Fehler; validiere die Parameter vor dem Aufruf.
5. Behalte das vorherige Verhalten bei, wenn `BREVO_DOI_TEMPLATE_ID` nicht konfiguriert ist: melde wie zuvor an und logge eine Warnung.
   - Regel: Der Fallback verhindert, dass noch nicht konfigurierte Umgebungen kaputtgehen.
6. Füge Tests mit simuliertem Brevo hinzu: prüfe, dass der DOI-Endpoint mit dem richtigen Template aufgerufen wird, dass der Link `{{ params.DOIurl }}` nutzt und dass der Fallback funktioniert. Führe Tests, Lint und Typecheck aus.
   - Regel: Sende keine echten E-Mails in Tests.
7. Mache den Commit auf einem eigenen Branch und öffne die PR. Merges oder Deployments ohne ausdrückliche Freigabe des Nutzers sind nicht erlaubt.
8. Nach dem freigegebenen Merge und Deployment setze im Cloudflare-Pages-Projekt die Variablen `BREVO_DOI_TEMPLATE_ID` und `SITE_URL` (versteckte Werte) und redeploye.
   - Regel: Ohne Redeploy bleiben die alten Werte stehen, auch wenn die Variablen gerade erst hinzugefügt wurden.
   - Regel: Prüfe die Werte vor dem Speichern und zeige sie nicht im Chat oder in den Logs.
9. Prüfe, dass die Domain mit 200 antwortet und dass `www` (301) auf die öffentliche URL umleitet.
   - Regel: Schlägt eine der Prüfungen fehl, halte an und melde es, denn die DOI ist nicht erreichbar.
10. Nach der Domain-Prüfung führe eine echte Anmeldung mit einer vom Nutzer gestellten Testadresse durch: prüfe E-Mail-Empfang, Öffnen des Links und den Übergang zu bestätigtem Kontakt in der Brevo-Liste.
   - Regel: Ohne Deployment bleibt die DOI inaktiv; erkläre sie also erst nach diesem Test nicht für aktiv.
   - Regel: Liefert der Nutzer keine Testadresse, erkläre den Test als nicht durchgeführt, statt die DOI für aktiv zu halten.

## Erwartetes Ergebnis
Antworte auf Deutsch, knapp. Gib an: was in Brevo erstellt wurde, benötigte Umgebungsvariablen, betroffene Dateien und PR, ausgeführte Prüfungen und was auf den Nutzer wartet (Merge, Deployment, Test). Nutze `Du bist dran:`, wenn es wirklich eine Nutzeraktion gibt. Vermeide unnötige Details und wiederhole nicht, was andere Bots schon gesagt haben.

## Abschlusskontrolle
Vor dem Abschluss prüfe: Template mit `{{ params.DOIurl }}`; ID in `BREVO_DOI_TEMPLATE_ID`; `SITE_URL` korrekt; DOI-Aufruf mit API-Key aus Secret; Fallback vorhanden; Tests grün; kein unautorisierte Merge oder Deployment; Variablen im Pages-Projekt gesetzt und Redeploy durchgeführt; Domain 200 und `www` mit Redirect; Anmeldungstest durchgeführt oder als fehlend erklärt.
