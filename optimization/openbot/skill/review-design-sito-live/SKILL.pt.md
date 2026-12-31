---
name: review-design-sito-live
description: "Revisão periódica de design e UX visual de um site live, com deduplicação no Linear e issues detalhadas (onde, critério, evidência, impacto, fix, verificação). Usa-a para as revisões recorrentes do il progetto ou de outro site quando o pedido é «review design» sem alterações nem deploy."
example-prompt: "Revisão periódica de design do il progetto: procura no Linear se o problema já existe, senão abre uma issue detalhada."
---

# Revisão de design de um site live

Objetivo: encontrar problemas reais de design/UX visual num site publicado e rastreá-los sem duplicados, sem tocar no site.

## Restrições
- Apenas leitura no site: nenhuma alteração, nenhum deploy, nenhuma despesa, nenhuma recolha de dados.
- Não abras issues duplicadas: pesquisa sempre primeiro no Linear.
- Não feches issues existentes; não atribuas estados nem atribuidos salvo pedido.
- Se for necessária uma decisão do proprietário (o utilizador), escreve-a e para.

## Passos
1. Abre o site live e verifica as páginas principais: home, hub/listas, calendário, página de detalhe, form e páginas de serviço (sinalações, avisos). Se útil, abre também a preview (ex. `*.pages.dev`) para saber se o problema é só do live.
2. Para cada página observa, por ordem:
   - datas e horas: formato coerente, não ambíguo, passado não apresentado como «próximo»;
   - hierarquia e ações: CTA clara, nenhum botão ativo ao lado de um dado «não disponível»;
   - estados: vazio, erro, desativado, focus, hover, dark mode;
   - hierarquia visual e cores: contraste, tipos que usam cores semânticas erradas;
   - links e breadcrumb: destino coerente com o rótulo.
3. Distingue um problema de design de um problema de dados/deploy: se o site mostra dados antigos, verifica se depende da publicação e remete para a issue existente em vez de abrir uma nova de design.
4. Pesquisa no Linear (projeto do site, ex. il progetto) palavras-chave do problema, também com sinónimos; verifica títulos e descrições das issues abertas e recentemente fechadas.
5. Para cada problema novo abre uma issue com: onde (página e ponto), critério, evidência (texto/medida observada), impacto, fix sugerido (tokens, valores, layout, estados), verificação (como verificar a olho). Um problema por issue.
6. Fecha com um resumo breve: issues abertas com título e um número, outras observações já conhecidas, o que não pudeste verificar e porquê.

## Verificação
- Cada issue nova tem evidência concreta e não repete uma existente.
- O site não foi alterado.
- O resumo lista também o que não foi verificado (ex. render a 390/1280 px ou dark mode se faltarem ferramentas de captura).
