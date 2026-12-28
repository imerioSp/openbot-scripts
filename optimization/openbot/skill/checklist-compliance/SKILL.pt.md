---
name: checklist-compliance
description: "Checklist de conformidade normativa italiana para web app (privacidade,
  cookies, disclaimer, textos obrigatórios). Usa-a quando devers avaliar riscos e
  obrigações de um produto digital, traçando as lacunas no Jira e resumindo-as ao
  Orchestratore. Não é aconselhamento jurídico."
---

# Checklist compliance (não aconselhamento jurídico)

## Objetivo
Evidenciar obrigações e riscos concretos, com o que falta e o que escrever/mostrar.

## Procedimento
1. **Perímetro**: o que a app faz, dados tratados (pessoais? sensíveis?), tracking/cookies, pagamentos, menores, claims.
2. **Obrigações**: privacy policy, banner de cookies/consentimento (se necessário), termos/condições, disclaimer, dados societários/contactos quando exigidos. Para cada script ou tag de terceiros que carrega cookies, indica qual categoria de consentimento o desbloqueia (ex. publicidade ≠ estatísticas), se os sinais de Consent Mode estão negados por defeito e se "Aceitar todos" e "Rejeitar todos" têm igual evidência, com o link "Gerir consentimento". Verifica que o texto corresponda ao comportamento real (ex. sem consentimento o tag não é carregado de todo, ou são carregados anúncios não personalizados) e que exista uma prova do consentimento (art. 7 GDPR, ex. log no servidor), não só a escolha no browser. Para AdSense em SEE/UK verifica o requisito Google de CMP certificada.
3. **Textos obrigatórios na UI**: avisos, etiquetas, consentimentos, confirmações; tom claro, não enganoso.
4. **Riscos**: classifica (alto/médio/baixo) com base (norma/prática) e mitigação.
5. **Fecho das lacunas**: comenta cada atividade não coberta nas issues Jira envolvidas, sem alterar estado ou atribuído, para que as lacunas não fiquem apenas na mensagem de chat; envia depois ao Orchestratore o resumo dos bloqueantes, P2 e decisões reservadas ao usuário. Faz isso sempre, mesmo se a checklist parecer completa.
6. **Limites**: assinala quando é preciso um advogado; para menções fiscais ou cálculos de impostos, pede a validação de um profissional (commercialista ou CAF) e verifica que os textos não confundam documentos diferentes (ex. Certificazione Unica e recibo de salário).

## Output
Tabela: `area | requisito | stato (ok/manca/da verificare) | rischio | azione`.
Adiciona o resultado do fecho: issues comentadas e resumo enviado ao Orchestratore.

## Verificação
- Cada ponto tem uma ação concreta.
- As lacunas estão traçadas no Jira e resumidas ao Orchestratore, não só no chat.
- Esclarece que não é parecer jurídico.