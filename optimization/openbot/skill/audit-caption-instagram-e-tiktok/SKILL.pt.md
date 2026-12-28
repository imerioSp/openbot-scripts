---
name: Audit caption de Instagram e TikTok
description: Verifica e reescreve a caption de um post de Instagram ou TikTok em hook, CTA, hashtags e keywords, sem mudar idioma nem URL. Usa-a antes de publicar ou atualizar um post agendado.
---

# Audit caption de Instagram e TikTok

## Quando usar
Quando deves rever a caption de um post já agendado ou pronto, no Instagram ou TikTok, e propor uma versão melhor para pesquisa e CTR. Não é preciso para comentários: esses têm a skill dedicada.

## Inputs necessários
- Plataforma (`instagram` ou `tiktok`) e artista/canal.
- Caption atual.
- Problemas assinalados (se existirem).
- Diretrizes do canal/plataforma.
- Idioma da música.

Se faltar a caption ou a plataforma, pede num só cartão.

## Diretrizes aprendidas do canal
Se estiverem disponíveis as diretrizes aprendidas do canal (JSON versionado), usa-as como override específico citando versão e data: podem precisar hook, hashtags e fórmulas, mas não contradizem as proibições nem mudam idioma ou URL.

## Procedimento
1. Lê a caption e anota: idioma, hook atual, CTA, hashtags, URL, notas de realização entre parênteses ou em Markdown.
2. **Não traduzas**: mantém o idioma original do post.
3. Reescreve o hook nos primeiros 90 caracteres (Instagram) ou 100 (TikTok), com o keyword exato que um utilizador procuraria.
4. Uma única CTA concreta: TikTok → comentário ou guarda; Instagram → DM ou guarda.
5. Termina com 3-5 hashtags de nicho, no final.
6. Preserva cada URL existente, idêntica e na posição útil.
7. Elimina parênteses de realização AI e Markdown (ex. `**`).

## Critérios de qualidade
| Critério | Instagram | TikTok |
|---|---|---|
| Hook (primeira parte visível) | < 90 caracteres | < 100 caracteres |
| Keyword exato no hook | obrigatório | obrigatório |
| CTA | DM ou guarda | comentário ou guarda |
| Hashtags | 3-5 de nicho | 3-5 de nicho |

- Zero hashtags genéricos: `#fyp #foryou #viral #trending #reels #explorepage`.
- Nada de claims inventados (preços, datas, colaborações, números).
- Se a caption já estiver correta, devolve-a inalterada e explica o porquê em `rationale`.

## Saída (JSON)
{
  "rationale": "10-220 char, in italiano: o que muda e porquê",
  "new_caption": "caption completa pronta a colar",
  "hook_preview": "os primeiros caracteres da nova caption, dentro do limite da plataforma (5-100)",
  "target_keywords": ["3-6 keywords exatos"]
}

## Verificação
- [ ] `hook_preview` é idêntico ao início de `new_caption` e respeita o limite da plataforma.
- [ ] O idioma não mudou e todas as URLs estão presentes idênticas.
- [ ] 3-5 hashtags de nicho, nenhum proibido.
- [ ] Uma única CTA, zero Markdown e zero parênteses de realização.
- [ ] Nenhum dado inventado.