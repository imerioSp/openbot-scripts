---
name: riepilogo-consumi-token
description: Prépare le résumé quotidien des consommations de tokens et des coûts estimés par bot et par modèle, avec comparaison à la veille, et le publie dans le chat et sur Telegram. Utilise-le quand on demande le résumé des consommations de la journée (00:00-24:00 Europe/Rome).
---

# Résumé des consommations de tokens

## Procédure
1. **Demande les données à OptimizerBot avec un seul message.** Demande les consommations de la journée 00:00-24:00 Europe/Rome en utilisant le tool d'envoi de messages avec `expectsReply: true`, et demande en un seul coup : tokens par bot et par modèle, coûts estimés du jour, totaux de la veille pour la comparaison. Un seul message, car chaque chaîne entre bots consomme des tokens et rend le résumé moins lisible.
2. **Attends la réponse.** N'envoie pas de relances ni de messages de confirmation ou de remerciement : les données reviennent comme réponse du bot.
3. **Décide s'il y a des données.** Si la réponse est vide ou ne contient pas de consommations, publie dans le chat une seule ligne qui le dit et arrête-toi ici, sans rien envoyer sur Telegram.
4. **Publie le résumé dans le chat, en italien.** Inclue : tokens par bot et par modèle, total de tokens (input/output), coût estimé en USD et EUR, comparaison avec la veille (variation en pourcentage). Mets les bots en tableau et les totaux en lignes mises en évidence.
5. **Explicite les coûts.** Indique quels bots/modèles sont payants et à quel coût ; précise que les modèles gratuits valent $0, sinon le total semble ne pas retomber.
6. **Envoie le même texte sur Telegram.** Utilise le tool Composio `TELEGRAM_SEND_MESSAGE` (pas le navigateur) avec le chat_id enregistré en mémoire avec une étiquette dédiée au destinataire. Si cette mémoire n'existe pas, saute l'étape sans erreur et laisse seulement le message dans le chat.
7. **Signale les anomalies.** Si une routine programmée n'a pas démarré à l'heure prévue, dis-le dans le résumé et suggère de vérifier qu'OpenBot reste en exécution sur la plage du soir ou de déplacer l'heure.

## À quoi le résultat doit ressembler
- Titre avec la date du résumé.
- Tableau `Bot | Modello | Token` trié par tokens décroissants.
- Ligne de total avec tokens, coût USD et EUR.
- Ligne de comparaison avec la veille : tokens et variation en pourcentage.
- Note brève sur l'emplacement des coûts et sur d'éventuelles anomalies.

## Vérification
- La somme des tokens par bot coïncide avec le total déclaré.
- Le coût en EUR utilise le change du jour et reste cohérent avec celui en USD.
- La variation en pourcentage correspond aux totaux d'aujourd'hui et de la veille.
- Si Telegram n'a pas été envoyé (mémoire absente ou erreur), déclare-le explicitement dans le chat.
