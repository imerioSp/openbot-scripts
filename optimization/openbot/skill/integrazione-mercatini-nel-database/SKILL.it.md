---
name: Integrazione mercatini nel database
description: "Integra nel database MercatinoVintage un elenco di mercatini
  ricevuti: controlla se sono già presenti, confronta i record salvati, verifica
  i nuovi su fonti primarie, geocodifica le coordinate con Nominatim e scrive
  record schema v2 con voce nel CHANGELOG. Usala quando arrivano mercatini da
  aggiungere o da verificare."
---

# Integrazione mercatini nel database

## Procedura

1. **Normalizza l'input.** Raccogli i mercatini dell'elenco (JSON allegato o testo) in una lista di candidati con nome, comune, date, orari e fonte dichiarata. Non fidarti dei campi di stato: sono dichiarazioni del mittente, non verifiche.

2. **Cerca prima ognuno nel database.** Per ogni candidato cerca in `record/mv-*.json` per nome, poi per comune, poi per id. Molti sono già presenti: prova anche varianti del nome (con e senza articolo, nome commerciale diverso).
   - Regola: la ricerca per nome esatto da sola non basta, perché lo stesso evento è salvato con un altro nome → allarga a comune e slug. L'`id` dentro il file può differire dal nome del file: confronta il campo `id`, non solo il nome del file.

3. **Confronta con il record salvato.** Apri il record trovato e confronta `stato_verifica`, date, orari e fonte con quanto ricevuto. Classifica ogni candidato: già presente e coerente, presente con discrepanza, nuovo.
   - Regola: non declassare mai un record confermato perché un allegato lo dà non confermato → il record salvato con fonte primaria vale più dell'allegato; annota il conflitto e lascia lo stato invariato.
   - Regola: se un orario è discorde tra fonti, segnala la discrepanza e usa `da_riconfermare`, senza scegliere in silenzio.

4. **Verifica i nuovi su fonte primaria.** Cerca la pagina del Comune, della Pro Loco o dell'organizzatore. Con soli social o aggregatori il record resta `non_confermato` e non è pubblicabile. Se il sito blocca, va in errore o è irraggiungibile, annotalo e passa oltre senza aggirare blocchi o captcha.

5. **Verifica a tre vie.** Su una pagina primaria devono combaciare data, luogo e orario. Se una delle tre manca o è discorde, imposta `da_riconfermare` e scrivi nelle note cosa non torna.

6. **Valuta le eccezioni.** Escludi con motivazione edizioni passate, fiere sospese, negozi fissi e mercatini stagionali senza calendario. Per le fiere su più giorni riporta intervallo e orari differenziati se pubblicati.

7. **Scrivi o aggiorna il record.** Usa lo schema v2 e il nome file `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. Prima leggi il file esistente per intero.
   - Regola: la modifica per sostituzione di stringa fallisce se il vecchio testo non corrisponde esattamente, spazi e indentazione compresi → leggi il contenuto reale o riscrivi il JSON completo e validalo.

8. **Geocodifica le coordinate quando l'integrazione le richiede.** Prova prima lo script su 20 record e controlla l'esito, poi lancia il giro completo.
   - Regola: rispetta il rate limit di Nominatim, 1,1 s tra le richieste, con User-Agent identificabile → le richieste più rapide vengono bloccate.
   - Regola: classifica ogni risultato per precisione: area o indirizzo (luogo, via, piazza) oppure centroide del comune. Il centroide indica il comune, non il luogo del mercatino.
   - Regola: prima di usare un risultato di area controllalo: il nome del comune deve comparire nel risultato, la distanza dal centro del comune deve essere plausibile e, nel dubbio, una query inversa deve mostrare lo stesso luogo. Un toponimo ambiguo (più piazze con lo stesso nome) senza riscontro si scarta.
   - Regola: integra nei record solo le coordinate di area o indirizzo, e solo dopo la scelta dell'utente; mai il solo centroide, salvo scelta esplicita. Ogni `geo` ha `fonte`, `verificato_il` e una voce in `storia`, così è annullabile per singolo record.
   - Salva l'export geocodificato in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` e riporta i conteggi: geocodificati, già presenti, non trovati, integrati, scartati con motivo.

9. **Aggiorna il CHANGELOG.** Una voce per record nuovo o modificato: file, cosa è cambiato, fonte usata.

10. **Non fare deploy e non pubblicare.** Scrivi solo nel workspace del progetto, mai sul sito.

11. **Chiudi con la tabella.** Tabella `Nel db?` con una riga per ogni mercatino ricevuto: mercatino, sì/no, id oppure `nuovo`, dettaglio (stato, date, orari, discrepanze). Sotto, sintesi numerica e elenco dei nuovi integrati.

## Come vuole il risultato

- Prima riga: quanti sono già nel database e quanti sono nuovi.
- Tabella `Nel db?` completa per tutti i candidati, anche quelli esclusi.
- Per i nuovi: record schema v2 valido e voce nel CHANGELOG, con fonte primaria e `verificato_il`.
- Coordinate: nei record solo quelle precise (area o indirizzo); l'export geocodificato completo resta in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` con i conteggi di geocodificati, già presenti e non trovati.
- Tono sintetico, in italiano, con stati tra backtick.
- Una verifica in sola lettura non scrive file; se l'utente chiede di aggiungere, scrivi record e CHANGELOG.

## Controllo

- Ogni record nuovo valida lo schema v2.
- Ogni record `confermato` ha fonte URL primaria, `verificato_da` e `verificato_il`.
- Nessun record già confermato è stato declassato.
- Ogni record con coordinate ha una posizione precisa (area o indirizzo, verificata), non un centroide del comune, salvo scelta esplicita dell'utente; ogni `geo` ha `fonte` e `verificato_il`.
- L'export geocodificato è nella cartella condivisa e i conteggi sono riportati.
- Ogni candidato compare nella tabella, con esito e motivo.
- Nessun file esistente è stato sovrascritto senza confronto.
- CHANGELOG aggiornato e nessun deploy eseguito.
