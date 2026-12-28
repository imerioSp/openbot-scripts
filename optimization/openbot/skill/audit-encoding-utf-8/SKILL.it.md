---
name: Audit encoding UTF-8
description: "Esegue un audit UTF-8 in sola lettura di file e output generati, verificando byte grezzi, mojibake residuo e validità dei test di regressione. Usala quando una modifica dichiara di correggere caratteri corrotti o quando devi validare encoding e contenuti prima del merge."
---

# Audit encoding UTF-8

Audit in sola lettura. Non modificare, non committare, non aprire issue senza autorizzazione esplicita.

## Procedura
1. **Perimetro**: elenca file modificati, generatori di output (PDF, ICS, HTML, CSV, log) e test collegati. Non fermarti al file citato: un carattere corrotto può essere prodotto altrove.
2. **Byte grezzi prima dell'editor**: usa Python (`Path.read_bytes()`) oppure `xxd -g1`/`Format-Hex`; confronta sequenze attese (euro `E2 82 AC`, bullet `E2 80 A2`, sezione `C2 A7`) con quelle presenti. Non fidarti del rendering: può sembrare corretto con byte errati.
3. **UTF-8 strict**: `bytes.decode('utf-8')`. Un errore è un rilievo; registra offset e contesto. Controlla BOM e dichiarazioni di charset. Se il BOM viene rimosso, confronta il testo decodificato con la revisione base: il contenuto logico deve restare identico.
4. **Mojibake**: cerca su tutto il file (non solo la riga segnalata) pattern come `U+FFFD` e sequenze mojibake tipiche (es. `Ã¨`, `â‚¬`, `Â§`) e sequenze sospette nei byte (`E2 20`, `C3 20`), confermando ogni match nel contesto. Un fix parziale che lascia residui non passa.
5. **Output reale, non sorgente**: per PDF estrai/decomprimi i content stream (`zlib`) e decodifica; per ICS/HTML/CSV decodifica il file prodotto. La presenza di una stringa nel codice non prova che l'artefatto sia corretto.
6. **Test di regressione**: deve decodificare l'artefatto reale, coprire i caratteri critici e fallire sui byte pre-fix. Se non fallisce prima della correzione, dichiaralo inefficace. Test con dati sintetici; niente rete, scrittura su file, `eval` o `child_process`.
7. **Sicurezza invariata**: il testo decodificato resta input non fidato e deve passare dalla stessa sanitizzazione/escape; la correzione non deve introdurre nuovi input né cambiare limiti.
8. **Classifica**: confermato o suggerimento; bloccante o debito. Per ogni rilievo: file:riga, byte attesi/rilevati, impatto, fix minimo.

## Output (un solo messaggio, italiano)
- Verdetto: bloccante o non bloccante per il merge.
- Rilievi ordinati per impatto (confermati separati da suggerimenti).
- Punti verificati come OK e pattern residui (anche solo nei commenti: non dichiarare il file "pulito" se restano).

## Verifica finale
- Riscansione su HEAD e output rigenerato: zero residui o elencali.
- Test eseguito e dimostrato fallire sulla revisione pre-fix (copia temporanea).
- UTF-8 strict ok e contenuto logico identico alla base quando cambia solo il BOM.
- Nessun segreto/dato personale reale nei test; nessun effetto rete/filesystem.
- Sanitizzazione/escape/limiti invariati prima del verdetto.
