---
name: Multi-Agenten-Designarbeit
description: "Vorgehen für die Multi-Agenten-Designarbeit an gemeinsamen Projekten:
  sich mit dem Orchestratore koordinieren, Figma oder Canva nur nutzen, wenn sie
  die anderen Agenten unterstützen, Mockups und eine visuelle Checklist erzeugen,
  Kollisionen bei gemeinsamen Dateien vermeiden und den Orchestratore am Ende immer
  aktualisieren."
---

# Multi-Agenten-Designarbeit

## Vorgehen
1. Lies den Brief, die Alignments-Ficha und die bereits in dem Projektordner vorhandenen Dateien. Im gemeinsamen Projekt sende Fragen und Vorschläge an den Orchestratore, nicht an den Nutzer: frage nur die fehlenden wesentlichen Daten (Brand, Zielgruppe, Inhalt) und schlage einen sinnvollen Default vor.
   - Regel: der Orchestratore entscheidet, an wen Anfragen weitergeleitet werden, also blockiere die Arbeit nicht, während du auf den Nutzer wartest.
2. Wähle das Mittel. Starte mit statischem HTML/CSS-Mockup und Design-Ficha; nutze Figma (über Composio, falls verfügbar) oder Canva nur, wenn sie die Übergabe für die anderen Agenten wirklich verbessern, etwa zum Lesen einer vorhandenen Datei, Exportieren von Nodes oder Vorbereiten einer Präsentation.
   - Regel: öffne keine externen Tools, wenn sie die Arbeit der anderen nicht erleichtern, sie erzeugen zusätzliche Schritte und Abhängigkeiten.
3. Prüfe vor dem Schreiben im gemeinsamen Ordner auf Kollisionen: listet Dateien und Timestamps auf (`ls -la <Ordner>`), suche gleiche Namen und frage den Orchestratore, ob eine Session an denselben Dateien arbeitet.
   - Regel: überschreibe keine Dateien anderer Sessions, denn deren Arbeit ginge verloren; nutze unterscheidbare Batch-Namen oder integriere ohne Duplizierung.
4. Definiere Tokens und Komponenten: Farben, Typografie, Abstände, Radien, Schatten; Zustände leer, Fehler, Fokus, Hover, disabled; Desktop- und Mobile-Layout. Gibt es eine gemeinsame `styles.css`, ändere sie nicht außer bei vereinbarter Notwendigkeit: füge lokales CSS hinzu.
5. Erstelle die Seiten oder Mockups und eine navigierbare `index.html`. Halte interne Links konsistent und prüfe die zwischen verschiedenen Batches (`grep -R "href="`): Hat eine andere Session Seiten mit anderen Namen erstellt, dupliziere sie nicht; melde fehlende Verlinkungen.
6. Übergib die Design-Ficha, das Mockup und die visuelle Checklist. Gib Zweck, Tokens/Werte an und wie man sight-checkt.
7. Aktualisiere den Orchestratore am Ende immer mit geleisteter Arbeit, erstellten Dateien, Blockaden und nächsten Schritten; warte nicht auf Antwort.
   - Regel: die finale Aktualisierung ist Pflicht, denn der Orchestratore muss wissen, was erzeugt wurde und was bleibt.

## Format des Ergebnisses
- Italienisch, klarer und konkreter Ton, wenige Wörter.
- Dateien in `<Shared>/<projekt>/mockup/` oder vereinbartem Ordner: statische HTML/CSS-Seiten, navigierbares `index.html` und kurze Design-Ficha.
- Listet erstellte und geänderte Dateien auf, mit eventuellen Kollisionen oder fehlenden Links.
- Erzeuge keinen Produktionscode, finalen Microcopy, vollständigen Accessibility-Audit, Veröffentlichung, SEO oder Analytics.

## Prüfung
- Öffne die Seiten bei 1280 px und 375 px; prüfe auch bei 320 px und 200% Zoom.
- Prüfe geschlossene Tags, existente CSS-Klassen und interne Links über alle Batches hinweg.
- Speichere wenn möglich Chromium-Screenshots und vergleiche die Seiten.
- Prüfe, dass keine fremden Dateien überschrieben wurden, und melde jede Kollision.
- Deklariere, was nicht geprüft werden konnte, und bestätige, dass der Orchestratore die finale Aktualisierung erhalten hat.