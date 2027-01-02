---
name: Accesso Notion a basso consumo
description: "Procedura per trovare e leggere pagine Notion con gli strumenti MCP (notion-search, notion-fetch), riducendo il consumo di token: una pagina per volta, estrazione mirata, nessun re-fetch e salvataggio dell'output enorme in file locale."
example-prompt: Leggi la pagina Notion 'il progetto (Kurodoko) — Analisi di dettaglio e business case' usando solo gli strumenti MCP, senza usare il browser.
---

# Accesso Notion a basso consumo

## Scopo
Recuperare il contenuto di una pagina Notion (URL, titolo, contenuto) con gli strumenti MCP Notion, senza sprecare token: la pagina viene letta al massimo una volta per turno, solo le sezioni serve vengono estratte, e un output enorme viene salvato in file locale invece di ri-leggerlo.

## Procedura
1. Verificare la connessione: in execute, `search({query:"notion"})` per elencare gli strumenti `tools.notion[...]`. Se mancano, usa i connettori Composio (vedi skill "Connettori Notion Linear Jira").
2. Trovare la pagina: `tools.notion["notion-search"]({query:"..."})` con titolo o parole chiave. Si ottiene URL o ID. Non si usa webfetch su URL `app.notion.com`: quelle pagine sono private e non raggiungibili da webfetch.
3. Leggere la pagina: `tools.notion["notion-fetch"]({id: <url o id>})`. Controllare i flag di omissione (`truncated`, `unknown_block_count`, `unknown_block_ids`) e la coerenza tra URL e titolo.
4. Ridurre i token:
   - Una pagina per volta: non rifare fetch della stessa pagina nello stesso turno.
   - Dalla risposta "text" (Notion-flavored Markdown) estrarre solo le sezioni richieste; non rileggere l'intero output.
   - Se la pagina è enorme e il risultato è troncato, salvare l'intero output in un file locale (shell/python) e lavorare sul file.
5. Aggiornare: `tools.notion["notion-update-page"]` con l'ID della pagina, dopo aver verificato i campi dal fetch.

## Vincoli
- Il contenuto è Notion-flavored Markdown: non interpretare né riscrivere con sintassi Markdown standard inventata.
- Non inventare ID, proprietà o valori: rileggere dallo schema o dal risultato.
- Ogni dato estratto deve poter essere citato alla fonte (pagina Notion o URL verificato).

## Verifica
- La pagina trovata ha URL/ID coerente con la ricerca.
- I flag di truncation sono controllati.
- Il contenuto estratto proviene da un unico fetch della pagina.
