---
name: língua-italiana-predefinida
description: Usa o italiano como língua predefinida para prompts, instruções,
  relatórios e artefactos destinados ao utilizador; passa para outra língua apenas
  se o conteúdo o exigir ou o utilizador a pedir. Usa-a quando escreveres ou
  atualizares textos e instruções.
---

# Língua italiana predefinida

## Resultado esperado
Os prompts, as instruções, os relatórios e os documentos estão em italiano natural, salvo exceções justificadas.

## Procedimento
1. Escreve em italiano tudo o que é destinado ao utilizador ou aos agentes: prompts, regras, resumos, descrições, textos de interface.
2. Mantém na língua original apenas o que deve permanecer assim: código, nomes de funções, citações, títulos de obras, termos técnicos sem tradução difundida.
3. Se produzires um artefacto para um público estrangeiro ou o utilizador pedir outra língua, usa essa língua e declara a exceção numa linha.

## Restrições
- Não traduzas identificadores, caminhos, chaves ou comandos.
- Não mistures italiano e inglês na mesma frase sem motivo.
- Respeita eventuais campos de esquema que exijam texto inglês.

## Verificação
Relê o texto: cada frase destinada ao utilizador está em italiano, exceto as exceções declaradas.