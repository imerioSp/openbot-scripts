---
name: Preparação de metadados KDP
description: "Prepara os metadados KDP de um livro low-content: descrição em HTML com apenas as tags permitidas, exatamente 3 categorias do seletor KDP, adult only e idade mínima para cada versão, com verificação final obrigatória contra o guia de publicação KDP. Usa-a quando tiveres de preencher ou atualizar a ficha de metadados de um livro destinado à Amazon KDP."
---

# Skill: Preparação de metadados KDP

# Preparação de metadados KDP

## Procedimento

1. Reúne a partir do brief: título, subtítulo, nicho, língua, marketplace, trim size, número de páginas, versões previstas (impresso e Kindle) e público. Não inventes dados em falta: pede-os.

2. Verifica que as tabelas `kdp_*` necessárias (`kdp_metadata`, `kdp_pipeline_log`) existam; se faltar uma, sinaliza-a e para em vez de criar estruturas alternativas.

3. Prepara os campos: título, subtítulo, descrição, 7 palavras-chave, 3 categorias, preço, royalty estimada.

4. Escreve a descrição em HTML usando apenas as tags permitidas pela KDP: `p`, `ul`, `li`, `b`, `i`. Confere que cada tag aberta esteja fechada, porque o campo Description aceita HTML mas tags não permitidas ou desequilibradas são rejeitadas ou mostradas como texto. Acrescenta a cada versão uma linha de fecho em HTML com formato, dimensões e páginas (ex. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Escolhe exatamente 3 categorias entre as realmente presentes no seletor KDP, verificando-as no seletor do marketplace de referência; a KDP permite no máximo 3 e percursos inexistentes não são aceites. Se uma categoria esperada não aparecer, toma a mais próxima disponível e anota a substituição no relatório.

6. Para cada versão (impresso e Kindle) indica sempre e de forma explícita `Adult only: Sim/Não` e `Idade mínima de leitura: N+`; é um campo obrigatório da ficha e deve ser preenchido em separado para ambas as versões.

7. Respeita as regras KDP sobre os textos: nada de "free", "best", nomes de marcas ou autores alheios, tudo em maiúsculas, promessas médicas ou legais, dados pessoais. Substitui por uma formulação neutra e descritiva.

8. Define 7 palavras-chave úteis e distintas, sem repetir o título nem usar marcas; usa variantes de pesquisa reais do nicho.

9. Calcula a royalty com a fórmula KDP do marketplace escolhido (para o impresso: preço menos custo de impressão, para o ebook: taxa de 70% ou 35% conforme a faixa de preço) e reporta tanto o preço como a royalty estimada.

10. Guarda os metadados como rascunho em `kdp_metadata`, atualiza o ficheiro de trabalho `metadati-kdp.md` e o log da pipeline. Não publiques nem carregues nada na KDP: espera a aprovação humana.

11. Quando as palavras-chave ou as categorias o exigirem, faz com que a SEO Growth valide a escolha antes de fechar o rascunho.

12. Verificação final obrigatória (gate antes da entrega): não declares os metadados completos até teres comparado cada campo com o guia de publicação KDP e as suas diretrizes ligadas. Abre o guia «Começa a publicar com KDP» (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) e as suas páginas ligadas aqui listadas, depois preenche a checklist do ponto «Como verificar». Se um campo ou uma escolha não estiver coberto ou não for verificável (ex. categoria ausente no seletor, dado em falta), declara-o no relatório com o impacto, em vez de inventar um valor.

## Fontes KDP a usar no gate final

Página-mãe: guia «Começa a publicar com KDP» (GHKDSCW2KQ3K4UU4). Cobre tipos de conteúdo permitidos, conteúdos já publicados noutro lado e requisitos/diretrizes de publicação. Páginas ligadas a conferir para os metadados:

- Diretrizes para os conteúdos (G200672390): conteúdos não permitidos, palavras e afirmações proibidas.
- Diretrizes sobre metadados dos livros (G201097560): regras sobre título, subtítulo, autor, descrição e palavras-chave (nada de promessas, marcas, repetições, texto enganador).
- Descrição do livro (G201189630) e a sua formatação (GC4VASCGNQP6LQ7L): conteúdo e HTML permitido no campo Description.
- Melhorar a visibilidade com as palavras-chave (G201298500): uso correto das 7 palavras-chave.
- Destinatários principais e idade de leitura (G201506310): adult only e idade mínima de leitura.
- Categorias KDP (G200652170): limite de 3 categorias do seletor.
- Línguas suportadas dos livros (G200673300) e Língua e direção de leitura da página (GQSHRFWZ5CEY7XAC): língua do livro e metadados de língua.
- Preços e royalties (G202181110); eBook Royalties (G200644210) e Royalty para livros impressos (G201834330): preço e royalty estimada.
- Formatos suportados para os eBooks (G200634390): formato de ficheiro da versão Kindle.
- Acessibilidade para os eBooks (GBPE3QVZ2J3HLQ4B) e Diretrizes para os conteúdos A+ (G4WB7VPPEAREHAAD) apenas se o livro prevê imagens, audiolivro ou Conteúdo A+.

Nota: os percursos exatos das categorias e os limites (ex. comprimento dos campos) podem mudar com o tempo; verifica-os no seletor e nas páginas de ajuda no momento da entrega e anota a data das verificações.

## Como quer o resultado

- Descrição pronta a colar no campo Description, em HTML com apenas as tags permitidas e equilibradas.
- Exatamente 3 categorias por versão, escolhidas do seletor KDP.
- Para cada versão: adult only e idade mínima de leitura sempre presentes.
- Prova da verificação final: uma linha por cada fonte KDP verificada, com resultado (respeitado / corrigido / não verificável).
- Relatório breve com resultado, ficheiros atualizados, eventuais substituições de categorias e bloqueios.

## Como verificar

1. Verifica o equilíbrio das tags com um parser HTML ou uma contagem de aberturas/fechos; não confies no aspeto visual.
2. Greppeia a descrição por tags fora da lista (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) e remove-as.
3. Confere que cada versão tenha 3 categorias, adult only e idade mínima.
4. Procura no texto as palavras proibidas (`free`, `best`, `gratis`, tudo em maiúsculas) e corrige.
5. Gate final guiado pelo guia KDP, campo a campo:
   - Título e subtítulo: coerentes com o conteúdo, sem claims nem palavras proibidas, sem repetições supérfluas (diretrizes de metadados).
   - Descrição: HTML permitido, sem afirmações enganadoras ou promessas, adequada à idade declarada.
   - 7 palavras-chave: distintas, sem marcas, sem repetir o título, sem termos genéricos vazios.
   - 3 categorias: presentes no seletor do marketplace e adequadas ao público declarado.
   - Adult only e idade mínima: presentes e coerentes com o conteúdo para ambas as versões.
   - Língua: correta e coerente entre o livro e os metadados.
   - Preço e royalty: coerentes com as regras do marketplace escolhido.
   - Tipo de conteúdo: permitido pela KDP (nada de revistas, periódicos, calendários ou encadernação de espiral).
6. Anota no relatório cada ponto não verificável e porquê, indicando o que é necessário para o verificar.
7. Confirma que o rascunho esteja guardado em `kdp_metadata` e no ficheiro de trabalho, sem qualquer publicação.