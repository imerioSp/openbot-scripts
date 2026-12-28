---
name: QA mobile navigateur
description: Teste une web app dans le navigateur sur des viewports mobiles (iPhone 14 et Pixel 7) et sur des pliables (Android et iPhone), avec matrice de résultats et preuves. Utilise-le pour la QA mobile sur preview/staging, pour contrôler la mise en page, les menus, les formulaires, les liens, la console et l'accessibilité de base.
---

# QA mobile navigateur

## Quand l'utiliser
- Avant un go-live ou après un déploiement, pour vérifier une web app sur mobile.
- Dans un tour de QA hebdomadaire sur plusieurs projets (matrice de résultats par projet).
- Quand il faut savoir si une page casse sur un petit viewport, si un menu ou un formulaire fonctionne au tactile, et si le contraste ou les cibles tactiles sont conformes.

Uniquement des environnements de test ou de staging. Jamais la production. Si un test peut créer des données réelles, arrête-toi et signale-le.

## Profils (px CSS, supposé approximatif tant qu'il n'est pas vérifié)
Classiques :
- iPhone 14 : 390x844, deviceScaleFactor 3
- Pixel 7 : 412x915, deviceScaleFactor 2.625

Pliables (toujours, en plus des classiques) :
- Galaxy Z Fold6 fermé 323x792 ; ouvert 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold ouvert 692x717
- iPhone Duo fermé ~466x678 ; ouvert ~626x890 (déduit de la résolution native /3, non vérifié)

Dans le report, indique toujours quels pliables tu as essayés et s'ils sont exacts ou approximés. Si un profil est inconnu, déclare-le.

## Outils
- `openbot_browser.open` pour ouvrir la page ; un onglet par appareil.
- `set_environment` avec width, height et deviceScaleFactor : ne change que le viewport, le schéma de couleurs et le reduced motion, pas le user agent ni le moteur.
- `snapshot` + `click`/`type`/`press`/`scroll` pour les actions ; `run_script` pour les séquences connues ; `evaluate` pour les contrôles ciblés (overflow, éléments couverts ou tronqués, cible <44 px, erreurs JS). Préfère evaluate/run_script à plusieurs snapshot : un snapshot par étape.
- `achander` (/data/.local/bin/achander) pour le contraste et un audit WCAG 2.2 rapide : `achander pair "#999" "#fff"` pour un contraste, `achander audit --file pagina.html` ou `--url https://...` pour une page. Complète axe-core et Lighthouse.
- `screenshot` avec `save: true` pour les preuves.

## Contrôles
1. Mise en page : overflow horizontal, éléments couverts ou tronqués, texte et CTA utilisables.
2. Menus : ouverture/fermeture, ancres, fonctionnement au tactile.
3. Formulaires : label, champs, erreurs, envoi sans données réelles.
4. Liens : atteignabilité et destinations (pas de liens morts ni de redirections inattendues).
5. Console : erreurs et warning nouveaux.
6. Accessibilité de base : `lang`, H1, images avec alt, contraste (`achander`), cible tactile >=44 px, ordre de tabulation.

## Output
Matrice : `profil | résultat (pass/fail/à vérifier) | problème | preuve`. Distingue vérifié et suspecté. Sauvegarde aussitôt dans `/data/OpenBot/Shared/giro-test-settimanale/<projet>-mobile-qa.md`.

## Limites à déclarer
- C'est Chromium : ni Safari/WebKit ni un appareil réel. `set_environment` ne change ni le user agent ni le moteur. Pour un vrai Safari il faut WebKit (voir la skill `emulazione-safari-iphone`), et même là ce n'est pas le vrai Safari iOS.
- Le tactile, les gestes, les permissions et les comportements iOS natifs ne sont pas couverts.
- Device farm payante ou émulateur Android : propose-les seulement à l'utilisateur, ne les utilise pas sans ok.

## Durées et règles du tour
- Maximum 10 minutes par projet ; puis ferme les onglets et passe au suivant.
- Page qui ne répond pas dans les 30 s : ferme l'onglet, marque « non atteignable » et continue.
- Un projet bloqué n'arrête pas le tour.
- Saute les projets dont la matrice du jour est déjà complète (reprise après interruption).
- Ne demande pas de confirmations et n'attends pas d'input.
- Si un test crée des données réelles : arrête-toi et signale-le.