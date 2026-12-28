---
name: Triage agente bloccato dal modello
description: Diagnostica un agente che non avanza (turno fermo, passi ripetuti, "model unavailable", pool free esaurito) e decide se riprovare, cambiare modello o provider, o spezzare il lavoro. Usala quando un turno si blocca o si ripete, o quando la quota free di un provider è finita.
---

# Triage agente bloccato dal modello

Obiettivo: capire in pochi minuti perché un agente non avanza e sbloccarlo senza perdere lavoro.

## Segnali e causa probabile

| Segnale | Causa probabile | Prima azione |
|---|---|---|
| "The agent stopped", turno senza testo | modello lento o instabile | apri `list_agents`, leggi il modello, prova un task minimo |
| "Model unavailable" | provider, chiave o connettore | controlla provider e chiave; non è il modello |
| Limite modelli free raggiunto | quota del pool esaurita | aspetta il reset o passa a un free di un altro provider |
| Passi ripetuti, stesso tool in loop | contesto troppo grande o istruzione ambigua | spezza il lavoro, nuovo contesto più piccolo |
| Turni interrotti sempre sullo stesso modello | modello inadatto a lavori lunghi | usa quel modello solo per task brevi e isolati |
| Risposta 200 ma contenuto vuoto | modello di ragionamento ha consumato i token nel pensiero | ripeti con budget output maggiore; se persiste, cambia modello |
| "Internal service failure" su `opencode-go/*` | instabilità temporanea del catalogo Go (stessa chiave di `opencode`) | prova equivalente `opencode/...` o altro provider free; non cambiare chiave |
| Turno fallito con "could not save this turn" o "database is locked" | concorrenza in scrittura sul database SQLite, non il modello | segui la skill "Mitigare lock SQLite OpenCode"; non rimandare la stessa richiesta |

## Procedura

1. Leggi lo stato reale con `openbot.read_agent` o `list_agents`: provider, modello, fallback, limiti.
2. Fai un test minimo con la chiave configurata (se hai la skill "Test live provider e modello", seguila). Un "model unavailable" con chiave valida indica provider o connettore, non il modello.
3. Se è quota free: non rimandare la stessa richiesta nella stessa sessione. Aspetta il reset (le routine con `limitPolicy: wait` partono da sole) o passa a un free di un altro provider.
4. Se il turno si è fermato a metà lavoro: salva i risultati parziali su file, poi riparti con un contesto nuovo e più piccolo, non con la stessa sessione.
5. Se il modello si blocca solo sui lavori lunghi: tieni quel modello come ultimo fallback e spezza il compito in passi verificabili.
6. Verifica la ripresa con un passo piccolo e concreto, non con "dovrebbe funzionare".

## Regole

- Non reinstallare o riconfigurare provider senza motivo: prima distingui chiave, provider e modello.
- Non cambiare il modello di un agente senza dirlo: riporta quale modello consigli e perché.
- Un turno bloccato non è un errore dell'utente: sblocca tu, chiedi solo per chiavi o decisioni di costo.

## Verifica

- Una richiesta minima riceve una risposta con il modello atteso.
- Il lavoro ripreso produce un risultato verificabile (file, test, pagine), non solo un messaggio di stato.
- Report finale: causa, azione fatta, esito, prossimo passo.
