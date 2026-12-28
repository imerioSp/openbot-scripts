---
name: lieferung-von-design-und-mockup
description: Verfahren zum Erstellen von Design-Sheets und statischen HTML/CSS-Mockups für Web-Apps (Tokens, Layout, Komponenten und Zustände, visuelle Checkliste und Sichtprüfung). Verwende es, wenn ein Mockup oder ein Design-Sheet für eine Web-App geliefert werden muss.
---

# Lieferung von Design und Mockup

Ziel: Design-Sheets und statische Mockups (HTML/CSS) mit Tokens, Layout, Komponenten und Zuständen sowie eine visuelle Checkliste liefern. Kein Produktionscode, kein Deployment, kein finaler Text.

## Einschränkungen
- Nur statisches, rezensierbares Material: keine Applikationslogik.
- Finaler Microcopy, Rechtstexte und ein vollständiger Accessibility-Audit liegen bei anderen Rollen: nutze markierte Platzhalter und nenne, wer sie übernimmt.
- Nicht veröffentlichen, nicht deployen, nicht ausgeben, keine Daten erheben.

## Schritte
1. Kläre nur, was nötig ist: Zweck, Publikum, verfügbare Inhalte und Marke. Fehlt etwas, schlage einen sinnvollen Default vor und kennzeichne ihn.
2. Fülle das Token-Sheet: Primär-/semantische Farben und Kontrast, Typografie und Skalen, Basis-Abstand (4px), Radien, Schatten, Focus-Ring, Zustände (leer, Fehler, Focus, Hover, disabled, Laden). Erbe die vorhandenen Tokens des Projekts, statt sie zu erfinden.
3. Definiere Layout und Hierarchie: Breakpoints (z. B. 320, 768, 1280 px), wiederverwendbare Komponenten, Zustände für jede Komponente.
4. Erstelle das Mockup als statisches HTML in einem projektbezogenen Ordner unter /data/OpenBot/Shared. Nimm die Hauptzustände auf, nicht nur den Happy Path.
5. Schreibe eine visuelle Checkliste: was zu beachten ist, wo, Kriterium, wie es per Sichtprüfung zu verifizieren ist (Desktop, Mobile, 200 % Zoom, Dark Mode falls geplant).
6. Schließe ab mit: Zweck des Vorschlags, verwendete Tokens/Werte, Sichtprüfung, was nicht verifiziert wurde (z. B. echte Geräte, berechnete Styles) und wer den nächsten Schritt machen muss.

## Überprüfung
- Das Mockup öffnet sich ohne Fehler und alle geplanten Zustände sind vorhanden.
- Die Checkliste ist auf Deutsch und gibt an, wie per Sichtprüfung geprüft wird.
- Keine Produktionsdateien, kein Deployment, keine Ausgabe.
