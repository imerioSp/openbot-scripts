---
name: YouTube-Thumbnail-Audit
description: Bewertet eine 16:9-YouTube-Thumbnail (Lesbarkeit, Kontrast, Motiv, Text) und schlägt bei Bedarf ein besseres Konzept mit Overlay-Text und Badge vor. Verwende sie, wenn du entscheiden musst, ob du ein Video-Cover neu machen sollst.
---

# YouTube-Thumbnail-Audit

## Wann verwenden
Wenn du eine vorhandene 16:9-Thumbnail hast und verstehen musst, ob sie bereits stark ist oder für mehr CTR neu gemacht werden muss.

## Notwendige Inputs
- Thumbnail-Bild (schau es dir wirklich an).
- Titel, Kanal und Views des Videos.

Fehlt das Bild oder ist es nicht lesbar, sag es und frage danach: urteile nicht vom Titel.

## Verfahren
1. Schau die Thumbnail in Handygröße (~168x94 px) an: erkennt man das Motiv? ist der Text lesbar?
2. Bewerte: Kontrast Motiv/Hintergrund, Schärfe, leerer Raum, abgeschnittener oder generischer Text, Presence von Logos oder echten Gesichtern, Konsistenz mit dem Titel.
3. `already_optimized = true` (d. h. `suggest_new_thumbnail = false`) NUR wenn sie visuell stark, lesbar und sorgfältig gestaltet ist. Wirkt sie wie ein Entwurf, blass, unklar oder für den CTR verbesserbar, antworte `false`.
4. Wenn `false`, entwirf das Konzept:
   - ikonisches zentrales Motiv, klein lesbar;
   - Overlay-Text max. 2-3 Wörter in Großbuchstaben, mit hoher Wirkung;
   - ein kurzer Badge (z. B. "NEW", BPM, Sprache) nur, wenn er Information hinzufügt;
   - Bild-Prompt auf Englisch, detailliert, mit "no text inside the image" (Text ist separates Overlay), "no watermarks", Format 16:9.
5. Komposition (aus realen Ergebnissen gelernte Prinzipien):
   - Fokalmotiv im rechten Drittel mit klarer Rim Light; Safe Zone unten rechts frei für native Timestamps/Overlays;
   - linkes Drittel sauber und hochkontrastreich, weil dort der Werbetext Platz hat;
   - synthetisches Overlay (2-4 Keywords) mit soliden Schriften, in Handygröße lesbar;
   - Color Grading passend zum Genre: Neon/dunkel für Phonk, satte lebendige Töne für Dance/Pop;
   - grafische Elemente passend zu Lore/Franchise und musikalem Mood, nie generische Dekorationen.
6. Keine erfundenen Daten: Titel, Kanal und Views sind die gelieferten.

## Verbote
- Gesichter echter Personen und bekannte Logos/Marken.
- Text im generierten Bild: Text ist Overlay.
- Urteile nur auf Basis von Titel oder Views.
- Vage Prompts ("cool cover"): beschreibe Motiv, Bildausschnitt, Licht, Farbe.

## Ausgabe (JSON)
{
  "rationale": "10-200 char, in italiano: was nicht funktioniert oder warum sie gut ist",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "Bild-Prompt auf Englisch, falls true",
  "thumbnail_title_text": "Overlay-Text, max. 3 Wörter",
  "thumbnail_hook": "visuelles Konzept in wenigen Worten",
  "thumbnail_badge": "kurzer Badge oder leerer String"
}

## Verifikation
- [ ] Das Urteil stammt vom Bild, nicht vom Titel.
- [ ] `true` nur, wenn die Thumbnail bereits stark und lesbar ist.
- [ ] Kein echtes Gesicht, Logo oder Text im Bild-Prompt.
- [ ] Der Prompt spezifiziert 16:9, Motiv, Licht und Palette.