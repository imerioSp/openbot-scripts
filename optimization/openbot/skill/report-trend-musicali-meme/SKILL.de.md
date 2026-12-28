---
name: report-trend-musicali-meme
description: Recherche und Report von Musik-Trends und Memes für ItPhonk, spim ai project und Übersetzungen. Nutze sie, wenn du frische, verifizierbare Ideen vorschlagen musst, die zu Tracks verarbeitet werden können.
---

# Report Musik-Trends und Memes

## Ziel
Ein paar frische, verifizierbare und sofort nutzbare Ideen liefern, eine pro Kanal, unter Einhaltung der historischen Erinnerung.

## Fenster und Quellen
- Fenster 1-3 Wochen (Standard die letzten 7 Tage), nur TRENDS IM AUFSTEIGEN (Rising/Breakout).
- Kreuze Google Trends mit YouTube, TikTok, Spotify und Apple Music; Priorität für die einträglichsten Länder.
- Jeder Eintrag hat einen Link oder eine Quelle. Niemals erfundene Zahlen, Chartpositionen oder Daten: wenn du unsicher bist, melde es.

## Struktur: 3 Ideen, eine pro Kanal
Für jedes Brief produziere genau 3 Ideen (1 ItPhonk, 1 spim ai project, 1 Multilingue-Übersetzungen) mit diesen Feldern:
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary`: 2-3 Zeilen dazu, warum es funktioniert und wie man es nutzt.
- `prompt`: konkreter Ansatz für den Track (Hook, Mood, BPM nur wenn begründet).
- `market`: Ziel-Sprache oder Land.

### ItPhonk (Phonk/Funk)
- Priorität: italienische TV-Hit-Sendungen, Kult-Sätze, italienische Clips und Memes im Aufsteigen, transformierbar zu Brazilian Funk / Italian Phonk mit vokalem Hook in den ersten 3 Sekunden.
- Zweiter Strang: globaler Gen-Z-Slang und Memes, geeignet für Funk/Phonk.
- Dritter Strang: instrumentaler Drift/Brazilian Phonk 140-150 BPM für Gaming, Autos, Anime und Film.
- Meide bereits abgelehnte Formate (Beispiel: Enrico Papi).

### spim ai project (Meme, Generalist)
- Absurde Memes, Food/Nonsense/Brainrot und virale Catchphrases → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Titel identisch zur gesuchten Query; Snack exact-name.
- Meide generische oder mehrdeutige Speisen ohne Hook.

### Mehrsprachige Übersetzungen
- Virale Tracks im Aufsteigen zur Anpassung in IT, CS, ES, EN, DE, FR; Priorität IT und CS.
- Nur eine Sprache pro Release: keine zweisprachigen Titel oder Multiple Versionen unter demselben Titel.

## Historische Erinnerung
Bevor du vorschlägst, berücksichtige:
- bereits genutzte Titel und Themen: nicht wiederholen;
- genehmigte Ideen: folge Stil und Vibe;
- verworfene Ideen: meide diesen Stil.
Wenn die Erinnerung nicht verfügbar ist, erkläre es.

## Mix 80/20
2 Ideen zu winning Patterns + 1 explorativ; mische keine Formate.

## Ausgabe
1. Kompakte Tabelle: `Kanal | Idee | Quelle/Link | wann | warum | wie nutzen | Risiko`.
2. JSON-Block mit den 3 Ideen und den exakten Schlüsseln `channel, priority, title, summary, prompt, genre, market`.
3. Maximal 5 Einträge insgesamt; die Übersetzungen nach realer Nachfrage sortiert.

## Überprüfung
- Jeder Eintrag hat Quelle und Datum.
- Keine erfundene Zahl.
- Nur eine Idee pro Kanal im JSON, außer bei anderer Anfrage.
