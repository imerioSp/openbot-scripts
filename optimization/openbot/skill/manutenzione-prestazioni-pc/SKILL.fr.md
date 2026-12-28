---
name: Maintenance des performances du PC
description: "Effectue la maintenance des performances du PC Windows : mesure la RAM et l'espace sur C et F, identifie le disque physique derrière chaque lettre, nettoie uniquement le temp et les cache régénérables et déplace sur F seulement les données froides, en laissant une junction et en vérifiant la copie. Ne touche pas les données en cours d'utilisation, les fichiers système ni le microSD E ; le pagefile reste sur C. Utilise-la quand il faut libérer de l'espace ou contrôler RAM et disques, aussi comme routine périodique."
---

# Maintenance des performances du PC

## Procédure

1. **Mesure C et F et identifie les disques.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libre GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- Ne lis ni ne mesure E : c'est une microSD, tout accès la consompe et la ralentit.
- Avant de déplacer des données vers une autre unité, vérifie quel disque physique se cache derrière la lettre : F peut être un disque virtuel dont le fichier se trouve sur la microSD, très lent et à risque d'usure.
- Enregistre les valeurs initiales avant chaque modification pour calculer l'espace libéré.

2. **Identifie les candidats.**
- Nettoyage : `$env:TEMP`, `C:\Windows\Temp`, cache des navigateurs et outils, cache de paquets, aperçus, mises à jour déjà installées. Uniquement du contenu régénérable.
- Déplacement vers F : seulement des données froides, c'est-à-dire archive, backup, documents anciens et installers déjà téléchargés que aucun processus n'utilise.
- Ne déplace jamais vers F les cache, temp, profils navigateur, programmes installés ou pagefile : le pagefile reste sur C.
- Ne touche pas : données OpenBot en cours d'utilisation, fichiers système, programmes installés, pilotes, données personnelles, disque E.
- Si un fichier est bloqué ou appartient à un processus actif, saute-le : forcer la suppression corrompt l'état de l'application.

3. **Nettoie.**
- Ferme ou demande de fermer les apps non nécessaires.
- Utilise `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` uniquement dans les dossiers temp/cache identifiés.
- N'utilise pas `-Force` sur des dossiers système ou des chemins non vérifiés.
- Contrôle le résultat et somme les octets libérés.

4. **Déplace vers F seulement des données froides, avec junction.**
- Confirme que le dossier n'est pas utilisé par un processus actif : s'il l'est, arrête la copie et laisse tout intact au lieu de forcer.
- Vérifie que F ait assez d'espace libre.
- Calcule la taille : `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Copie en préservant les attributs : `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Vérifie le nombre de fichiers et la taille totale (ou le hash) entre source et destination. S'ils diffèrent, arrête-toi et laisse tout en l'état : sans copie identique tu ne peux pas revenir en arrière.
- Renomme l'original en `<nome>.old` et crée le lien : `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Vérifie que le chemin original fonctionne et que les données soient lisibles.
- Supprime `.old` seulement après l'accord de l'utilisateur : c'est le filet de sécurité.

5. **Journal et résumé.**
- Écris le détail (valeurs initiales et finales, actions, erreurs) dans le log sur F, en réutilisant le fichier existant s'il y en a un.
- N'écris pas de credentials, clés ou données personnelles dans le log.
- Envoie un seul message bref : RAM totale et libre, espace libre sur C et F, espace libéré, ce qui a été déplacé ou sauté.

6. **Redémarrage.**
- Si un redémarrage est nécessaire, propose-le et explique pourquoi : ne redémarre pas tout seul parce que tu interromps le travail de l'utilisateur.
- Après le redémarrage, lis le log et confirme le résultat avant de déclarer le travail terminé.

7. **Récurrence, seulement si demandée.**
- Enregistre une tâche planifiée toutes les 12 heures, par exemple avec `Register-ScheduledTask` et `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, avec les privilèges adaptés.
- Fais exécuter le script de façon non interactive et avec log sur F.
- À la fin, vérifie avec `Get-ScheduledTask` et `Get-ScheduledTaskInfo` que la tâche existe et que le résultat est `0`.

## Comment il veut le résultat
- Un seul message en italien, bref : valeurs mesurées, espace libéré, actions faites et choses sautées.
- Le détail technique reste dans le log sur F.
- Aucune modification irréversible sans accord : pas de redémarrage automatique, pas de suppression de la copie `.old`.
- Sur F ne garde que des données froides ; les données vivantes et le pagefile restent sur C.
- Exclue toujours E.

## Vérification
- Relis le log et vérifie qu'il ne contient pas d'erreurs.
- Vérifie que chaque junction pointe vers la destination et que le chemin original est accessible.
- Rercompare RAM et espace libre sur C et F : le delta doit correspondre à ce qui est rapporté.
- Si une étape a échoué, déclare-le et laisse le système dans son état précédent.