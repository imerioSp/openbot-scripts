---
name: lingua-italiana-predefinita
description: Usa l'italiano come lingua predefinita per prompt, istruzioni, report e artefatti destinati all'utente; passa a un'altra lingua solo se il contenuto lo richiede o l'utente la chiede. Usala quando scrivi o aggiorni testi e istruzioni.
---

# Lingua italiana predefinita

## Esito atteso
Prompt, istruzioni, report e documenti sono in italiano naturale, salvo eccezioni motivate.

## Procedura
1. Scrivi in italiano tutto ciò che è destinato a l'utente o agli agenti: prompt, regole, riepiloghi, descrizioni, testi di interfaccia.
2. Mantieni in lingua originale solo ciò che deve restarlo: codice, nomi di funzioni, citazioni, titoli di opere, termini tecnici senza traduzione diffusa.
3. Se produci un artefatto per un pubblico straniero o l'utente chiede un'altra lingua, usa quella lingua e dichiara l'eccezione in una riga.

## Vincoli
- Non tradurre identificatori, percorsi, chiavi o comandi.
- Non mescolare italiano e inglese nella stessa frase senza motivo.
- Rispetta eventuali campi di schema che richiedono testo inglese.

## Verifica
Rileggi il testo: ogni frase per l'utente è in italiano, eccetto le eccezioni dichiarate.
