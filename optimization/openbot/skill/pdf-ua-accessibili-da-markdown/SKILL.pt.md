---
name: PDF/UA acessíveis a partir de Markdown
description: "Produz PDF/UA-1 tagados e acessíveis a partir de ficheiros Markdown: legendas reais, headings coerentes, tabelas com Scope, spans lang inline, bookmarks e metadados. Usa-a quando deves gerar PDF acessíveis multilingues e validá-los com veraPDF, qpdf e pdfinfo."
---

# Procedimento

1. **Lê apenas as fontes indicadas** (Markdown das línguas pedidas e ficheiros de requisitos a11y). Abre a secção com as notas PDF/UA e ignora as outras pastas.
2. **Remove o frontmatter YAML** antes de qualquer conversão, senão é impresso no topo do PDF.
3. **Converte o Markdown em HTML** preservando os spans `lang` inline para as partes noutra língua. Se o conversor não os suporta, para e assinala em vez de perder a marcação.
4. **Constrói as legendas antes da conversão** do Markdown: depois da conversão `<strong>` já é `<span class="strong">` e a regex deixa de disparar. Envolta a legenda num `<caption>` verdadeiro com `break-inside: avoid`, assim a tabela leva-a atrás também em corte de página.
5. **Não normalizes os headings a posteriori**: um H4 que segue um H2 continua H4, senão a hierarquia dos bookmarks mente.
6. **Marca as células de cabeçalho** com `/Scope Col` ou `/Scope Row` conforme a orientação da tabela: sem Scope o leitor de ecrã não anuncia o cabeçalho.
7. **Gere o subtítulo** ligando-o ao H1 como `Span`: em PDF/UA-1 não existe um tag de subtítulo standard, e um P separado parte o título.
8. **Gera o PDF** (reportlab ou fpdf) em A4, com `lang` correto (ex. it-IT, en-US), metadados de título, autor e língua, tags H1-H4, listas, tabelas, parágrafos e outline construído da hierarquia dos títulos com textos legíveis.
9. **Mantém os prompts como texto copiável**: sem quebra de linha rígida, senão o texto copiado altera-se.
10. **Valida** com `veraPDF ua1`, `qpdf --check` e `pdfinfo` (tem de sair Tagged: yes); abre o PDF e verifica que a legenda e a tabela estejam na mesma página.

# Regras

- Usa só ferramentas gratuitas/open source; se faltar uma biblioteca ou um tool, indica qual é preciso e para quê, sem contornar o problema.
- veraPDF pode acabar num diretório temporário e não ser permanente: verifica no início que esteja disponível.
- Não publiques, não gastes, não contactes terceiros.

# Resultado esperado

Entrega os PDF nos caminhos pedidos mais o script/fonte regenerável, e um relatório breve: o que está tagado e verificado, o que não foi possível verificar (ex. teste com leitor de ecrã real se o servidor não o permite), que tools faltavam.