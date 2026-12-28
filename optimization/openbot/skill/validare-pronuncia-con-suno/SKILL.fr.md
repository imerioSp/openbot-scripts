---
name: validare-pronuncia-con-suno
description: Exécute un vrai A/B sur Suno pour savoir si une graphie guidée change
  vraiment la prononciation chantée, puis met à jour les contenus en distinguant ce qui
  est testé de ce qui reste une hypothèse. Utilise-la quand tu dois valider des accents,
  doubles consonnes, iatres ou autres corrections phonétiques avant de les publier, ou
  quand de nouveaux résultats de test arrivent.
---

# Valider la prononciation avec Suno

## Procédure

1. **Demande l'ok pour les crédits et le compte.** N'utilise le compte et les crédits Suno qu'avec une autorisation explicite. Ne publie rien et ne dépense rien d'autre sans ok.
2. **Choisis une seule strophe de test**, identique pour A et B, qui contient les mots cibles. Ne change qu'une variable à la fois, sinon la différence n'est pas attribuable.
3. **Définis A et B :** A est la graphie normale, B la graphie guidée à vérifier (accent, trait d'union, division en syllabes). Note exactement les variantes.
4. **Compte les crédits avant de générer.** Une génération coûte N crédits et chaque take s'ajoute : calcule combien de paires A/B tu peux réellement faire. Avec peu de crédits, le test reste une indication, pas une preuve.
5. **Génère avec le connecteur Suno MCP** (création audio, attente, analyse, voix). Garde style, voix et paramètres identiques pour A et B.
6. **Compare dans le même morceau, avec 2 takes par variante.** Ne compare pas des morceaux différents. Demande-toi seulement : le mot cible a-t-il changé ? Si oui, le cas est testé avec résultat ; si non, la correction doit être déclassée.
7. **Enregistre l'état de chaque cas :** testé-confirmé, `[testato: nessun effetto]`, incomplet, non testé. Ne compte pas parmi les corrections actives un cas démenti ou sans résultat A/B. Un filtre copyright ou une erreur ne sont pas un résultat : c'est un test incomplet.
8. **Mets à jour les fichiers indiqués** (versions client IT et EN, ou seulement celles demandées) : retire les corrections démenties, marque `[ipotesi]` et `[non testato]`, mets à jour le compte, la section résultats, la checklist et les crédits restants.
9. **Ne touche pas au master interne** si la demande concerne seulement les versions client, et **ne publie pas** sans ok.
10. **Réponds avec ce que tu as changé** et le nouveau compte des corrections actives.

### Règles pour éviter les erreurs typiques

- Accent (p. ex. mot Esclave ou Parole) : peut ne pas changer la sortie, car le modèle ignore souvent le signe graphique. Ne le présente pas comme solution sans un A/B.
- Trait d'union : ne crée pas de pause dans les doubles consonnes ni dans l'iatre. Ne le propose pas comme fix automatique.
- Doubles consonnes : sortent souvent déjà géminées avec la graphie normale. Vérifie le cas de base avant d'inventer une graphie guidée.
- Iatre : deux voyelles voisines peuvent déjà être séparées. Teste une génération avec plusieurs takes, pas une seule écoute.
- GL, GN, SC et emphase : dans le test étendu, la graphie guidée (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) n'a pas changé la prononciation de façon fiable. Ne les ajoute pas aux corrections actives sans un nouvel A/B.
- Filtre copyright : peut bloquer une variante. Signale le cas comme incomplet et n'en déduis rien sur la prononciation.

## Comment l'utilisateur veut le résultat

- Italien clair, ton direct avec le « tu » ; dans les versions client pas de noms internes, pas de comptes, pas de sections de fabrication.
- Chaque correction a un état explicite : testée (avec résultat), hypothèse, ou non testée/incomplète.
- Pas de nombres inventés : déclare toujours les crédits restants et ce qui manque.
- Comptes cohérents entre titre, sous-titre, section résultats et checklist (cas totaux distincts des corrections actives).
- Si tu mets à jour italien et anglais, garde-les alignés et avec le marqueur de langue correct.
- Avec peu de crédits, écris clairement « indication, pas preuve ».

## Comment vérifier

- Chaque cas A/B rapporte : variante A, variante B, nombre de takes, résultat.
- Les cas démentis sont marqués `[testato: nessun effetto]` et aucune correction démentie n'est encore listée comme active.
- Corrections actives = cas totaux − cas démentis − cas non testés ou incomplets.
- Les crédits restants sont notés et cohérents avec la possibilité ou non de faire d'autres tests.
- Les versions client ne contiennent pas de noms internes ; les passages dans une autre langue ont le marqueur `lang` correct.
- Le master interne n'est pas changé s'il n'est pas demandé et rien n'a été publié sans ok.
