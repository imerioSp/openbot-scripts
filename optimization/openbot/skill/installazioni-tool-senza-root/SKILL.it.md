---
name: Installazioni tool senza root
description: Installa tool e pacchetti su un server senza root usando micromamba
  in spazio utente e wrapper in una dir già nel PATH. Usala quando sudo manca o
  non è disponibile e servono strumenti come poppler, qpdf, ghostscript, zip,
  Java o epubcheck.
---

## Procedura

1. **Accerta i privilegi.** Esegui `id -u` e `command -v sudo`. Se non sei root e `sudo` manca o non funziona, procedi solo in spazio utente. Regola: non proporre né tentare `sudo apt install` quando sudo non esiste, perché fallisce e fa perdere tempo.

2. **Scegli le directory di destinazione.** Tieni gli ambienti sotto una dir dedicata (es. `/data/tools`) e i binari esposti in una dir già nel `PATH` (es. `/data/.local/bin`). Controlla con `echo "$PATH"` e crea le dir mancanti con `mkdir -p`. Regola: non usare `export PATH=...` in una sessione, perché non sopravvive alla sessione successiva.

3. **Installa o riusa micromamba.** Se non c'è, scarica il binario statico (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) e mettilo in `/data/.local/bin`, così è raggiungibile senza attivazione. Regola: micromamba non richiede root, a differenza di apt.

4. **Crea un ambiente per famiglia di tool.** Esempio: `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Regola: non installare nel base, perché un pacchetto rotto compromette tutti gli altri.

5. **Esponi i comandi.** Per ogni binario che serve, crea un wrapper o un symlink in `/data/.local/bin` che punti all'eseguibile dell'ambiente (es. tramite `micromamba run -p /data/tools/pdfenv <cmd>` o path assoluto). Regola: nei wrapper imposta le variabili necessarie (es. `JAVA_HOME`) perché i tool standalone spesso non trovano l'interprete.

6. **Gestisci i tool standalone.** Per programmi distribuiti come archivio (es. epubcheck): scompatta sotto `/data/tools/<nome>` e crea un wrapper in `/data/.local/bin` che invochi lo script o il jar con l'interprete dell'ambiente. Regola: non copiare il solo jar, perché perde le librerie di supporto che stanno accanto.

7. **Verifica ogni tool prima di dichiarare l'installazione.** Esegui l'opzione di versione propria di ciascuno (`--version`, `-v`, `-version`). Regola: cattura anche stderr e controlla il codice di uscita, perché molti tool stampano la versione su stderr o escono con codice non zero.

8. **Esegui un test funzionale minimo.** Es. `pdfinfo` su un PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` su un EPUB valido. Regola: la sola presenza del binario non prova che le librerie condivise siano risolte.

9. **Documenta.** Annota in `AGENTS.md` o in un README percorsi dell'ambiente, wrapper creati e comando di verifica, così le sessioni successive non ripetono la scoperta.

## Formato del risultato

- Rispondi in italiano, conciso.
- Prima di ogni modifica spiega in una riga cosa farai.
- Elenca i tool installati con percorso e versione verificata.
- Segnala ciò che manca o che richiede comunque un'azione di sistema, senza chiedere installazioni di sistema.
- Non mostrare chiavi, token o segreti.

## Verifica finale

- `command -v <tool>` risolve in `/data/.local/bin`.
- `<tool> --version` (o l'opzione equivalente) restituisce la versione attesa.
- Un comando reale rappresentativo funziona (es. generare o validare un file).
- Ripetendo i comandi in una nuova shell il tool resta raggiungibile, segno che PATH persistente e wrapper sono corretti.
