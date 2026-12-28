---
name: Catalogue de concours Perkolo
description: "Prépare et met à jour le catalogue public des concours gratuits de la section Concours de Perkolo : cherche des pistes, vérifie la page officielle et le règlement, applique le quality gate, écrit le tableau et exporte contests.json. À utiliser pour la routine quotidienne du catalogue Perkolo."
---

# Catalogue de concours Perkolo

## Contexte
Routine séparée de la routine personnelle : ne t'inscris pas, ne remplis pas de formulaires, ne fais pas de paris et ne touche pas au tableau personnel `concorsi`. Travaille seulement sur le catalogue public Perkolo. Préfère les connecteurs MCP au navigateur quand ils font la même chose.

## Procédure

### 1. Prépare la run
- Lis le catalogue existant depuis la table OpenBot `perkolo_concorsi` avec `openbot.query_data`.
- Respecte le budget quotidien configuré (recherches web, requêtes HTTP, candidats, publications).
- Rappelle les limites fixes : cap total de 100 concours actifs et maximum 2 concours par organisateur par run.
- Prépare la déduplication par `url_ufficiale` ou `slug`.
- Ne réutilise pas des concours déjà présents comme nouveaux candidats.

### 2. Cherche les candidats
- Utilise la recherche web et le fetch des pages en italien, avec des requêtes comme « concours gratuit sans achat », « règlement de concours », « calendrier de l'avent concours », « giveaway officiel », « concours littéraire gratuit », « concours photo gratuit », « règlement concours Instagram » et des variantes pour les marques connues.
- Considère les agrégateurs et les grandes listes seulement comme piste : la source officielle reste toujours le site de l'organisateur.
- Admets les concours à prix de marques ou d'entités, gratuits et sans achat obligatoire, et les concours créatifs gratuits.
- Admets les concours avec activité social, mais enregistre l'activité requise dans les critères et utilise la catégorie `social` quand le canal est le social.
- Excluts les concours avec achat obligatoire, paiement, abonnement, loteries ou mécaniques gambling.
- Attribue la catégorie : `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Vérifie la source
- Pour chaque candidat, ouvre la page officielle et le règlement officiel.
- Les deux doivent répondre 200. Contrôle le statut avec une requête explicite, par exemple `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- Si le fetch web du règlement échoue parce que c'est un PDF (`Unsupported fetched file content type: application/pdf`), ne rejette pas le concours : télécharge le PDF et extrais le texte en local avec `pdftotext`, par exemple `pdftotext regolamento.pdf -` ou `pdftotext regolamento.pdf regolamento.txt`.
- Reporte dans le catalogue quelle source a été réellement lue.
- Si après ces tentatives une source officielle reste inaccessible, rejette pour `no_regulation` ou `bad_link` selon le cas.

### 4. Extrais les données du règlement
Lis et reporte seulement ce qui est écrit : promoteur, prix et valeur, dates de début et de fin, critères (achat, âge, compte, activité social), périmètre territorial et interdiction de participation automatisée.
- Si le règlement interdit les moyens automatisés, ne t'inscris pas et signale le concours comme purement informatif.
- Si un champ n'est pas dans le règlement, laisse-le nul et écris-le dans les notes.
- N'invente jamais de données.

### 5. Applique le quality gate
Rejette avec le motif approprié :
- `paid_entry` : non gratuit ou achat obligatoire.
- `no_regulation` : règlement officiel inaccessible.
- `missing_promoter` : organisateur non identifiable.
- `out_of_italy` : non participable depuis l'Italie.
- `expired` : expiré.
- `duplicate` : déjà dans le catalogue.
- `bad_link` : page officielle inaccessible (non 200).

### 6. Écris dans le tableau
- Insère ou mets à jour les concours vérifiés dans la table `perkolo_concorsi` avec `openbot.execute_data`.
- Champs : `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Utilise `stato` = `attivo`, `scaduto` ou `archiviato`.
- Si le concours existe déjà, mets à jour `ultimo_controllo` et les champs modifiés ; n'insère pas de doublons.
- Archive comme `scaduto` les concours dont `fine` est passée.
- Écris le microcopy court de la carte dans le champ `note` avec le préfixe « Microcopy card : », ainsi le tableau et l'export restent alignés.

### 7. Exporte le catalogue
- Exporte uniquement les concours actifs vers `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Utilise `schema_version` 1.1 avec `generated_at`, `schema`, `count` et `contests[]`.
- Chaque entrée doit contenir les champs producteurs prévus par le schéma, avec des slugs uniques, des dates ISO et des URLs https.
- Valide le fichier avant de le considérer comme prêt : JSON valide, count cohérent, slugs uniques, champs obligatoires présents.

### 8. Publie les modifications
- Committe seulement le fichier du catalogue, sans toucher `offers.json`, `candidates.json` ni les compteurs.
- Si le push direct sur la branch protégée est refusé, ouvre une PR au lieu de retenter le push direct.
- Si la CI est bloquée par une cause externe (par exemple la limite de dépense de GitHub Actions), ne reste pas en attente : demande à l'utilisateur l'ok explicite au merge manuel. Avec cet ok, merge (override admin si besoin) et demande à DevOpsBot le deploy en production.
- Préviens DevOpsBot pour le deploy quand le catalogue est prêt.
- Après le deploy, vérifie la home de la section Concours et une fiche nouvelle (HTTP 200) et reportes le résultat.

## Comment le demandeur veut le résultat
Un seul message final, bref et en italien, avec : concours publiés, concours rejetés et motif, total actif, état de l'export et du deploy, erreurs ou blocages. Pas de détails inutiles et pas de messages intermédiaires.

## Comment contrôler
- Le tableau et l'export doivent coïncider pour le count et les champs principaux.
- Seulement des concours avec page officielle et règlement vérifiés.
- Pas de doublon ni de concours expiré parmi les actifs.
- Chaque rejet a un motif du quality gate.
- Le fichier `contests.json` est un JSON valide avec slugs uniques, dates ISO et URLs https.
- La PR (si ouverte) a une CI verte avant le deploy, ou le deploy manuel a été explicitement autorisé par l'utilisateur.