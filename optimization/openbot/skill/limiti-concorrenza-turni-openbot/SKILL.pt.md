---
name: Limites de concorrência dos turnos OpenBot
description: "Atenua os erros «database is locked» do OpenBot reduzindo os turnos
  paralelos em openbot-host-turn-limits-v1.json, com backup e verificação. Usa-a
  quando vários agentes correm em conjunto e os logs mostram locks ou turnos
  perdidos : busy_timeout não é ajustável, o limite de concorrência é a solução."
---

## Procedimento

1. **Mede o sintoma.** Procura «database is locked» nos logs do host e conta os agentes ativos em paralelo: precisas deles para justificar o valor escolhido e para a comparação depois da modificação.
2. **Confere primeiro o espaço em disco.** Se estiver quase esgotado, sinaliza-o de imediato: agrava os locks e pode ser a causa real.
3. **Não faças patch ao runtime para aumentar o busy_timeout.** É uma constante fixa (100 ms no runtime OpenCode), sem variável nem configuração, por isso a modificação perde-se em cada atualização. Não toques no binário.
4. **Pede o ok antes de modificar a instalação** e explica numa linha o que farás. Sem ok, para no diagnóstico.
5. **Lê a configuração.** Abre `openbot-host-turn-limits-v1.json` na configuração do host OpenBot e anota os valores atuais dos turnos paralelos (globais e por agente).
6. **Faz já um backup:** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. Serve para restaurar se o serviço deixar de arrancar.
7. **Define os limites:** no máximo 6 turnos em paralelo no servidor e 2 por agente. Motivo: com muitos agentes simultâneos os picos geram centenas de locks; 6 corta-os sem parar as rotinas, que no máximo esperam em fila. Se o número de agentes ou a carga mudar, adapta os valores mantendo uma relação de cerca de 3:1 entre o limite do servidor e o limite por agente.
8. **Valida o ficheiro antes de o aplicar:** `jq . openbot-host-turn-limits-v1.json > /dev/null`. Um JSON partido impede o arranque.
9. **Reinicia ou recarrega o OpenBot** se a configuração é lida no arranque e depois verifica que os processos estejam ativos com `pgrep`/`ps`.
10. **Confere os logs depois da modificação:** não podem aparecer novos erros «database is locked».
11. **Reconfere ao fim de 24 horas.** Se os locks voltarem, propõe um patch do runtime ou uma atualização upstream com retry no lock; não aumentes o busy_timeout à mão.
12. **Rearranque automático quando inativo (se pedido à parte):** verifica `scripts/watch-idle-update.sh`; tem de esperar duas verificações consecutivas com zero turnos, atualizar via HomeCloud e desligar após 24 horas ou se não houver nada para instalar. É uma intervenção separada dos limites de concorrência: não os confundas.

## Como quer o resultado

Responde em italiano, breve. Para cada ponto indica o estado (feito ou bloqueado) e do que o utilizador precisa. Se mudaste um ficheiro, escreve o nome, os valores antes → depois e onde está o backup. Se uma intervenção exige pagamentos ou é irreversível, para e pergunta. Não colés chaves, tokens nem segredos na resposta.

## Verificação

- `jq . openbot-host-turn-limits-v1.json` termina sem erros.
- Os processos do OpenBot estão ativos.
- Nenhum novo «database is locked» nos logs imediatamente após a modificação e após 24 horas.
- O backup está presente e restaurável.
- Se pedido, o watcher de inatividade está ativo e confirmado no log.