---
name: Extension de disque LVM en ligne
description: Étend en ligne une partition et un volume logique LVM sous Linux
  quand le disque a de l'espace non alloué et que le filesystem peut croître sans
  redémarrage. Utilise la sauvegarde GPT, growpart, pvresize et lvextend avec
  croissance du filesystem, en vérifiant VG/LV et l'espace libre avant et après.
---

# Extension de disque LVM en ligne

## Quand l'utiliser
Serveur Linux avec un disque plein mais de l'espace non alloué après la dernière partition, avec LVM et un filesystem extensible en ligne. Si le volume group a de l'espace libre, saute la partition ; si tu n'as pas d'accès root/sudo ou que les dispositifs ne sont pas visibles, arrête-toi et demande l'accès à l'hôte.

## Procédure
1. Vérifie le contexte et l'accès.
   - Exécute `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs`.
   - Règle : annonce en une ligne la cible et l'action avant les modifications, car cela évite les erreurs sur les systèmes partagés.
   - Règle : confirme que le filesystem à croître est monté et que le VG a de l'espace libre ; s'il en a, utilise `lvextend -l +100%FREE -r <LV>` et saute les étapes partition, car il n'est pas nécessaire de toucher la table.
   - Règle : si `lvs` affiche deux lignes pour le même LV, c'est peut-être un LV linéaire avec plusieurs segments ; vérifie avec `lvdisplay` avant de le qualifier d'erreur.
   - Règle : si tu n'es pas root/sudo ou que `/dev/mapper` et les disques ne sont pas visibles, ne procède pas : depuis un conteneur, tu ne peux pas modifier l'hôte.
2. Sauvegarde et alignement GPT.
   - Si le disque est plus grand que la table sauvegardée, sauvegarde d'abord : `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Puis `sgdisk -e /dev/<disk>` pour déplacer la sauvegarde GPT à la fin du disque, et `partprobe /dev/<disk>` ou `partx -u /dev/<disk>`.
   - Règle : fais-le avant growpart, car une sauvegarde GPT ancienne peut faire percevoir au kernel moins d'espace qu'il n'y en a.
   - Règle : si l'hyperviseur le permet, crée un snapshot d'abord ; les sauvegardes locales réduisent le risque, elles ne le remplacent pas.
3. Fais grandir la partition.
   - Utilise `growpart /dev/<disk> <numero-partizione>` pour la dernière partition adjacente à l'espace libre ; vérifie avec `lsblk` que l'espace est vraiment après cette partition.
   - Règle : utilise l'outil d'extension plutôt qu'un éditeur interactif, car il est plus sûr et évite les écritures multiples de la table.
   - Règle : si la partition n'est pas la dernière ou que l'espace libre n'est pas contigu, arrête-toi : il n'est pas possible de l'étendre simplement.
4. Mets à jour le volume physique.
   - Exécute `pvresize /dev/<disk><partizione>`.
   - Règle : utilise la partition existante comme PV, pas le disque entier, sauf configuration correcte ; vérifie avec `pvs`.
5. Fais grandir le volume logique et le filesystem.
   - Identifie le LV avec `lvs` ou `lvdisplay` et utilise le chemin complet, par exemple `/dev/mapper/<vg>-<lv>` ou `/dev/<vg>/<lv>`.
   - Exécute `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>`.
   - Règle : `-r` lance la croissance du filesystem ; ne l'utilise que si le filesystem supporte le resize en ligne. S'il ne le supporte pas, étends le LV puis utilise la commande de resize adaptée au filesystem, en la vérifiant d'abord.
   - Règle : si après `pvresize` le VG a un espace libre de zéro, ne force pas : il faut un nouveau disque comme PV ou un disque virtuel plus grand.
6. Vérifie le résultat.
   - Exécute `df -hT <montatura>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <montatura>`.
   - Vérifie que le filesystem et le LV sont plus grands, que le VG a l'espace attendu et que le montage reste actif sans redémarrage ni restart des services/conteneurs.
   - Règle : ne considère pas le travail terminé seulement si `df` change : vérifie aussi `lvs` et `vgs`.
   - Exécute `sgdisk -v /dev/<disk>` pour contrôler la table ; un avertissement sur une partition non alignée sur 2048 secteurs ne bloque pas s'il n'y a pas de LUKS, mais pour un futur chiffrement il vaut mieux réaligner.

## Résultat requis
Partition, PV, LV et filesystem étendus en ligne, montage fonctionnel, aucun redémarrage. Fournis les valeurs avant/après, les commandes utilisées, les sauvegardes créées et les avertissements sur l'espace VG résiduel, l'alignement et le nombre de segments LV.
