---
name: Publicação de produtos no Gumroad
description: "Publica e atualiza produtos digitais no Gumroad: criação do produto via API, capa, moeda EUR, códigos de desconto, páginas multilíngues, otimização SEO e retomada após o limite diário. Use-a quando um produto digital for colocado online no Gumroad ou quando uma ficha existente precisar ser melhorada."
---

## Procedimento

1. **Prepara os materiais**: arquivo do produto, capa 16:9 (mínimo 1280x720, melhor 1920x1080, PNG/JPEG abaixo de 50 MB) e miniatura quadrada 600x600 separada. Texto grande, no máximo 3 elementos, legível em miniatura. Nos arquivos Excel dos produtos usa a vírgula como separador de argumentos nas fórmulas (ex. `=SOMMA(A1:A10)`), não o ponto e vírgula: é a sintaxe padrão do Excel e algumas versões da folha não calculam as fórmulas com ponto e vírgula.
2. **Gera a capa** com `tools.generate_image` e o modelo `gemini-nano-banana-3` (0 créditos OpenBot). Evita gateways por consumo porque cobram créditos por cada imagem. Verifica por OCR que o texto esteja correto antes de enviá-la: um título errado na capa aparece de imediato na vitrine.
3. **Cria o produto via API** do Gumroad: nome, preço, descrição, arquivos. Define a moeda do produto como **EUR**, caso contrário o JSON-LD declara USD e os buscadores mostram um preço diferente do real.
4. **Envia arquivos e capa via API** e verifica que estejam vinculados. A miniatura quadrada só se define pelo dashboard: assinala-a como passo manual, porque a API não a expõe.
5. **Cria os códigos de desconto via API** (percentual, janela de validade, limite de uso) e declara as condições no texto. Uma aprovação do usuário vale só para aquela ação: pede de novo antes de gastar, inscrever ou publicar.
6. **Publica** e recupera o link `/l/<permalink>`. Verifica a página em somente leitura: título, meta description, `og:image:alt`, `Offer` no JSON-LD, canonical.
7. **Multilíngue**: publica uma página por idioma só se o título, a descrição e os arquivos estiverem traduzidos; caso contrário evita fichas quase idênticas, que resultam duplicadas e não se posicionam.
8. **Otimiza a ficha**: keyword principal no início do título (cerca de 60 caracteres visíveis no Google), primeiros 160 caracteres como meta description, seções com keyword, FAQ, tags específicos, nome de arquivo de imagem descritivo. Mantém a seção «O que não é» no final, porque é confiança e não SEO.
9. **Comunicação com clientes (apenas rascunho)**: se necessário, prepara na Brevo via Composio rascunhos de emails, contactos ou newsletters de produto (recibos, avisos, novidades). Não envies emails, campanhas nem SMS sem OK explícito do utilizador.

## Limite diário e retomada

O Gumroad limita os produtos novos por conta num dia. Antes de um lote:
1. Conta os produtos já publicados hoje e quantos restam.
2. Publica apenas até o limite. Não forces com contas diferentes ou duplicados.
3. Escreve a fila em `gumroad-coda.md` no workspace: nome, arquivo, preço, idioma, estado, motivo.
4. Na retomada lê a fila, verifica no Gumroad que produtos já existem (por nome e permalink) e continua apenas com os que faltam. Não recries um produto já publicado.
5. Reporta: publicados, restantes na fila, próximo horário útil.

## Como o utilizador quer o resultado

- Link direto do produto, preço em EUR, anexos, promo ativa com condições.
- Nenhuma despesa não aprovada; reporta por euro: gasto, recebido, saldo e próximo passo.
- Nada de promessas de rendimento: apenas números verificados.

## Verificação

- Abre a página: preço e moeda corretos, capa visível, arquivos descarregáveis, código de desconto aplicável.
- Abre os arquivos Excel anexados e verifica se as fórmulas calculam: separador de argumentos com a vírgula.
- Verifica se o `Offer` do JSON-LD está em EUR e se canonical e `og:url` apontam para o permalink correto.
- Verifica o corte da capa em miniatura.
- Verifica se cada produto da fila tem um estado e se nenhum produto foi criado duas vezes.