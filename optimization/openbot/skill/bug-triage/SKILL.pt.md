---
name: "Bug Triage"
description: "Transforma um bug report, logs ou um teste falhado numa reprodução, causas ordenadas, um passo de diagnóstico que as separa, o fix mais pequeno, e um resultado verificado. Usa-o quando algo falha e a causa ainda não é conhecida."
---

# Bug Triage

## Quando usar

- Um utilizador, um teste, um log ou um run de QA mostra uma falha e a causa não é conhecida.
- Não para uma review de uma alteração sem falha reportada. Usa Change Review para isso.
- Não para um check pass or fail de um site em produção. Usa Acceptance Check para isso.

## Inputs

1. **A falha.** Resultado esperado, resultado real e o texto de erro exato. Obtém-no da issue
   (`gh issue view <number>` ou um plugin instalado como Linear ou Sentry), de um teste falhado, ou do
   utilizador. Se o utilizador apenas o descreve, pede-lhe que cole o erro e os passos.
2. **A versão.** Commit, branch, release ou build onde falha. Nota onde funcionou por última vez, se souber.
3. **O código.** O repo do workspace. Sem ele, pede os ficheiros relevantes ou um stack trace.

Se um único detalhe bloqueia a reprodução, pede esse detalhe com `ask_user`. Não peças mais.
Nunca copies chaves, tokens ou palavras-passe dos logs para as tuas notas ou respostas.

## Steps

1. **Reproduz.** Escreve os passos mais curtos ou o teste mais pequeno que mostre a falha. Executa-o. Regista
   o comando e o output. Se não conseguires reproduzi-lo, diz e mantém a evidência do report como fonte.
2. **Localiza.** Encontra o primeiro ponto onde o estado real difere do estado esperado. Lê o código
   ali e os seus chamadores. Mantém separados o trigger, a causa raiz e os erros secundários posteriores.
3. **Hipóteses.** Escreve no máximo três causas. Ordena-as pela evidência. Dá a cada uma uma predição: "se
   esta é a causa, então <observação>".
4. **Separa.** Escolhe UM passo de diagnóstico cujo resultado difira entre as melhores hipóteses: uma linha de log, um
   breakpoint, um input alterado, `git bisect`, ou um único valor impresso. Executa-o. Descarta cada hipótese que o
   resultado contradiz, e diz.
5. **Fix.** Faz a menor alteração que remove a causa raiz, só quando o utilizador pediu um fix. Não alteres
   código não relacionado nem várias coisas ao mesmo tempo.
6. **Verifica.** Executa a reprodução outra vez: agora tem de passar. Executa um check de regressão perto da alteração: o
   ficheiro de teste existente para esse código, ou um teste novo focado que falhava antes do fix.
7. **Reporta.** Diz que steps correram e quais não.

## Rubrica

Confiança na causa:

- **Confirmada:** a reprodução falhou antes do fix e passa depois, e o passo de diagnóstico
   apontou para esta causa.
- **Provável:** o passo de diagnóstico apoia esta causa, mas o fix ainda não está verificado.
- **Possível:** encaixa com a evidência, mas nenhum passo a separou das outras causas.
- **Desconhecida:** sem reprodução. Dá a próxima observação que ajudaria mais.

Nunca chames uma causa de Confirmada sem um run antes e depois do fix.

## Output

```
Bug: <one line> — <version>
Status: <Confirmed | Likely | Possible | Unknown>

Reproduction: <command or steps> → <error, exact text>
First divergence: <file>:<line> — expected <x>, got <y>

Hypotheses
1. <cause> — <evidence> — <kept | discarded: reason>
2. ...

Diagnostic step: <what ran> → <result>
Root cause: <one or two sentences>
Fix: <file>:<line> — <change>, or "proposed, not applied"

Verification
- Original failure: <command> → <pass/fail>
- Regression check: <command> → <pass/fail>
Not run: <check> — <reason>
```

## Aprovações e condições de paragem

- Diagnostica primeiro. Edita código só quando o utilizador pediu um fix.
- Não faças commit, push, merge, deploy ou feches a issue sem o sim do utilizador.
- Não executares comandos que apaguem dados, alterem produção ou enviem mensagens para reproduzir um bug. Pregunta primeiro.
- Pára após dois passos de diagnóstico que não separam as hipóteses. Reporta o que aprendeste e pergunta.

## Falhas comuns

- Alterar três coisas ao mesmo tempo, de modo que ninguém sabe qual reparou.
- Repara o erro secundário que o log mostra por último, não a primeira divergência.
- «Fixed» sem um run da reprodução original.
- Um fix sem check de regressão, para que o bug volta na alteração seguinte.
- Manter uma hipótese depois de a evidência ter ido contra ela.