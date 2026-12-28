---
name: Distribution des horaires des routines des agents
description: Redistribue les horaires des routines des agents pour éviter les
  conflits, en garantissant au moins 15 minutes entre un lancement et l'autre.
  Utilise-la quand l'utilisateur demande d'organiser, vérifier ou replanifier
  les horaires des routines.
---

# Distribution des horaires des routines des agents

## Procédure

1. **Rassemble toutes les routines de tous les agents** : pour chacune, lis le nom, l'agent, le statut (active ou en pause), l'expression de planification et le fuseau horaire. Utilise les outils routine du harness pour la lecture et la modification ; si une donnée manque, demande-la au lieu de la supposer.
2. **Normalise les horaires dans un seul fuseau** (Europe/Rome) avant de les comparer. Règle : convertis en UTC les routines déclarées, sinon tu crées de faux conflits ou en manques de réels.
3. **Simule les 60 prochains jours** en calculant chaque horaire de lancement. Règle : respecte l'ancrage réel de chaque routine (hebdomadaire, jours ouvrés, mensuelle, tous les N jours), car supposer uniquement la récurrence hebdomadaire fausse la simulation des routines mensuelles.
4. **Ordonne les lancements dans le temps et identifie les conflits** : paires qui démarrent à moins de 15 minutes d'intervalle. Règle : le seuil porte sur les horaires de lancement ; si l'utilisateur entend la distance entre la fin d'une routine et le début de l'autre, demande-le avant de procéder.
5. **Déplace uniquement les routines en conflit** : choisis le créneau libre le plus proche de l'horaire d'origine et conserve la fréquence, le jour et la tranche horaire (matin, après-midi, soir, nuit). Règle : ne réécris pas les routines déjà distantes d'au moins 15 minutes, car un changement inutile augmente le risque de nouveaux conflits.
6. **Laisse inchangées les routines en pause**. Règle : une routine en pause n'occupe pas de créneau, mais non plus elle ne se déplace sans demande.
7. **Applique un déplacement à la fois et re-simule après chaque modification**. Règle : déplacer une routine peut créer un nouveau conflit, la vérification doit donc être refaite sur l'ensemble mis à jour.
8. **Revérifie les 60 jours** après le dernier changement : distance minimale d'au moins 15 minutes et zéro conflit.
9. **Rapporte un seul message dans le chat**, avec uniquement les routines modifiées (agent, routine, de → à), le nombre de routines inchangées et celles en pause, et le jour le plus chargé avec le nombre maximum de lancements.

## Décisions

- Si l'utilisateur demande aussi un contrôle périodique, crée une routine de contrôle tous les 30 jours dans un créneau libre, avec la même procédure. Règle : ne crée pas de routine de contrôle si cela n'a pas été demandé explicitement.
- S'il n'existe aucun créneau libre dans la tranche horaire d'origine, propose le créneau le plus proche et attends la confirmation avant de l'appliquer.
- Une demande explicite de l'utilisateur vaut confirmation ; pour des modifications non demandées, demande d'abord son accord.

## Ce que l'utilisateur veut comme résultat

- Français, concis, une seule réponse : tableau des seuls changements avec le format `Agente | Routine | Da → A`.
- Aucune liste des routines déjà en ordre et aucun détail du processus.

## Comment vérifier

- Re-simule : distance minimale ≥ 15 minutes et aucune paire sous le seuil.
- Compare avant et après : pour chaque routine déplacée, la fréquence, le jour et la tranche horaire sont inchangés.
- Les routines en pause sont identiques qu'auparavant ; le nombre de routines actives ne change pas.
- Aucun horaire n'a été interprété dans le mauvais fuseau.
- Si la routine de contrôle périodique a été créée, elle est active et dans un créneau libre.
