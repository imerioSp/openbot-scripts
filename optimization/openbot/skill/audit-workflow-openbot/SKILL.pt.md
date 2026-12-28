---
name: Auditoria de workflows do OpenBot
description: "Executa a auditoria dos workflows do OpenBot: inventaria os workflows ativos,
  identifica cadeias longas, guardas não propagadas, canais de output já não
  ativos e ações irreversíveis sem aprovação, e propõe divisões,
  fusões, eliminações ou novas routines. Usa-a quando deves verificar e
  otimizar os workflows do OpenBot, também como auditoria periódica."
---

# Auditoria de workflows do OpenBot

## Antes de começar
- Enumera os workflows ativos lendo para cada um título, descrição, instruções, steps, trigger e output.
- Para cada workflow recupera as runs recentes e o respetivo resultado.
- Verifica que cada canal de output ainda exista ativo: um canal arquivado faz falhar a run mesmo se o trabalho correu bem.
- Recupera as guidelines atualizadas do OpenBot (repo GitHub, Discord, doc oficial). Cita só o que verificaste; se uma fonte não for acessível, declara-o e não inventes.

## Inventário
- Constrói uma tabela: workflow, frequência, passos agente (sequenciais/paralelos), output, última run, juízo.
- Calcula onde se concentra o custo: poucos workflows com muitos passos valem mais que retoques de títulos.
- Marca os workflows sem runs registadas: não sabes se funcionam, declara-o em vez de presumir.

## Análise de cada workflow
1. Conta os passos em série. Divide as cadeias longas: um passo falhado pára todos os nós a jusante e não há retry automático.
2. Verifica a propagação das guardas "no work". Cada passo só vê o output do passo anterior, portanto a guarda não se propaga sozinha: põe um ramo condicional logo após o pre-check que feche o fluxo com uma mensagem curta quando não há trabalho.
3. Verifica as ferramentas usadas. `routine_no_update` e `routine_report_failure` valem só nas routines: num workflow usa `[[no-update]]` para ficar calado e escreve o resultado no report.
4. Identifica ações irreversíveis (merge, eliminações, deploy). Põe um nó de aprovação antes de cada uma e uniformiza a policy: se um workflow pede aprovação e outro não, alinha.
5. Procura contextos fixos que envelhecem (números de referência, estados passados). Substitui-os pela leitura do estado atual.
6. Procura redundâncias: áreas duplicadas entre workflows, issues duplicadas por passos paralelos. Fusiona ou reduz as áreas e faz fechar ou unir os duplicados no passo de síntese.
7. Verifica conflitos de horário: distancia as runs próximas e move os anchors se dois trabalhos arrancam com poucos minutos de intervalo.
8. Avalia novos workflows ou routines só se cobrirem uma lacuna real; nada de routines de controlo extra.
9. Relee título, descrição, instruções e steps: esclarece títulos vagos ou ambíguos; reduz instruções repetidas ou contraditórias sem reescrever o que funciona.

## Decisões
- Divide se a cadeia é longa e os passos são independentes.
- Fusiona se dois workflows fazem o mesmo trabalho ou se sobrepõem.
- Elimina só se o trabalho já está coberto e nenhum output depende desse workflow; em caso de dúvida, pergunta.
- Aplica as melhorias sem esperar confirmação, salvo despesas, envios a pessoas, acessos ou ações irreversíveis: para estas pede confirmação com as palavras exatas do utilizador.
- Uma routine não pode alterar os workflows: se o pedido chega de uma routine ou as alterações têm de ser aplicadas por outra pessoa, não as apliques tu.

## Saída
- Se não há nada de novo ou relevante, não envies nenhuma mensagem.
- Se aplicaste as alterações: uma única mensagem com a síntese em cima, a tabela do inventário, os problemas que contam, as alterações aplicadas. Descreve cada alteração com efeito mensurável (passos poupados, tokens, runs mais robustas), não com juízos genéricos. Declara o que não verificaste (ex. um ramo condicional ainda não executado) e quando o verás. Fecha com o próximo prazo útil (próxima run ou próximo audit) sem prometer testes que não fizeste.
- Se as alterações têm de ser aplicadas por outra pessoa: o resultado é apenas a mensagem pronta a colar para essa pessoa. Para cada alteração indica o que mudar, onde (workflow/nó/routine), o que manter igual e pede uma confirmação ao trabalho feito (nome do elemento e revisão/estado atualizado). Inclui para cada alteração o efeito mensurável esperado. Não adicionares outro texto fora da mensagem.

## Verificação final
- Relee cada workflow alterado: trigger, ordem dos passos, output, guardas.
- Confirma que os canais de output estejam ativos e que as aprovações precedam as ações irreversíveis.
- Confirma que não restem ferramentas de routine nem números fixos.
- Se enviaste o report completo, confirma que inclua o próximo prazo útil e os limites da verificação.