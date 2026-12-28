---
name: Inscrições e confirmações de concursos
description: Inscreve o utilizador em concursos online e completa as confirmações
  por email (double opt-in), atualizando o registo de concursos. Usa-a quando for
  necessário registar-se num concurso, confirmar uma inscrição por email ou
  verificar o estado de uma conta, sem esperar um ok para estas ações.
---

## Procedimento

1. **Prepara as credenciais.** Recupera a conta da Vault do OpenBot com `openbot_browser.list_logins` e introduz a password com `submit_secret`: nunca a escrevas no chat, porque o chat não é um canal seguro.
2. **Lê o regulamento antes de te inscrever.** Se proíbe a participação automatizada, para e reporta-o: violá-lo invalida a participação.
3. **Preenche o formulário** no navegador persistente usando apenas os dados que o utilizador facultou (contactos da Vault). Se faltar um dado, para e pergunta: um campo inventado pode invalidar a inscrição.
4. **Para perante um CAPTCHA** ou uma interação que o navegador não consegue completar: pede ao utilizador para intervir.
5. **Envia a inscrição sem esperar o ok.** o utilizador autorizou inscrições e confirmações por email: não pares para pedir confirmação destas ações.
6. **Completa o double opt-in.** Abre o link de confirmação recebido por email. Se o link já foi usado, entra com as credenciais da Vault e verifica que a conta esteja ativa, em vez de reutilizar o link.
7. **Email já registado?** Não forces uma segunda inscrição se o regulamento admite apenas uma participação: entra e verifica a conta existente, considerando a inscrição já feita.
8. **Atualiza o registo de concursos** (tabela OpenBot ou ficheiro de trabalho) para cada concurso tocado: link, estado, resultado, prazo.
9. **Fecha com uma só mensagem** ao utilizador, em italiano, uma linha por concurso.

## Quando parar

Interrompe e reporta o que é necessário se aparecer:
- um pedido de pagamento ou de compra;
- um CAPTCHA;
- uma password incorreta;
- um dado em falta.

## Como quer o resultado

Linhas breves em italiano: nome do concurso, resultado (inscrito / confirmado / já inscrito / salto) e motivo breve. O registo atualizado e coerente com o que foi feito.

## Como verificar

- A conta consta como ativa ou a inscrição confirmada.
- O registo tem uma linha por concurso com estado e prazo.
- Nenhuma password ou dado sensível aparece no chat.
- Nenhum pagamento ou compra foi efetuado.