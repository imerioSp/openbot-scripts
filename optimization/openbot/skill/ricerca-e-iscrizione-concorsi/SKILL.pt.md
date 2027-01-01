---
name: Ricerca e iscrizione concorsi
description: Procura concursos italianos abertos com inscrição direta apenas no site, filtra-os lendo o regulamento e, com o ok permanente do utilizador para inscrições e confirmações, preenche o formulário com os dados do Vault e regista resultado e prazos. Usa-a para a pesquisa e inscrição diária em concursos (não para o catálogo público il progetto).
---

# Pesquisa e inscrição em concursos

## Procedimento

1. **Recupera os dados do utilizador do Vault contactos** (nome, email, telefone, morada, data de nascimento se disponível).
   - Se faltar um dado exigido pelo formulário, para e pede-o: um formulário com dados inventados é uma inscrição errada.
   - Não guardes dados pessoais no chat ou no registo além do estritamente necessário.

2. **Procura concursos abertos em Itália** com browser ou pesquisa web. Para cada um recolhe: prémio, requisitos, prazo, link direto e link para o regulamento.

3. **Filtra já na fase de pesquisa**:
   - Inclui apenas concursos com inscrição direta no site do organizador.
   - Exclui sempre os que exigem interações no Instagram ou Facebook (follow, comentário, DM, Story, like): o bot não os consegue completar.
   - Descarta os com compra obrigatória e os suspeitos (pedido de pagamento, phishing, newsletter obrigatória).

4. **Lê o regulamento inteiro** antes de propor um concurso. Pontos de decisão:
   - Se proíbe a participação automatizada, não inscrevas: assinala-o apenas como participação manual.
   - Se for exigida uma compra ou o regulamento não for consultável na totalidade, descarta.
   - Se forem precisos dados ou documentos que não tens, para e pergunta.
   - Se os consentimentos de marketing/perfilage forem opcionais, deixa-os desativados (NÃO) salvo pedido explícito do utilizador.

5. **Manda a lista ao utilizador** (5-10 concursos) com prémio, requisitos, prazo e link. Para as inscrições e as confirmações email proceeds sem esperar outro ok (ok permanente do utilizador), salvo pagamentos, compras ou dados em falta.

6. **Abre o formulário e preenche-o** com os dados do Vault. Preenche apenas os campos exigidos, sem inventar nem deduzir valores.

7. **Antes do envio verifica a captura/snapshot do formulário preenchido.** Se o utilizador já deu o ok permanente para as inscrições ou a rotina prevê, envia sem pedir confirmação adicional. Para apenas por pagamentos, compras, CAPTCHA, palavras-passe ou dados em falta.

8. **Envia a inscrição.** Se aparecer um CAPTCHA ou um bloqueio anti-bot, para, manda a captura e pede ao utilizador que a complete: não tentes contorná-lo.

9. **Gere o double opt-in**: se depois do envio chegar um email de confirmação, abre o link a partir da caixa indicada pelo utilizador e confirma sem pedir ok. Avisa se o browser está lado do servidor e não no PC do utilizador.

10. **Atualiza o registo** (`concorsi-registro.md`) para cada concurso tocado: nome, link, estado (proposto/preenchido/enviado/confirmado/descartado), resultado, prazo, consentimento escolhido, próxima ação.

## Como o utilizador quer o resultado

- Escreve em italiano, com horas no fuso Europe/Rome.
- Lista curta e ordenada, com link e requisitos em destaque; nada de muros de texto.
- Uma só mensagem por atualização, sem repetir o que já foi dito.
- Não assinales mais concursos que exijam redes sociais.
- Para e pergunta apenas por pagamento, compra, CAPTCHA, palavra-passe ou dado em falta; não abras voltas de confirmações inúteis.

## Verificação final

- Cada concurso proposto tem regulamento lido e link direto.
- Nenhum envio com pagamento/compra; nenhum dado inventado.
- O registo está atualizado para cada concurso tocado.
- Se faltar um dado ou houver um CAPTCHA, o chat contém uma pergunta, não uma inscrição.
