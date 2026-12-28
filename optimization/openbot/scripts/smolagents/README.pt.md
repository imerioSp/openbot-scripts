name: smolagents-ottimizza-prompt
description: "Script para otimizar prompts usando um toolset essencial (smolagents): reduz tokens e custo mantendo a qualidade. Reutiliza a lógica de compressão do hermes-agent."

version: 1

## Procedimento

1. **Executa a rotina** às 18:30 Europe/Rome (ou manualmente: `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Insira o prompt** a otimizar (ou passe um arquivo .prompt como argumento).
3. **O script remove:**
   - Linhas duplicadas e placeholders excessivos
   - Instruções não essenciais
   - Reduz para 1-2 exemplos representativos em vez de muitos
4. **Define um limite máximo de tokens** (default 2000, ajustável).
5. **Saída:** imprimir 1 linha com o prompt otimizado e 1 linha com a economia de tokens.
6. **Salva** a versão otimizada em `.last-smolagents-YYYY-MM-DD` na pasta do agente.

## Restrições
- Horário fixo: 18:30 Europe/Rome (antes da rotina de modelos das 19:00).
- Saída: máximo 2 linhas (prompt otimizado + meta).
- Redução de tokens esperada: mínimo 10%, alvo 30% para prompts longos.
- Nenhuma remoção de instruções críticas para a tarefa (ex. regras WCAG, formatos exigidos).
- Apenas ferramentas essenciais: db_query, token_count, format_output.

## Verificação
- Run manual: `python smolagents.pt.py` deve imprimir o prompt otimizado e a economia de tokens.
- Run agendado: a rotina às 18:30 Europe/Rome executa automaticamente os passos 2-5.
- Saída esperada: exemplo `Risparmio: 150 token (25% riduzione)` seguido do prompt comprimido.

## Notas
- Inspiração de `huggingface/smolagents`: framework leve para agentes com ferramentas mínimas.
- Integra-se com a rotina "Verificação semanal do uso do Mem0" para rastrear as economias acumuladas.
- Compatível com todos os agentes: a economia se acumula no Mem0.