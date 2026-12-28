---
name: Déplacer le stockage OpenBot
description: "Déplace le stockage OpenBot sur un autre disque de façon sécurisée :
  ferme les processus, vérifie la copie, renomme l'ancien dossier et crée une
  junction, en confirmant le chemin réel avant d'annoncer le résultat."
---

# Déplacer le stockage OpenBot

## Procédure
1. **Vérifie la copie.** Copie les données sur le nouveau disque avec `robocopy $old $new /E /XD .venv node_modules` après avoir défini `$old = Join-Path $env:USERPROFILE 'OpenBot'` et `$new = 'F:\OpenBot'`. N'exclus que des caches recréables. Vérifie le code de sortie : `<8` c'est réussi, `>=8` non. Compare le nombre et la taille des fichiers. Décision : s'il manque des fichiers ou si le code est `>=8`, ne renomme pas ; refais la copie. Règle : une copie incomplète cause une perte de données, car après le changement l'ancien chemin n'est plus lu.
2. **Ferme les processus.** Exécute `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue`. Ferme OpenBot de l'extérieur (Quitter) et attends au moins 30 secondes. Décision : si le processus courant est `opencode` ou `OpenBot`, ne continue pas depuis l'intérieur ; la session tomberait avant le changement. Fais exécuter les étapes par un script externe ou au redémarrage. Règle : les fichiers ouverts bloquent le renommage et la junction.
3. **Contrôle l'état.** Exécute `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p`. Décision : si c'est déjà une junction vers le nouveau chemin, arrête-toi ; si `OpenBot.old` existe, vérifie que c'est un backup ; si le nouveau chemin n'existe pas ou est vide, arrête-toi.
4. **Renomme l'ancien dossier.** Exécute `Rename-Item $p 'OpenBot.old'`. Si tu reçois Access Denied, reviens au pas 2 : un processus tient encore les fichiers ouverts.
5. **Crée la junction.** Exécute `New-Item -ItemType Junction -Path $p -Target $new`. Règle : utilise une junction, pas une copie normale, pour que le chemin Windows reste valide et que les données restent sur le nouveau disque.
6. **Vérifie le chemin réel.** Exécute `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` et compare avec `$new`. Règle : ne déclare pas le changement fait seulement parce que la commande n'a pas donné d'erreur ; la copie peut être incomplète ou le chemin peut encore être un dossier normal.
7. **Rouvre et valide.** Ouvre OpenBot et vérifie les chats, les agents, les mémoires, les downloads et Shared. Supprime le backup seulement après, avec `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Mets à jour les références.** Cherche l'ancien chemin dans les scripts, les configurations et les variables d'environnement, et remplace-le par le nouveau. Règle : une vieille référence ramène les données sur le disque local et crée deux copies divergentes.

## Comment l'utilisateur veut le résultat
Réponds en italien, en un seul message court : **Chemin actif**, **Données réelles**, **Résultat de la vérification**. Si quelque chose est bloqué, dis-le clairement et indique le pas suivant.

## Vérification finale
- `LinkType` est `Junction` et `Target` est le nouveau chemin.
- Nombre et taille des fichiers cohérents entre le backup et le nouveau chemin.
- OpenBot se rouvre et voit les chats, agents, mémoires et downloads.
- Aucun processus ni script n'utilise encore l'ancien chemin.
