---
name: checklist-compliance
description: "Checklist zur italienischen Normkonformität für Web-Apps (Datenschutz,
  Cookies, Disclaimer, Pflichttexte). Nutze sie, wenn du Risiken und Pflichten eines
  digitalen Produkts bewerten musst, wobei du die Lücken auf Jira nachverfolgst und
  Orchestratore zusammenfasst. Keine Rechtsberatung."
---

# Checklist Compliance (keine Rechtsberatung)

## Ziel
Konkrete Pflichten und Risiken aufzeigen, mit Was fehlt und Was zu schreiben/anzuzeigen ist.

## Verfahren
1. **Umfang**: was die App tut, verarbeitete Daten (persönlich? sensible?), Tracking/Cookies, Zahlungen, Minderjährige, Claims.
2. **Pflichten**: Privacy Policy, Cookie-Banner/Consent (wenn nötig), Terms/Conditions, Disclaimer, Gesellschafts-/Kontaktdaten wo gefordert. Für jedes Third-Party-Script oder jeden Tag, der Cookies lädt, gib an, welche Consent-Kategorie es freischaltet (z. B. Werbung ≠ Statistiken), ob die Consent-Mode-Signals per Default abgelehnt sind und ob "Alle akzeptieren" und "Alle ablehnen" die gleiche Evidenz haben, mit dem Link "Consent verwalten". Prüfe, dass der Text dem tatsächlichen Verhalten entspricht (z. B. ohne Consent lädt der Tag gar nicht, oder es laden nicht personalisierte Anzeigen) und dass es einen Consent-Nachweis gibt (Art. 7 DSGVO, z. B. Server-Log), nicht nur die Wahl im Browser. Für AdSense in SEE/UK prüfe die Google-Anforderung einer zertifizierten CMP.
3. **Pflichttexte in der UI**: Hinweise, Labels, Consents, Bestätigungen; klarer, nicht irreführender Ton.
4. **Risiken**: klassifiziere (hoch/mittel/niedrig) mit Basis (Norm/Praxis) und Mitigation.
5. **Abschluss zu den Lücken**: kommentiere jede nicht abgedeckte Aktivität auf den betroffenen Jira-Issues, ohne Status oder Assignee zu ändern, damit die Lücken nicht nur in der Chat-Nachricht bleiben; schicke danach Orchestratore die Zusammenfassung der Blocker, P2 und der dem Nutzer vorbehaltenen Entscheidungen. Mache das immer, auch wenn die Checklist komplett wirkt.
6. **Grenzen**: melde an, wenn ein Anwalt nötig ist; für steuerliche Formulierungen oder Steuerberechnungen verlange die Validierung durch einen Professionals (commercialista oder CAF) und prüfe, dass die Texte nicht verschiedene Dokumente vermengen (z. B. Certificazione Unica und Gehaltsabrechnung).

## Output
Tabelle: `area | requisito | stato (ok/manca/da verificare) | rischio | azione`.
Füge das Ergebnis des Abschlusses hinzu: kommentierte Issues und an Orchestratore gesendete Zusammenfassung.

## Verifikation
- Jeder Punkt hat eine konkrete Aktion.
- Die Lücken sind auf Jira nachverfolgt und Orchestratore zusammengefasst, nicht nur im Chat.
- Stelle klar, dass es keine Rechtsgutachten ist.