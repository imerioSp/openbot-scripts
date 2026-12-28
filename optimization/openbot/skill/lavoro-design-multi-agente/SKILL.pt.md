---
name: Trabalho design multi-agente
description: "Procedimento para o trabalho de design multi-agente em projetos
  partilhados: coordenar com o Orchestratore, usar Figma ou Canva apenas quando
  facilitam os restantes agentes, produzir mockups e checklist visual, evitar
  colisões nos ficheiros partilhados e atualizar sempre o Orchestratore no final."
---

# Trabalho design multi-agente

## Procedimento
1. Lê o brief, a ficha de alinhamento e os ficheiros já presentes na pasta do projeto. Em projeto partilhado manda perguntas e propostas ao Orchestratore, não ao utilizador: pede apenas os dados essenciais em falta (marca, target, conteúdo) e propõe um default sensato.
   - Regra: o Orchestratore decide a quem encaminhar os pedidos, por isso não bloqueies o trabalho à espera do utilizador.
2. Escolhe o meio. Parte de um mockup HTML/CSS estático e ficha de design; usa Figma (via Composio, se disponível) ou Canva apenas se melhorarem mesmo a entrega para os restantes agentes, por exemplo para ler um ficheiro existente, exportar nós ou preparar uma apresentação.
   - Regra: não abras ferramentas externas se não facilitam o trabalho dos outros, porque acrescentam passos e dependências.
3. Antes de escrever na pasta partilhada, confirma colisões: lista ficheiros e timestamps (`ls -la <pasta>`), procura nomes iguais e pergunta ao Orchestratore se uma sessão está a trabalhar nos mesmos ficheiros.
   - Regra: não sobrescrevas ficheiros de outras sessões, porque o trabalho delas se perderia; usa nomes de batch distintos ou integra sem duplicar.
4. Define tokens e componentes: cores, tipografia, espaçamento, raios, sombras; estados vazio, erro, focus, hover, disabled; layout desktop e mobile. Se existir um `styles.css` partilhado, não o modifiques salvo necessidade acordada: acrescenta CSS local.
5. Realiza as páginas ou os mockups e um `index.html` navegável. Mantém coerentes as ligações internas e confirma as entre batches diferentes (`grep -R "href="`): se outra sessão criou páginas com nomes diferentes, não as dupliques; sinaliza as ligações em falta.
6. Entrega a ficha de design, o mockup e a checklist visual. Indica objetivo, tokens/valores e como verificar a olho.
7. Atualiza sempre o Orchestratore no final com o trabalho feito, ficheiros criados, bloqueios e próximos passos; não esperes resposta.
   - Regra: a atualização final é obrigatória, porque o Orchestratore tem de saber o que foi produzido e o que resta.

## Formato do resultado
- Italiano, tom claro e concreto, poucas palavras.
- Ficheiros em `<Shared>/<projeto>/mockup/` ou pasta acordada: páginas HTML/CSS estáticas, `index.html` navegável e ficha de design breve.
- Lista os ficheiros criados e modificados, com eventuais colisões ou ligações em falta.
- Não produzas código de produção, microcopy final, auditoria de acessibilidade completa, publicação, SEO ou analytics.

## Verificação
- Abre as páginas a 1280 px e 375 px; confirma também a 320 px e zoom 200%.
- Verifica tags fechados, classes CSS existentes e ligações internas entre todos os batches.
- Se possível, guarda screenshots de Chromium e compara as páginas.
- Confirma não ter sobrescrito ficheiros alheios e sinaliza qualquer colisão.
- Declara o que não pudeste verificar e confirma que o Orchestratore tenha recebido a atualização final.