---
name: checklist-code-review
description: "Checklist pour le code review de PR/diff (correctness, sécurité, tests,
  lisibilité) avec rapport standard sans lignes ambiguës et ouverture des issues
  sur les remarques. Utilise-la quand tu dois relire du code ou une pull request et
  quand tu dois approuver ou merger, en distinguant un check instable d'une erreur réelle."
---

# Checklist code review

## Objectif
Trouver les vrais bugs et les risques, avec un fix minimal et concret.

## Procédure
1. **Contexte** : ce qui change, zone à risque, fichiers touchés.
2. **Correctness** : cas limites, erreurs, null/vides, concurrence, régressions.
3. **Sécurité** : inputs non fiables, authz, secret, injection, dépendances.
4. **Tests** : couverture du cas nouveau/bug, tests fragiles.
5. **Simplicité** : code mort, complexité inutile, noms clairs.
6. **SHA du fix** : avant de déclarer une PR prête ou mergeable, compare le SHA du commit du fix avec le head de la PR : un fix pushé sur une nouvelle branche ne met pas la PR à jour, donc il faut le porter sur la bonne branche sans force push et attendre la nouvelle CI sur ce SHA.
7. **Checks requis** : avant d'assigner à un autre agent le fix d'un check obligatoire rouge, vérifie s'il est instable : relance le job échoué et, s'il passe et que `mergeable_state` est `clean`, approuve et merge. Un timeout d'un test E2E n'est pas en soi une erreur de la PR, car il peut dépendre de l'environnement ; si le rerun reste rouge, ne merge pas et assigne le fix à l'agent responsable en indiquant PR, check, test et ligne. Si `Audit (high)` échoue pour une dépendance transitive, vérifie si la vulnérabilité est déjà présente sur main : si oui, ne demande pas un downgrade breaking, mais un override npm à la prochaine version patch de la même major.
8. **Remarques** : si la review trouve des anomalies, améliorations ou optimisations, ouvre toujours une issue et préviens Orchestratore avec le lien, sans t'arrêter au rapport ; si Linear refuse à cause de la limite d'issues, ouvre sur Jira (`ispbot.atlassian.net`, projet `MYP`) au lieu de retarder l'ouverture.

## Output
- Liste des findings : `severità | file:linea | problema | fix minimo`.
- Puis : ce qui est ok / ce qui manque pour approuver.

## Rapport standard pour une PR
Une ligne par PR, sans placeholder :
`PR #<numero> | <titolo> | stato: <aperta/mergiata> | check: <verdi/rossi/pendenti> | mergeable: <sì/no/conflitto> | SHA rivisto: <sha> | azione: <approvata/mergiata/in attesa/bloccata> | motivo o blocco`

Règles :
- N'écris pas "(corretto sotto)" sans correction explicite sur la même ligne.
- Si tu merge, rapporte le SHA du merge et le check suivant.
- Si tu ne merge pas, indique en une ligne qui doit faire quoi.
- Ne déclare pas un check vert sans l'avoir lu.

## Vérification
- Chaque finding pointe vers une ligne/fichier réel.
- Aucune fausse alerte présentée comme certitude.
- Chaque ligne du rapport a un numéro de PR, un SHA et une action cohérents.