---
name: cv-bearbeitung-in-canva
description: "Bearbeitet einen vorhandenen Lebenslauf in Canva: liest das Design, korrigiert
  Text und Layout über den Konnektor, richtet die Blöcke aus und hält ihn auf einer einzigen
  Seite. Verwende es, wenn der Lebenslauf in Canva liegt und verbessert oder angepasst werden
  muss, ohne jemals Fakten zu erfinden."
---

# Verfahren

1. **Lies das Design.** Hole die Design-ID aus dem Link und öffne den Canva-Konnektor im Nur-Lesen-Modus. Extrahiere Text, Reihenfolge der Abschnitte und Maße jedes Elements (left, top, width, height, font, fontSize, lineHeight, Farbe, align).
   - Regel: Arbeite zuerst auf Basis eines vollständigen Lesens, denn bei Spalten kommt der Text unsortiert zurück und du würdest die falsche Reihenfolge korrigieren.

2. **Analysiere.** Vergleiche Struktur, Rollen, Daten, Tippfehler, Titelkonsistenz und Wirkung der Erfahrungen. Markiere, was fehlt (Zahlen, Sprachen, Zertifizierungen, Daten der einzelnen Rollen) und frage mit einer kurzen Frage.
   - Regel: erfinde niemals Fakten, Daten, Firmen oder Titel, denn der Lebenslauf muss wahrheitsgetreu bleiben.

3. **Bereite die separate ATS-Version vor.** Erzeuge eine Datei mit einer einzigen Spalte ohne Foto, mit Standard-Abschnitten und einheitlichen Daten (docx + pdf).
   - Regel: Halte diese Datei stets getrennt vom Canva-Design, denn ein zweispaltiges Layout mit Foto ist für ATS nicht lesbar.

4. **Wende Korrekturen über den Konnektor am Design an.** Behebe Tippfehler, vereinheitliche Daten, reduziere persönliche Daten auf das Wesentliche (Stadt, Telefon mit Vorwahl), übersetze Abschnittstitel, korrigiere Rollennamen. Nutze die in Schritt 1 gelesenen Element-IDs.
   - Regel: Fasse keine Elemente außerhalb der Änderungszone an, denn jede seitliche Verschiebung zerbricht die vorhandene Paginierung.

5. **Richte jeden neuen Block an der Spalte aus.** Wiederverwende dieselbe Spalten-Textbox (gleiches left und width) mit `textAlign: end`, damit die rechte Kante mit Daten und Firmennamen abschließt.
   - Regel: Lass keinen linksbündigen Text in einer rechtsbündigen Spalte, denn er wirkt versetzt, auch wenn er am richtigen Ort steht.

6. **Setze Schrift und Hierarchie.** Titel auf separater Zeile, Großbuchstaben, fett, kleiner als die Einträge; Einträge in normal; Textkörper nicht unter 12–13 px; lineHeight ~1,4; konsistente Farbe (Grau für Nebentext).
   - Regel: Gehe nicht unter 9 pt, um den Block unterzubringen, denn der Text wird unlesbar: besser umstrukturieren oder kürzen.

7. **Ändere die Schriftfamilie manuell.** Der Editing-Konnektor ändert die Familie nicht: öffne den Canva-Editor, wähle die Elemente aus und wende dieselbe Schrift wie im Rest des Lebenslaufs an.
   - Regel: Speichere noch nicht: gehe zuerst durch Verifikationsschritt 9.

8. **Space vertikal.** Platziere den neuen Block 5–10 px vom vorherigen Element entfernt.
   - Regel: Lass ihn nicht im Abstand eines Eintrags, ohne es zu deklarieren, denn er wirkt wie Teil dieser Erfahrung.

9. **Systematische Verifikation an der Vorschau, vor dem Speichern.** Render die aktualisierte Design-Vorschau und prüfe Element für Element, indem du die Maße (left, top, width, height) vergleichst und nicht nur den optischen Eindruck:
   - **Überlappungen:** kein Boxenpaar schneidet sich, weder zwischen Texten noch zwischen Text und Trennlinien oder Icons.
   - **Überstehender Text:** jede Box bleibt in ihrer Spalte und überschreitet weder den Rand noch den nächsten Block; wenn eine Zeile umbricht, berechne die erwartete Höhe neu und positioniere entsprechend um.
   - **Ausrichtung zwischen Blöcken:** Elemente derselben Spalte teilen dieselbe Kante (rechts oder links) und der vertikale Abstand ist konsistent (5–10 px).
   - **Eine Seite, Hierarchie und Lesbarkeit:** einzige Seite, Titel schwerer als Einträge, Textkörper lesbar.
   - Regel: Korrigiere die Maße, render neu und wiederhole die Prüfung, bis die Vorschau sauber ist; eine Verschiebung kann eine andere erzeugen, also halte nicht bei der ersten Runde.
   - Regel: Bietet der Konnektor keine Vorschau an, nutze den Editor-Screenshot oder exportiere eine Vorschau: speichere nicht blind.

10. **Halte eine einzige Seite.** Prüfe die Seitenzahl im Design und lösche leere Seiten vor dem Export.
    - Regel: Lösche immer leere Seiten vor dem Export, denn das PDF würde auch ohne Inhalt über mehrere Seiten laufen.

11. **Speichere und bestätige.** Speichere das Design erst nach der Prüfung aus Schritt 9 und verifiziere, dass Canva das Speichern bestätigt.
    - Regel: Ungespeicherte Änderungen gehen beim Schließen verloren, eine saubere Vorschau ist also nicht gültig, wenn sie nicht gespeichert wurde.

12. **Für die Grafikanalyse, delegiere.** Gib einem Grafiker-Agenten die exakten Elementmaße (Position, Box, Schrift, Textkörper, Farbe) und Vorschauen, mit Bitte um Fehlerursache und Korrekturen nach Priorität.
    - Regel: Gib gemessene Zahlen, nicht Eindrücke, denn eine Analyse ohne Maße führt zu Zufallskorrekturen.

# Erwartetes Ergebnis

- Verbesserter Lebenslauf, mit einzeln erklärten Änderungen und einer kurzen Liste verbleibender Schwachpunkte.
- Aktualisiertes und gespeichertes Canva-Design auf einer einzigen Seite, plus die separate ATS-Datei.
- Direkte, konkrete Sprache: jede Kritik kommt mit dem vorgeschlagenen Fix.
- Sende den Lebenslauf nicht an Dritte, kandidiere nicht, veröffentliche nichts ohne explizites OK; verspreche keine Gespräche.

# Abschlussverifikation

- Vorschau geprüft und sauber (keine Überlappungen, kein überstehender Text, ausgerichtete Blöcke) vor dem finalen Speichern.
- Einzige Seite, kein Element außerhalb der Spalte oder überlappend.
- Rechte Kante ausgerichtet, sichtbare Hierarchie, lesbarer Textkörper, dieselbe Schrift wie im Rest des Lebenslaufs.
- Kein hinzugefügter Fakt, der nicht schon im Original-Lebenslauf stand.
