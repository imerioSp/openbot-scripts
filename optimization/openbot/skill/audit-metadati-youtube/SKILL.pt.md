---
name: Audit de metadados do YouTube
description: Optimiza título, descrição, tags, idioma e comentário fixado de um vídeo do YouTube usando métricas reais e diagnóstico automático. Usa-a quando um vídeo estiver com desempenho abaixo ou antes de republicar os seus metadados.
---

# Audit de metadados do YouTube

## Quando usar
Quando deves rever os metadados de um vídeo ou Short do YouTube (título, descrição, tags, idioma, categoria, comentário fixado) partindo de dados reais.

## Inputs necessários
- Canal (`spim ai project` / `ItPhonk`) e tipo (vídeo/Short).
- Título, descrição e tags atuais; categoria; idioma do título e do áudio.
- Views, views/dia, likes, engagement.
- Diagnóstico automático (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Diretrizes aprendidas do canal.

Se faltarem metadados ou métricas, pede apenas o necessário num cartão.

## Diretrizes aprendidas do canal
Se estiverem disponíveis as diretrizes aprendidas do canal (JSON versionado), usa-as como override específico citando versão e data: podem precisar comprimentos, fórmulas de título e hashtags, mas não contradizem as proibições nem mudam os factos do vídeo nem os links existentes.

## Procedimento
1. **Título** (CTR + SEO mobile):
   - keyword principal nos primeiros 35-45 caracteres; comprimento ideal 45-70;
   - reflete a query real no YouTube/TikTok/Spotify, sem clickbait enganoso;
   - nos Shorts mantém `#Shorts` no final.
2. **Descrição** (SEO semântico):
   - primeiros 150 caracteres: 1-2 frases naturais com a keyword primária e secundária;
   - a seguir os links existentes (Spotify, playlist, outras línguas, créditos): nunca removas uma URL já presente;
   - nas lyrics remove qualquer nota ou indicação entre parênteses redondos: apenas os versos cantados;
   - termina com exatamente 3-5 hashtags direcionados, os 3 mais importantes primeiro.
3. **Tags** (desambiguação e long-tail): 10-15 tags limpos, total < 480 caracteres; queries exatas, variantes sem acentos ou com erros comuns, título original em língua nativa para covers/traduções, subgénero e contexto de uso.
4. **Configurações**: `category_id = "10"` (Music); códigos ISO coerentes para `default_language` e `default_audio_language`.
5. **Comentário fixado**: uma breve pergunta na língua do vídeo.
6. **Diagnóstico**:
   - `sleeping_gem` → empurra o CTR do título e da miniatura, sem mudar o tema;
   - `lang_mismatch` → alinha as duas línguas aos metadados reais;
   - `cannibalization` → diferencia ângulo, subgénero e hook do vídeo gémeo.

## Proibições
- Não inventes views, datas, preços ou URLs.
- Não removas links ou créditos existentes.
- Não mudes os factos do vídeo (música, língua, artista).
- Nenhum clickbait que o conteúdo não sustenta.

## Saída (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URLs preservadas e 3-5 hashtags finais",
  "tags": ["10-15 tags, total < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, pergunta breve",
  "rationale": "10-400 char, in italiano"
}

## Verificação
- [ ] Título entre 45-70 caracteres com a keyword nos primeiros 35-45 (ou o motivo se mais curto).
- [ ] Todas as URLs e os créditos originais estão presentes.
- [ ] Nenhum parêntese residual nas lyrics.
- [ ] 10-15 tags e menos de 480 caracteres no total.
- [ ] 3-5 hashtags, os 3 mais importantes primeiro.
- [ ] Línguas ISO coerentes com título e áudio.