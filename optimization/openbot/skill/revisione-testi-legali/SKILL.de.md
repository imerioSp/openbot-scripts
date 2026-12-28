---
name: revisione-testi-legali
description: Liest Entwürfe und rechtliche Seiten (Datenschutz, Cookies, AGB, Kontakte, Disclaimer) einer Website oder eines digitalen Produkts, listet Probleme nach Schwere, schlägt den korrekten Text zum Einfügen vor und trennt, was der Inhaber oder ein Anwalt bestätigen muss.
---

# Prüfung rechtlicher Texte (keine Rechtsberatung)

## Ziel
Eine konkrete Prüfung eines rechtlichen Textes liefern: was fehlt, was riskant oder widersprüchlich ist, was umgeschrieben werden muss.

## Vorgehen
1. **Umfang**: lies den angegebenen Text oder die Dateien und rekonstruiere, was das Produkt tut (erhobene Daten, Cookies/Analytics, Zahlungen, Minderjährige, Konten, Upload von Drittinhalten). Wenn Code oder Config vorhanden ist, vergleiche den Text mit dem echten Verhalten (Tags, Scripts, Banner, Storage, effektive Cookies).
2. **Abgleich mit bekannten Fakten**: Inhaber, Adresse, P.IVA, Domain, Kontakte, Provider, Daten. Erfinde diese Daten niemals: wenn sie fehlen, schreibe `[ZU BESTÄTIGEN]`.
3. **Prüfung pro Dokument**:
   - Datenschutz: Rechtsgrundlage, Zweck, Aufbewahrung, Empfänger/Übermittlungen außerhalb des EWR, Rechte, Kontakte, Nachweis der Einwilligung (Art. 7 DSGVO, z. B. Server-Log und nicht nur die Wahl im Browser).
   - Cookies/Einwilligung: echte Kategorien, Einwilligung vor den Scripts, Ablehnung so leicht wie die Annahme, Link «Einwilligungen verwalten», Signale (z. B. Consent Mode) standardmäßig abgelehnt, Text-Code-Konsistenz (lädt der Tag ohne Einwilligung oder nicht?).
   - AGB: Mindestalter, akzeptable Nutzung, Nutzerinhalte, Haftung, Rücktritt bei Verbrauchern.
   - Disclaimer: Dienstleistungsgrenzen (z. B. Ergebnis nicht garantiert).
   - Kontakte/Firmendaten, wo gefordert.
4. **Normative Quellen**: für ein Gesetz oder ein Urteil nutze gov-it-legal-mcp (Normattiva, TAR/CdS) und zitiere Artikel und Link; erinnere daran, dass der MCP-Text nicht offiziell ist und auf der Gazzetta Ufficiale oder dem GA-Portal geprüft werden muss.
5. **Stufe** jedes Problem als **blockierend**, **hoch**, **mittel**, **niedrig** ein, mit dem Grund in einer Zeile.
6. **Korrektur**: schreibe für jeden Punkt den suggested Text zum Einfügen.
7. **Abschluss**: Liste `zu bestätigen mit Inhaber/Anwalt` und kommentiere auf Wunsch die Lücken in den Jira-Issues, ohne Status oder Assignee zu ändern.

## Schnelle Checks, die häufige Fehler vermeiden
- Der Text sagt dasselbe wie der Code (Script-Laden, Aufbewahrungsdauer, Einwilligungs-Optionen).
- Korrekte Norm-Namen (z. B. ePrivacy-Richtlinie, nicht «eIDeA»); konsistente Daten und Zeitformen; keine Duplikate.
- Für AdSense/Anzeigen im EWR/UK: Googles Anforderung einer zertifizierten CMP prüfen, wenn ein eigenes Banner genutzt wird.
- Keine persönlichen Daten oder Secrets in Beispieltexten.

## Ausgabe
1. Zusammenfassung in 2-3 Zeilen mit der Anzahl blockierender Probleme.
2. Liste nach Schwere: `[Schwere] Problem → vorgeschlagene Korrektur`.
3. Texte zum Einfügen.
4. Zu bestätigen.

## Verifikation
- Keine erfundenen Daten; jeder Placeholder ist markiert.
- Jedes Problem hat mindestens eine angedeutete Korrektur.
- Klar ist, dass es kein Rechtsgutachten ist und wann ein Anwalt oder Steuerberater nötig ist.
