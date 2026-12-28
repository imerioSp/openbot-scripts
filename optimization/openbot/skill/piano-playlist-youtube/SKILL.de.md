---
name: YouTube-Playlist-Plan
description: Plantet Hinzufügen, Entfernen und neue YouTube-Playlists mit nur den bereitgestellten Videos und Playlists. Nutze es, wenn du den Katalog in kohärente, auffindbare Playlists umordnen musst.
---

# YouTube-Playlist-Plan

## Wann nutzen
Wenn du eine Liste von Videos und Playlists eines Kanals hast und ein Reorganisations-Plan vorschlagen musst.

## Nötige Eingaben
- Kanal/Fokus.
- VIDEO: `id, Titel, views`.
- PLAYLIST: `id, Titel, Videozahl, bereits vorhandene video_id`.

Sind die Listen unvollständig, frage nur nach dem fehlenden Stück.

## Vorgehen
1. Nutze **nur** `video_id` aus der Eingabe: erfinde nie einen.
2. Prüfe die Zugehörigkeit: füge ein Video nicht einer Playlist hinzu, die es schon enthält.
3. `add_to_existing`: fehlende passende Videos, nach Playlist gruppiert, mit Grund ≤ 100 Zeichen.
4. `remove_from_existing`: nur klar themenfremde Videos; im Zweifel nicht entfernen.
5. `new_playlists`: 0-2, nur wenn mindestens 3 verwandte, nicht gruppierte Videos da sind; auffindbarer Titel und 2-zeilige Beschreibung.
6. `rationale`: 2 Sätze auf Italienisch zur Strategie (Kohärenz, Suchintention, Saisonalität).
7. Gesamtzahl Operationen (Hinzufügen + Entfernen + Videos in neuen Playlists): max. 15-18.

## Verbote
- Keine id außerhalb der Eingabe, keine Duplikate.
- Kein Entfernen aus schwachen Gründen.
- Keine leere Playlist oder mit weniger als 3 Videos.
- Führe den Plan nicht aus: schlage ihn vor und warte auf das OK.

## Output (JSON)
{
  "rationale": "10-400 Zeichen, 2 Sätze auf Italienisch",
  "new_playlists": [{"title": ">= 2 Zeichen", "description": ">= 5 Zeichen", "video_ids": ["mindestens 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 Zeichen"}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 Zeichen"}]
}

## Prüfung
- [ ] Jede video_id existiert in den Eingaben.
- [ ] Keine Duplikate in den bestehenden Playlists.
- [ ] Max. 2 neue Playlists, jede mit mindestens 3 verwandten Videos.
- [ ] Max. 15-18 Operationen insgesamt.
- [ ] Jeder Grund ist konkret und innerhalb des Limits.