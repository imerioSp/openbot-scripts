---
name: Livros low-content na Amazon KDP
description: "Cria e valida livros low-content (planner, diários, cadernos) para
  publicar na Amazon KDP como pipeline: pesquisa de nichos com dados US/IT e
  ferramentas gratuitas, rascunho, revisão de PDF/capa segundo as diretrizes KDP,
  metadados validados por SEO e gate humano antes de cada upload. Usa-a quando o
  utilizador peça um produto KDP de baixo conteúdo ou um plano para o vender com
  pouco capital."
---

# Procedimento

## 1. Define mandato e pipeline
- Lê o registo do projeto: orçamento, saldo, despesas aprovadas, receitas e deadline.
- Orquestra o trabalho como pipeline: pesquisa de nichos, seleção e rascunho, revisão de PDF e capa, metadados SEO, aprovação humana, upload como rascunho. Não saltes uma fase: cada uma produz um artefacto e um resultado registado.
- Regista nichos, snapshots, livros, review, metadados e log nas tabelas `kdp_*` à medida que a pipeline avança; não elimines linhas existentes.
- Não gastes, não te inscrevas, não carregues nem publiques nada sem aprovação explícita do utilizador para essa ação única: uma aprovação vale apenas para essa ação.
- Se o registo não existir, cria-o com o orçamento e a deadline acordados.

## 2. Pesquisa de nichos com dados US/IT e ferramentas gratuitas
- Parte de candidatos específicos, não de um caderno genérico: procura um público que se reconheça numa frase, uma ocasião de oferta e uma compra repetível.
- Reúne dados por país, pelo menos US e IT: volume de pesquisa, número de concorrentes na Amazon e interesse da nicho. Usa primeiro ferramentas gratuitas e conectores já disponíveis; não atives serviços pagos sem aprovação.
- Usa o autocomplete da Amazon e do Google para a query principal; conta os resultados na Amazon; abre os 10 primeiros produtos e anota preço, resenhas, BSR, número de páginas e posicionamento.
- Trata o BSR apenas como estimativa: converte-o com uma calculadora pública e declara que é uma estimativa, não um dado oficial da Amazon.
- Classifica as nichos e guarda os resultados em `kdp_*`.
- Decisão: se o autocomplete não confirmar a procura na língua escolhida, muda língua, mercado ou nicho. Não escolhas uma nicho só porque a concorrência é baixa.
- Se a Amazon bloquear o fetch, não inventes os números: faz a verificação manual ou declara o dado como não verificado.

## 3. Escolhe mercado e posicionamento
- Parte do marketplace onde existem autocomplete e resultados reais na língua do público: Amazon.com para o inglês, Amazon.it para o italiano. Não assumas que o mercado com menos concorrência seja o certo.
- Escreve o título e o subtítulo com a palavra-chave principal nas primeiras palavras, abaixo de 200 caracteres, sem marcas, sem `free` ou `best` e sem tudo em maiúsculas.
- Prepara 7 espaços de palavras-chave de máximo 50 caracteres, sem repetir palavras já presentes no título; inclui variantes sem acento e intenção de oferta.

## 4. Produz o manuscrito
- Define uma estrutura repetível: introdução, secções principais, páginas especiais, notas e disclaimer se houver conselhos médicos ou financeiros.
- Para um diário ou planner apunta a cerca de 100 páginas úteis; verifica ainda o mínimo KDP para o formato escolhido.
- Gera o texto com um script ou um fluxo reprodutível, não à mão página por página.
- Verifica com um script: número de páginas, marcadores de secção, ausência de palavras proibidas ou claims absolutos, presença do disclaimer.
- Não passes à revisão sem um rascunho completo e o seu resultado registado em `kdp_*`.

## 5. Revisão e paginação do PDF interior
- Usa o trim acordado, em regra 6x9 in.
- Aplica as margens KDP para o número de páginas: no projeto 0,7 in em horizontal e 0,6 in em vertical; acrescenta margem de segurança.
- Incorpora as fontes e confirma que cada página tenha a dimensão exata, para 6x9: 432x648 pt.
- Verifica a página de copyright, o disclaimer e a coerência entre texto, imagens e metadados do documento.
- Verifica o PDF com `pdfinfo` e `pdffonts` e depois com o Previewer KDP antes do upload.
- Regista a review em `kdp_*` e corrige antes de passar à capa.

## 6. Prepara a capa wrap
- Calcula a lombada: páginas × espessura do papel. Para papel branco usa o valor KDP corrente e arredonda por excesso. Recalcula a lombada sempre que o número de páginas muda.
- Acrescenta bleed e zona de segurança; usa 300 dpi e um perfil de cor adequado à KDP.
- Confere que a lombada, a largura e a altura correspondam ao interior e ao formato escolhido.
- Verifica área de barcode livre, safe zone, contraste, hierarquia e legibilidade em thumbnail; faz uma review visual antes de a considerar definitiva.
- Gera a arte a custo zero quando possível e põe o blurb na quarta capa.
- Regista a review da capa em `kdp_*`.

## 7. Prepara e valida a ficha SEO
- Fixa 9,99 € ou 9,99 $: abaixo de 9,98 a royalty desce para 50%.
- Calcula a royalty com: preço × 60% − custo de impressão, para a distribuição Amazon. Verifica sempre o custo de impressão na calculadora KDP.
- Exemplo de controlo: 120 páginas p/b em Itália a 9,99 € rendem cerca de 3,80 € líquidos; a 6,99 € descem para cerca de 1,31 €.
- Prepara descrição, categorias, 7 palavras-chave e nome de autor. Não prometas rendimentos.
- Faz validar palavras-chave, categorias e abertura da descrição por uma revisão SEO; guarda a versão validada em `kdp_*`.

## 8. Pede aprovação, carrega como rascunho e publica
- Faz aprovar com uma card explícita: nome de autor, capa, ficha, preço e upload. Indica valor, risco e motivo.
- Carrega apenas como rascunho após a aprovação e regista-o em `kdp_*`.
- Publica apenas com um sim explícito e separado: não presses Publish sem confirmação.
- Não toques contas nem cartões e não uses dinheiro não aprovado.
- Se faltar um dado necessário, como autor, contacto, marketplace ou preço, para e pede-o: não o inventes.

## Como quer o resultado
- Responde breve, em italiano, concreto, em euros: gasto, receita, saldo, próximo passo.
- Se não há nada de novo, escreve apenas `Nessuna novità, saldo X €` e, se houver, o produto ou a ideia proposta.
- Entrega ficheiros locais prontos e com nomes claros: interior PDF, capa, script de build e ficha KDP.
- Atualiza o registo com os números verificados e as ideias descartadas com o motivo.
- Nada de entusiasmo falso nem promessas de rendimento.

## Como verificar
- Procura confirmada por autocomplete e contagem de resultados; dados em falta declarados como tal.
- Dados das nichos US/IT e respetivas review guardados nas tabelas `kdp_*`.
- Título e subtítulo abaixo de 200 caracteres; 7 palavras-chave dentro de 50 caracteres, sem repetir palavras do título.
- PDF interior com páginas exatas, dimensões corretas, fontes incorporadas, margens KDP, copyright e disclaimer.
- Capa com lombada calculada e dimensões coerentes com o interior.
- Metadados validados por SEO e guardados em `kdp_*`.
- Preço 9,99 e royalty recalculada, não estimada de memória.
- Aprovação do utilizador registada antes de cada upload ou publicação; nenhum upload sem gate humano.