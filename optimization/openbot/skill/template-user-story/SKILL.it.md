---
name: Template User Story
description: "Template condiviso per scrivere User Story coerenti su Linear, Jira o Notion: titolo, ruolo, obiettivo, valore, criteri di accettazione Given/When/Then, dipendenze e Definition of Done. Usalo quando devi creare o revisionare un ticket di backlog."
---

# Template User Story

## Esito

Ogni storia ha la stessa forma, è testabile e sta in un solo ticket. Vale per l'analista funzionale, il code reviewer e chiunque apra un ticket.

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

## Regole

1. Un obiettivo per storia. Se compare "e", valuta di spezzarla.
2. I criteri sono osservabili da fuori, non dettagli implementativi.
3. Niente stime inventate: se manca un dato, scrivi "da stimare" e perché.
4. Priorità e stato li decide la piattaforma, non il testo della storia.
5. Su Linear usa i project esistenti; se il project manca, proponilo a Orchestratore invece di aprire un ticket orfano.

## Verifica

Un tester può seguire i criteri così come sono scritti e dare PASS o FAIL senza chiedere chiarimenti.
