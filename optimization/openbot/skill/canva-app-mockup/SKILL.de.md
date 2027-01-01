---
name: canva-app-mockup
description: "Procedure, um mit Canva einen Mobile-App-Mockup aus einem Design-Brief zu erzeugen: Format wählen, Views, Tokens, Komponenten und Zustände beschreiben, Design generieren, auf Job-Abschluss warten, Inhalt lesen und Vorschau- und Bearbeitungs-Links teilen. Enthält den Vergleich mit einem vorhandenen HTML-Mockup und die Auswahl der anzuwendenden Option."
---

# Canva für Mobile-App-Mockups (Washi & Sumi)

## Zweck
Ein visuelles Mockup einer Mobile-App mit Canva aus einem Design-Brief erzeugen und mit einem vorhandenen HTML-Mockup vergleichen, damit der Nutzer wählen kann, welche Variante angewendet wird.

## Wann verwenden
Wenn der Nutzer bittet, Canva für das Redesign einer Web-App zu nutzen, und vor der Entscheidung beide Optionen sehen will (Canva + vorhandener Mockup).

## Steps

1. Sammle den Brief: App-Views, visuelle Richtung, Farb-Tokens, Layout, Komponenten, Zustände, Sprachen, Constraints (keine Tracker/Ads, keine externen Assets).

2. Rufe create-design mit Brief (vollständige Beschreibung auf Italienisch, inklusive Views, Elemente pro Bildschirm, Palette, Schriften, Barrierefreiheits-Anforderungen: Target >=44px, Kontrast AA/AAA, nie nur Farbe), Format (z. B. Mobile App oder lass Canva wählen), user_intent (kurze Zweckbeschreibung).

3. Warte auf Abschluss: nutze get-create-design-async-job mit job_id und continuation_token und beachte polling_policy.wait_seconds zwischen den Aufrufen.

4. Lies das Design: read-design mit design_id für Metadaten, Seiten und Inhalt.

5. Exportiere bei Bedarf: export-design für Bild/PDF, wenn der Nutzer eine Download-Datei will.

6. Vergleiche mit der vorhandenen Option (z. B. HTML-Mockup in /data/OpenBot/Shared/): Tabelle mit Format, Views, Interaktivität, Navigation, Sichtprüfung, Handoff an FrontendBot.

7. Lass den Nutzer wählen: wende nichts an, solange er nicht gewählt hat. Wählt er Canva, speichere die Wahl als Skill für später und teile die Links.

## Erwartetes Ergebnis
- Vorschau- und Bearbeitungs-Link des Canva-Designs
- Vergleich mit der Alternative
- Gespeicherte Skill für spätere Wiederverwendung

## Konkretes Beispiel (il progetto)
- Brief: 9 Seiten 1080x1920, Home, Level, Spiel, Einstellungen, Drawer, Hint Sheet, Level-Ende, IT/EN
- Palette: hell #f6f1e7 Papier, dunkel #141619 Graphit, hoher Kontrast #fff/#000, Akzent #9e2b25
- Zell-Zustände: leer, markiert, schwarz, Fehler, Fokus, Hover, deaktiviert
- Constraints: keine Tracker, keine Werbung, keine externen Assets, sofortiger Sprachwechsel
- Ergebnis: Design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Hinweise
- Canva nutzt die Credits des Nutzers: lies vor der Generierung von Bildern/Videos/Audio den Preis und frage um Bestätigung. Dieser Fall war Text/Layout, keine generativen Kosten.
- Das Canva-Design ist editierbar, aber statisch: für die Produktionsimplementierung muss es von FrontendBot exportiert oder in Code nachgebaut werden.