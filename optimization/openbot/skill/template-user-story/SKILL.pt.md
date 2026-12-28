---
name: Template User Story
description: "Template partilhado para escrever User Story coerentes no Linear, Jira ou
  Notion: título, papel, objetivo, valor, critérios de aceitação Given/When/Then,
  dependências e Definition of Done. Usa-o quando tiveres de criar ou revêr um ticket
  de backlog."
---

# Template User Story

## Resultado

Cada história tem a mesma forma, é testável e cabe num único ticket. Vale para o analista
funcional, o code reviewer e qualquer pessoa que abra um ticket.

## Formato

```markdown
**Titolo**: [area] Verbo all'infinito + esito

**Come** <ruolo utente>
**Voglio** <azione o capacità>
**Per** <valore o problema risolto>

**Contesto**: una o due frasi, con il link al business case o all'ADR.

**Criteri di accettazione**
- Given <stato iniziale>
  When <azione>
  Then <esito osservabile>
- Given ...
  When ...
  Then ...

**Fuori scope**: cosa non fa questa storia.

**Dipendenze**: ticket, design, dati o servizi esterni.

**Note tecniche**: solo se cambiano la soluzione (preferenza front-end statica per le web app).

**Definition of Done**
- [ ] Criteri di accettazione verificati
- [ ] Test aggiunti o aggiornati
- [ ] Accessibilità e mobile controllati
- [ ] Nessun dato personale o segreto nel ticket
```

## Regras

1. Um objetivo por história. Se aparecer « e », avalia dividi-la.
2. Os critérios são observáveis de fora, não detalhes de implementação.
3. Sem estimativas inventadas: se faltar um dado, escreve « a estimar » e porquê.
4. A prioridade e o estado são decididos pela plataforma, não pelo texto da história.
5. No Linear usa os project existentes; se faltar o project, propõe-o ao Orchestratore em vez de abrir um ticket órfão.

## Verificação

Um tester consegue seguir os critérios tal como estão escritos e dar PASS ou FAIL sem
pedir esclarecimentos.
