---
name: pacchetto-songwriting
description: Define o pack de output de uma música (metadados, letras, SEO social, cover art) e as orientações por canal ItPhonk, spim ai project e traduções. Usa-a quando preparas ou revês uma música antes da produção.
---

# Pack songwriting

## Quando usar
Antes de gerar ou rever uma música: fixa os campos de output, a orientação do canal e o prompt da cover art. Não substitui a produção (Suno/Gemini), complementa-a.

## Regra de língua
- Notas de produção, arranjo e prompt de cover art: em inglês.
- Letra e caption: na língua do mercado alvo.
- Se o mercado não estiver declarado, pergunta numa única ficha antes de escrever.

## Campos de output (todos obrigatórios)
- `title`: título curto e viral.
- `bpm`: inteiro coerente com o género.
- `key`: tonalidade (ex. «F Minor»).
- `mood`: descrição curta.
- `music_specifications`: detalhes para a geração de áudio (tempo, instrumentos, bateria, baixo, synth, voz, progressão, produção).
- `lyrics_and_arrangement`: estrutura completa com tags `[Intro] [Chorus] [Verse 1] [Pre-Chorus] [Verse 2] [Bridge] [Outro]`, cues de produção em inglês e letra na língua do mercado.
- `youtube_titles`: exatamente 3 títulos de alto CTR, 45-65 caracteres, meme/keyword exata nos primeiros 35, nada de clickbait enganoso.
- `best_youtube_title_index` (0-2) e `youtube_title_rationale`.
- `hook_variants`: 3 variantes de gancho, máx 3 palavras cada.
- `youtube_description`: SEO, gancho nas primeiras 2 linhas, 3-5 hashtags mirados no fim.
- `tiktok_caption`: query pesquisável (título + meme/género + use-case) nos primeiros 100 caracteres, CTA curto, 3-5 hashtags de nicho (nada de #fyp/#foryou/#viral).
- `instagram_caption`: primeira linha abaixo de 90 caracteres, 2-3 linhas keyword-rich, CTA DM-partilha, 3-5 hashtags mirados.
- `threads_post`: conversacional, máx 320 caracteres, pergunta direta, máx 1 hashtag.
- `hashtags`: 10 hashtags mirados, sem `#`.
- `thumbnail_hook`: 2-3 palavras EM MAIÚSCULAS de alto CTR.
- `cover_art_prompt`: prompt de imagem em inglês, detalhado (ver abaixo).

## Hook e viralidade
- Hook rápido em 3-5 segundos: elemento de áudio invulgar, gancho verbal ou drop excêntrico.
- Contraste estético/semântico: letra irónica sobre produção épica.
- Secções memeáveis com Break + Drop para o UGC.
- POV em primeira pessoa, micro-experiências reconhecíveis com twist humorístico.

## Orientações por canal
### ItPhonk
- Hook com citação cult italiana nos primeiros 3 segundos; drop 132-145 BPM com 808s distorcidos e voz hiper-energética.
- Título SEO só italiano: «Citazione Cult» + «Funk»; nada de títulos bilingues.
- Réplica os formats top; evita os nomes já recusada (exemplo: Enrico Papi).
- Se a retention 0-3s for fraca, antecipa o drop e sobe a energia vocal.

### spim ai project
- Trends snack/food globais exact-name, Eurodance 128-150 BPM; título 100% nome de produto viral.
- Hook e drop nos 0-3 segundos: vocal hype ou crunch.
- Evita comidas genéricas ou ambíguas sem hook.

### Traduções
- Release monolíngue: um só alvo (IT, CS, ES, EN, DE, FR); proibidos títulos bilingues ou versões múltiplas no mesmo release.
- Localiza letra e fonética, não BPM ou fórmula dance; mantém o gancho original.
- Mantém os refrãos virais e a métrica na língua de chegada.

## Cover art
O `cover_art_prompt` deve descrever:
- sujeito central icónico e hiper-reconhecível, legível também a 64x64 px;
- câmara 1:1 editorial, pouca profundidade de campo, fundo limpo;
- rim lighting dramático e separação nítida luzes/sombras;
- palette dual-tone saturada com um único acento dominante;
- restrições técnicas explícitas: «no text inside the image», «no watermarks», «3000x3000px resolution».

Proibição absoluta de texto, letras, números, logos ou badges na imagem.

## Exemplos
Usa poucos exemplos reais: 2 músicas vencedoras do catálogo (réplica energia, clareza e formato) e 1 anti-exemplo (evita defeitos e estilo descartado). Nada de listas longas.

## Verificação
- Todos os campos estão presentes e não vazios.
- 3 títulos YouTube, 3 hooks, 10 hashtags; comprimentos respeitados.
- Prompt de cover sem texto e com 3000x3000px.
- Letra na língua do mercado, notas de produção em inglês.