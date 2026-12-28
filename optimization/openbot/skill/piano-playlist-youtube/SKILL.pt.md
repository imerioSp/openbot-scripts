---
name: Plano playlist YouTube
description: Plane adições, remoções e novas playlists do YouTube usando apenas os vídeos e playlists fornecidos. Usa-o quando deves reordenar o catálogo em playlists coerentes e pesquisáveis.
---

# Plano playlist YouTube

## Quando usar
Quando tens uma lista de vídeos e playlists de um canal e deves propor um plano de reorganização.

## Entradas necessárias
- Canal/foco.
- VIDEO: `id, título, views`.
- PLAYLIST: `id, título, número de vídeos, video_id já presentes`.

Se as listas estiverem incompletas, pede apenas a peça em falta.

## Procedimento
1. Usa **apenas** `video_id` presentes na entrada: nunca inventes um.
2. Verifica a pertença: não adiciones um vídeo a uma playlist que já o contém.
3. `add_to_existing`: vídeos pertinentes em falta, agrupados por playlist, com motivo ≤ 100 caracteres.
4. `remove_from_existing`: apenas vídeos claramente fora do tema; em dúvida, não removas.
5. `new_playlists`: 0-2, só se houver pelo menos 3 vídeos afins não agrupados; título pesquisável e descrição de 2 linhas.
6. `rationale`: 2 frases em italiano sobre a estratégia (coerência, intenção de pesquisa, sazonalidade).
7. Total de operações (adições + remoções + vídeos nas novas playlists): máx 15-18.

## Proibições
- Nenhum id fora da entrada, nenhum duplicado.
- Nenhuma remoção por motivações fracas.
- Nenhuma playlist vazia ou com menos de 3 vídeos.
- Não executes o plano: propõe-o e espera o ok.

## Output (JSON)
{
  "rationale": "10-400 car., 2 frases em italiano",
  "new_playlists": [{"title": ">= 2 car.", "description": ">= 5 car.", "video_ids": ["pelo menos 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}]
}

## Verificação
- [ ] Cada video_id existe nas entradas.
- [ ] Nenhum duplicado nas playlists existentes.
- [ ] Máx 2 novas playlists, cada uma com pelo menos 3 vídeos afins.
- [ ] Máx 15-18 operações no total.
- [ ] Cada motivo é concreto e dentro do limite.