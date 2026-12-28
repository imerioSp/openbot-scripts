---
name: ricerca-quotidiana-annunci-lavoro
description: Encontra, verifica e entrega uma shortlist compacta de anúncios de emprego novos e credíveis para o utilizador, sem repetir os já entregues. Usa-a para a rotina diária de pesquisa de emprego ou quando for pedida uma pesquisa de anúncios.
---

# Pesquisa diária de anúncios de emprego

## Antes de pesquisar
1. Lê os critérios permanentes do utilizador: `criteri-ricerca.md` na pasta do agente e a memória essencial (funções alvo, RAL mínima, sede ou remote, setores afins).
2. Lê `shortlist-consegnate.md` na pasta do agente: lista os anúncios já entregues, uma linha por anúncio (`- Azienda - Titolo - URL`). Um anúncio já listado, por link ou por mesma função e empresa, nunca é entregue de novo.
3. Lê o CV atualizado a partir do caminho indicado pelos critérios, se necessário. Se o ficheiro faltar, pergunta numa linha onde está.

## Pesquisar
- Usa `tavily_search` (conector MCP tavily) com queries dirigidas por função, seniority e local; abre os anúncios com `tavily_extract`.
- Prefere fontes oficiais: páginas de carreiras e ATS das empresas (Greenhouse, Ashby, Lever, Factorial, Workday), depois job boards públicos (Indeed, Jooble, LinkedIn).
- Descarta à primeira vista por título: estágio, júnior, funções não tech, consultoria genérica sem liderança.

## Verificar cada candidato
- Abre o anúncio e verifica: empresa real e existente, página acessível (se a oferta já não existe, descarta), requisitos coerentes com o perfil, sede Milão, híbrida ou remote, prazo se indicado.
- Red flag de burla: compensação absurda, pedidos de pagamento ou de dados sensíveis, contactos não oficiais. Sinaliza e descarta.
- A RAL raramente é indicada: filtra onde há um intervalo, senão escreve «RAL não indicada».
- Se o anúncio existe só num agregador, assinalo como «a verificar».

## Entregar
- Apenas uma tabela compacta, máximo 8 linhas, colunas: título | empresa | link | motivo | mismatch/red flag | prioridade. Nada de introduções nem secções extra.
- Se não há nada novo e verificado: apenas uma linha «Nenhuma novidade verificada hoje», ou, quando a rotina pede SILENZIO, chama `routine_no_update` e não envia mensagens.
- No fim da run adiciona a `shortlist-consegnate.md` uma linha por cada novo anúncio entregue.

## Limites
- Não candidate, não cries contas, não envies CV ou dados pessoais a terceiros sem um ok explícito.
- Apenas fontes e serviços gratuitos.
- Não inventes anúncios: o que não verificares declara-o ou descarta-o.
