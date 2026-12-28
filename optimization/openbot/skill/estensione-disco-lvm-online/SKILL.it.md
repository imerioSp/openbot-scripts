---
name: Estensione disco LVM online
description: Estende online una partizione e un volume logico LVM su Linux
  quando il disco ha spazio non allocato e il filesystem può crescere senza
  riavvio. Usa backup GPT, growpart, pvresize e lvextend con crescita del
  filesystem, verificando VG/LV e spazio libero prima e dopo.
---

# Estensione disco LVM online

## Quando usarla
Server Linux con disco pieno ma spazio non allocato dopo l'ultima partizione, con LVM e filesystem estensibile online. Se il volume group ha spazio libero salta la partizione; se non hai accesso root/sudo o i dispositivi non sono visibili, fermati e chiedi accesso all'host.

## Procedura
1. Verifica contesto e accesso.
   - Esegui `df -hT`, `lsblk -f`, `findmnt /`, `pvs`, `vgs`, `lvs`.
   - Regola: annuncia in una riga target e azione prima delle modifiche, perché evita errori su sistemi condivisi.
   - Regola: conferma che il filesystem da crescere è montato e che il VG ha spazio libero; se lo ha, usa `lvextend -l +100%FREE -r <LV>` e salta i passi partizione, perché non serve toccare la tabella.
   - Regola: se `lvs` mostra due righe per lo stesso LV, può essere un LV lineare con più segmenti; verifica con `lvdisplay` prima di chiamarlo errore.
   - Regola: se non sei root/sudo o `/dev/mapper` e i dischi non sono visibili, non procedere: da un container non puoi modificare l'host.
2. Backup e allineamento GPT.
   - Se il disco è più grande della tabella salvata, salva prima: `sfdisk -d /dev/<disk> > /root/<disk>-sfdisk-<timestamp>.txt`, `sgdisk --backup=/root/<disk>-gpt-<timestamp>.bin /dev/<disk>`, `sgdisk --print=/dev/<disk> > /root/<disk>-gpt-print-<timestamp>.txt`.
   - Poi `sgdisk -e /dev/<disk>` per spostare il backup GPT in coda al disco e `partprobe /dev/<disk>` o `partx -u /dev/<disk>`.
   - Regola: fallo prima di growpart, perché un backup GPT vecchio può far percepire al kernel meno spazio di quanto c'è.
   - Regola: se l'ipervisore lo consente, crea uno snapshot prima; i backup locali sono una riduzione di rischio, non una sostituzione.
3. Cresci la partizione.
   - Usa `growpart /dev/<disk> <numero-partizione>` per l'ultima partizione adiacente allo spazio libero; verifica con `lsblk` che lo spazio sia davvero dopo quella partizione.
   - Regola: usa lo strumento di crescita invece di un editor interattivo, perché è più sicuro e evita scritture multiple della tabella.
   - Regola: se la partizione non è l'ultima o lo spazio libero non è contiguo, fermati: non è possibile estenderla semplicemente.
4. Aggiorna il volume fisico.
   - Esegui `pvresize /dev/<disk><partizione>`.
   - Regola: usa la partizione esistente come PV, non il disco intero, salvo configurazione corretta; verifica con `pvs`.
5. Cresci il volume logico e il filesystem.
   - Identifica il LV con `lvs` o `lvdisplay` e usa il path completo, ad esempio `/dev/mapper/<vg>-<lv>` o `/dev/<vg>/<lv>`.
   - Esegui `lvextend -l +100%FREE -r /dev/mapper/<vg>-<lv>`.
   - Regola: `-r` avvia la crescita del filesystem; usalo solo se il filesystem supporta resize online. Se non lo supporta, estendi il LV e poi usa il comando di resize adeguato al filesystem, verificandolo prima.
   - Regola: se dopo `pvresize` il VG ha spazio libero zero, non forzare: serve un disco nuovo come PV o un disco virtuale più grande.
6. Verifica il risultato.
   - Esegui `df -hT <montatura>`, `lsblk`, `pvs`, `vgs`, `lvs`, `findmnt <montatura>`.
   - Controlla che filesystem e LV siano più grandi, che il VG abbia lo spazio atteso e che la montatura resti attiva senza riavvio o restart di servizi/container.
   - Regola: non considerare il lavoro fatto solo se `df` cambia: verifica anche `lvs` e `vgs`.
   - Esegui `sgdisk -v /dev/<disk>` per controllare la tabella; un avviso su partizione non allineata a 2048 settori non blocca se non c'è LUKS, ma per cifratura future conviene riallineare.

## Risultato richiesto
Partizione, PV, LV e filesystem estesi online, montatura funzionante, nessun riavvio. Fornisci valori prima/dopo, comandi usati, backup creati e avvertenze su spazio VG residuo, allineamento e numero di segmenti LV.
