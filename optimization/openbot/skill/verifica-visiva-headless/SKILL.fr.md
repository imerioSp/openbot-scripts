---
name: Vérification visuelle headless
description: Effectue une vérification visuelle (screenshot, layout, clic) dans les
  exécutions automatiques quand le navigateur headless est absent. Utilise-la dans une
  routine ou un job sans utilisateur, quand il faut contrôler une page mais qu'il est
  signalé « aucun navigateur headless disponible ».
---

# Vérification visuelle headless

Objectif : contrôler vraiment une page dans une exécution automatique, ou dire clairement
que ce n'a pas été possible.

## Avant d'abandonner

1. Cherche les navigateurs déjà présents sur la machine : `ls /data/OpenBot/Shared/ms-playwright` et `which google-chrome chromium chromium-browser`.
2. Définis le chemin partagé au lieu de retélécharger :
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   Si Playwright est installé, réessaie avec `npx playwright screenshot <url> out.png` ou un script court.
3. Dans une session interactive, préfère les tool `openbot_browser` (open, snapshot, screenshot) : ils ont le profil déjà accessible.
4. Dans une routine sans navigateur : essaie la ligne de commande ; s'il manque encore, arrête-toi sur une vérification statique (HTML/CSS, liens, texte) et déclare que la vérification visuelle n'a pas été faite.

## Règles

- N'installe pas de navigateur ou de paquet dans une routine sans approbation : c'est un téléchargement lourd.
- Ne dis pas « page vérifiée » si tu n'as pas un screenshot ou un DOM réel.
- Enregistre le screenshot dans un fichier avec un chemin clair et joins le fichier au rapport quand tu peux.
- Une erreur de sandbox ou de certificat se rapporte, elle ne se contourne pas.

## Vérification

- Le fichier du screenshot existe, s'ouvre et montre la page attendue.
- Le rapport dit : l'URL, ce qui était visible, le fichier du screenshot, ou le motif exact pour lequel ce n'a pas été possible.
