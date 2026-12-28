---
name: User Story Template
description: "Shared template for writing consistent User Stories on Linear, Jira, or Notion: title, role, goal, value, Given/When/Then acceptance criteria, dependencies, and Definition of Done. Use it when you need to create or review a backlog ticket."
---

# User Story Template

## Outcome

Every story has the same shape, is testable, and fits in a single ticket. It applies to the functional analyst, the code reviewer, and anyone opening a ticket.

## Format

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

## Rules

1. One goal per story. If "and" appears, consider splitting it.
2. The criteria are observable from the outside, not implementation details.
3. No invented estimates: if a figure is missing, write "to be estimated" and why.
4. Priority and status are decided by the platform, not by the story text.
5. On Linear use existing projects; if the project is missing, propose it to Orchestratore instead of opening an orphan ticket.

## Verification

A tester can follow the criteria exactly as written and give PASS or FAIL without asking for clarification.