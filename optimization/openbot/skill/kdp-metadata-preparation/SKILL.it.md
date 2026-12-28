---
name: KDP metadata preparation
description: "Prepara i metadati KDP di un libro low-content: descrizione in HTML con soli tag ammessi, esattamente 3 categorie dal selettore KDP, adult only ed età minima per ogni versione, con verifica finale obbligatoria contro la guida di pubblicazione KDP. Usa quando devi compilare o aggiornare la scheda metadati di un libro destinato ad Amazon KDP."
---

# Skill: KDP metadata preparation

# Preparazione metadati KDP

## Procedura

1. Raccogli dal brief: titolo, sottotitolo, nicchia, lingua, marketplace, trim size, numero pagine, versioni previste (cartacea e Kindle) e pubblico. Non inventare dati mancanti: chiedili.

2. Verifica che le tabelle `kdp_*` necessarie (`kdp_metadata`, `kdp_pipeline_log`) esistano; se ne manca una, segnalala e fermati invece di creare strutture alternative.

3. Prepara i campi: titolo, sottotitolo, descrizione, 7 keyword, 3 categorie, prezzo, royalty stimata.

4. Scrivi la descrizione in HTML usando solo i tag ammessi da KDP: `p`, `ul`, `li`, `b`, `i`. Controlla che ogni tag aperto sia chiuso, perché il campo Description accetta HTML ma tag non ammessi o sbilanciati vengono rifiutati o mostrati come testo. Accoda a ogni versione una riga di chiusura in HTML con formato, dimensioni e pagine (es. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Scegli esattamente 3 categorie tra quelle realmente presenti nel selettore KDP, verificandole nel selettore del marketplace di riferimento; KDP ne consente al massimo 3 e percorsi non esistenti non vengono accettati. Se una categoria attesa non compare, prendi la più vicina disponibile e annota la sostituzione nel report.

6. Per ogni versione (cartacea e Kindle) indica sempre e in modo esplicito `Adult only: Sì/No` ed `Età minima di lettura: N+`; è un campo obbligatorio della scheda e va compilato separatamente per entrambe le versioni.

7. Rispetta le regole KDP sui testi: niente "free", "best", nomi di marchi o autori altrui, tutto maiuscolo, promesse mediche o legali, dati personali. Sostituisci con una formulazione neutra e descrittiva.

8. Imposta 7 keyword utili e distinte, senza ripetere il titolo né usare marchi; usa varianti di ricerca reali della nicchia.

9. Calcola la royalty con la formula KDP del marketplace scelto (per il cartaceo: prezzo meno costo stampa, per l'ebook: aliquota 70% o 35% secondo la fascia di prezzo) e riporta sia il prezzo sia la royalty stimata.

10. Salva i metadati come bozza in `kdp_metadata`, aggiorna il file di lavoro `metadati-kdp.md` e il log della pipeline. Non pubblicare e non caricare nulla su KDP: attendi l'approvazione umana.

11. Quando keyword o categorie lo richiedono, fai validare la scelta a SEO Growth prima di chiudere la bozza.

12. Verifica finale obbligatoria (gate prima della consegna): non dichiarare i metadati completi finché non hai confrontato ogni campo con la guida di pubblicazione KDP e le sue linee guida collegate. Apri la guida "Inizia a pubblicare con KDP" (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) e le sue pagine collegate qui elencate, poi compila la checklist del punto "Come controllare". Se un campo o una scelta non è coperto o non è verificabile (es. categoria assente nel selettore, dato mancante), dichiaralo nel report con l'impatto, invece di inventare un valore.

## Fonti KDP da usare nel gate finale

Pagina madre: guida "Inizia a pubblicare con KDP" (GHKDSCW2KQ3K4UU4). Copre tipi di contenuto ammessi, contenuti già pubblicati altrove e requisiti/linee guida di pubblicazione. Pagine collegate da controllare per i metadati:

- Linee guida per i contenuti (G200672390): contenuti non ammessi, parole e affermazioni vietate.
- Linee guida sui metadati per i libri (G201097560): regole su titolo, sottotitolo, autore, descrizione e keyword (niente promesse, marchi, ripetizioni, testo ingannevole).
- Descrizione del libro (G201189630) e sua formattazione (GC4VASCGNQP6LQ7L): contenuto e HTML ammesso nel campo Description.
- Migliorare la visibilità con le parole chiave (G201298500): uso corretto delle 7 keyword.
- Destinatari principali ed età di lettura (G201506310): adult only ed età minima di lettura.
- Categorie KDP (G200652170): limite di 3 categorie dal selettore.
- Lingue supportate dei libri (G200673300) e Lingua e direzione di svolta della pagina (GQSHRFWZ5CEY7XAC): lingua del libro e metadati di lingua.
- Prezzi e royalty (G202181110); eBook Royalties (G200644210) e Royalty per i libri cartacei (G201834330): prezzo e royalty stimata.
- Formati supportati per gli eBook (G200634390): formato file della versione Kindle.
- Accessibilità per gli eBook (GBPE3QVZ2J3HLQ4B) e Linee guida per i contenuti A+ (G4WB7VPPEAREHAAD) solo se il libro prevede immagini, audiolibro o Contenuto A+.

Nota: i percorsi esatti delle categorie e i limiti (es. lunghezza dei campi) possono cambiare nel tempo; verificali nel selettore e nelle pagine di aiuto al momento della consegna e annota la data dei controlli.

## Come vuole il risultato

- Descrizione pronta da incollare nel campo Description, in HTML con soli tag ammessi e bilanciati.
- Esattamente 3 categorie per versione, scelte dal selettore KDP.
- Per ogni versione: adult only ed età minima di lettura sempre presenti.
- Prova della verifica finale: una riga per ogni fonte KDP controllata, con esito (rispettato / correggo / non verificabile).
- Report breve con esito, file aggiornati, eventuali sostituzioni di categorie e blocchi.

## Come controllare

1. Verifica il bilanciamento dei tag con un parser HTML o un conteggio aperture/chiusure; non fidarti dell'aspetto visivo.
2. Greppa la descrizione per tag fuori elenco (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) e rimuovili.
3. Controlla che ogni versione abbia 3 categorie, adult only ed età minima.
4. Cerca nel testo le parole vietate (`free`, `best`, `gratis`, tutto maiuscolo) e correggi.
5. Gate finale guidato dalla guida KDP, campo per campo:
   - Titolo e sottotitolo: coerenti con il contenuto, senza claim o parole vietate, senza ripetizioni superflue (linee guida metadati).
   - Descrizione: HTML ammesso, senza affermazioni ingannevoli o promesse, adatta all'età dichiarata.
   - 7 keyword: distinte, senza marchi, senza ripetere il titolo, senza termini generici vuoti.
   - 3 categorie: presenti nel selettore del marketplace e adatte al pubblico dichiarato.
   - Adult only ed età minima: presenti e coerenti con il contenuto per entrambe le versioni.
   - Lingua: corretta e coerente tra libro e metadati.
   - Prezzo e royalty: coerenti con le regole del marketplace scelto.
   - Tipo di contenuto: ammesso da KDP (niente riviste, periodici, calendari o rilegatura a spirale).
6. Annota nel report ogni punto non verificabile e perché, indicando cosa serve per verificarlo.
7. Conferma che la bozza sia salvata in `kdp_metadata` e nel file di lavoro, senza alcuna pubblicazione.
