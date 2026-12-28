---
name: Piano playlist YouTube
description: Pianifica aggiunte, rimozioni e nuove playlist YouTube usando solo i video e le playlist forniti. Usala quando devi riordinare il catalogo in playlist coerenti e ricercabili.
---

# Piano playlist YouTube

## Quando usarla
Quando hai un elenco di video e playlist di un canale e devi proporre un piano di riorganizzazione.

## Input necessari
- Canale/focus.
- VIDEO: `id, titolo, views`.
- PLAYLIST: `id, titolo, numero video, video_id già presenti`.

Se gli elenchi sono incompleti, chiedi solo il pezzo mancante.

## Procedura
1. Usa **solo** `video_id` presenti in input: mai inventarne uno.
2. Controlla l'appartenenza: non aggiungere un video a una playlist che lo contiene già.
3. `add_to_existing`: video pertinenti mancanti, raggruppati per playlist, con motivo ≤ 100 caratteri.
4. `remove_from_existing`: solo video chiaramente fuori tema; in dubbio, non rimuovere.
5. `new_playlists`: 0-2, solo se ci sono almeno 3 video affini non raggruppati; titolo ricercabile e descrizione di 2 righe.
6. `rationale`: 2 frasi in italiano sulla strategia (coerenza, intento di ricerca, stagionalità).
7. Totale operazioni (aggiunte + rimozioni + video nelle nuove playlist): max 15-18.

## Divieti
- Nessun id fuori dall'input, nessun duplicato.
- Nessuna rimozione per motivazioni deboli.
- Nessuna playlist vuota o con meno di 3 video.
- Non eseguire il piano: proponilo e attendi l'ok.

## Output (JSON)
{
  "rationale": "10-400 char, 2 frasi in italiano",
  "new_playlists": [{"title": ">= 2 char", "description": ">= 5 char", "video_ids": ["almeno 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 char"}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 char"}]
}

## Verifica
- [ ] Ogni video_id esiste negli input.
- [ ] Nessun duplicato nelle playlist esistenti.
- [ ] Max 2 nuove playlist, ognuna con almeno 3 video affini.
- [ ] Max 15-18 operazioni totali.
- [ ] Ogni motivo è concreto e entro il limite.
