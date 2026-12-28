---
name: revisione-testi-legali
description: Relit les brouillons et pages légales (confidentialité, cookies, conditions, contacts, disclaimer) d'un site ou d'un produit numérique, énumère les problèmes par gravité, propose le texte correct prêt à coller et sépare ce qui doit être confirmé par le titulaire ou par un avocat.
---

# Révision de textes légaux (pas un conseil juridique)

## Objectif
Donner une révision concrète d'un texte légal : ce qui manque, ce qui est risqué ou incohérent, ce qu'il faut réécrire.

## Procédure
1. **Périmètre** : lis le texte ou les fichiers indiqués et reconstruis ce que fait le produit (données collectées, cookies/analytics, paiements, mineurs, comptes, upload de contenus de tiers). Quand il y a du code ou de la config, compare le texte au comportement réel (tags, scripts, bannières, storage, cookies effectifs).
2. **Comparaison avec les faits connus** : titulaire, adresse, P.IVA, domaine, contacts, providers, dates. N'invente jamais ces données : s'ils manquent, écris `[À CONFIRMER]`.
3. **Contrôle par document** :
   - confidentialité : base légale, finalité, conservation, destinataires/transferts hors SEE, droits, contacts, preuve du consentement (art. 7 RGPD, ex. log serveur et pas seulement le choix dans le navigateur).
   - cookies/consentement : catégories réelles, consentement avant les scripts, refus aussi facile que l'acceptation, lien « Gérer le consentement », signaux (ex. Consent Mode) niés par défaut, cohérence texte-code (sans consentement le tag se charge ou pas ?).
   - conditions : âge minimum, usage acceptable, contenus utilisateur, responsabilité, rétractation si consommateur.
   - disclaimer : limites du service (ex. résultat non garanti).
   - contacts/données société quand requis.
4. **Sources normatives** : pour une norme ou un arrêt, utilise gov-it-legal-mcp (Normattiva, TAR/CdS) et cite l'article et le lien ; rappelle que le texte MCP n'est pas officiel et doit être vérifié sur la Gazzetta Ufficiale ou le portail GA.
5. **Classifie** chaque problème comme **bloquant**, **élevé**, **moyen**, **faible**, avec la raison en une ligne.
6. **Correction** : pour chaque point, écris le texte suggéré prêt à coller.
7. **Clôture** : liste `à confirmer avec le titulaire/avocat` et, si demandé, commente les lacunes sur les issues Jira sans en changer le statut ni l'assignataire.

## Contrôles rapides qui évitent les erreurs fréquentes
- Le texte dit la même chose que le code (chargement des scripts, durée de conservation, options de consentement).
- Noms de normes corrects (ex. directive ePrivacy, pas « eIDeA ») ; dates et temps verbaux cohérents ; pas de doublons.
- Pour AdSense/annonces dans le SEE/UK : vérifier l'exigence Google d'un CMP certifié quand on utilise une bannière propre.
- Aucune donnée personnelle ni secret dans les textes d'exemple.

## Sortie
1. Résumé en 2-3 lignes avec le nombre de bloquants.
2. Liste par gravité : `[gravité] problème → correction suggérée`.
3. Textes prêts à coller.
4. À confirmer.

## Vérification
- Aucune donnée inventée ; chaque placeholder est marqué.
- Chaque problème a une correction au moins ébauchée.
- Il est clair que ce n'est pas un avis juridique et quand un avocat ou un comptable est nécessaire.
