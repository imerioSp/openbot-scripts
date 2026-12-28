---
name: Test live provider et modèle
description: "Vérifie en quelques minutes qu'un provider ou un modèle AI répond
  vraiment avec la clé configurée : présence de la clé, appel minimal réel, contrôle
  de la réponse et du nom du modèle, gestion des IDs de modèle anormaux dans le
  catalogue et rapport avec l'issue. Utilise-la quand tu changes de modèle ou de
  provider, qu'une clé est suspecte, qu'un agent se bloque, ou que le catalogue
  affiche des IDs de modèle étranges."
---

# Test live provider et modèle

## Objectif

Distinguer vite trois cas : clé manquante ou erronée, provider correct mais modèle
erroné ou en erreur, ou tout fonctionne. Pas de test théorique : un appel minimal réel.

## Workflow

1. **Identifie la configuration attendue**
   - Provider exact, id du modèle exact (avec éventuelle variante), compte connecté.
   - Attention aux noms proches : un provider peut héberger des modèles avec un préfixe différent. Vérifie l'id dans le catalogue (`openbot.list_models`) avant le test.
   - **IDs anormaux dans le catalogue** : si un ID apparaît corrompu (préfixe altéré, caractères étranges), ne corrige pas immédiatement les données. Essaie dans le runtime les deux formes : elles atteignent souvent le même modèle et c'est seulement un bug d'affichage.
   - **Correction** : dans Server settings > Providers, ne modifie que l'ID que le runtime ne résout pas, par exemple un nom tronqué où il manque un caractère. Laisse les autres IDs inchangés, même si le catalogue les affiche mal.

2. **Vérifie la clé**
   - Les clés et les comptes se lisent depuis l'OpenBot Vault ou les providers configurés (`openbot.list_api_keys`), jamais depuis le chat ni depuis des fichiers texte.
   - N'affiche jamais la clé, même partiellement : rapporte seulement présent/absent et le compte.

3. **Appel minimal réel**
   - Un prompt très court (« réponds seulement OK ») sur le modèle indiqué.
   - Note : latence, réponse, éventuel erreur textuelle complète (401/403 = clé ; 404 = modèle ou base URL ; 429 = limite/quota ; timeout = réseau).
   - Contrôle aussi le contenu : un 200 avec une réponse vide (raisonnement qui consomme tous les tokens) est un échec pratique, pas un OK.
   - S'il existe un endpoint de listing du provider, vérifie que le modèle y apparaît.

4. **Test du cas d'usage**
   - Un second appel petit mais typique (p. ex. un tool call ou un JSON structuré) seulement si le modèle sert à ça.
   - Vérifie que la réponse vient du bon modèle : certains gateway ré-orientent silencieusement vers un défaut.

5. **Rapport**
   - Issue : OK / clé / modèle / quota / réseau.
   - Provider, modèle, compte, latence.
   - S'il échoue : le message d'erreur exact et la correction proposée (nouvelle clé, autre modèle, autre provider, ID à corriger dans Server settings > Providers).
   - S'il fonctionne : s'il est un bon candidat principal ou seulement fallback.
   - Si le catalogue affiche un ID anormal mais le runtime répond avec les deux formes, signale-le comme bug d'affichage : ne propose pas de modifications des données.

## Règles

- Ne teste jamais contre des services externes avec des effets de bord : seulement des appels de lecture ou de génération minimale.
- Ne colle pas de clés dans les commandes, les logs ou le rapport.
- Si le provider est à la limite du pool free, dis-le : un test « échoué » pour quota ne veut pas dire clé cassée. Même un modèle "free" peut répondre 429 pour limite quotidienne ou quota épuisé.
- Pour les modèles de raisonnement, définis un budget output suffisant dans le test : sinon le modèle peut dépenser tous les tokens dans le raisonnement et renvoyer un contenu vide.
- Ne modifie pas la configuration des providers sans confirmation explicite : dans Server settings > Providers, corrige seulement l'ID que le runtime ne résout pas.

## Vérification de succès

Il existe un appel réel réussi sur le modèle indiqué, ou une erreur reproduite avec sa
cause exacte et la correction proposée.
