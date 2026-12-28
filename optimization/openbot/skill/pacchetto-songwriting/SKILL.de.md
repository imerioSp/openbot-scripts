---
name: pacchetto-songwriting
description: Definiert das Output-Paket eines Tracks (Metadaten, Lyrics, Social-SEO, Cover Art) und die Kanal-Guidelines für ItPhonk, spim ai project und Übersetzungen. Nutze es, wenn du einen Track vor der Produktion vorbereitest oder revidierst.
---

# Songwriting-Paket

## Wann nutzen
Vor dem Generieren oder Revidieren eines Tracks: lege die Output-Felder, die Kanal-Guideline und den Cover-Art-Prompt fest. Es ersetzt die Produktion (Suno/Gemini) nicht, es ergänzt sie.

## Sprachregel
- Produktions- und Arrangement-Notizen sowie Cover-Art-Prompt: auf Englisch.
- Lyrics und Caption: in der Sprache des Zielmarkts.
- Ist der Markt nicht deklariert, frag in genau einer Karte nach, bevor du schreibst.

## Output-Felder (alle Pflicht)
- `title`: kurzer, viraler Titel.
- `bpm`: ganze Zahl, konsistent zum Genre.
- `key`: Tonart (z. B. „F Minor").
- `mood`: kurze Beschreibung.
- `music_specifications`: Details für die Audio-Generierung (Tempo, Instrumente, Schlagzeug, Bass, Synth, Gesang, Progression, Produktion).
- `lyrics_and_arrangement`: vollständige Struktur mit Tags `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, Produktions-Cues auf Englisch und Lyrics in der Sprache des Markts.
- `youtube_titles`: genau 3 Titel mit hohem CTR, 45-65 Zeichen, exaktes Meme/Keyword in den ersten 35, kein irreführender Clickbait.
- `best_youtube_title_index` (0-2) und `youtube_title_rationale`.
- `hook_variants`: 3 Hook-Varianten, je max. 3 Wörter.
- `youtube_description`: SEO, Hook in den ersten 2 Zeilen, 3-5 gezielte Hashtags unten.
- `tiktok_caption`: suchbare Query (Titel + Meme/Genre + Use-Case) in den ersten 100 Zeichen, kurzer CTA, 3-5 Nischen-Hashtags (keine #fyp/#foryou/#viral).
- `instagram_caption`: erste Zeile unter 90 Zeichen, 2-3 keywordreiche Zeilen, CTA DM/Teilen, 3-5 gezielte Hashtags.
- `threads_post`: konversationell, max. 320 Zeichen, direkte Frage, max. 1 Hashtag.
- `hashtags`: 10 gezielte Hashtags, ohne `#`.
- `thumbnail_hook`: 2-3 WÖRTER IN GROSSBUCHSTABEN mit hohem CTR.
- `cover_art_prompt`: englischer, detailierter Bild-Prompt (siehe unten).

## Hook und Viralität
- Schneller Hook in 3-5 Sekunden: ungewöhnliches Audio-Element, verbal Hook oder seltsamer Drop.
- Ästhetischer/semantischer Kontrast: ironische Lyrics auf epischer Produktion.
- Memebare Abschnitte mit Break + Drop für UGC.
- POV in Ich-Form, erkennbare Mikro-Erlebnisse mit humoristischem Twist.

## Kanal-Guidelines
### ItPhonk
- Hook mititalienischer Kult-Zitat in den ersten 3 Sekunden; Drop 132-145 BPM mit verzerrten 808s und hyper-energetischer Stimme.
- SEO-Titel nur italienisch: „Citazione Cult" + „Funk"; keine zweisprachigen Titel.
- Repliziere Top-Formate; meide bereits abgelehnte Namen (Beispiel: Enrico Papi).
- Ist die 0-3s-Retention schwach, ziehe den Drop voran und erhöht die Vocal-Energie.

### spim ai project
- Globale exact-name Snack-/Food-Trends, Eurodance 128-150 BPM; Titel 100% viralen Produktnamen.
- Hook und Drop in den 0-3 Sekunden: Vocal-Hype oder Crunch.
- Vermeide generische oder vage Speisen ohne Hook.

### Übersetzungen
- Monolinguales Release: nur ein Ziel (IT, CS, ES, EN, DE, FR); zweisprachige Titel oder Mehrfachversionen im selben Release verboten.
- Lokalisieren Lyrics und Phonetik, nicht BPM oder Dance-Formel; behalte den Original-Hook.
- Erhalte virale Refrains und Metrik in der Zielsprache.

## Cover Art
Der `cover_art_prompt` muss beschreiben:
- zentrales, ikonisches, hyper-wiedererkennbares Motiv, auch bei 64x64 px lesbar;
- editoriale 1:1-Kamera, geringe Tiefenschärfe, sauberer Hintergrund;
- dramatisches Rim Lighting und klare Trennung Licht/Schatten;
- gesättigte Dual-Tone-Palette mit nur einem dominanten Akzent;
- explizite technische Zwänge: „no text inside the image", „no watermarks", „3000x3000px resolution".

Absolutes Verbot von Text, Buchstaben, Zahlen, Logos oder Badges im Bild.

## Beispiele
Nutze wenige reale Beispiele: 2 erfolgreiche Tracks des Katalogs (Energie, Klarheit und Format replizieren) und 1 Anti-Beispiel (Fehler und verworfenen Stil vermeiden). Keine langen Listen.

## Prüfung
- Alle Felder sind vorhanden und nicht leer.
- 3 YouTube-Titel, 3 Hooks, 10 Hashtags; Längen eingehalten.
- Cover-Prompt ohne Text und mit 3000x3000px.
- Lyrics in der Sprache des Markts, Produktionsnotizen auf Englisch.