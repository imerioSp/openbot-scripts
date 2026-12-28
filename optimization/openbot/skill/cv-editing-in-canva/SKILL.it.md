---
name: CV editing in Canva
description: "Modifica un CV esistente su Canva: legge il design, corregge testo
  e layout via connettore, allinea i blocchi e mantiene una sola pagina. Usala
  quando il CV vive su Canva e va migliorato o adattato, senza mai inventare
  fatti."
---

# Procedura

1. **Leggi il design.** Ricava l'ID del design dal link e apri il connettore Canva in sola lettura. Estrai testo, ordine delle sezioni e misure di ogni elemento (left, top, width, height, font, fontSize, lineHeight, colore, align).
   - Regola: lavora prima su una lettura completa, perché con le colonne il testo torna fuori ordine e correggeresti la sequenza sbagliata.

2. **Analizza.** Confronta struttura, ruoli, date, refusi, coerenza dei titoli e impatto delle esperienze. Segna ciò che manca (numeri, lingue, certificazioni, date dei singoli ruoli) e chiedilo con una domanda breve.
   - Regola: non inventare mai fatti, date, aziende o titoli, perché il CV deve restare vero.

3. **Prepara la versione ATS separata.** Genera un file a colonna singola, senza foto, con sezioni standard e date uniformi (docx + pdf).
   - Regola: tieni sempre questo file distinto dal design Canva, perché un layout a due colonne con foto non è leggibile dagli ATS.

4. **Applica le correzioni al design via connettore.** Correggi refusi, uniforma le date, riduci i dati personali all'essenziale (città, telefono con prefisso), traduci i titoli di sezione, sistema i nomi dei ruoli. Usa gli ID degli elementi letti al passo 1.
   - Regola: non toccare elementi fuori dall'area della modifica, perché ogni spostamento laterale rompe l'impaginazione esistente.

5. **Allinea ogni blocco nuovo alla colonna.** Riusa lo stesso box del testo della colonna (stesso left e width) con `textAlign: end`, così il bordo destro coincide con le date e i nomi delle aziende.
   - Regola: non lasciare un testo allineato a sinistra in una colonna allineata a destra, perché appare sfalsato anche se è nel posto giusto.

6. **Imposta font e gerarchia.** Titolo su riga separata, maiuscolo, grassetto, più piccolo delle voci; voci in tondo; corpo non sotto 12–13 px; lineHeight ~1,4; colore coerente (grigio per il testo secondario).
   - Regola: non scendere sotto i 9 pt per far stare il blocco, perché il testo diventa illeggibile: meglio ristrutturare o accorciare.

7. **Cambia la famiglia di font a mano.** Il connettore di modifica non cambia la famiglia: apri l'editor Canva, seleziona gli elementi e applica lo stesso carattere del resto del CV.
   - Regola: non salvare ancora: prima passa dal passo 9 di verifica.

8. **Spazia in verticale.** Metti il nuovo blocco a 5–10 px dall'elemento precedente.
   - Regola: non lasciarlo dentro l'intervallo di una voce senza dichiararlo, perché sembra appartenere a quella esperienza.

9. **Verifica sistematica sull'anteprima, prima di salvare.** Renderizza l'anteprima aggiornata del design e controlla, elemento per elemento, confrontando le misure (left, top, width, height) e non solo l'aspetto a occhio:
   - **Sovrapposizioni:** nessuna coppia di box si interseca, né tra testi né tra testo e righe divisorie o icone.
   - **Testi che sforano:** ogni box resta dentro la sua colonna e non supera il margine né il blocco successivo; se una riga va a capo, ricalcola l'altezza attesa e riposiziona di conseguenza.
   - **Allineamento tra blocchi:** gli elementi della stessa colonna condividono lo stesso bordo (destro o sinistro) e la spaziatura verticale è coerente (5–10 px).
   - **Una sola pagina, gerarchia e leggibilità:** pagina unica, titolo più pesante delle voci, corpo leggibile.
   - Regola: correggi le misure, ri-renderizza e ripeti il controllo finché l'anteprima è pulita; uno spostamento può crearne un altro, quindi non fermarti al primo giro.
   - Regola: se il connettore non offre l'anteprima, usa lo screenshot dell'editor o esporta una preview: non salvare alla cieca.

10. **Tieni una sola pagina.** Controlla il numero di pagine nel design e cancella quelle vuote prima dell'export.
    - Regola: elimina sempre le pagine vuote prima di esportare, perché il PDF uscirebbe su più pagine anche senza contenuto.

11. **Salva e conferma.** Salva il design solo dopo il controllo del passo 9 e verifica che Canva confermi il salvataggio.
    - Regola: le modifiche non salvate si perdono alla chiusura, quindi un'anteprima pulita non vale se non è stata salvata.

12. **Per la revisione grafica, delega.** Passa a un agente grafico le misure esatte degli elementi (posizione, box, font, corpo, colore) e le anteprime, chiedendo cause del problema e correzioni per priorità.
    - Regola: passa numeri misurati, non impressioni, perché una review senza misure porta a correzioni a caso.

# Risultato atteso

- CV migliorato, con modifiche spiegate una per una e un breve elenco dei punti deboli residui.
- Design Canva aggiornato e salvato, su una sola pagina, più il file ATS separato.
- Italiano diretto e concreto: ogni critica arriva con la correzione proposta.
- Non inviare il CV a terzi, non candidare, non pubblicare nulla senza un ok esplicito; non promettere colloqui.

# Verifica finale

- Anteprima controllata e pulita (nessuna sovrapposizione, nessun testo che sfora, blocchi allineati) prima dell'ultimo salvataggio.
- Una sola pagina, nessun elemento fuori colonna o sovrapposto.
- Bordo destro allineato, gerarchia visibile, corpo leggibile, stesso carattere del resto del CV.
- Nessun fatto aggiunto che non fosse già nel CV originale.
