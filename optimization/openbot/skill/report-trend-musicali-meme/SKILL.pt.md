---
name: report-trend-musicali-meme
description: Pesquisa e relatório de trends musicais e memes para ItPhonk, spim ai project e traduções. Usa-a quando tiveres de propor ideias frescas e verificáveis para transformar em músicas.
---

# Relatório de trends musicais e memes

## Objetivo
Entregar poucas ideias frescas, verificáveis e imediatamente utilizáveis, uma por canal, respeitando a memória histórica.

## Janela e fontes
- Janela de 1-3 semanas (por defeito os últimos 7 dias), apenas trends EM CRESCIMENTO (Rising/Breakout).
- Cruza o Google Trends com YouTube, TikTok, Spotify e Apple Music; prioridade para os países mais remuneradores.
- Cada entrada tem um link ou uma fonte. Nunca números, classificações ou datas inventadas: se estiveres incerto, assinala.

## Estrutura: 3 ideias, uma por canal
Para cada brief produz exatamente 3 ideias (1 ItPhonk, 1 spim ai project, 1 Traduções Multilingua) com estes campos:
- `channel`, `priority`, `title`, `summary`, `prompt`, `genre`, `market`.
- `summary`: 2-3 linhas sobre porque funciona e como usar.
- `prompt`: pista concreta para a música (hook, mood, BPM apenas se justificado).
- `market`: idioma ou país alvo.

### ItPhonk (Phonk/Funk)
- Prioridade: programas TV italianos, frases cult, clips e memes italianos em crescimento, transformáveis em Brazilian Funk / Italian Phonk com hook vocal nos primeiros 3 segundos.
- Segundo filão: slang e memes Gen-Z globais adequados a Funk/Phonk.
- Terceiro filão: Drift/Brazilian Phonk instrumental 140-150 BPM para gaming, carros, anime e cinema.
- Evita os formatos já rejeitados (exemplo: Enrico Papi).

### spim ai project (meme, generalista)
- Memes absurdos, food/nonsense/brainrot e catchphrases virais → Dance/EDM/Hard Techno/Glitchcore/Eurodance.
- Título idêntico à query pesquisada; snack exact-name.
- Evita comidas genéricas ou ambíguas sem hook.

### Traduções multilingues
- Músicas virais em crescimento para adaptar em IT, CS, ES, EN, DE, FR; prioridade IT e CS.
- Um só idioma por release: nada de títulos bilingues nem versões múltiplas sob o mesmo título.

## Memória histórica
Antes de propor considera:
- títulos e temas já usados: não os repitas;
- ideias aprovadas: segue estilo e vibe;
- ideias descartadas: evita esse estilo.
Se a memória não estiver disponível, declara-o.

## Mix 80/20
2 ideias sobre padrões vencedores + 1 exploratória; descarta os formatos mistos.

## Saída
1. Tabela compacta: `canal | ideia | fonte/link | quando | porquê | como usar | risco`.
2. Bloco JSON com as 3 ideias e as chaves exatas `channel, priority, title, summary, prompt, genre, market`.
3. Máximo 5 entradas no total; as traduções ordenadas por procura real.

## Verificação
- Cada entrada tem fonte e data.
- Nenhum número inventado.
- Uma só ideia por canal no JSON, salvo pedido diferente.
