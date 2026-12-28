---
name: Mises à jour de paquets Python sûres
description: "Mettez à jour en toute sécurité les paquets Python partagés :
  cartographiez les contraintes amont, ne mettez à jour que s'ils restent
  compatibles, restaurez immédiatement en cas de casse et terminez avec des
  imports et un pip check propres. Si un paquet apparaît installé mais incomplet,
  réinstallez le paquet complémentaire qui contient les fichiers. Utilisez-la
  quand l'utilisateur approuve la mise à jour ou la réparation de paquets Python installés."
---

# Mises à jour de paquets Python sûres

## Procédure

1. **Délimitez le périmètre.** Vérifiez l'environnement en usage (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) et tenez la liste des paquets approuvés par l'utilisateur. Travaillez sur l'environnement utilisateur ou le virtualenv de l'application.
   - Jamais `sudo` ni paquets système, sauf demande explicite.
   - Un paquet à la fois : ainsi vous savez lequel a causé un problème.

2. **Photographiez l'état actuel.** Enregistrez le freeze dans un dossier temporaire approuvé : `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. Pour chaque candidat, exécutez `python3 -m pip show <pkg>` et notez la version, `Requires` et `Required-by`.
   - La version exacte notée est le point de restauration : sans elle, le rollback est une devinette.

3. **Cartographiez les contraintes.** Exécutez `python3 -m pip check` pour voir les conflits déjà présents. Pour chaque candidat, lisez les paquets qui le requièrent et leurs limites : `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` sur les dépendants.
   - Si un dépendant fixe une limite supérieure incompatible, ne mettez pas à jour : signalez le blocage et attendez.

4. **Essayez à sec.** Exécutez `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` et lisez la liste des paquets et versions qui seraient touchés, y compris les traînés.
   - Si le dry-run toucherait aussi des paquets non approuvés, arrêtez-vous et demandez confirmation.
   - Avant de mettre à jour une bibliothèque utilisée par une application, vérifiez les imports de son code (ex. `Icon` depuis `mcp.types`) : si le code utilise l'API de la version installée, ne la mettez pas à jour et déclarez qu'elle reste à cette version.

5. **Mettez à jour.** Exécutez `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>`, après avoir expliqué en une ligne ce que vous êtes sur le point de changer.

6. **Vérifiez après chaque mise à jour.**
   - `python3 -m pip check`
   - importez chaque module aval listé dans `Required-by` : `python3 -c "import <module>; print(<module>.__version__)"`
   - exécutez un test minimal de la fonction qui utilise le paquet (une commande courte de l'application ou un script de quelques secondes)
   - si l'application tourne, vérifiez les logs pour de nouveaux traceback
   - Ne passez pas au paquet suivant tant que ces contrôles ne passent pas.

7. **Réparez les installations incomplètes.** Si un paquet semble installé mais des fichiers manquent (ex. `fastmcp` sans `fastmcp/__init__.py`), identifiez le paquet complémentaire qui les contient (ex. `fastmcp-slim`) et réinstallez les deux avec `uv` dans le même environnement.
   - Les imports qui passent ne suffisent pas : après la réparation, retestez le vrai lancement de l'app ou du serveur et le test complet, puis vérifiez la version résultante des paquets concernés.

8. **Restaurez dès la première erreur.** Si les imports, les tests ou `pip check` échouent, réinstallez immédiatement la version précédente : `python3 -m pip install '<pkg>==<version-précédente>'`, puis répétez les contrôles de l'étape 6.
   - Ne laissez pas l'environnement cassé pour « voir s'il se répare ».
   - Si la restauration ne suffit pas, réinstallez les paquets touchés par le freeze enregistré et signalez l'incident.

9. **Terminez par la vérification globale.** `python3 -m pip check` doit être propre, tous les modules principaux doivent importer et, s'il existe une commande de lancement, exécutez-la quelques secondes. Supprimez les fichiers temporaires créés, en conservant le freeze s'il peut servir.

## Comment livrer le résultat
- Tableau court : paquet, version précédente → nouvelle (ou restaurée), résultat.
- Une ligne pour chaque paquet bloqué, avec le motif (ex. « requiert < X ») et quand il pourra être mis à jour.
- Concluez avec le résultat final : `pip check` propre et modules importés sans erreurs.

## Règles
- Ne montrez jamais de clés ou de secrets, même quand les paquets concernent des fournisseurs.
- Ne désinstallez ni ne supprimez d'environnements pour résoudre un conflit : mettez à jour, réinstallez ou restaurez.
- Un saut de version majeure est un changement séparé : demandez l'approbation avant de l'appliquer.
