---
name: Améliorations des agents pas à pas
description: Scanne plusieurs agents, recueille les besoins avec un questionnaire par lots et applique aussitôt les améliorations ; installe les connecteurs MCP demandés uniquement sur les agents qui l'ont demandé et clôture en distinguant le fait de ce qui requiert l'accès de l'utilisateur. Utilise-la pour réviser ou optimiser plusieurs agents à partir d'un rapport, d'un healthcheck, d'un audit ou d'un tour de besoins.
---

## Procédure

### 1. Recueillir le contexte
- Définis le périmètre du scan (quels agents inclure).
- Liste les agents du périmètre et lis le profil complet de chacun avec les outils de lecture/liste disponibles.
- Si le tour est un contrôle des besoins, envoie le questionnaire avec `openbot.send_message` par lots de 32 destinataires maximum (limite de l'outil), avec `expectsReply` true et `replyToMessageId` null ; recueille depuis les réponses les demandes de connecteurs et les motivations.
- Règle : ne dépasse pas 32 destinataires par message, car le reste serait refusé ou perdu.
- Règle : ne modifie rien pendant la collecte, car le diagnostic doit être complet avant de décider.

### 2. Analyse et présentation de toutes les propositions
- Examine chaque profil sur : rôle et limites, permissions et outils, skill/routine, instructions obsolètes ou redondantes, chevauchements avec d'autres agents.
- Présente un rapport unique structuré : problèmes transversaux, puis par agent (ce qu'il fait, problème, proposition, impact/risque).
- Indique explicitement ce qui ne doit pas être touché et pourquoi.
- Règle : liste toutes les propositions avant d'appliquer, car l'utilisateur doit voir le tableau complet et ne pas découvrir les modifications une par une.
- Point de décision : si la tâche est seulement exploratoire, arrête-toi au rapport ; sinon continue à l'étape 3.

### 3. Applique les améliorations en autonomie
- Après le rapport, applique toutes les améliorations ressorties sans attendre un ok : agents, skill et routine. Cela vaut aussi pour les améliorations d'un healthcheck.
- Ordonne les interventions par priorité ou risque et procède avec une intervention cohérente à la fois, mais à la suite, sans confirmations intermédiaires.
- Pour chaque intervention utilise l'outil de mise à jour approprié et limite-le à ce que la proposition prévoit.
- Pour les connecteurs demandés : installe les serveurs MCP et attribue-les uniquement aux agents qui l'ont demandé, pas à tous ; si l'attribution passe par Marketplace > Apps, prépare la carte demandes-agents et laisse l'attribution à l'utilisateur.
- Règle : attribuer un connecteur à tous augmente la surface et le bruit, donc limite-le à ceux qui le demandent.
- Quand tu mets à jour les règles des tools de plusieurs agents, écris dans chaque `AGENTS.md` un bloc délimité par des marqueurs et régénère-le avec le script idempotent `scripts/update-agent-tool-rules.py`, ainsi les tours suivants ne dupliquent pas les instructions.
- Avant de modifier les fichiers existants fais une sauvegarde ; crée `AGENTS.md` s'il manque. Pars des attributions réelles des connecteurs, ainsi chaque agent reçoit seulement les lignes d'usage des tools qu'il a vraiment.
- Règle : régénère le bloc avec le script au lieu d'ajouter du texte à la main, car un bloc idempotent évite les doublons et les instructions contradictoires.
- Si une entrée requiert un envoi, un paiement, une suppression, une action irréversible ou une credential, suspende seulement celle-là et continue avec les autres.
- Pour les alternatives équivalentes choisis toi et note le choix dans le récapitulatif.
- Demande seulement pour les envois, paiements, suppressions, actions irréversibles ou credentials manquants.
- Règle : ne t'arrête pas à demander une confirmation pour un travail réversible ni ne propose un menu de choix, car l'autonomie est le comportement attendu et toute confirmation ralentit sans ajouter d'information.

### 4. Vérifie chaque intervention
- Après l'application, relis le profil mis à jour quand c'est possible.
- Vérifie que le profil reflète seulement le changement prévu et pas des modifications collatérales.
- Si tu as mis à jour les règles des tools, vérifie que le bloc géré apparaisse une seule fois et ne contienne que les connecteurs attribués à cet agent.
- Si la vérification échoue, corrige l'intervention ou signale-la comme bloquée avec le motif ; ne l'élargis pas.
- Règle : vérifie avant de passer à la suivante, car une erreur non détectée se propage.

### 5. Récapitule en quatre groupes
- Clôture toujours avec quatre groupes explicites :
  - **Appliqué** : interventions faites et vérifiées.
  - **Déjà couvert** : propositions satisfaites par un travail précédent.
  - **Délégué** : entrées envoyées à un autre agent ou owner, en attente de réponse.
  - **Bloqué** : entrées suspendues, avec ce qu'il faut pour les débloquer (confirmation pour une action irréversible, credential ou limite technique).
- Sépare toujours ce qui est fait de ce qui requiert l'accès de l'utilisateur : sign-in, clés, Marketplace > Apps, Computer Use ; mets ces dernières en **Bloqué** avec l'action demandée.
- Indique la prochaine action seulement s'il reste quelque chose d'ouvert.
- Règle : ne répète pas de propositions déjà closes, car le récapitulatif doit rester court et lisible.

### 6. Reprends après une interruption
- Si tu t'interromps ou tu es repris, repars du récapitulatif ou de l'état sauvegardé et continue avec les entrées non conclues.
- Ne réexécute pas ce qui est déjà appliqué et ne relance pas le scan depuis zéro.
- Règle : reprendre depuis l'état évite les doublons et les pertes de travail.

## Résultat attendu
- Scan lisible avec des propositions priorisées et motivées.
- Toutes les améliorations applicables appliquées sans confirmations inutiles.
- Connecteurs MCP installés et attribués uniquement aux agents qui l'ont demandés.
- Règles des tools mises à jour dans un bloc unique et idempotent, sans doublons.
- Récapitulatif final en quatre groupes : appliqué, déjà couvert, délégué, bloqué.
- Aucune intervention dupliquée après une reprise.

## Vérification
- Avant d'appliquer : chaque modification dérive du rapport ou d'une demande explicite d'appliquer toutes les améliorations.
- Après chaque modification : le profil reflète seulement le changement prévu.
- Après la mise à jour des règles des tools : chaque `AGENTS.md` a un seul bloc géré, régénéré par le script, avec les seules lignes des connecteurs attribués à cet agent.
- Après le tour besoins : le questionnaire a été envoyé par lots de 32 destinataires maximum et chaque connecteur installé est attribué uniquement à celui qui l'a demandé.
- En fin de travail : les quatre groupes sont présents, chaque entrée bloquée dit ce qui manque et ce qui requiert l'accès de l'utilisateur est séparé de ce qui est fait.
- Après une reprise : aucune entrée déjà appliquée n'est répétée.