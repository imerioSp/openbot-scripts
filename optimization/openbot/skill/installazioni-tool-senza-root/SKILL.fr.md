---
name: Installation d'outils sans root
description: Installe des outils et paquets sur un serveur sans root avec micromamba
  dans l'espace utilisateur et des wrappers dans un dossier déjà dans le PATH.
  Utilise-la quand sudo manque ou n'est pas disponible et qu'il faut des outils
  comme poppler, qpdf, ghostscript, zip, Java ou epubcheck.
---

## Procédure

1. **Vérifie les privilèges.** Exécute `id -u` et `command -v sudo`. Si tu n'es pas root et que `sudo` manque ou ne fonctionne pas, procède uniquement dans l'espace utilisateur. Règle : ne propose ni ne tente `sudo apt install` quand sudo n'existe pas, car cela échoue et fait perdre du temps.

2. **Choisis les dossiers de destination.** Garde les environnements sous un dossier dédié (ex. `/data/tools`) et les binaires exposés dans un dossier déjà dans le `PATH` (ex. `/data/.local/bin`). Vérifie avec `echo "$PATH"` et crée les dossiers manquants avec `mkdir -p`. Règle : ne fais pas `export PATH=...` dans une session, car cela ne survit pas à la session suivante.

3. **Installe ou réutilise micromamba.** S'il n'y en a pas, télécharge le binaire statique (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) et mets-le dans `/data/.local/bin`, pour qu'il soit atteignable sans activation. Règle : micromamba ne nécessite pas root, contrairement à apt.

4. **Crée un environnement par famille d'outils.** Exemple : `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Règle : n'installe pas dans le base, car un paquet cassé compromet tous les autres.

5. **Expose les commandes.** Pour chaque binaire nécessaire, crée un wrapper ou un symlink dans `/data/.local/bin` pointant vers l'exécutable de l'environnement (ex. via `micromamba run -p /data/tools/pdfenv <cmd>` ou chemin absolu). Règle : dans les wrappers définis les variables nécessaires (ex. `JAVA_HOME`), car les outils standalone ne trouvent souvent pas l'interpréteur.

6. **Gère les outils standalone.** Pour les programmes distribués comme archives (ex. epubcheck) : décompresse sous `/data/tools/<nom>` et crée un wrapper dans `/data/.local/bin` qui invoque le script ou le jar avec l'interpréteur de l'environnement. Règle : ne copie pas le jar seul, car il perd les bibliothèques de support qui l'accompagnent.

7. **Vérifie chaque outil avant de déclarer l'installation terminée.** Exécute l'option de version propre à chacun (`--version`, `-v`, `-version`). Règle : capture aussi stderr et vérifie le code de sortie, car beaucoup d'outils affichent la version sur stderr ou sortent avec un code non nul.

8. **Fais un test fonctionnel minimal.** Ex. `pdfinfo` sur un PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` sur un EPUB valide. Règle : la simple présence du binaire ne prouve pas que les bibliothèques partagées sont résolues.

9. **Documente.** Note dans `AGENTS.md` ou dans un README les chemins de l'environnement, les wrappers créés et la commande de vérification, pour que les sessions suivantes ne répètent pas la découverte.

## Format du résultat

- Réponds en italien, de manière concise.
- Avant chaque modification, explique en une ligne ce que tu feras.
- Énumère les outils installés avec chemin et version vérifiée.
- Signale ce qui manque ou ce qui requiert quand même une action système, sans demander d'installations système.
- N'affiche aucune clé, aucun token ni aucun secret.

## Vérification finale

- `command -v <outil>` résout dans `/data/.local/bin`.
- `<outil> --version` (ou l'option équivalente) renvoie la version attendue.
- Une commande réelle représentative fonctionne (ex. générer ou valider un fichier).
- En rejouant les commandes dans un nouveau shell, l'outil reste atteignable, signe que le PATH persistant et les wrappers sont corrects.