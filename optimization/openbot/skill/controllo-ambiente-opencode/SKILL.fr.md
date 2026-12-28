---
name: vérification-de-l'environnement-opencode
description: Effectue un contrôle de base de l'environnement OpenCode (Python, Node, npm,
  versions d'OpenCode et de git, clés des providers, outils disponibles) sans rien installer,
  puis corrige les problèmes mineurs comme des alias manquants ou un modèle par défaut absent.
  Utilise-le quand tu dois vérifier l'état de l'environnement ou résoudre de petits problèmes
  de configuration.
---

## Procédure

1. **Récolte les versions** : exécute `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` et note la plateforme et l'architecture.
   - Règle : vérifie `command -v python` séparément ; s'il manque mais que `python3` existe, note seulement l'alias manquant, pas un problème de Python.
2. **Contrôle les clés des providers** : lis `opencode.json` et vérifie que chaque provider configuré a sa clé présente, sans l'afficher.
   - Règle : un `opencode auth list` vide n'est pas une panne si les clés sont dans le fichier de configuration.
3. **Vérifie les modèles** : pour openrouter et groq, ne te fie pas aux listes du fichier, car les modèles viennent du catalogue dynamique ; confirme chaque provider avec un appel réel.
4. **Liste les outils disponibles** : outils du harness et serveurs MCP actifs ; signale ceux attendus mais absents.
5. **Contrôle les ressources** : espace disque et RAM disponible, seulement si demandé ou utile pour expliquer un problème.
6. **Résume** : liste brièvement les problèmes trouvés, en distinguant les bloquants et les mineurs ; en mode vérification seule, ne change rien.

## S'il faut corriger des choses

7. **Explique d'abord** : une ligne sur ce que tu changeras ; ne touche pas aux données ou aux fichiers sans nécessité.
8. **Sauvegarde** : copie `opencode.json` dans un fichier `.bak` avant chaque modification.
9. **Alias `python`** : s'il manque et que `python3` existe, crée-le (p. ex. lien symbolique dans un répertoire du PATH) au lieu d'installer un autre Python.
10. **Modèle par défaut** : définis le modèle choisi dans `opencode.json`, puis lance un test de démarrage d'OpenCode.
11. **Confirme les providers** : refais un appel réel ; si le provider répond, ne réauthentifie pas.
12. **Résume les points résolus**, un par ligne, avec ce qui était cassé et comment tu l'as vérifié.

## Résultat attendu

- Format : une courte liste en français avec les versions, les providers et les outils ; puis les problèmes ; puis, après les corrections, les points résolus.
- Vérification : `python --version` répond, OpenCode démarre avec le modèle par défaut, chaque provider a répondu à un appel réel.
- N'affiche ni ne déplace de clés ou de secrets.
