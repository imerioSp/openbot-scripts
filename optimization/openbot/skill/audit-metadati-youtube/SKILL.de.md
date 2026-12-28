---
name: YouTube-Metadaten-Audit
description: Optimiert Titel, Beschreibung, Tags, Sprache und angepinnten Kommentar eines YouTube-Videos mit echten Metriken und automatischer Diagnose. Verwende sie, wenn ein Video unterperformt oder bevor seine Metadaten neu veröffentlicht werden.
---

# YouTube-Metadaten-Audit

## Wann verwenden
Wenn du die Metadaten eines YouTube-Videos oder Shorts (Titel, Beschreibung, Tags, Sprache, Kategorie, angepinnter Kommentar) auf Basis echter Daten prüfen musst.

## Notwendige Inputs
- Kanal (`spim ai project` / `ItPhonk`) und Typ (Video/Short).
- Aktueller Titel, Beschreibung und Tags; Kategorie; Sprache von Titel und Audio.
- Views, Views/Tag, Likes, Engagement.
- Automatische Diagnose (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Gelernte Kanal-Richtlinien.

Fehlen Metadaten oder Metriken, frage nur nach dem, was in einer Karte nötig ist.

## Gelernte Kanal-Richtlinien
Wenn die gelernten Kanal-Richtlinien verfügbar sind (versioniertes JSON), nutze sie als spezifischen Override mit Nennung von Version und Datum: sie können Längen, Titel-Formeln und Hashtags präzisieren, widersprechen aber nicht den Verboten und ändern weder die Fakten des Videos noch die bestehenden Links.

## Verfahren
1. **Titel** (CTR + Mobile-SEO):
   - Haupt-Keyword in den ersten 35-45 Zeichen; ideale Länge 45-70;
   - spiegelt die echte Query auf YouTube/TikTok/Spotify, ohne irreführenden Clickbait;
   - bei Shorts `#Shorts` am Ende behalten.
2. **Beschreibung** (semantisches SEO):
   - ersten 150 Zeichen: 1-2 natürliche Sätze mit primärem und sekundärem Keyword;
   - direkt danach die bestehenden Links (Spotify, Playlist, andere Sprachen, Credits): eine vorhandene URL niemals entfernen;
   - in den Lyrics jede Notiz oder Angabe in runden Klammern entfernen: nur die gesungenen Verse;
   - schließe mit genau 3-5 gezielten Hashtags, die 3 wichtigsten zuerst.
3. **Tags** (Disambiguierung und Long-Tail): 10-15 saubere Tags, insgesamt < 480 Zeichen; exakte Queries, Varianten ohne Akzente oder mit häufigen Fehlern, Originaltitel in Landessprache für Cover/Übersetzungen, Subgenre und Nutzungskontext.
4. **Konfigurationen**: `category_id = "10"` (Music); kohärente ISO-Codes für `default_language` und `default_audio_language`.
5. **Angepinnter Kommentar**: eine kurze Frage in der Sprache des Videos.
6. **Diagnose**:
   - `sleeping_gem` → CTR von Titel und Thumbnail stärken, ohne das Thema zu ändern;
   - `lang_mismatch` → die beiden Sprachen an die realen Metadaten angleichen;
   - `cannibalization` → Winkel, Subgenre und Hook vom Zwillingsvideo unterscheiden.

## Verbote
- Keine erfundenen Views, Daten, Preise oder URLs.
- Keine bestehenden Links oder Credits entfernen.
- Die Fakten des Videos (Song, Sprache, Künstler) nicht ändern.
- Kein Clickbait, den der Inhalt nicht hält.

## Ausgabe (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URLs erhalten und 3-5 finale Hashtags",
  "tags": ["10-15 tags, total < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, kurze Frage",
  "rationale": "10-400 char, in italiano"
}

## Verifikation
- [ ] Titel innerhalb 45-70 Zeichen mit dem Keyword in den ersten 35-45 (oder Grund, falls kürzer).
- [ ] Alle URLs und Original-Credits sind vorhanden.
- [ ] Keine restlichen Klammern in den Lyrics.
- [ ] 10-15 Tags und weniger als 480 Zeichen insgesamt.
- [ ] 3-5 Hashtags, die 3 wichtigsten zuerst.
- [ ] ISO-Sprachen kohärent mit Titel und Audio.