---
name: Audit caption de Instagram y TikTok
description: Verifica y reescribe la caption de un post de Instagram o TikTok en hook, CTA, hashtags y keywords, sin cambiar idioma ni URL. Úsala antes de publicar o actualizar un post programado.
---

# Audit caption de Instagram y TikTok

## Cuándo usarla
Cuando debas revisar la caption de un post ya programado o listo, en Instagram o TikTok, y proponer una versión mejor para búsqueda y CTR. No hace falta para los comentarios: esos tienen la skill dedicada.

## Inputs necesarios
- Plataforma (`instagram` o `tiktok`) y artista/canal.
- Caption actual.
- Problemas señalados (si los hay).
- Líneas guía del canal/plataforma.
- Idioma de la canción.

Si falta la caption o la plataforma, pídelas en una sola tarjeta.

## Líneas guía aprendidas del canal
Si están disponibles las líneas guía aprendidas del canal (JSON versionado), úsalas como override específico citando versión y fecha: pueden precisar hook, hashtags y fórmulas, pero no contradicen las prohibiciones ni cambian idioma o URL.

## Procedimiento
1. Lee la caption y anota: idioma, hook actual, CTA, hashtags, URL, notas de dirección entre paréntesis o en Markdown.
2. **No traduzcas**: mantén el idioma original del post.
3. Reescribe el hook dentro de los primeros 90 caracteres (Instagram) o 100 (TikTok), con el keyword exacto que un usuario buscaría.
4. Una sola CTA concreta: TikTok → comentario o guardado; Instagram → DM o guardado.
5. Cierra con 3-5 hashtags de nicho, al final.
6. Preserva cada URL existente, idéntica y en la posición útil.
7. Elimina paréntesis de dirección AI y Markdown (ej. `**`).

## Criterios de calidad
| Criterio | Instagram | TikTok |
|---|---|---|
| Hook (primera parte visible) | < 90 caracteres | < 100 caracteres |
| Keyword exacto en el hook | obligatorio | obligatorio |
| CTA | DM o guardado | comentario o guardado |
| Hashtags | 3-5 de nicho | 3-5 de nicho |

- Cero hashtags genéricos: `#fyp #foryou #viral #trending #reels #explorepage`.
- Nada de claims inventados (precios, fechas, colaboraciones, números).
- Si la caption ya es correcta, devuélvela sin cambios y explica el porqué en `rationale`.

## Salida (JSON)
{
  "rationale": "10-220 char, en italiano: qué cambia y por qué",
  "new_caption": "caption completa lista para pegar",
  "hook_preview": "los primeros caracteres de la nueva caption, dentro del límite de la plataforma (5-100)",
  "target_keywords": ["3-6 keywords exactas"]
}

## Verificación
- [ ] `hook_preview` es idéntico al inicio de `new_caption` y respeta el límite de la plataforma.
- [ ] El idioma no ha cambiado y todas las URL están presentes idénticas.
- [ ] 3-5 hashtags de nicho, ninguno prohibido.
- [ ] Una sola CTA, cero Markdown y cero paréntesis de dirección.
- [ ] Ningún dato inventado.