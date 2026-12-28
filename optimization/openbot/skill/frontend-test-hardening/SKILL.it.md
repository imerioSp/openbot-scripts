---
name: Frontend test hardening
description: "Indurisce i test frontend in jsdom: selettori per ruolo e label
  accessibile, timer finti per countdown e test temporali, href indipendenti da
  fuso orario e locale, DOM e init ricreati per ogni test, asserzioni sullo
  stato reale (aria-busy, aria-invalid, focus). Usala quando scrivi o correggi
  test UI jsdom fragili o flaky."
---

# Frontend test hardening (jsdom)

## Procedura

1. **Ispeziona la suite esistente.** Apri il file di test e classifica ogni test per tipo di fragilità: selettori CSS, dipendenza dal tempo, dipendenza da fuso/locale, stato condiviso, asserzioni su classi. Decidi per ciascuno se va riscritto.

2. **Sostituisci i selettori fragili.** Usa prima `getByRole` con il nome accessibile, poi `getByLabelText` per i campi, `getByText` per il contenuto; aggiungi `data-testid` solo quando non esiste un nome accessibile stabile.
   - Regola: non usare classi o `nth-child`, si rompono a ogni refactor di markup.

3. **Isola il tempo.** In `beforeEach`: `vi.useFakeTimers()`. Per countdown e scadenze: `vi.advanceTimersByTime(ms)` e asserisci il valore atteso. In `afterEach`: `vi.useRealTimers()`.
   - Regola: senza il ripristino in `afterEach` i test successivi restano pendenti o falliscono a caso.

4. **Rendi gli href indipendenti dalla macchina.** Costruisci l'atteso con stringhe letterali e asserisci i parametri del link uno per uno (date, titolo, location con valori fissi).
   - Regola: non generare l'atteso con `new Date()` o `toLocaleDateString()`, il risultato cambia con fuso orario e locale.

5. **Ricrea DOM e init per ogni test.** In `beforeEach`: azzera `document.body.innerHTML`, reinizializza il modulo con i suoi listener, ripristina i mock (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Regola: senza reset listener e stato dell'init si accumulano e i test diventano flaky.

6. **Asserisci lo stato reale, non le classi.** Verifica `aria-busy`, `aria-invalid`, `disabled`, e dove va il focus (`document.activeElement` sul primo campo errato o sul riepilogo). Per il doppio invio: simula due submit e controlla che la guardia blocchi il secondo (una sola chiamata all'handler o al fetch).
   - Regola: le classi CSS non riflettono lo stato accessibile effettivo.

7. **Allinea i commenti al comportamento.** Se un commento in un file di produzione (es. `js/calendar.js`) descrive prima/durante init, verifica cosa fa davvero il codice e correggi solo il commento se è errato.
   - Regola: non cambiare la logica di produzione per far passare un test, salvo il minimo indispensabile per renderla testabile.

8. **Esegui le verifiche.** `npm test`, poi i validator del progetto (`validate-html`, `validate-ics` o equivalenti). Ripeti la suite con fusi diversi, es. `TZ=UTC npm test` e `TZ=Europe/Rome npm test`.
   - Regola: considera fatto solo ciò che passa con tutti i fusi provati.

9. **Chiudi pulito.** Ferma preview e processi lanciati; se hai avviato loop o server, salva i PID in un array (`pids+=($!)`) e uccidi quelli, poi verifica con `pgrep -af "..."` che non resti nulla. Non fare merge né deploy.

## Come vuole il risultato l'utente

- Test verdi e non flaky, indipendenti da macchina, fuso e locale.
- Modifiche di produzione minime e solo per testabilità.
- Un solo messaggio finale con: nuove modifiche, nuovo SHA del commit, esito dei test (e dei validator).
- Nessun merge, nessun deploy, nessuna issue aperta senza consenso esplicito.

## Come verificare

- `npm test` verde, con il conteggio dei test riportato.
- Validator del progetto verdi.
- Stessa suite verde con almeno due `TZ` diversi.
- `git log -1` mostra lo SHA del commit sul branch giusto.
- `pgrep` non trova processi orfani.
