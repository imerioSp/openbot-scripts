---
name: Descoberta de brindes Perkolo
description: "Executa a descoberta diária de brindes, promoções e cashback 100% utilizáveis a partir da Itália para a Perkolo: fontes oficiais, verificação dos links, deduplicação e gravação dos únicos candidatos verificados na tabela perkolo_candidates. Usa-o para a rotina diária de pesquisa de brindes ou quando chegar um pedido para encontrar novos."
---

# Descoberta de brindes Perkolo

## Resultado esperado
Apenas candidatos verificados gravados em `perkolo_candidates` (DB partilhada da OpenBot), um relatório enxuto em italiano de máximo 15 linhas, nenhuma publicação.

## Procedimento
1. Lê o contrato do registo: `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails com `cashback_details` aninhado).
2. Conta os pedidos: orçamento típico de 15 pesquisas web e 60 pedidos HTTP, máximo 15 candidatos e 6 gravados por run. Um pedido por domínio de cada vez, pausa 2-5 s, respeita o robots.txt.
3. Pesquisa nas últimas 24 h: promos, brindes, ofertas grátis e cashback 100% («Provami Gratis») a custo 0 € ou apenas com gastos de envio, em todos os setores (beauty-saúde, food-beverage, casa-animais, foto-impressão-gadgets, tech-software-licenças, gaming, livros-ebook-streaming).
4. Parte das fontes oficiais da marca ou do distribuidor. Fontes de software que costumam funcionar: Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Abre cada link com um pedido real (`curl -L` ou `trafilatura -u <url>`), não confies no snippet: segue os redirecionamentos e anota o status e o URL final.
6. Status: 200 → confirma o conteúdo; 404/410 → descarta; 429, captcha, 403, bloqueio ou timeout → não contornes, marca `source_unverified` com confidence low ou descarta e sinaliza.
7. URL final pertinente: tem de ser a página da promo, não a homepage, o login, a área de conta ou uma categoria. Um 200 com «não encontrado», «expired» ou conteúdo não pertinente é um soft-404: descarta.
8. Verifica mesmo a oferta: produto, preço ou gratuidade, condições, envio, validade, utilizabilidade a partir da Itália. Campo não verificável → `null` + confidence low; nunca inventes dados, preços ou links.
9. Deduplica antes de gravar: `source_id`, URL canónico (sem parâmetros de tracking e fragmento) e marca+título+tipo, tanto dentro do run como contra a DB. Um segundo run no mesmo dia deve produzir zero duplicados.
10. Grava na tabela Perkolo de candidatos se existir, senão em `perkolo_candidates`, com os campos do registo mais `candidate_id`, `source_id`, `run_id`, `saved_at`. Não modifiques outras tabelas. Não configures os campos do batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. Não escrevas `data/offers.json`, não publiques, não modifiques o site. Se o catálogo ativo mudou, pede o deploy ao DevOpsBot e fecha.
12. Grava um ficheiro de apoio `candidates-YYYY-MM-DD.json` no workspace e o relatório no chat.

## Exclusões
- Concursos e sorteios, cashback abaixo dos 100%, descontos e cupões, ofertas expiradas ou não utilizáveis a partir da Itália, duplicados.
- Nenhuma compra, inscrição, pagamento ou envio de formulários; nenhum dado pessoal.
- Se o provider, a pesquisa, o browser ou a DB faltarem ou estiverem em erro, não graves resultados parciais: sinaliza e para.

## Bloqueios conhecidos (a reverificar, podem mudar)
- `omaggiomania.com` e `gratisemeglio.it`: muitas vezes inacessíveis (timeout).
- `scontify`: 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg`: 403.
- Alguns agregadores linkam a homepage em vez da promo: nesse caso descarta ou marca `source_unverified`.

## Relatório (máximo 15 linhas)
Data, provider usado, pedidos HTTP e pesquisas web face ao orçamento, encontrados/válidos/duplicados/descartados/erros, físicos/digitais/cashback 100%, tabela e `run_id`, ofertas gravadas numa linha cada, descartes importantes com URL e motivo, bloqueios. Se não encontrares nada: uma linha com 0 ofertas e o motivo.

## Verificação
- Cada registo gravado tem URL final 200, a página da promo e a oferta presente.
- Nenhum campo preenchido sem ter sido lido.
- Um segundo run no mesmo dia não cria duplicados.
- O relatório indica o orçamento real e cada bloqueio encontrado.
