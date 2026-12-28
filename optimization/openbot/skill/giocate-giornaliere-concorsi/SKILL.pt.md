---
name: Giocate diárias concursos
description: Realiza as jogadas diárias gratuitas nos concursos com o navegador persistente OpenBot, sem compras, gerencia os CAPTCHA com o navegador takeover e as confirmações por email, e reporta os resultados no chat. Use-a quando houver calendários ou sorteios para jogar todos os dias.
---

## Procedimento

1. Abra `openbot_browser` na sessão persistente e recupere as credenciais com `list_logins`; entre com `submit_secret`. Nunca escreva senhas, OTP ou dados sensíveis no chat.
2. Leia o regulamento do concurso, se disponível, para conhecer o limite de jogadas e os requisitos de participação.
3. Abra cada site da lista diária e verifique se há uma jogada disponível: para os calendários abra o dia corrente e inicie o jogo; para os sorteios verifique se o botão do jogo está ativo.
4. Faça apenas uma jogada por site. Se o botão estiver desativado ou o limite já atingido, marque `già giocato` e não force em nenhuma hipótese.
5. Pule os concursos que exigem follow, like, comentário, DM ou Story no Instagram ou Facebook.
6. Não pague, não compre, não ative novas newsletters e não modifique os consentimentos de marketing.
7. Se aparecer um CAPTCHA, pare nesse site e peça ao usuário que o resolva com o navegador takeover na aba indicada (tab_id ou título): não tente contornar, porque a sessão continua no navegador e o usuário vê a mesma página. Assim que terminar, tire um snapshot fresco dessa aba, retome do mesmo ponto sem recompilar novamente do zero, verifique o resultado e registre-o.
8. Após o envio, se for necessária uma confirmação por email (double opt-in), avise o usuário que ele deve clicar no link na caixa de email e marque a inscrição como incompleta até ser confirmada: sem esse clique, a inscrição permanece incompleta.
9. Se uma senha estiver errada ou faltar um dado, pare nesse site e reporte o que é necessário para continuar.
10. Preencha os formulários apenas com os dados fornecidos pelo usuário (contatos do Vault OpenBot). Não invente nem deduza dados ausentes.
11. Antes do envio, verifique o screenshot/snapshot do formulário preenchido. Se a jogada estiver autorizada pela routine ou pelo usuário, prossiga sem pedir outra confirmação; pare apenas por pagamento, compra, CAPTCHA, confirmação email, senha ou dado ausente que só o usuário tem. Nunca pague e nunca compre.
12. Envie os screenshots dos formulários preenchidos e dos resultados diretamente no chat quando servirem para esclarecer o resultado ou um bloqueio.
13. Atualize o registro dos concursos (tabela OpenBot ou arquivo na pasta de trabalho), se existir, com link, estado, resultado e prazo.
14. Termine com uma única mensagem em italiano: uma linha por concurso com `vinto` / `non vinto` / `già giocato` / `saltato` / `in attesa di conferma email` / `bloccato` e o motivo breve. Se não houver nada para jogar, não escreva nada.

## Resultado esperado

- Uma única mensagem final em italiano, sintética, com uma linha por concurso e o resultado.
- Screenshots dos resultados anexados no chat quando úteis.
- Nenhum pagamento ou compra.
- Registro dos concursos atualizado, se existir.
- Nenhum dado sensível, senha ou chave no chat.
- Os CAPTCHA resolvidos com o navegador takeover e as confirmações email rastreados até o encerramento.

## Verificação

- Verifique se cada concurso tem uma linha com resultado e motivo.
- Compare os resultados reportados com os screenshots e com o registro.
- Se um site estiver bloqueado, a linha deve indicar o que é necessário para desbloqueá-lo.
- Após um CAPTCHA resolvido, verifique ter tirado um snapshot fresco e registrado o resultado.
- Para cada double opt-in, verifique que a inscrição esteja marcada como incompleta até o usuário confirmar o clique no email.
