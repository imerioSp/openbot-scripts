---
name: KDP handoff workbench
description: Prépare et transmet un paquet KDP complet, en version papier et
  numérique, entre serveurs OpenBot avec un seul repo GitHub privé réutilisable
  kdp-workbench, avec un dossier par livre et un template. Utilise-la quand tu dois
  livrer à un agent éditeur sur un autre serveur ou réutiliser le même espace pour
  les livres futurs.
---

# KDP handoff workbench

## Procédure

1. Prépare le paquet dans le dossier de travail du livre en deux versions, papier et numérique, chacune avec toutes les métadonnées nécessaires au téléversement sur Amazon KDP. Pour le papier : intérieur PDF, couverture wrap PDF, aperçu JPG. Pour le numérique : EPUB et couverture ebook JPG ; ajoute AZW3 ou MOBI seulement si le canal l'exige. Inclus le manuscrit source, les métadonnées KDP séparées par version et le README de livraison. Vérifie que chaque fichier existe et s'ouvre.
   - Règle : ne déclare pas un livre complet avec une seule version, car le paquet doit pouvoir être téléversé à la fois en paperback et en ebook.
   - Règle : s'il faut une archive unique, crée-la et vérifie sa présence avant de déclarer le paquet prêt, car une archive manquante bloque le transfert.
   - Règle : n'insère aucune credential KDP ni aucun token dans le paquet, car le repo sera partagé avec un autre serveur.

2. Choisis le canal selon la fréquence et ce qui est déjà accessible depuis les deux serveurs. Pour un transfert occasionnel, utilise Google Drive ; pour un flux répété, utilise un GitHub privé. Vérifie d'abord `gh auth status` et la disponibilité du connecteur Drive. Si les connecteurs ne sont pas clairs, demande au Configurateur lesquels sont reliés sur les deux serveurs.
   - Règle : ne choisis pas un canal seulement parce qu'il est commode sur un serveur, car l'autre doit pouvoir le lire sans nouvelles credentials.

3. Utilise un seul repo privé `kdp-workbench`, pas un repo par livre. S'il n'existe pas, crée-le depuis le squelette du workbench ; s'il existe, clone-le ou mets-le à jour.
```bash
gh auth status
gh repo create kdp-workbench --private --source . --push
# se esiste già
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
```
   - Règle : garde le repo privé, car les PDF, les EPUB et les métadonnées ne sont pas destinés au public.

4. Garde cette structure :
```
kdp-workbench/
├── README.md
└── books/
    ├── _template/
    │   ├── README.md
    │   └── metadati-kdp.md
    └── <slug>/
        ├── README.md
        ├── manoscritto.md
        ├── interno.pdf
        ├── copertina.pdf
        ├── copertina.jpg
        ├── libro.epub
        ├── copertina-ebook.jpg
        └── metadati-kdp.md
```
   - Règle : un dossier par livre avec un slug stable, car l'autre agent doit retrouver le paquet sans ambiguïté.
   - Règle : garde dans le même dossier les deux versions et leurs métadonnées respectives, car l'autre agent doit livrer le livre complet sans chercher de fichiers ailleurs.

5. Pour chaque nouveau livre, copie `books/_template/` vers `books/<slug>/`, remplis les fichiers, ajoute le paquet et mets à jour le tableau du README principal avec le slug, le titre, le `book_id`, l'état, les versions présentes et les fichiers à télécharger.
```bash
cp -R books/_template 'books/<slug>'
# aggiungi i file del libro
git add 'books/<slug>' README.md
git commit -m 'Aggiungi <slug> al workbench KDP'
git push
```
   - Règle : mets à jour le README principal dans le même commit, car l'autre serveur décide quoi télécharger en le lisant.
   - Règle : mets à jour le template et le README du workbench quand le format du paquet change, par exemple avec l'ajout de la version numérique, car les livres futurs doivent naître complets.

6. Écris dans `books/<slug>/README.md` le message de livraison à coller dans le chat avec l'agent éditeur : ce que contient le paquet dans les deux versions, quels fichiers et métadonnées il doit montrer avant le téléversement et ce qu'il ne doit pas faire. Ne publie pas et ne téléverse pas sur KDP.
   - Règle : demande à l'autre agent de te montrer les fichiers et métadonnées du papier et du numérique avant de poursuivre, car le transfert est une livraison, pas une autorisation à publier.

7. Sur le serveur récepteur, authentifie GitHub avec `gh auth login` ou une deploy key en lecture seule, puis clone ou mets à jour le workbench et ouvre le dossier du livre.
```bash
gh auth status
gh repo clone <owner>/kdp-workbench
cd kdp-workbench
git pull
ls -l 'books/<slug>'
```
   - Règle : utilise un accès en lecture seule quand l'autre serveur doit seulement télécharger, car cela réduit le risque de modifications accidentelles.

8. Livraison : ouvre un chat avec l'agent éditeur, colle le message de `books/<slug>/README.md` et attends qu'il montre les fichiers et métadonnées des deux versions. Si le canal est Drive, téléverse le dossier, partage-le en lecture et transmet le lien.
   - Règle : ne lance pas d'agents d'une autre instance OpenBot, car depuis ici ils ne sont pas contrôlables ; le transfert se fait par message et lien.
   - Règle : s'il manque une version ou une métadonnée, corrige, revalide et re-livre, car un paquet incomplet n'est pas prêt.

## Forme voulue pour le résultat
Un seul workbench privé et réutilisable, avec un dossier par livre et un template pour les livres futurs. Chaque livre n'est complet qu'avec la version papier et la version numérique, chacune avec ses métadonnées. Le README principal est l'index ; chaque livre a son README avec le message de livraison. Aucune credential dans le repo, aucune publication KDP.

## Vérification
- `gh repo view <owner>/kdp-workbench --json visibility,name` renvoie `PRIVATE`.
- `git status` est propre et `git log -1` montre le commit du livre.
- `ls -l 'books/<slug>'` énumère les deux versions : intérieur PDF, couverture PDF/JPG, EPUB, couverture ebook, manuscrit, métadonnées et README.
- Valide les PDF et l'EPUB avant la livraison :
```bash
qpdf --check 'books/<slug>/interno.pdf'
qpdf --check 'books/<slug>/copertina.pdf'
pdfinfo 'books/<slug>/interno.pdf'
pdfinfo 'books/<slug>/copertina.pdf'
epubcheck 'books/<slug>/libro.epub'
```
- `sha256sum 'books/<slug>'/*` (ou un manifest dans le livre) coïncide sur les deux serveurs.
- Sur le serveur récepteur, le clone contient le dossier et le README principal l'énumère.
- Les métadonnées sont complètes pour les deux versions et aucun fichier ne contient de credentials.