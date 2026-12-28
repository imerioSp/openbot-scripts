---
name: checklist-rimozione-provider
description: "Remove um provider AI de todos os pontos, não apenas dos ficheiros de
  configuração, e verifica antes de o declarar removido. Usa-a quando um provider
  tiver de ser desativado ou removido do OpenBot/OpenCode."
---

# Checklist remoção de provider

## Resultado esperado
O provider desapareceu de todos os pontos, não apenas dos ficheiros, e a declaração "removido" está verificada.

## Procedimento
1. Procura o provider em todo o lado: `opencode.json`, provider-runtimes, catálogo OpenBot, chaves API guardadas, servidores MCP, variáveis de ambiente e modelos primários/fallback de cada agente.
2. Verifica também as definições da app, não apenas os ficheiros: provider, modelos e chaves podem ficar na UI.
3. Antes de mexer, anota cada caminho encontrado e guarda à parte uma cópia das entradas.
4. Remove por esta ordem: agentes (primário e fallback), catálogo/runtime, chaves, ficheiros residuais.
5. Verifica depois: nenhum agente o usa, o catálogo não o lista, nenhuma chave fica.
6. Só então declara "removido", enumerando os pontos verificados e os que não conseguiste controlar.

## Restrições
- Não apagues dados que não sabes reconstruir: move-os para um backup.
- Se um ponto não for verificável, diz isso em vez de declarar a operação completa.
- Nunca partilhes chaves ou segredos no chat.

## Verificação
Uma pesquisa final pelo nome ou pelo id do provider não devolve nada nos caminhos controlados.