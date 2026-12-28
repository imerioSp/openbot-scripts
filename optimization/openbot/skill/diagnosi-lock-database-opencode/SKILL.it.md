---
name: Diagnosi lock database OpenCode
description: Diagnostica un turno OpenCode fallito con errore di salvataggio o
  lock sul database SQLite locale, distinguendo la concorrenza in scrittura da
  un errore di modello. Usala quando più agenti in parallelo producono turni
  persi, blocchi o chiusure anomale.
---

# Diagnosi lock database OpenCode

## Procedura

1. **Riconosci il sintomo**: turno non salvato nello storage di OpenCode oppure messaggio di database bloccato. Regola: trattalo come concorrenza SQLite, non come errore di modello, perché il turno è stato eseguito e solo la scrittura è fallita; non riprovare con un altro modello.
2. **Individua il database**: `/data/.local/share/opencode/opencode.db`. Regola: non toccare `/data/.config/OpenBot/openbot.db`, che contiene i consumi degli agenti e va aperto solo in sola lettura (`mode=ro`).
3. **Ispeziona log e dimensione**: controlla dimensione del file (`ls -lh`, `du -h`), cerca le occorrenze di lock nel log di OpenCode e contale per fascia oraria. Regola: correla i picchi con routine o loop in esecuzione, perché il lock dura di più con turni lunghi e paralleli.
4. **Non lanciare `opencode stats`** su questo database: è lento e tiene occupato il server.
5. **Mappa la concorrenza**: agenti attivi, routine in parallelo, server MCP caricati per agente. Regola: ogni MCP aggiunge righe scritte nel `kv` a ogni turno.
6. **Riduci le scritture parallele** in ordine di impatto:
   - sposta le routine pesanti su thread (`runIn: "thread"`) così ogni run riparte da un contesto breve;
   - metti in pausa o elimina loop che falliscono di continuo, soprattutto quelli che richiedono un'azione umana;
   - taglia gli MCP inutilizzati per agente, tenendo solo quelli usati dal lavoro;
   - abbassa il numero di agenti eseguiti in parallelo.
7. **Per un database fermo o troppo grande**: ferma il server OpenCode, esegui `VACUUM` (ed eventuale pulizia della cache degli schemi MCP), poi riavvia. Regola: farlo a server fermo, altrimenti il lock peggiora; verifica anche lo spazio libero su disco.
8. **Valuta i fix strutturali**: retry con backoff esponenziale sui timeout di lock, sharding per sessione o per albero di sessioni, aggiornamento di OpenCode. Regola: la versione installata può non ritentare i lock, quindi verifica la versione e considera l'aggiornamento.
9. **Se è bloccato il turno di un altro agente**: non ripetere la stessa richiesta; leggi gli step e le evidenze già prodotte, completa il resto e chiedi solo la parte mancante.
10. **Verifica dopo le modifiche**: ricontrolla il log per nuove occorrenze di lock, confronta i turni falliti e misura i token per chiamata degli agenti pesanti.

## Formato del risultato

- Messaggio breve in italiano (massimo dieci righe): causa (lock SQLite), cosa è già stato applicato, cosa resta da fare.
- Tabella per gli agenti anomali: agente | token per chiamata | causa | azione.
- Distingui sempre errore di modello da errore di storage e non attribuire i blocchi ai prompt.
- Per spese, invii, accessi o azioni irreversibili prepara la proposta e chiedi conferma.

## Verifica

- Nessuna nuova occorrenza di lock nel log dopo le modifiche.
- Meno turni falliti e meno token per chiamata sugli agenti pesanti.
- `opencode.db` stabile in dimensione e `openbot.db` intatto, mai modificato.
