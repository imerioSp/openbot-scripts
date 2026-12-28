---
name: Connettori Notion Linear Jira
description: "Usare i connettori Composio per leggere e scrivere su Notion, Linear e Jira quando i connettori MCP diretti non sono esposti o danno errore, evitando di bloccarsi e rispettando i formati richiesti da Linear."
---

# Connettori Notion, Linear, Jira

## Procedura
1. Verifica i connettori MCP diretti (Notion, Linear, Jira). Se non sono esposti o restituiscono errore, passa ai connettori Composio per leggere e scrivere (non bloccarti).
2. Prima di creare pagine Notion o issue Linear, controlla i nomi esatti dei campi richiesti dallo schema del tool. Non usare `title` per `notion_create_pages` (campo sconosciuto).
3. Linear: usa solo etichette gi? esistenti. Recupera prima le etichette disponibili del team e riusa quelle; `addLabels` fallisce se una non esiste.
4. Linear: passa `teamId` come UUID (un identificatore breve/nome non ? accettato).
5. Linear: per i colori usa solo valori esadecimali.
6. Se un tool MCP non ? disponibile in sessione, salva i deliverable in `Shared` come bozza pronta e importa/pubblica via Composio, senza attendere.
7. Quando notifichi altri bot: un solo messaggio per bot, regola Composio, `priority false`, nessuna richiesta di risposta.

## Gestione errori
- Errore di validazione (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, etichetta non trovata): correggi il campo e riprova una volta; se persiste, riporta l'errore esatto e il payload usato.
- Mai inventare ID/slug/argomenti: rileggili dallo schema o dal risultato precedente.

## Verifica
- Nessun errore di validazione sui campi sopra.
- Pagine/issue create o aggiornate e link o ID annotati nel deliverable.
- Un solo messaggio inviato per bot (se necessario).
