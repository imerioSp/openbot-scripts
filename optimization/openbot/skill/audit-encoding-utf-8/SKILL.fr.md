---
name: Audit encoding UTF-8
description: "Exécute un audit UTF-8 en lecture seule de fichiers et outputs générés, en vérifiant les octets bruts, le mojibake résiduel et la validité des tests de régression. À utiliser quand une modification prétend corriger des caractères corrompus ou quand tu dois valider encoding et contenus avant le merge."
---

# Audit encoding UTF-8

Audit en lecture seule. Ne modifie pas, ne commit pas, n'ouvre pas d'issue sans autorisation explicite.

## Procédure
1. **Périmètre** : énumère les fichiers modifiés, les générateurs d'outputs (PDF, ICS, HTML, CSV, log) et les tests liés. Ne t'arrête pas au fichier cité : un caractère corrompu peut être produit ailleurs.
2. **Octets bruts avant l'éditeur** : utilise Python (`Path.read_bytes()`) ou `xxd -g1`/`Format-Hex` ; compare les séquences attendues (euro `E2 82 AC`, bullet `E2 80 A2`, section `C2 A7`) à celles présentes. Ne te fie pas au rendu : il peut sembler correct avec les mauvais octets.
3. **UTF-8 strict** : `bytes.decode('utf-8')`. Une erreur est un constat ; enregistre l'offset et le contexte. Vérifie le BOM et les déclarations de charset. Si le BOM est supprimé, compare le texte décodé à la révision de base : le contenu logique doit rester identique.
4. **Mojibake** : cherche sur tout le fichier (pas seulement la ligne signalée) des patterns comme `U+FFFD` et des séquences mojibake typiques (ex. `Ã¨`, `â‚¬`, `Â§`) et des séquences suspectes dans les octets (`E2 20`, `C3 20`), en confirmant chaque match dans le contexte. Un fix partiel qui laisse des résidus n'est pas accepté.
5. **Output réel, pas la source** : pour les PDF, extrais/décompresse les content stream (`zlib`) et décode ; pour ICS/HTML/CSV, décode le fichier produit. La présence d'une chaîne dans le code ne prouve pas que l'artefact est correct.
6. **Test de régression** : il doit décoder l'artefact réel, couvrir les caractères critiques et échouer sur les octets pré-fix. S'il n'échoue pas avant la correction, déclare-le inefficace. Tests avec données synthétiques ; pas de réseau, d'écriture sur fichier, d'`eval` ou de `child_process`.
7. **Sécurité inchangée** : le texte décodé reste une entrée non fiable et doit passer par la même sanitisation/escape ; la correction ne doit pas introduire de nouvelles entrées ni changer les limites.
8. **Classification** : confirmé ou suggestion ; bloquant ou dette. Pour chaque constat : fichier:ligne, octets attendus/détectés, impact, fix minimum.

## Sortie (un seul message, en italien)
- Verdict : bloquant ou non bloquant pour le merge.
- Constats triés par impact (les confirmés séparés des suggestions).
- Points vérifiés comme OK et patterns résiduels (même seulement dans les commentaires : ne déclare pas le fichier « propre » s'il en reste).

## Vérification finale
- Rescan sur HEAD et output régénéré : zéro résidu ou énumère-les.
- Test exécuté et démontré échouer sur la révision pré-fix (copie temporaire).
- UTF-8 strict ok et contenu logique identique à la base quand seul le BOM change.
- Aucun secret/donnée personnelle réelle dans les tests ; aucun effet réseau/filesystem.
- Sanitisation/escape/limites inchangés avant le verdict.