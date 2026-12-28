# Convenzione multilingue (openbot-scripts)

Questo documento definisce la convenzione per rendere il repository multilingue. È il riferimento per chi prepara o aggiorna le traduzioni.

## Lingue supportate

Codici lingua (ISO 639-1) usati nei nomi file:

- `it` — italiano
- `en` — inglese
- `fr` — francese
- `es` — spagnolo
- `de` — tedesco
- `pt` — portoghese

## Convenzione per i file Markdown (skill e documenti)

- I file Markdown tradotti usano il suffisso lingua prima dell'estensione: `NOME.<lang>.md`.
- Per le skill la convenzione è: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` (nella stessa cartella della skill).
- Mantieni la stessa struttura del file originale: stessi heading, frontmatter, elenchi e ordine delle sezioni.
- Traduci solo il testo descrittivo. **Non tradurre** comandi, blocchi di codice, path, nomi di file, chiavi/parametri e valori tecnici.

## Convenzione per gli script Python

- Ogni file Python ha il suo suffisso lingua: `nome.it.py` è la versione canonica in italiano (coperta dai test), `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` sono le traduzioni parallele nella stessa cartella.
- Gli script nelle varie lingue devono avere lo stesso comportamento e gli stessi parametri; cambia solo il testo rivolto all'utente (help da riga di comando, messaggi, docstring/commenti) nella lingua corrispondente.
- Non introdurre dipendenze esterne per la traduzione o per l'esecuzione: gli script restano utilizzabili così come sono.

## Come integrare (per chi usa il repo)

- Scegli la lingua desiderata e copia solo i file con il suffisso di quella lingua (più gli eventuali file comuni necessari).
- Esempio: per usare una skill in francese, copia `SKILL.fr.md`; per usare uno script in spagnolo, copia `nome.es.py` (oppure `nome.it.py` per la versione canonica in italiano).
- Non è necessario copiare le versioni in altre lingue.

## Regole pratiche

- Non cancellare file esistenti (in particolare i file/cartelle il cui nome inizia per `skill`).
- Quando aggiungi una nuova lingua, usa il codice ISO 639-1 sopra indicato e mantieni lo stesso nome base del file.
- In caso di dubbio sulla forma di un termine tecnico, preferisci chiarezza e coerenza con gli altri file della stessa lingua.
