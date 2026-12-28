---
name: Aggiornamenti pacchetti Python sicuri
description: "Aggiorna in modo sicuro i pacchetti Python condivisi: mappa i
  vincoli a monte, aggiorna solo se restano compatibili, ripristina subito in
  caso di rottura e chiude con import e pip check puliti. Se un pacchetto
  risulta installato ma incompleto, reinstalla insieme il pacchetto
  complementare che contiene i file. Usalo quando l'utente approva
  l'aggiornamento o la riparazione di pacchetti Python installati."
---

# Aggiornamenti pacchetti Python sicuri

## Procedura

1. **Delimita il perimetro.** Verifica l'ambiente in uso (`python3 -m pip --version`, `python3 -c "import sys; print(sys.prefix)"`) e tieni l'elenco dei pacchetti approvati dall'utente. Lavora sull'ambiente utente o sul virtualenv dell'applicazione.
   - Mai `sudo` né pacchetti di sistema, salvo richiesta esplicita.
   - Un pacchetto alla volta: così sai quale ha causato un problema.

2. **Fotografa lo stato attuale.** Salva il freeze in una cartella temporanea approvata: `python3 -m pip freeze > /tmp/opencode/pip-freeze-$(date +%F-%H%M).txt`. Per ogni candidato esegui `python3 -m pip show <pkg>` e annota versione, `Requires` e `Required-by`.
   - La versione esatta annotata è il punto di ripristino: senza di essa il rollback è un indovinello.

3. **Mappa i vincoli.** Esegui `python3 -m pip check` per vedere i conflitti già presenti. Per ogni candidato leggi i pacchetti che lo richiedono e i loro limiti: `python3 -c "from importlib.metadata import requires; print(requires('<pkg>'))"` sui dipendenti.
   - Se un dipendente fissa un limite superiore incompatibile, non aggiornare: segnala il blocco e attendi.

4. **Prova a secco.** Esegui `python3 -m pip install --dry-run --upgrade --upgrade-strategy only-if-needed <pkg>` e leggi l'elenco di pacchetti e versioni che verrebbero toccati, inclusi i trascinati.
   - Se il dry-run cambierebbe anche pacchetti non approvati, fermati e chiedi conferma.
   - Prima di aggiornare una libreria usata da un'applicazione, controlla gli import del suo codice (es. `Icon` da `mcp.types`): se il codice usa l'API della versione installata, non aggiornarla e dichiara che resta a quella versione.

5. **Aggiorna.** Esegui `python3 -m pip install --upgrade --upgrade-strategy only-if-needed <pkg>`, dopo aver spiegato in una riga cosa stai per cambiare.

6. **Verifica dopo ogni aggiornamento.**
   - `python3 -m pip check`
   - importa ogni modulo a valle elencato in `Required-by`: `python3 -c "import <modulo>; print(<modulo>.__version__)"`
   - esegui un test minimo della funzione che usa il pacchetto (un comando breve dell'applicazione o uno script di pochi secondi)
   - se l'applicazione gira, controlla i log per nuovi traceback
   - Non passare al pacchetto successivo finché questi controlli non passano.

7. **Ripara installazioni incomplete.** Se un pacchetto sembra installato ma mancano file (es. `fastmcp` senza `fastmcp/__init__.py`), individua il pacchetto complementare che li contiene (es. `fastmcp-slim`) e reinstalla entrambi con `uv` nello stesso ambiente.
   - Gli import che passano non bastano: dopo la riparazione riprova l'avvio reale dell'app o del server e il test completo, poi controlla la versione risultante dei pacchetti coinvolti.

8. **Ripristina al primo errore.** Se import, test o `pip check` falliscono, reinstalla subito la versione precedente: `python3 -m pip install '<pkg>==<versione-precedente>'`, poi ripeti i controlli del passo 6.
   - Non lasciare l'ambiente rotto per "vedere se si sistema".
   - Se il ripristino non basta, reinstalla i pacchetti toccati dal freeze salvato e segnala l'accaduto.

9. **Chiudi con la verifica globale.** `python3 -m pip check` deve essere pulito, tutti i moduli principali devono importare e, se esiste un comando di avvio, eseguilo per pochi secondi. Elimina i file temporanei creati, conservando il freeze se può servire.

## Come consegnare il risultato
- Tabella breve in italiano: pacchetto, versione precedente → nuova (o ripristinata), esito.
- Una riga per ogni pacchetto bloccato, con il motivo (es. "richiede < X") e quando potrà essere aggiornato.
- Concludi con l'esito finale: `pip check` pulito e moduli importati senza errori.

## Regole
- Mai mostrare chiavi o segreti, anche quando i pacchetti riguardano provider.
- Non disinstallare o rimuovere ambienti per risolvere un conflitto: aggiorna, reinstalla o ripristina.
- Un salto di versione maggiore è un cambio separato: chiedi approvazione prima di applicarlo.
