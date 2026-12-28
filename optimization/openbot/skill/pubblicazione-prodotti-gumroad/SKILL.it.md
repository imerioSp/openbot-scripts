---
name: Pubblicazione prodotti Gumroad
description: "Pubblica e aggiorna prodotti digitali su Gumroad: creazione del prodotto via API, copertina, valuta EUR, codici sconto, pagine multilingua, ottimizzazione SEO e ripresa dopo il limite giornaliero. Usala quando un prodotto digitale va messo online su Gumroad o quando una scheda esistente va migliorata."
---

## Procedura

1. **Prepara i materiali**: file del prodotto, copertina 16:9 (minimo 1280x720, meglio 1920x1080, PNG/JPEG sotto 50 MB) e thumbnail quadrata 600x600 separata. Testo grande, massimo 3 elementi, leggibile in miniatura. Nei file Excel dei prodotti usa la virgola come separatore degli argomenti nelle formule (es. `=SOMMA(A1:A10)`), non il punto e virgola: è la sintassi standard di Excel e alcune versioni del foglio non calcolano le formule col punto e virgola.
2. **Genera la copertina** con `tools.generate_image` e il modello `gemini-nano-banana-3` (0 crediti OpenBot). Evita i gateway a consumo perché addebitano crediti per ogni immagine. Verifica con OCR che il testo sia corretto prima di caricarla: un titolo sbagliato nella copertina si vede subito in vetrina.
3. **Crea il prodotto via API** Gumroad: nome, prezzo, descrizione, file. Imposta la valuta del prodotto su **EUR**, altrimenti il JSON-LD dichiara USD e i motori di ricerca mostrano un prezzo diverso da quello reale.
4. **Carica file e copertina via API**, poi verifica che siano agganciati. La thumbnail quadrata si imposta solo dalla dashboard: segnalala come passo manuale, perché l'API non la espone.
5. **Crea i codici sconto via API** (percentuale, finestra di validità, limite d'uso) e dichiara le condizioni nel testo. Un'approvazione dell'utente vale solo per quell'azione: chiedila di nuovo prima di spendere, iscrivere o pubblicare.
6. **Pubblica** e recupera il link `/l/<permalink>`. Verifica la pagina in sola lettura: titolo, meta description, `og:image:alt`, `Offer` nel JSON-LD, canonical.
7. **Multilingua**: pubblica una pagina per lingua solo se titolo, descrizione e file sono tradotti; altrimenti evita schede quasi identiche, che risultano duplicate e non si posizionano.
8. **Ottimizza la scheda**: keyword primaria in testa al titolo (circa 60 caratteri visibili su Google), prime 160 battute come meta description, sezioni con keyword, FAQ, tag specifici, nome file immagine parlante. Tieni la sezione "Cosa non è" in basso, perché è fiducia e non SEO.
9. **Comunicazioni clienti (solo bozza)**: se serve, prepara in Brevo via Composio bozze di email, contatti o newsletter di prodotto (ricevute, avvisi, novità). Non inviare email, campagne o SMS senza OK esplicito di l'utente.

## Limite giornaliero e ripresa

Gumroad limita i prodotti nuovi per account in un giorno. Prima di un lotto:
1. Conta i prodotti già pubblicati oggi e quanti ne restano.
2. Pubblica solo fino al limite. Non forzare con account diversi o duplicati.
3. Scrivi la coda in `gumroad-coda.md` nel workspace: nome, file, prezzo, lingua, stato, motivo.
4. Alla ripresa leggi la coda, verifica su Gumroad quali prodotti esistono già (per nome e permalink) e continua solo con quelli mancanti. Non ricreare un prodotto già pubblicato.
5. Riporta: pubblicati, rimasti in coda, prossimo orario utile.

## Come vuole il risultato

- Link diretto del prodotto, prezzo in EUR, allegati, promo attiva con condizioni.
- Nessuna spesa non approvata; riporta per euro: speso, incassato, saldo e prossimo passo.
- Niente promesse di rendimento: solo numeri verificati.

## Verifica

- Apri la pagina: prezzo e valuta corretti, copertina visibile, file scaricabili, codice sconto applicabile.
- Apri i file Excel allegati e controlla che le formule si calcolino: separatore degli argomenti con la virgola.
- Controlla che il JSON-LD `Offer` sia in EUR e che canonical e `og:url` puntino al permalink giusto.
- Controlla il taglio della copertina in miniatura.
- Controlla che ogni prodotto della coda abbia uno stato e che nessun prodotto sia stato creato due volte.
