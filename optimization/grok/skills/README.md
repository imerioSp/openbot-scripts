# Skill e istruzioni per agenti

Questa cartella raccoglie skill e template di istruzioni usati per far lavorare gli agenti in modo più economico e più ordinato. L'obiettivo è lo stesso della raccolta di script: **risparmiare token garantendo comunque un'alta qualità dell'output**.

I testi sono generici: non contengono nomi di persone, email, identificativi di agenti o riferimenti a progetti privati. Puoi copiarli e adattarli.

## Contenuto

| Percorso | Tipo |
|---|---|
| `governance-autonoma-e-proattiva/SKILL.it.md` | Skill |
| `script-python-condivisi/SKILL.it.md` | Skill |
| `produzione-brano-ai/SKILL.it.md` | Skill |
| `checklist-uscita-distrokid/SKILL.it.md` | Skill |
| `ultra-human-mode/SKILL.it.md` | Skill |
| `agent-instructions/coordinatore.md` | Template di istruzioni |
| `agent-instructions/agente-specialistico.md` | Template di istruzioni |
| `agent-instructions/routing-modelli-free.md` | Template di istruzioni |
| `agent-instructions/soglia-consumo-settimanale.md` | Template di istruzioni |
| `agent-instructions/handoff-e-anti-sprawl.md` | Template di istruzioni |
| `agent-instructions/riuso-script-cli.md` | Template di istruzioni |

## Come installarle in Grok Bot

1. Apri la skill che ti serve e leggila: è un file Markdown con un blocco iniziale `name` e `description`.
2. Crea una skill nell'agente con lo stesso nome e incolla il contenuto del file, oppure chiedi all'agente di salvarla come skill riutilizzabile.
3. Per i template di istruzioni, copia il testo nelle istruzioni dell'agente: il coordinatore usa `coordinatore.md`, gli specialisti usano `agente-specialistico.md`, e gli altri file si aggiungono solo se servono.
4. Dopo l'importazione, verifica che l'agente citi la skill quando il compito corrisponde alla sua descrizione, e correggi una sola regola alla volta se il comportamento non è quello atteso.

Non esiste un formato proprietario oltre al Markdown. Se la tua installazione di Grok Bot ha una libreria di skill, inserisci ogni cartella che contiene `SKILL.it.md` (o `SKILL.en.md` in inglese) in quella libreria.

## Come adattarle ad altri agenti

- **Cursor:** copia una skill in una regola del progetto (per esempio sotto `.cursor/rules/`) oppure incollala nelle istruzioni dell'agente. Tieni il nome del file uguale al nome della skill.
- **Claude Code:** copia la cartella della skill dove Claude Code legge le skill del progetto o dell'utente, mantenendo il file `SKILL.it.md` (o `SKILL.en.md`). I template di istruzioni possono stare in `CLAUDE.md`.
- **OpenBot o un agente custom:** salva i file in una cartella di skill o istruzioni letta all'avvio. Se l'agente non supporta le skill, concatena i template pertinenti nel prompt di sistema, senza duplicare le stesse regole in più punti.

In tutti i casi lascia invariati i vincoli di sicurezza: niente segreti nel testo, niente pubblicazioni senza ok esplicito, approvazione del proprietario per pagamenti, invii verso l'esterno e azioni irreversibili.

## Tabella riassuntiva

| Elemento | Cosa fa | Quando usarla | Guadagno atteso |
|---|---|---|---|
| `governance-autonoma-e-proattiva` | Definisce autonomia, anti-sprawl, gate delle routine verso il coordinatore e i casi in cui serve il proprietario. | Quando un agente o una routine deve decidere se procedere, chiedere o fermarsi. | Meno interruzioni e meno turni di conferma; le decisioni reversibili non risalgono al proprietario. |
| `script-python-condivisi` | Impone di cercare e riusare gli script CLI prima di rifare un lavoro a mano, e di rendere generici i nuovi script. | Prima di un'attività ripetitiva o quando si crea uno script Python. | Meno token: il lavoro deterministico esce dal prompt e l'agente legge un output breve. |
| `produzione-brano-ai` | Descrive la produzione di un brano AI dalla richiesta alla consegna, riusando mastering, trascrizione e lyric video. | Per ogni nuova canzone AI, traduzione o strumentale, senza pubblicare. | Meno ripianificazioni e meno script riscritti; consegna in un solo messaggio. |
| `checklist-uscita-distrokid` | Checklist dei campi, degli errori già visti e dell'anteprima prima di un'uscita su DistroKid. | Quando si prepara o si invia un singolo o un album dal browser. | Una sola sessione browser e meno invii da correggere; nessun extra a pagamento non approvato. |
| `ultra-human-mode` | Riscrive testi rivolti a persone togliendo i segnali di scrittura artificiale, senza cambiare i fatti. | Post, email, risposte e bozze multilingue che devono suonare naturali. | Qualità del testo più alta, senza aggiungere informazioni inventate. |
| `agent-instructions/coordinatore.md` | Istruzioni per l'agente che smista il lavoro e decide al posto del proprietario sulle scelte reversibili. | Quando configuri l'agente che coordina gli altri. | Un solo messaggio per consegna e meno passaggi tra agenti. |
| `agent-instructions/agente-specialistico.md` | Istruzioni per uno specialista: perimetro, riuso script, handoff e approvazioni. | Quando configuri un agente di analisi, contenuti, test o sviluppo. | Meno lavoro fuori perimetro e meno messaggi di sola conferma. |
| `agent-instructions/routing-modelli-free.md` | Ordine di scelta tra script CLI, modelli gratuiti e fallback economici. | Quando l'agente deve scegliere come eseguire un compito. | Risparmio di crediti, con controllo di qualità e attenzione ai dati privati. |
| `agent-instructions/soglia-consumo-settimanale.md` | Limita i lavori non bloccanti quando il consumo settimanale è alto. | Prima di avviare lavori lunghi, o quando il limite settimanale è vicino. | Evita di esaurire la quota prima del reset. |
| `agent-instructions/handoff-e-anti-sprawl.md` | Passaggi lunghi su file, un responsabile per fase, zero conferme tra agenti. | Quando più agenti si passano un lavoro. | Meno token spesi a rileggere conversazioni e meno agenti duplicati. |
| `agent-instructions/riuso-script-cli.md` | Promemoria breve: `--help`, JSON, `--dry-run`, chiavi solo da variabili d'ambiente. | Come istruzione corta accanto agli script del repository. | Output più corto e meno errori di esecuzione. |

## Licenza

Questi file fanno parte di openbot-scripts e sono distribuiti con Apache License 2.0. Vedi `LICENSE` e `NOTICE` nella radice del repository.
