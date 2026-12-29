---
name: "Riformattazione doc md/Notion"
description: "Riformatta in blocco documenti Markdown e pagine Notion con una pipeline script+modello, risparmiando token: lo script fa la struttura, il modello solo la prosa. Usala quando serve uniformare molti documenti esistenti."
---

# Riformattazione doc md/Notion

Obiettivo: uniformare documenti md e pagine Notion a uno schema comune spendendo meno token possibile. Un solo lavoro per run: riformattare la lista assegnata, nient'altro.

## Pipeline (in quest'ordine)

1. **Inventario.** Elenca i documenti da riformattare (file md in un percorso, o pagine Notion di un database/ricerca). Salva l'inventario in un file di checkpoint prima di toccare nulla.
2. **Schema prima dei testi.** Definisci (o leggi) lo schema di destinazione: titoli, sezioni obbligatorie, stile dei titoli, frontmatter. Chiedi conferma dello schema all'utente solo se non esiste già.
3. **Struttura con script.** Genera/usa uno script (Python o Node nel workspace) che riscrive struttura e frontmatter di tutti i documenti: nessun token di modello qui. Lo script non deve mai cancellare contenuto; le parti che non capisce le marca `<!-- TODO-RIFORMATTA -->`.
4. **Prosa con modello, a blocchi.** Passa al modello solo le sezioni di testo da riscrivere, un documento alla volta, con lo schema in uno snippet. Non mandare mai un intero documento se servono solo 2 sezioni.
5. **Notion.** Per Notion, aggiorna le pagine via API con blocchi strutturati; non riscrivere pagine già conformi. Verifica ogni pagina aggiornata leggendo indietro solo i titoli, non tutto il testo.
6. **Checkpoint e report.** Segna documento per documento: fatto / da-rivedere / saltato-con-motivo. Se un run si interrompe, riparti dal checkpoint, mai da zero. Report finale: contatori e lista dei `TODO-RIFORMATTA` rimasti.

## Anti-lavori

- Non riscrivere contenuti tecnici o dati numerici: solo forma.
- Non toccare documenti fuori dalla lista assegnata.
- Silenzio o report breve; nessuna domanda su dettagli rivedibili.
