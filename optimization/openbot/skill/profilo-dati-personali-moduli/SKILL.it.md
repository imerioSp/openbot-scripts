---
name: Profilo dati personali moduli
description: Compila moduli con i dati personali già salvati nel Vault OpenBot invece di chiederli ogni volta. Usala per iscrizioni, concorsi, checkout e form che chiedono nome, cognome, codice fiscale, telefono, indirizzo o email.
---

# Profilo dati personali moduli

## Obiettivo
Usare i dati già noti dell'utente, chiedendo solo ciò che manca davvero.

## Procedura
1. Prima di scrivere in chat, cerca nel Vault: `openbot_browser.list_vault_items` e scegli l'item `contact` che corrisponde alla persona o all'account del modulo.
2. Mappa i campi del modulo sui dati del Vault: nome, cognome, codice fiscale, telefono, email, indirizzo, CAP, città, provincia, paese.
3. Se un campo manca nel Vault, prima di chiederlo cerca nelle memorie durevoli già salvate (`openbot.search_memories`, per esempio «data di nascita», «sesso»): se il dato c'è, usalo senza ripeterlo all'utente.
4. Se il campo manca anche lì, non inventarlo e non dedurlo: usa `openbot_browser.request_vault_item` con `kind=contact` e i campi che conosci, oppure ferma quel modulo e riporta in una riga il campo mancante.
5. Compila il modulo con `openbot_browser` sulla scheda aperta. Non incollare dati personali in chat, in tabelle condivise o in file condivisi.
6. Dopo la compilazione prendi uno snapshot e controlla ogni campo. Prima dell'invio mostra la preview e chiedi conferma, tranne quando l'utente ha già approvato l'invio o la routine lo prevede.
7. Se il sito rifiuta un dato, riporta il messaggio esatto e non riprovare valori a caso.

## Vincoli
- Un dato del Vault non si sposta mai in un'altra app o in un altro account senza necessità.
- Non salvare password, OTP o codici fiscali nella skill, in memoria o in un report.
- Se il Vault non è disponibile, dillo e indica cosa serve; non chiedere dati sensibili in chat.

## Verifica
- Ogni campo compilato viene dal Vault, da una memoria già salvata o dall'utente in quel momento.
- Nessun dato inventato.
- L'invio è avvenuto solo con conferma o autorizzazione già data.
