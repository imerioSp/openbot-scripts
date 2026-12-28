---
name: checklist-uscita-distrokid
description: >-
  Usala ogni volta che prepari o invii un'uscita su DistroKid (singolo o album)
  dal browser: checklist fissa dei campi, errori di validazione già visti e come
  evitarli, tutto in una sola sessione.
---
# Checklist uscita DistroKid

Regola d'oro: non inviare mai e non modificare nulla su DistroKid senza aver mostrato all'utente un'anteprima completa e ricevuto il suo ok esplicito in chat. Non inventare mai dati: se un campo manca, chiedilo.

## 0. Prima di aprire il browser
1. Recupera master (WAV, meglio a 24 bit) e copertina (3000x3000 JPG/PNG) dalla consegna, ad esempio da un archivio cloud, e scaricali sul computer.
2. Usa la copertina **senza testo** se quella con testo contiene diciture come "INSTRUMENTAL", generi, URL o loghi: DistroKid e gli store la rifiutano.
3. Se è la traduzione o cover di una canzone altrui: fermati e avvisa l'utente se manca il permesso dell'editore. Niente Content ID senza permesso.
4. Niente marchi o nomi di terzi (videogiochi, brand, artisti) in titolo e metadati.
5. Prepara l'anteprima con tutti i campi qui sotto e falla approvare in un solo messaggio, numerando le domande aperte.

## 1. Campi obbligatori (anteprima)
- **Artista**: artista esistente sul profilo DistroKid; etichetta già salvata.
- **Titolo**: esatto, senza "(Instrumental)" o simili se non richiesto.
- **Data di uscita**: quella indicata dall'utente (almeno 1-2 settimane avanti per i pitch).
- **Store**: di norma tutti, **tranne Beatport, che va sempre deselezionato** (Beatport rimuove i brani AI per la sua policy). Non modificare le uscite già inviate.
- **Lingua**: chiedila; per uno strumentale va comunque scelta una lingua.
- **Genere principale e secondario**: devono esistere nell'elenco DistroKid. Se un genere non esiste, usa il genere ammesso più vicino. **Se scegli Electronic come secondario, il sottogenere è obbligatorio**.
- **Strumentale sì/no** e **testo esplicito sì/no**: mai strumentale ed esplicito insieme (DistroKid blocca l'invio). Strumentale = esplicito No.
- **Crediti**: autore/songwriter con nome e cognome reali come li dà l'utente; crediti Apple Music (Performer con strumento e Producer) compilati, altrimenti compare un avviso.
- **Dichiarazioni AI**: persona dell'artista (umana o AI, chiedere: il default è umana), musica AI, audio interamente AI, **flag AI della copertina** se la copertina è generata.
- **Dichiarazioni degli store**: alcune piattaforme chiedono dichiarazioni aggiuntive sui diritti. Vanno chieste di nuovo a ogni uscita: un ok passato non vale per la successiva.
- **Extra a pagamento**: tutti disattivati (Content ID, extra di riconoscimento, servizi a pagamento, ecc.).
- **Totale**: deve essere 0 nella valuta del profilo, salvo costi approvati dall'utente.

## 2. Compilazione in una sola sessione browser
1. Login con le credenziali salvate; se arriva un codice 2FA, lascialo inserire all'utente. Non aggirare un captcha.
2. Apri il modulo di upload e compila tutto in un solo passaggio, con screenshot del modulo prima dell'invio. Controlla nello screenshot che Beatport risulti deselezionato.
3. Spunta solo le dichiarazioni approvate. Se un campo richiede una scelta non approvata, fermati e chiedi.
4. Dopo l'ok finale invia. Se compare un'offerta di miglioramento audio a pagamento, scegli di usare gli originali.
5. Se la validazione fallisce, leggi l'errore, correggi solo i campi già approvati, altrimenti chiedi.

## 3. Errori già incontrati
| Errore | Come evitarlo |
|---|---|
| Genere secondario Electronic senza sottogenere | Scegli subito il sottogenere |
| Strumentale + esplicito | Strumentale = esplicito No |
| Persona artista lasciata "umana" di default | Chiedi sempre umana o AI |
| Avviso crediti Apple Music | Compila Performer e Producer |
| Dichiarazioni degli store non spuntate | Chiedile nell'anteprima |
| Upsell audio a pagamento | Usa gli originali |
| Copertina con testo | Usa la versione senza testo |
| Brani AI rimossi da Beatport | Beatport deselezionato a ogni nuova uscita |

## 4. Dopo l'invio
- Salva screenshot della conferma, identificativo dell'uscita e link pubblico se disponibile.
- Comunica all'utente data, numero di store, totale e link.
- Avvisa chi ha consegnato il brano con un solo messaggio.
