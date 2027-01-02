---
name: review-design-sito-live
description: "Regelmäßige Review von Design und visueller UX einer live-Website, mit Deduplizierung auf Linear und detaillierten Issues (Wo, Kriterium, Evidenz, Impact, Fix, Verifikation). Nutze sie für wiederkehrende Reviews von il progetto oder einer anderen Website, wenn die Anfrage «review design» ohne Änderungen und ohne Deploy lautet."
example-prompt: "Regelmäßige Design-Review von il progetto: prüfe auf Linear, ob das Problem schon existiert, sonst eröffne ein detailliertes Issue."
---

# Design-Review einer live-Website

Ziel: echte Design-/UX-Visuell-Probleme auf einer veröffentlichten Website finden und ohne Duplikate tracken, ohne die Website zu berühren.

## Einschränkungen
- Nur-Lesen auf der Website: keine Änderungen, kein Deploy, keine Ausgaben, keine Datenerfassung.
- Keine doppelten Issues eröffnen: suche zuerst immer auf Linear.
- Schließe keine bestehenden Issues; weise keine Statusse oder Assignees zu, außer auf Anfrage.
- Wenn eine Entscheidung des Eigentümers (des Nutzers) nötig ist, schreibe sie auf und halte an.

## Schritte
1. Öffne die live-Website und prüfe die Hauptseiten: Home, Hub/Listen, Kalender, Detailseite, Form und Service-Seiten (Meldungen, Hinweise). Öffne bei Bedarf auch die Preview (z. B. `*.pages.dev`), um zu wissen, ob das Problem nur vom Live kommt.
2. Schaue auf jeder Seite der Reihe nach:
   - Daten und Uhrzeiten: konsistentes Format, nicht mehrdeutig, Vergangenheit nicht als «kommend» ausgegeben;
   - Hierarchie und Aktionen: klare CTA, kein aktiver Button neben einer «nicht verfügbar»-Angabe;
   - Zustände: leer, Fehler, deaktiviert, Focus, Hover, Dark Mode;
   - visuelle Hierarchie und Farben: Kontrast, Typen mit falschen semantischen Farben;
   - Links und Breadcrumb: Ziel konsistent mit dem Label.
3. Unterscheide ein Design-Problem von einem Daten-/Deploy-Problem: zeigt die Website alte Daten, prüfe, ob es an der Veröffentlichung liegt, und verweise auf das bestehende Issue statt ein neues Design-Issue zu eröffnen.
4. Suche auf Linear (Projekt der Website, z. B. il progetto) nach Schlüsselwörtern des Problems, auch mit Synonymen; prüfe Titel und Beschreibungen der offenen und kürzlich geschlossenen Issues.
5. Eröffne für jedes neue Problem ein Issue mit: wo (Seite und Stelle), Kriterium, Evidenz (beobachteter Text/Messwert), Impact, vorgeschlagenem Fix (Tokens, Werte, Layout, Zustände), Verifikation (wie man es von Angesicht prüft). Ein Problem pro Issue.
6. Schließe mit einer kurzen Zusammenfassung: offene Issues mit Titel und Nummer, andere bereits bekannte Hinweise, was du nicht prüfen konntest und warum.

## Verifikation
- Jedes neue Issue hat konkrete Evidenz und wiederholt kein bestehendes Issue.
- Die Website wurde nicht verändert.
- Die Zusammenfassung listet auch auf, was nicht verifiziert wurde (z. B. Rendering bei 390/1280 px oder Dark Mode, wenn Screenshot-Tools fehlen).
