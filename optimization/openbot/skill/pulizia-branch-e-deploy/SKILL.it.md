---
name: Pulizia branch e deploy
description: "Esegue la pulizia periodica dei branch Git e dei deploy Vercel più
  vecchi di 7 giorni: elimina solo quelli sicuri, elenca quelli da decidere e
  riporta cancellati e saltati con il motivo. Usala per le pulizie settimanali
  approvate o quando serve liberare branch e preview obsolete."
---

# Pulizia branch Git e deploy Vercel

## Procedura

1. **Inventario GitHub.** Elenca i repo dell'utente: escludi fork, archiviati e senza push recenti. Usa il server MCP GitHub; se un tool manca, usa il connettore GitHub di Composio già autorizzato.
   - Non aggirare un tool mancante con la shell: le cancellazioni devono passare da un connettore autorizzato e tracciato.

2. **Dati per repo.** Per ogni branch non-default annota: data dell'ultimo commit, se è protetto, stato della PR collegata (aperta/chiusa/mergiata) e se il tip del branch coincide con la head della PR.
   - Se l'API non restituisce la data, marca il branch come "non datato": non indovinare e non cancellarlo.

3. **Decisione.** Cancella un branch solo se valgono tutte: ultimo commit >7 giorni, non protetto, non default, PR mergiata il cui tip coincide con la head.
   - Mai cancellare default, protetti o con PR aperta.
   - PR mergiata ma con commit extra dopo il merge (tip ≠ head): non cancellare, segnala.
   - Branch vecchi non mergiati: elencali soltanto.

4. **Cancellazione.** Esegui le delete con il tool disponibile. Se il server MCP GitHub non ha il delete, usa il connettore GitHub di Composio. Se nessuno dei due ha il delete, fermati e riporta quale tool serve.
   - Non usare la shell per sopperire, perché bypassa permessi e traccia delle azioni.

5. **Verifica branch.** Riconta i branch per repo prima e dopo; conferma il numero cancellato, gli errori e che default e protetti esistano ancora.

6. **Vercel.** Elenca i deploy per progetto. Non toccare mai: deploy di produzione, deploy collegati a domini personalizzati, i 5 deploy più recenti per progetto. Elimina solo preview più vecchie di 7 giorni.
   - Se il connettore Vercel non è connesso o manca il tool di delete, riporta e salta: non aggirare.
   - I deploy vecchi di produzione restano, anche se molto vecchi.

7. **Report.** Elenca i cancellati per repo, i saltati con motivo (non mergiati, PR aperta, tip ≠ head, non datati, protetti) e i deploy toccati. Chiudi con `✅ **Lavoro completato**` o `⏳ **Lavoro in corso**` con il motivo.

## Formato del risultato

- Report breve in italiano, elenco puntato: prima i cancellati, poi i saltati con motivo.
- Non chiedere conferma per ciò che la routine ha già approvato; chiedi solo per i casi ambigui.
- Non elencare branch o deploy intatti se non come "saltati con motivo".

## Controlli finali

- Conteggio branch prima/dopo coerente con il numero dichiarato.
- Default e branch protetti ancora presenti.
- Nessun deploy di produzione o con dominio personalizzato eliminato.
- Ultima riga esattamente `✅ **Lavoro completato**` oppure `⏳ **Lavoro in corso**` con il motivo.
