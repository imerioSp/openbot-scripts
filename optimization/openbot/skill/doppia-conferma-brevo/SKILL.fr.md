---
name: Double confirmation Brevo
description: "Configure la double confirmation (DOI) de Brevo pour les
  inscriptions du site : crée le template avec le lien de confirmation, relie
  l'endpoint DOI au code, définit les variables en production et vérifie le
  flux. Utilise-la quand l'utilisateur demande d'activer la double confirmation
  ou quand une inscription doit être confirmée par email."
---

# Double confirmation Brevo

## Procédure
1. Vérifie l'accès au compte Brevo. Utilise la session déjà ouverte ; si elle manque, demande à l'utilisateur de se connecter (même avec Google) et ne demande jamais d'identifiants dans le chat. Vérifie que le domaine de l'expéditeur est validé ; s'il ne l'est pas, arrête-toi et rapporte ce qui manque. N'implique pas le Configurateur : c'est une configuration du compte, pas du PC.
2. Ne cherche pas d'interrupteur « double confirmation » dans l'UI : il n'existe pas. Crée à la place un template Brevo pour la DOI, avec un objet et un corps clairs et le lien de confirmation exactement `{{ params.DOIurl }}`.
   - Règle : n'utilise que ce placeholder pour le lien, sinon le contact n'est pas réellement confirmé.
3. Note l'ID numérique du template et transmets-le à l'application via la variable d'environnement `BREVO_DOI_TEMPLATE_ID` ; définis aussi `SITE_URL` avec l'URL publique de l'environnement.
   - Règle : ne code pas l'ID ou l'URL en dur dans le code, car ils changent selon l'environnement et se mettent à jour sans nouveau déploiement du code.
4. Dans le code d'inscription, appelle l'endpoint DOI officiel de Brevo (API v3, `POST /v3/contacts/doubleOptinConfirmation`) en passant l'email, `templateId`, la liste de destination et l'URL de redirection. Lis la clé API depuis un secret d'environnement.
   - Règle : ne commite jamais la clé API et ne l'écris pas dans les logs.
   - Règle : si `templateId` ou l'URL manquent, l'endpoint répond avec une erreur ; valide les paramètres avant l'appel.
5. Conserve le comportement précédent quand `BREVO_DOI_TEMPLATE_ID` n'est pas configuré : inscris comme avant et journalise un avertissement.
   - Règle : le fallback évite de casser des environnements pas encore configurés.
6. Ajoute des tests avec Brevo simulé : vérifie que l'endpoint DOI est appelé avec le bon template, que le lien utilise `{{ params.DOIurl }}` et que le fallback fonctionne. Exécute les tests, le lint et le typecheck.
   - Règle : n'envoie pas d'emails réels dans les tests.
7. Fais un commit sur une branche dédiée et ouvre la PR. Ne fais ni merge ni déploiement sans approbation explicite de l'utilisateur.
8. Après le merge et le déploiement autorisés, définis dans le projet Cloudflare Pages les variables `BREVO_DOI_TEMPLATE_ID` et `SITE_URL` (valeurs masquées) et redistribue.
   - Règle : sans redistribution, les anciennes valeurs restent, même si les variables viennent d'être ajoutées.
   - Règle : vérifie les valeurs avant de les sauvegarder et ne les affiche pas dans le chat ni dans les logs.
9. Vérifie que le domaine répond 200 et que `www` redirige (301) vers l'URL publique.
   - Règle : si l'un des contrôles échoue, arrête-toi et signale-le, car la DOI n'est pas accessible.
10. Après la vérification du domaine, teste une inscription réelle avec une adresse de test fournie par l'utilisateur : vérifie la réception de l'email, l'ouverture du lien et le passage en contact confirmé dans la liste Brevo.
   - Règle : sans déploiement, la DOI reste inactive ; ne la déclare donc pas active avant ce test.
   - Règle : si l'utilisateur ne fournit pas d'adresse de test, déclare que le test n'a pas été fait au lieu de donner la DOI pour active.

## Résultat attendu
Réponds en français, de façon concise. Indique : ce qui a été créé dans Brevo, les variables d'environnement nécessaires, les fichiers et la PR touchés, les vérifications effectuées et ce qui attend l'utilisateur (merge, déploiement, test). Utilise `À toi de faire :` seulement s'il y a vraiment une action de l'utilisateur. Évite les détails inutiles et ne répète pas ce qui a déjà été dit par d'autres bots.

## Contrôle final
Avant de clore, vérifie : template avec `{{ params.DOIurl }}` ; ID dans `BREVO_DOI_TEMPLATE_ID` ; `SITE_URL` correct ; appel DOI avec la clé API depuis un secret ; fallback présent ; tests verts ; aucun merge ou déploiement non autorisé ; variables définies dans le projet Pages et redistribution faite ; domaine 200 et `www` qui redirige ; test d'inscription effectué ou déclaré manquant.
