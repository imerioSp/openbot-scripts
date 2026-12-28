---
name: entrega-design-e-mockup
description: Procedimento para produzir fichas de design e mockups HTML/CSS estáticos para web apps (tokens, layout, componentes e estados, checklist visual e verificação a olho). Use-a quando um mockup ou uma ficha de design para uma web app deva ser entregue.
---

# Entrega de design e mockup

Objetivo: entregar fichas de design e mockups estáticos (HTML/CSS) com tokens, layout, componentes e estados, mais uma checklist visual. Nenhum código de produção, nenhum deploy, nenhum texto final.

## Restrições
- Apenas material estático e revisável: nenhuma lógica de aplicação.
- Microcopy final, textos legais e auditoria de acessibilidade completa pertencem a outros papéis: use placeholders sinalizados e nomeie quem cuida deles.
- Não publique, não faça deploy, não gaste, não colete dados.

## Passos
1. Esclareça apenas o que é necessário: objetivo, público, conteúdos disponíveis e marca. Se faltar, proponha um default sensato e sinalize.
2. Preencha a ficha de tokens: cores primárias/semânticas e contraste, tipografia e escalas, espaçamento base (4px), raios, sombras, focus ring, estados (vazio, erro, focus, hover, disabled, carregamento). Herde os tokens existentes do projeto em vez de inventá-los.
3. Defina layout e hierarquia: breakpoints (ex. 320, 768, 1280 px), componentes reutilizáveis, estados para cada componente.
4. Produza o mockup como HTML estático numa pasta por projeto sob /data/OpenBot/Shared. Inclua os estados principais, não só o caso feliz.
5. Escreva uma checklist visual: o que observar, onde, critério, como verificar a olho (desktop, mobile, zoom 200%, dark mode se previsto).
6. Feche com: objetivo da proposta, tokens/valores usados, como verificar a olho, o que não foi verificado (ex. dispositivos reais, estilos computados) e quem deve fazer o próximo passo.

## Verificação
- O mockup abre sem erros e todos os estados previstos estão presentes.
- A checklist está em português e indica como conferir a olho.
- Nenhum arquivo de produção, nenhum deploy, nenhum gasto.
