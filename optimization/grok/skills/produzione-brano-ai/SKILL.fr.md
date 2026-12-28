---
name: "Production de morceau AI"
description: "Utilise-la pour chaque nouvelle chanson AI à produire : traduction d'un morceau avec un outil de cover, ou morceau instrumental généré, en utilisant les script partagés (y compris transcribe_audio.fr.py) jusqu'au master, vidéo longue, Short, pack SEO et livraison sur une archive cloud. Ne publie jamais rien."
---
# Production de morceau AI (de la demande à la livraison)

## Règles fixes
- Ne publie jamais rien, sur aucune plateforme. La publication est gérée par l'agent des réseaux sociaux, qui demande toujours l'ok à l'utilisateur.
- Traductions de morceaux d'autrui : pas de Content ID et pas de distributeur digital sans le permis de l'éditeur. Publication uniquement là où c'est autorisé, avec les credits complets de l'original et la note "adaptation non officielle générée avec AI".
- Morceaux inspirés de jeux, films ou marques : aucun audio ou échantillon original, aucun logo ou marque dans le graphisme, titre original. Le nom de la marque va seulement dans les tags et la description, avec la note "fan-made tribute, not affiliated".
- N'imprime jamais les clés API.
- Choisis le moteur avec les paramètres par défaut du projet. Demande à l'utilisateur seulement si la demande ne dit pas lequel utiliser et ce n'est pas clair depuis les défauts.
- Si l'idée arrive déjà décidée (langue, moteur, voix ou instrumental), ne refais pas les questions.
- Pour les activités répétitives (mastering, transcription, lyric video, mesures audio), utilise d'abord les script partagés et suis le skill des script Python partagés au lieu de réécrire des script depuis zéro pour chaque morceau.

## 1. Texte et style
- Traduction : cherche la structure, le BPM, la tonalité, les auteurs, les éditeurs et le lien officiel de l'original. Écris un texte chantable qui respecte les syllabes et la structure, avec les tags de section et les mots clés du hook laissés en langue originale s'ils sonnent mieux. Ne copie pas le texte original complet.
- Écris un prompt de style court, plus une ligne d'éléments à exclure.
- Sauvegarde le texte en UTF-8 à la fois comme .txt et comme page .html avec meta charset utf-8 et une textarea, depuis laquelle le browser copie le texte sans abîmer les accents. N'utilise pas un serveur local qui ne déclare pas UTF-8.
- Instrumental : le prompt de style suffit (BPM, instruments, mood), sans texte.

## 2. Génération
- Cover : si l'original est nécessaire, l'utilisateur le télécharge d'abord sur son propre compte de l'outil de génération. Colle le texte, le style, les exclusions et le titre. Avant de générer, vérifie que les accents soient corrects. Crée une seule fois, ne télécharge rien et rapporte les liens et les durées des variantes.
- Fais choisir la variante à l'utilisateur. Puis télécharge seulement celle-ci, en WAV et pas en MP3, si les téléchargements du plan sont limités : vérifie combien il en reste.
- Génération instrumentale via API : utilise la pipeline configurée par l'utilisateur. Vérifie l'instrumental avec `musica/transcribe_audio.fr.py` pour exclure les voix.
- Ferme les éventuels serveurs locaux démarrés pour le browser.

## 3. Mastering, vidéo, SEO et livraison
- Mastering : utilise `musica/master_audio.fr.py` pour porter l'audio à -12 LUFS avec limiteur brickwall, true peak à -1 dBTP et WAV PCM 24 bits (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Avant de passer l'audio en AAC 320k, baisse le ceiling du limiteur à environ -2 dBTP, ainsi le MP4 final reste sous -1 dBTP.
- Transcription : utilise `musica/transcribe_audio.fr.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`) pour obtenir les timestamps par mot, le fichier SRT et le texte synchronisé sur ce qui est vraiment chanté. Quand `GROQ_API_KEY` est configurée, préfère `--backend groq`, en gardant le backend local comme fallback.
- Vidéo 1920x1080 et Short 9:16 : utilise `musica/render_lyric_video.fr.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` pour la vidéo longue et `--format 9:16 --start ... --end ...` pour le Short de 15-25 secondes sur le hook, plus `--title`). Pour l'instrumental, cover animée. Pas de visages de personnes réelles ni de logos. Prépare aussi la miniature.
- Pack SEO dans la langue de la vidéo : 3 titres, description avec credits et note sur les droits, environ 15 tags, hashtags, titre du Short et playlist.
- Mesure les MP4 finaux (LUFS, true peak, durée et résolution).
- Charge tout dans un sous-dossier dédié au morceau dans l'archive cloud du projet.
- Rapporte les liens, les mesures, le titre proposé et les vers incertains.

## 4. Livraison
- Un seul message final à l'utilisateur avec les liens, les mesures et les vers à réécouter.
- Passe les chemins locaux et les liens à l'agent des réseaux sociaux pour l'aperçu, en lui rappelant qu'il faut l'ok explicite de l'utilisateur avant de publier.

## Économie
- Ne replanifie pas : suis ces étapes.
- Réutilise les script partagés ; si tu dois ajouter une option ou un nouveau script réutilisable, versionne-le là en suivant le skill des script Python partagés.
- Délégué seulement les passages longs (texte, génération, vidéo) et regroupe le travail en peu d'agents.
- Ne télécharge pas des fichiers juste pour les comparer dans le chat : envoie les liens.
