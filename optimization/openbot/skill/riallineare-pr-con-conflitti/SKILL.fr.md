---
name: Riallineare PR con conflitti
description: "Réaligne une pull request en conflit avec main : merge de main dans la branche, résolution du code, de la documentation et du lockfile, régénération de la baseline PDF et revérification complète avant de repush. Utilise-la quand une PR a mergeable_state dirty, quand les checks ne partent pas à cause de conflits ou quand la branche est restée en retard."
---

# Réaligner une PR avec des conflits

## Objectif

Amener une PR en conflit à un état mergeable : branche alignée sur `main`, conflits résolus sans perdre de travail, checks verts sur le head mis à jour.

## Workflow

1. **État réel avant de toucher quoi que ce soit**
   - Lis la PR (numéro, head, base, `mergeable_state`) et les checks requis.
   - `git fetch origin` et vérifie combien de commits elle est en retard : `git log --oneline HEAD..origin/main`.
   - Si la branche est déjà en retard sur main mais sans conflits, fais d'abord l'update branch depuis l'UI/API et passe à la vérification.

2. **Prépare un clone propre**
   - Travaille sur un clone du repo, pas sur les dossiers du workspace.
   - `git checkout <branch>` et `git merge origin/main` (pas de rebase sur des branches partagées déjà ouvertes en PR, sauf demande explicite : le rebase exige un force push).

3. **Résous un conflit à la fois**
   - Code : comprends l'intention des deux parties (`git log`/blame sur les blocs) et garde la sémantique, pas seulement la syntaxe. Si main a renommé quelque chose, converge vers le nom de main et mets à jour les call site.
   - Documentation et texte : garde les deux ajouts s'ils ne se contredisent pas.
   - Lockfile et fichiers générés : ne les résous pas à la main. Régénère-les avec le package manager du repo et vérifie que le diff ne touche que le lockfile.
   - Si un fichier est binaire ou généré (baseline PDF, snapshot) : régénère-le avec le script du repo, ne fusionne pas le binaire.

4. **Revérification complète**
   - Lint, typecheck, unit, build locaux.
   - Tests d'intégration/E2E que le repo exige.
   - Régénère la baseline PDF/snapshot s'il existe un script dédié et vérifie le diff : il doit contenir uniquement les modifications attendues.
   - Répète les checks que la CI obligatoire exécute, pour que la PR ne repasse pas en rouge.

5. **Push et attente**
   - Push normal (`git push`), sans force push si non autorisé.
   - Attends les nouveaux checks sur le head mis à jour : les checks obligatoires valent sur le merge commit mis à jour, pas sur l'ancien.
   - Mets à jour la PR/le responsable avec : PR, conflits résolus, fichiers touchés, résultat des checks.

## Règles

- Jamais de force push, jamais de merge ni de fermeture de la PR sans ok explicite du titulaire.
- Si le conflit porte sur une logique que tu ne connais, arrête-toi, rapporte les fichiers et demande au responsable du code : mieux vaut un blocage clair qu'une résolution inventée.
- Rapporte : numéro de PR, résultat, sha, motif du blocage s'elle reste bloquée.

## Vérification de succès

La PR est `mergeable`, les checks obligatoires sont verts sur le dernier head et le diff par rapport à main ne contient que le travail voulu.
