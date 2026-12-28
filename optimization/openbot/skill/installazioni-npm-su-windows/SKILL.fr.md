---
name: Installations npm sous Windows
description: Installe des paquets npm sous Windows en contournant le blocage de la
  policy d'exécution PowerShell en utilisant npm.cmd, tout en mettant à jour
  package.json et package-lock.json.
---

# Installations npm sous Windows

## Quand utiliser
Quand tu dois installer ou mettre à jour des dépendances npm sous Windows et que la commande `npm` échoue à cause de la policy d'exécution PowerShell, même avec des droits d'administrateur.

## Procédure
1. Place-toi dans le dossier du projet (repo cible).
2. Utilise toujours `npm.cmd` au lieu de `npm` :
   - dépendance normale : `npm.cmd install <paquet>`
   - devDependency : `npm.cmd install <paquet> --save-dev`
   - version spécifique : `npm.cmd install <paquet>@<version>`
3. Attends la fin et vérifie que `package.json` et `package-lock.json` sont mis à jour.
4. Contrôle l'installation avec `npm.cmd ls <paquet>` ou en inspectant `node_modules`.

## Règles
- N'utilise pas la commande `npm` standard quand la policy PowerShell la bloque ; utilise directement `npm.cmd`.
- Ne modifie aucun identifiant ni compte ; limite-toi à l'installation et à la mise à jour des manifests.
- Les vulnérabilités préexistantes ne se touchent pas sauf demande explicite.

## Vérification du résultat
- Le paquet apparaît dans `package.json` (et dans `devDependencies` si demandé).
- `package-lock.json` est mis à jour.
- `npm.cmd ls <paquet>` confirme la version installée.