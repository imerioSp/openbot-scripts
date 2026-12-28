---
name: PDF/UA accessibles depuis Markdown
description: "Produit des PDF/UA-1 tagués et accessibles à partir de fichiers Markdown : légendes réelles, heading cohérents, tableaux avec Scope, spans lang inline, signets et métadonnées. Utilise-la quand tu dois générer des PDF accessibles multilingues et les valider avec veraPDF, qpdf et pdfinfo."
---

# Procédure

1. **Lis uniquement les sources indiquées** (Markdown des langues demandées et fichiers d'exigences a11y). Ouvre la section avec les notes PDF/UA et ignore les autres dossiers.
2. **Retire le frontmatter YAML** avant toute conversion, sinon il est imprimé en haut du PDF.
3. **Convertis le Markdown en HTML** en conservant les spans `lang` inline pour les parties dans une autre langue. Si le convertisseur ne les supporte pas, arrête-toi et signale-le au lieu de perdre la balise.
4. **Construis les légendes avant la conversion** du Markdown : après conversion `<strong>` devient déjà `<span class="strong">` et la regex ne part plus. Enveloppe la légende dans un vrai `<caption>` avec `break-inside: avoid`, ainsi le tableau l'emporte aussi en coupe de page.
5. **Ne normalise pas les heading a posteriori** : un H4 qui suit un H2 reste H4, sinon la hiérarchie des signets ment.
6. **Marque les cellules d'en-tête** avec `/Scope Col` ou `/Scope Row` selon l'orientation du tableau : sans Scope le lecteur d'écran n'annonce pas l'en-tête.
7. **Gère le sous-titre** en le rattachant au H1 comme `Span` : en PDF/UA-1 il n'existe pas de tag sous-titre standard, et un P séparé fend le titre.
8. **Génère le PDF** (reportlab ou fpdf) en A4, avec `lang` correct (ex. it-IT, en-US), métadonnées de titre, auteur et langue, tags H1-H4, listes, tableaux, paragraphes et outline construit depuis la hiérarchie des titres avec des textes lisibles.
9. **Garde les prompts comme texte copiable** : aucun retour à la ligne rigide, sinon le texte copié est altéré.
10. **Valide** avec `veraPDF ua1`, `qpdf --check` et `pdfinfo` (doit donner Tagged: yes) ; ouvre le PDF et vérifie que la légende et le tableau soient sur la même page.

# Règles

- N'utilise que des outils gratuits/open source ; s'il manque une bibliothèque ou un outil, indique lequel est nécessaire et pour quoi, sans contourner le problème.
- veraPDF peut finir dans un dossier temporaire et ne pas être permanent : vérifie au début qu'il est disponible.
- Ne publie pas, ne dépense pas, ne contacte pas de tiers.

# Résultat attendu

Livre les PDF aux chemins demandés plus le script/source régénérable, et un report bref : ce qui est tagué et vérifié, ce qui n'a pas pu être vérifié (ex. essai avec un vrai lecteur d'écran si le serveur ne le permet pas), quels outils manquaient.