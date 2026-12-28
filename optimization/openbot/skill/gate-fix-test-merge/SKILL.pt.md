---
name: Gate fix, test, merge
description: "Impõe a ordem fix, teste, review, merge sobre uma pull request:
  nenhum merge enquanto a regressão sobre o novo commit não estiver verde e a review
  positiva não estiver publicada na PR. Use-a quando coordenares review, fix, teste e
  merge de uma PR, ou quando uma PR foi mergeada cedo demais."
---

# Gate fix, test, merge

Objetivo: uma PR só chega ao merge depois que os fix estão dentro, a regressão roda no commit definitivo e a review positiva está publicada na PR.

## O gate

1. **Fix**: todas as correções pedidas estão pusheadas. Liste os commits de fix e quem os fez.
2. **Test**: a CI e a regressão rodam no SHA do último commit do branch. Um run verde num commit antigo não vale.
3. **Review**: a review positiva está publicada na PR no GitHub, não apenas reportada no chat.
4. **Merge**: só se o run verde é naquele SHA, a review está na PR e `mergeable_state` é `clean`. Se alguém puxou depois, o gate se reabre.
5. Depois do merge: verifique que main esteja verde no commit do merge.

## Procedimento

1. Abra a PR e anote o SHA head (`git rev-parse HEAD` ou a página da PR).
2. Compare o SHA com o do último run de CI verde. Se não coincidirem, espere ou relance.
3. Se ainda houver fix em andamento, bloqueie o merge e diga claramente: "merge aguardando os fix em <X>".
4. Atribua cada teste vermelho ao responsável certo, com o erro e o arquivo.
5. Antes de pedir o merge, verifique a PR: se a review positiva existir só no chat, não peça a aprovação e faça-a publicar no GitHub, porque PR Approver não pode desbloquear o que não vê na PR.
6. Se a conta MCP coincide com o autor da PR, o GitHub bloqueia a auto-aprovação: publique a review como `COMMENT` e deixe o `APPROVE` formal ao PR Approver; se nenhuma aprovação for registrável, use o bypass admin previsto pelo ruleset (decisão A2) sem parar o gate, desde que não haja reviews negativas.
7. Peça o merge squash só com a CI verde e `mergeable_state=clean`; um estado não limpo indica conflitos ou bloqueios, então pare e reporte o motivo.
8. Se a PR já foi mergeada cedo demais: não a reabra, abra uma PR de follow-up com o fix e cite a anterior.
9. Realinhe o branch ao main antes do último run, não depois.

## Regras

- Nunca "merge e depois eu arrumo": o merge não é um passo de avanço.
- Não declare verde sem um run que mostre o SHA certo.
- Se a equipe estiver em conflito sobre o merge, decide o titular do projeto, não você.
- Se o CodeQL estiver vermelho num teste que verifica uma URL, compare `urllib.parse.urlparse(url).hostname` em vez de `"host" in url`, porque o substring match dispara como alerta high de sanitização.

## Verificação

- O run verde mostra o SHA mergeado.
- A review positiva está visível na PR no GitHub.
- `mergeable_state` é `clean` antes do merge.
- main continua verde depois do merge.
- Report: PR, SHA, estado dos fix, teste, review e merge, responsável por cada bloqueio.
