---
name: Audit miniatura do YouTube
description: Avalia uma miniatura do YouTube 16:9 (legibilidade, contraste, sujeito, texto) e, se necessário, propõe um concept melhor com texto overlay e badge. Usa-a quando deves decidir se refazes a capa de um vídeo.
---

# Audit miniatura do YouTube

## Quando usar
Quando tens uma miniatura existente 16:9 e precisas de perceber se já é forte ou se deve ser refeita para aumentar o CTR.

## Inputs necessários
- Imagem da miniatura (vê-a mesmo).
- Título, canal e visualizações do vídeo.

Se a imagem faltar ou não for legível, diz e pede-a: não julgues pelo título.

## Procedimento
1. Vê a miniatura a tamanho de telemóvel (~168x94 px): o sujeito é reconhecível? o texto lê-se?
2. Avalia: contraste sujeito/fundo, focagem, espaço vazio, texto cortado ou genérico, presença de logótipos ou rostos reais, coerência com o título.
3. `already_optimized = true` (ou seja `suggest_new_thumbnail = false`) APENAS se for visualmente forte, legível e bem tratada. Se parecer um rascunho, apagada, confusa ou melhorável para o CTR, responde `false`.
4. Se `false`, desenha o concept:
   - sujeito central icónico, legível em pequeno;
   - texto overlay máx 2-3 palavras em maiúsculas, de alto impacto;
   - um badge curto (ex. "NEW", o BPM, a língua) só se acrescentar informação;
   - prompt de imagem em inglês, detalhado, com "no text inside the image" (o texto é overlay separado), "no watermarks", formato 16:9.
5. Composição (princípios aprendidos com resultados reais):
   - sujeito focal no terço direito com rim light nítido; safe zone livre em baixo à direita para timestamps/overlays nativos;
   - terço esquerdo limpo e de alto contraste, porque receberá o texto promocional;
   - overlay sintético (2-4 keywords) com fontes sólidas, legível a tamanho de telemóvel;
   - color grading coerente com o género: neon/escuro para Phonk, tons saturados e vivos para dance/pop;
   - elementos gráficos pertinentes à lore/franchise e ao mood musical, nunca decorações genéricas.
6. Não inventes dados: título, canal e views são os fornecidos.

## Proibições
- Rostos de pessoas reais e logótipos/marcas conhecidas.
- Texto dentro da imagem gerada: o texto é overlay.
- Julícios baseados só no título ou nas views.
- Prompts vagos ("cool cover"): descreve sujeito, enquadramento, luz, cor.

## Saída (JSON)
{
  "rationale": "10-200 char, em italiano: o que não funciona ou porque está bem",
  "suggest_new_thumbnail": true,
  "thumbnail_prompt": "prompt de imagem em inglês, se true",
  "thumbnail_title_text": "texto overlay, máx 3 palavras",
  "thumbnail_hook": "concepto visual em poucas palavras",
  "thumbnail_badge": "badge curto ou string vazia"
}

## Verificação
- [ ] O juízo deriva da imagem, não do título.
- [ ] `true` apenas se a miniatura já for forte e legível.
- [ ] Nenhum rosto real, logótipo ou texto dentro do prompt de imagem.
- [ ] O prompt especifica 16:9, sujeito, luz e paleta.