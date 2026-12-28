---
name: Template User Story
description: "Template partagé pour écrire des User Story cohérentes sur Linear, Jira
  ou Notion : titre, rôle, objectif, valeur, critères d'acceptation Given/When/Then,
  dépendances et Definition of Done. Utilise-le quand tu dois créer ou réviser un
  ticket de backlog."
---

# Template User Story

## Résultat

Chaque histoire a la même forme, est testable et tient dans un seul ticket. Ça vaut pour
l'analyste fonctionnel, le code reviewer et quiconque ouvre un ticket.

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

## Règles

1. Un objectif par histoire. Si « et » apparaît, envisage de la scinder.
2. Les critères sont observables de l'extérieur, pas des détails d'implémentation.
3. Pas d'estimations inventées : s'il manque une donnée, écris « à estimer » et pourquoi.
4. La priorité et le statut sont décidés par la plateforme, pas par le texte de l'histoire.
5. Sur Linear, utilise les project existants ; si le project manque, propose-le à Orchestratore au lieu d'ouvrir un ticket orphelin.

## Vérification

Un tester peut suivre les critères tels qu'ils sont écrits et donner PASS ou FAIL sans
demander de clarification.
