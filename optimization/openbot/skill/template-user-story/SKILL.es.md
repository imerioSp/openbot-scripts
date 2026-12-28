---
name: Template User Story
description: "Plantilla compartida para escribir User Story coherentes en Linear, Jira
  o Notion: título, rol, objetivo, valor, criterios de aceptación Given/When/Then,
  dependencias y Definition of Done. Úsala cuando debas crear o revisar un ticket de
  backlog."
---

# Template User Story

## Resultado

Cada historia tiene la misma forma, es testeable y cabe en un solo ticket. Vale para el
analista funcional, el code reviewer y cualquiera que abra un ticket.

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

## Reglas

1. Un objetivo por historia. Si aparece « y », valora partirla.
2. Los criterios son observables desde fuera, no detalles de implementación.
3. Ninguna estimación inventada: si falta un dato, escribe « por estimar » y por qué.
4. La prioridad y el estado los decide la plataforma, no el texto de la historia.
5. En Linear usa los project existentes; si falta el project, propónlo a Orchestratore en vez de abrir un ticket huérfano.

## Verificación

Un tester puede seguir los criterios tal como están escritos y dar PASS o FAIL sin pedir
aclaraciones.
