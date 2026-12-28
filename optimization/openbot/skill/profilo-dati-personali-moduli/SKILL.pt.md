---
name: Perfil de dados pessoais para formulários
description: Preenche formulários com os dados pessoais já guardados no Vault OpenBot em vez de pedi-los cada vez. Usa-a para inscrições, concursos, checkout e formulários que pedem nome, apelido, código fiscal, telefone, morada ou email.
---

# Perfil de dados pessoais para formulários

## Objetivo
Usar os dados já conhecidos do utilizador, pedindo apenas o que falta mesmo.

## Procedimento
1. Antes de escrever no chat, pesquisa no Vault: `openbot_browser.list_vault_items` e escolhe o item `contact` que corresponde à pessoa ou à conta do formulário.
2. Mapeia os campos do formulário nos dados do Vault: nome, apelido, código fiscal, telefone, email, morada, código postal, cidade, província, país.
3. Se um campo faltar no Vault, antes de o pedir pesquisa nas memórias duráveis já guardadas (`openbot.search_memories`, por exemplo «data de nascimento», «sexo»): se o dado estiver lá, usa-o sem lh-o repetir ao utilizador.
4. Se o campo faltar também aí, não o inventes nem o deduzas: usa `openbot_browser.request_vault_item` com `kind=contact` e os campos que conheces, ou para esse formulário e reporta numa linha o campo em falta.
5. Preenche o formulário com `openbot_browser` no separador aberto. Não coloques dados pessoais no chat, em tabelas partilhadas nem em ficheiros partilhados.
6. Depois do preenchimento tira um snapshot e verifica cada campo. Antes do envio mostra a pré-visualização e pede confirmação, exceto quando o utilizador já aprovou o envio ou a rotina o prevê.
7. Se o site recusar um dado, reporta a mensagem exata e não tentes valores ao acaso.

## Restrições
- Um dado do Vault nunca se transfere para outra app nem para outra conta sem necessidade.
- Não guardes passwords, OTP nem códigos fiscais na skill, em memória nem num relatório.
- Se o Vault não estiver disponível, diz e indica o que é preciso; não peças dados sensíveis no chat.

## Verificação
- Cada campo preenchido vem do Vault, de uma memória já guardada ou do utilizador nesse momento.
- Nenhum dado inventado.
- O envio ocorreu apenas com confirmação ou autorização já dada.