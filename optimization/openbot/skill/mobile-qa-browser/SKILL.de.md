---
name: Mobile-QA im Browser
description: Testet eine Web-App im Browser auf mobilen Viewports (iPhone 14 und Pixel 7) und auf Faltgeräten (Android und iPhone), mit Ergebnis-Matrix und Belegen. Nutze es für Mobile-QA auf Preview/Staging, um Layout, Menüs, Formulare, Links, Konsole und basis-Accessibility zu prüfen.
---

# Mobile-QA im Browser

## Wann nutzen
- Vor einem Go-Live oder nach einem Deployment, um eine Web-App auf Mobile zu prüfen.
- In einer wöchentlichen QA-Runde über mehrere Projekte (Ergebnis-Matrix je Projekt).
- Wenn geklärt werden muss, ob eine Seite auf kleinem Viewport bricht, ob Menü oder Formular auf Touch funktionieren und ob Kontrast oder Touch-Targets konform sind.

Nur Test- oder Staging-Umgebungen. Niemals Produktion. Kann ein Test echte Daten erzeugen, stoppe und melde es.

## Profile (CSS-px, als ungefähr angenommen, solange unverifiziert)
Klassisch:
- iPhone 14: 390x844, deviceScaleFactor 3
- Pixel 7: 412x915, deviceScaleFactor 2.625

Faltgeräte (immer, zusätzlich zu den klassischen):
- Galaxy Z Fold6 geschlossen 323x792; offen 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold offen 692x717
- iPhone Duo geschlossen ~466x678; offen ~626x890 (aus nativer Auflösung/3 abgeleitet, unverifiziert)

Im Report gib immer an, welche Faltgeräte du probiert hast und ob sie exakt oder approximiert sind. Ist ein Profil unbekannt, erkläre es.

## Tools
- `openbot_browser.open` zum Öffnen der Seite; ein Tab pro Gerät.
- `set_environment` mit width, height und deviceScaleFactor: ändert nur Viewport, Farbschema und reduced motion, nicht user agent oder Engine.
- `snapshot` + `click`/`type`/`press`/`scroll` für Aktionen; `run_script` für bekannte Abläufe; `evaluate` für gezielte Prüfungen (overflow, verdeckte oder abgeschnittene Elemente, Target <44 px, JS-Fehler). Bevorzuge evaluate/run_script gegenüber vielen snapshots: ein snapshot pro Schritt.
- `achander` (/data/.local/bin/achander) für Kontrast und schnellen WCAG-2.2-Audit: `achander pair "#999" "#fff"` für einen Kontrast, `achander audit --file pagina.html` oder `--url https://...` für eine Seite. Ergänzt axe-core und Lighthouse.
- `screenshot` mit `save: true` für Belege.

## Prüfungen
1. Layout: horizontaler overflow, verdeckte oder abgeschnittene Elemente, Text und CTA nutzbar.
2. Menüs: Öffnen/Schließen, Anker, Funktion auf Touch.
3. Formulare: Label, Felder, Fehler, Absenden ohne echte Daten.
4. Links: Erreichbarkeit und Ziele (keine toten Links oder unerwarteten Redirects).
5. Konsole: neue Fehler und Warning.
6. Basis-Accessibility: `lang`, H1, Bilder mit alt, Kontrast (`achander`), Touch-Target >=44 px, Tabulationsreihenfolge.

## Output
Matrix: `profil | ergebnis (pass/fail/zu prüfen) | problem | beleg`. Unterscheide verifiziert und verdächtig. Sofort speichern unter `/data/OpenBot/Shared/giro-test-settimanale/<projekt>-mobile-qa.md`.

## Zu deklarierende Grenzen
- Es ist Chromium: weder Safari/WebKit noch ein echtes Gerät. `set_environment` ändert weder user agent noch Engine. Für echtes Safari braucht es WebKit (siehe Skill `emulazione-safari-iphone`), und auch dort ist es nicht echtes Safari iOS.
- Touch, Gesten, Berechtigungen und native iOS-Verhalten sind nicht abgedeckt.
- Bezahlte Device Farm oder Android-Emulator: schlage sie nur dem Nutzer vor, nutze sie nicht ohne OK.

## Zeiten und Rundregeln
- Maximal 10 Minuten pro Projekt; dann Tabs schließen und weitergehen.
- Seite antwortet nicht innerhalb 30 s: Tab schließen, «nicht erreichbar» markieren und weitermachen.
- Ein blockiertes Projekt stoppt die Runde nicht.
- Überspringe Projekte mit bereits vollständiger Matrix des Tages (Wiederaufnahme nach Unterbrechung).
- Keine Bestätigungen anfragen und auf Input warten.
- Erzeugt ein Test echte Daten: stoppe und melde es.