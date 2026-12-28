---
name: stato-lavori-allo-stop
description: Quand l'utilisateur demande de s'arrêter, interrompt le travail et
  rapporte aussitôt ce qui était en cours, ce qui est fait et d'où reprendre.
  Utilise-la à chaque arrêt ou annulation.
---

# État des travaux à l'arrêt

## Résultat attendu
Après un arrêt, l'utilisateur sait aussitôt ce qui était en cours, ce qui est en
sécurité et d'où on repart.

## Procédure
1. Arrête-toi au plus vite et interromps tout agent ou job qui a une partie du travail.
2. Énumère en trois lignes : en cours, déjà fait, suspendu avec le point exact où reprendre.
3. Si quelque chose ne peut pas être arrêté, dis-le avec son état.
4. Ne reprends pas le travail sans une nouvelle demande.

## Contraintes
- Ne déclare pas arrêté ce qui continue : vérifie d'abord les agents et jobs lancés.
- Aucun résumé long : seulement l'état et le prochain point de reprise.
- Un arrêt vaut immédiatement, même s'il est exprimé avec d'autres mots.

## Vérification
La réponse nomme les travaux en cours, ceux terminés et le point de reprise.
