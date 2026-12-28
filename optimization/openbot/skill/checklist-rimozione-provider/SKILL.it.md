---
name: checklist-rimozione-provider
description: Rimuove un provider AI da tutti i punti, non solo dai file di configurazione, e verifica prima di dichiararlo rimosso. Usala quando un provider va disattivato o eliminato da OpenBot/OpenCode.
---

# Checklist rimozione provider

## Esito atteso
Il provider è sparito da ogni punto, non solo dai file, e la dichiarazione "rimosso" è verificata.

## Procedura
1. Cerca il provider ovunque: `opencode.json`, provider-runtimes, catalogo OpenBot, chiavi API salvate, MCP server, variabili d'ambiente e modelli primari/fallback di ogni agente.
2. Controlla anche le impostazioni dell'app, non solo i file: provider, modelli e chiavi possono restare nella UI.
3. Prima di toccare, annota ogni percorso trovato e metti da parte una copia delle voci.
4. Rimuovi in ordine: agenti (primario e fallback), catalogo/runtime, chiavi, file residui.
5. Verifica dopo: nessun agente lo usa, il catalogo non lo elenca, nessuna chiave resta.
6. Solo allora dichiara "rimosso", elencando i punti verificati e quelli che non hai potuto controllare.

## Vincoli
- Non cancellare dati che non sai ricostruire: spostali in un backup.
- Se un punto non è verificabile, dillo invece di dichiarare l'operazione completa.
- Non condividere mai chiavi o segreti in chat.

## Verifica
Una ricerca finale del nome o dell'id del provider non restituisce nulla nei percorsi controllati.
