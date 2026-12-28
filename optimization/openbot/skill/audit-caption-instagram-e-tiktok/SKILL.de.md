---
name: Caption-Audit für Instagram und TikTok
description: Prüft und schreibt die Caption eines Instagram- oder TikTok-Posts auf Hook, CTA, Hashtags und Keywords um, ohne Sprache oder URL zu ändern. Verwende sie vor der Veröffentlichung oder Aktualisierung eines geplanten Posts.
---

# Caption-Audit für Instagram und TikTok

## Wann verwenden
Wenn du die Caption eines bereits geplanten oder fertigen Posts auf Instagram oder TikTok prüfen und eine bessere Version für Suche und CTR vorschlagen musst. Für Kommentare nicht nötig: die haben den eigenen Skill.

## Notwendige Inputs
- Plattform (`instagram` oder `tiktok`) und Künstler/Kanal.
- Aktuelle Caption.
- Gemeldete Probleme (falls vorhanden).
- Richtlinien des Kanals/der Plattform.
- Sprache des Stücks.

Fehlen die Caption oder die Plattform, frage nach beidem in einer einzigen Karte.

## Gelernte Kanal-Richtlinien
Wenn die gelernten Kanal-Richtlinien verfügbar sind (versioniertes JSON), nutze sie als spezifischen Override mit Nennung von Version und Datum: sie können Hook, Hashtags und Formeln präzisieren, widersprechen aber nicht den Verboten und ändern weder Sprache noch URL.

## Verfahren
1. Lies die Caption und notiere: Sprache, aktueller Hook, CTA, Hashtags, URL, Regie-Notizen in Klammern oder Markdown.
2. **Nicht übersetzen**: behalte die Originalsprache des Posts bei.
3. Schreibe den Hook innerhalb der ersten 90 Zeichen (Instagram) oder 100 (TikTok) um, mit dem exakten Keyword, das ein Nutzer suchen würde.
4. Eine einzige konkrete CTA: TikTok → Kommentar oder Speichern; Instagram → DM oder Speichern.
5. Schließe mit 3-5 Nischen-Hashtags, ganz unten ab.
6. Bewahre jede existente URL identisch und an der sinnvollen Position.
7. Entferne AI-Regie-Klammern und Markdown (z. B. `**`).

## Qualitätskriterien
| Kriterium | Instagram | TikTok |
|---|---|---|
| Hook (sichtbarer Anfang) | < 90 Zeichen | < 100 Zeichen |
| Exaktes Keyword im Hook | obligatorisch | obligatorisch |
| CTA | DM oder Speichern | Kommentar oder Speichern |
| Hashtags | 3-5 Nischen-Hashtags | 3-5 Nischen-Hashtags |

- Keine generischen Hashtags: `#fyp #foryou #viral #trending #reels #explorepage`.
- Keine erfundenen Claims (Preise, Daten, Kollaborationen, Zahlen).
- Ist die Caption bereits korrekt, gib sie unverändert zurück und erkläre den Grund in `rationale`.

## Ausgabe (JSON)
{
  "rationale": "10-220 char, in italiano: was sich ändert und warum",
  "new_caption": "vollständige, fertige zum Einfügen Caption",
  "hook_preview": "die ersten Zeichen der neuen Caption, innerhalb des Plattform-Limits (5-100)",
  "target_keywords": ["3-6 exakte Keywords"]
}

## Verifikation
- [ ] `hook_preview` ist identisch mit dem Anfang von `new_caption` und beachtet das Plattform-Limit.
- [ ] Die Sprache hat sich nicht geändert und alle URLs sind identisch vorhanden.
- [ ] 3-5 Nischen-Hashtags, keiner verboten.
- [ ] Eine einzige CTA, kein Markdown und keine Regie-Klammern.
- [ ] Keine erfundenen Daten.