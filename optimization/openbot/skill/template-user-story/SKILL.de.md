---
name: Template User Story
description: "Gemeinsame Vorlage für konsistente User Stories in Linear, Jira oder
  Notion: Titel, Rolle, Ziel, Wert, Akzeptanzkriterien Given/When/Then, Abhängigkeiten
  und Definition of Done. Nutze sie, wenn du ein Backlog-Ticket erstellen oder
  revidieren musst."
---

# Template User Story

## Ergebnis

Jede Story hat dieselbe Form, ist testbar und passt in ein einzelnes Ticket. Gilt für den
Fachanalysten, den Code-Reviewer und jeden, der ein Ticket eröffnet.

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

## Regeln

1. Ein Ziel pro Story. Taucht « und » auf, prüfe das Aufteilen.
2. Die Kriterien sind von außen beobachtbar, keine Implementierungsdetails.
3. Keine erfundenen Schätzungen: fehlt ein Wert, schreibe « zu schätzen » und warum.
4. Priorität und Status entscheidet die Plattform, nicht der Story-Text.
5. Nutze in Linear die vorhandenen Projects; fehlt ein Project, schlage es Orchestratore vor, statt ein verwaistes Ticket zu eröffnen.

## Überprüfung

Ein Tester kann die Kriterien genau wie geschrieben verfolgen und PASS oder FAIL geben,
ohne Rückfragen.
