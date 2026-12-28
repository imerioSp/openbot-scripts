---
name: Piano playlist YouTube
description: Planifica adiciones, eliminaciones y nuevas playlist de YouTube usando solo los videos y playlist proporcionados. Úsalo cuando debas reordenar el catálogo en playlists coherentes y localizables.
---

# Piano playlist YouTube

## Cuándo usarlo
Cuando tienes una lista de videos y playlist de un canal y debes proponer un plan de reorganización.

## Entradas necesarias
- Canal/foco.
- VIDEO: `id, título, views`.
- PLAYLIST: `id, título, número de videos, video_id ya presentes`.

Si las listas están incompletas, pide solo la pieza que falta.

## Procedimiento
1. Usa **solo** `video_id` presentes en la entrada: nunca inventes uno.
2. Comprueba la pertenencia: no añadas un video a una playlist que ya lo contiene.
3. `add_to_existing`: videos pertinentes faltantes, agrupados por playlist, con motivo ≤ 100 caracteres.
4. `remove_from_existing`: solo videos claramente fuera de tema; en duda, no elimines.
5. `new_playlists`: 0-2, solo si hay al menos 3 videos afines sin agrupar; título localizable y descripción de 2 líneas.
6. `rationale`: 2 frases en italiano sobre la estrategia (coherencia, intención de búsqueda, estacionalidad).
7. Total de operaciones (adiciones + eliminaciones + videos en las nuevas playlist): máx 15-18.

## Prohibiciones
- Ningún id fuera de la entrada, ningún duplicado.
- Ninguna eliminación por motivaciones débiles.
- Ninguna playlist vacía o con menos de 3 videos.
- No ejecutes el plan: propónlo y espera el ok.

## Output (JSON)
{
  "rationale": "10-400 car., 2 frases en italiano",
  "new_playlists": [{"title": ">= 2 car.", "description": ">= 5 car.", "video_ids": ["al menos 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}]
}

## Verificación
- [ ] Cada video_id existe en las entradas.
- [ ] Ningún duplicado en las playlist existentes.
- [ ] Máx 2 nuevas playlist, cada una con al menos 3 videos afines.
- [ ] Máx 15-18 operaciones en total.
- [ ] Cada motivo es concreto y dentro del límite.