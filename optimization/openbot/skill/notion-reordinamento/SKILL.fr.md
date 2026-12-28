---
name: notion-reordinamento
description: "Workflow pour réorganiser et structurer les pages et bases Notion : inventaire, diagnostics, backup avant réorganisation, création de hub et sous-pages, renommage via update_properties, mise à jour des index. Utilise-le quand l'utilisateur veut nettoyer/réorganiser un workspace Notion ou quand un gaspillage de structure émerge (pages dupliquées, trop longues, orphelines)."
---

# Réorganisation Notion

## Objectif
Rendre un workspace Notion lisible sans perdre ni dupliquer de contenu, en restant dans la liste des permissions accordées par l'utilisateur. La réorganisation doit toujours être réversible, ou protégée par un backup dans tous les cas.

## Workflow

1. **Inventaire**
   - Cherche pages et bases : `notion-search` avec des requêtes génériques (`progetto`, `app`, `bot`, `analisi`, etc.).
   - Fetch chaque page une seule fois et sauvegarde titre, sections et longueur (compter les mots).
   - N'ouvre pas la même page plus d'une fois.
   - Classe : base, pages top-level, sous-pages.

2. **Diagnostic**
   - Doublons ou contenu chevauchant (ex. page principale avec analyse dépassée + historique séparé).
   - Groupes similaires à regrouper sous un hub.
   - Pages trop longues : seuil ~8-10 sections ou ~1500 mots.
   - Pages orphelines sans liens.

3. **Backup avant réorganisation**
   - Avant chaque « spoke » (fractionnement ou réorganisation), crée une sous-page `Backup pre-riordino` avec le contenu original complet.
   - Copie le contenu propre : le `text` du fetch inclut un wrapper `<page ...>...</page>` ; retire le wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` avant de sauvegarder.

4. **Créer hub et sous-pages**
   - Hub : sections fixes Objectif, État, Décisions, Index, Liens.
   - Index : liens vers les sous-pages (mentions natives Notion, pas de markdown brut).
   - Sous-pages : contenu des sections correspondantes + section « Documents liés » qui pointe vers le hub.
   - Ne supprime rien : la page originale reste comme « originale » ou comme backup.

5. **Renommer**
   - Utilise `notion-update-page` avec `command: "update_properties"` et `properties: { title: "Nuovo titolo" }`.
   - N'utilise pas `replace_content` avec `allow_deleting_content: true` (cela supprime le contenu).
   - Le renommage est réversible (on remet l'ancien titre).

6. **Mettre à jour les index**
   - Les mentions natives Notion résolvent automatiquement le titre mis à jour : vérifie avant de faire update_content.
   - Si le texte visible du lien est ancien, utilise `update_content` avec des `old_str`/`new_str` minimaux qui matchent une seule fois.
   - Jamais `replace_content` sans confirmation.

## Contraintes communes
- Jamais supprimer, fusionner ou archiver sans ok explicite de l'utilisateur.
- Ne touche pas les bases sans nécessité ni ok.
- Aucune dépense, aucun envoi, aucune modification sur Linear/GitHub sans permission.
- Si une opération exige `allow_deleting_content: true`, saute-la et signale-la dans le report.
- Limite : ne dépasse pas le périmètre de l'utilisateur.

## Vérification
- Refetch les pages modifiées et confirme titre, contenu et liens.
- Compare backup et contenu avant/après.
- Rapporte : pages créées/modifiées (titre + URL), sautées avec motif, points nécessitant un ok.