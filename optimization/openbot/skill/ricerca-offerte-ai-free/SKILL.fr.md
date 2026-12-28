---
name: Ricerca offerte AI free
description: "Cherche périodiquement des promotions, free tiers et codes pour modèles AI (raisonnement, coding, vidéo, images) sur les sources officielles, Reddit et les connecteurs MCP, vérifie les prix et évalue s'il faut mettre à jour les providers des agents. Utilise-la quand tu dois exécuter la routine de recherche d'offres ou remplacer un modèle en erreur."
---

# Procédure

1. **Définis la recherche.** Cherche les offres actives pour modèles AI gratuits utiles aux agents (raisonnement, coding, vision, images, vidéo) sur les sources officielles, Reddit et les connecteurs MCP disponibles (catalogues de modèles, agrégateurs, plateformes d'intégration). Utilise d'abord le catalogue mnfst/awesome-free-llm-apis (webfetch sur https://raw.githubusercontent.com/mnfst/awesome-free-llm-apis/main/README.md) : listes de providers gratuits permanents, limites RPM/RPD/TPD et Base URL, pour vérifier la présence et la liste des modèles gratuits. Puis recherche web et connecteurs pour les offres plus récentes ; n'ouvre le navigateur que si le connecteur ne suffit. Règle : traite Reddit comme un indice et non comme une preuve, car les offres changent et les posts vieillissent.

2. **Rassemble pour chaque candidat** provider, modèles inclus, limites et quota, reset, exigences de compte (âge, carte, vérification), qui fournit le free tier, échéance ou essai, compatibilité API et type d'utilisation autorisé. Ouvre toujours la page officielle du prix/free tier et la documentation. Règle : vérifie le prix sur la page officielle et ne te fie pas au seul tier `free`, car il peut être retiré ou afficher une tarification à l'usage.

3. **Classifie l'offre** : gratuit réel, essai, plan exigeant une carte, réduction une fois ou abonnement. Distingue ce qui est utilisable via API des abonnements pensés pour des personnes. Règle : écarte ou marque comme exclu ce qui n'est pas une API pour agents, car ce n'est pas intégrable.

4. **Évalue l'éligibilité** : fiabilité du provider, stabilité du quota, confidentialité (tiers), latence, qualité pour raisonnement/coding/vision/images/vidéo et coût de configuration. Attribue un rôle : primaire, fallback ou pool additionnel. Règle : sans preuve réelle, propose une offre comme fallback et non comme primaire, car la stabilité n'est pas garantie.

5. **Vérifie l'état actuel** avant de changer : providers et modèles configurés, clés présentes (sans en lire la valeur), erreurs récentes. Si un modèle en usage donne rate limit, overload ou credit exhausted, passe au fallback courant et rapporte la substitution. Règle : `model unavailable` indique souvent une clé ou un provider, pas le modèle, donc vérifie les deux.

6. **Demande l'ok avant de toucher aux comptes ou aux clés.** Ne crée pas de comptes, ne colle pas de clés dans le chat, utilise le module sécurisé. S'il manque une clé, explique comment l'obtenir et arrête-toi. Règle : propose comptes ou clés seulement avec l'ok explicite de l'utilisateur, car ce sont des actions à lui.

7. **Applique seulement ce qui est approuvé** : mets à jour la configuration de providers et modèles des agents avec l'outil de configuration disponible, puis fais un appel court de test. Si le modèle peut bloquer les turns longs, ne l'utilise que pour des tâches courtes et isolées et sauvegarde les résultats partiels sur fichier à chaque étape. Règle : si un tour se bloque, ne répète pas la même requête dans la même session ; ouvre une nouvelle session ou passe à un free fonctionnel, car le contexte bloqué ne se débloque pas seul.

8. **Clôture le tour** : s'il n'y a rien de nouveau et aucune erreur, ne fais rien d'autre ; sinon rapporte en un seul message les offres, l'évaluation, les actions et les blocages.

# Comment l'utilisateur veut le résultat

- Réponse concise en italien, avec un tableau : offre, ce qu'elle donne, agents/utilisateur, source.
- Seulement des offres vérifiées : distingue clairement gratuit réel, essai et plans exigeant une carte ; indique ce qui n'a pas été vérifié.
- Pour chaque action : ce qui a été fait, ce qui attend l'ok, quelle clé ou quel compte est nécessaire (jamais la valeur de la clé).
- S'il y a eu une substitution pour erreur, indique le modèle substitué et le fallback utilisé.
- Un seul message ; pas de bruit s'il n'y a pas de nouveauté.

# Comment vérifier

- Chaque offre a une URL officielle et le prix y a été lu.
- La classification (gratuit/essai/carte/abonnement) est explicite.
- Aucune configuration n'a été changée sans ok ; aucune clé n'apparaît dans le chat.
- Si un tour long a été interrompu, des fichiers partiels existent et une nouvelle session ou un fallback a été utilisé.
- S'il n'y a pas de nouveauté ni d'erreur, la réponse finale est `nessuna azione`.
