---
name: Bannière de consentement cookies
description: Ajoute ou révise une bannière de consentement cookies réutilisable et conforme, avec refus facile, catégories granulaires et blocage des scripts avant le consentement. À utiliser quand un projet web doit gérer cookies et tracking.
---

# Bannière de consentement cookies

## Objectif
Un consentement cookies simple à utiliser, identique sur tous les projets, qui ne charge pas de trackers avant le choix.

## Exigences minimales
- Accepter et refuser au même niveau visuel. Pas de bannière qui cache le refus.
- Catégories séparées : nécessaires, analytiques, marketing, préférences. Les nécessaires restent toujours actifs et expliqués.
- Aucun cookie non nécessaire avant le consentement. Bloque les scripts, pas seulement la bannière.
- Liens vers la politique de confidentialité et la cookie policy, et un moyen de rouvrir les préférences.
- Consentement sauvegardé avec date et version, renouvelé après ~6 mois ou quand le texte change.
- Google Consent Mode v2, s'il y a des produits Google : `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` à `denied` par défaut, puis mis à jour.
- Texte court, en italien clair, avec le nom du titulaire et pourquoi les cookies sont utilisés.

## Procédure
1. Inventaire : énumère les scripts, cookies et domaines tiers déjà présents dans le projet.
2. Composant interne réutilisable (pas de CMP externe, sauf demande) : état du consentement, catégories, boutons, panneau de préférences, fonction pour les rouvrir.
3. Charge chaque script seulement si sa catégorie est consentie. Un seul helper `loadIfConsented(category, loader)` évite des contrôles éparpillés.
4. Sauvegarde le consentement dans `localStorage` avec une clé stable, par exemple `cookie-consent-v1`.
5. Applique et vérifie sur mobile, clavier, screen reader et avec JavaScript lent.

## Vérification
- Avant le consentement : aucun cookie analytique ou marketing et aucune requête vers les domaines concernés.
- Refus : analytics et marketing restent éteints même après un reload.
- N'accepte que les analytiques : les marketing restent éteints.
- Préférences rouvertes et modifiées : le chargement change sans reset.
- La bannière est atteignable et utilisable au clavier et à 390 px de largeur.