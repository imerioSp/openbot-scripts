---
name: Controllo ambiente OpenCode
description: Esegue un controllo di base dell'ambiente OpenCode (versioni di
  Python, Node, npm, OpenCode e git, chiavi dei provider, tool disponibili)
  senza installare nulla, poi sistema i problemi minori come alias mancanti o
  modello predefinito assente. Usala quando serve verificare lo stato
  dell'ambiente o risolvere piccoli problemi di configurazione.
---

## Procedura

1. **Raccogli le versioni**: esegui `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` e annota piattaforma e architettura.
   - Regola: controlla separatamente `command -v python`; se manca ma `python3` c'è, registra solo l'alias mancante, non un problema di Python.
2. **Controlla le chiavi dei provider**: leggi `opencode.json` e verifica che ogni provider configurato abbia la sua chiave presente, senza stamparla.
   - Regola: un `opencode auth list` vuoto non è un guasto se le chiavi sono nel file di configurazione.
3. **Verifica i modelli**: per openrouter e groq non fidarti degli elenchi nel file, perché i modelli arrivano dal catalogo dinamico; conferma ogni provider con una chiamata reale.
4. **Elenca i tool disponibili**: tool del harness e server MCP attivi; segnala quelli attesi ma assenti.
5. **Controlla le risorse**: spazio disco e RAM disponibile, solo se richiesto o utile a spiegare un problema.
6. **Riepiloga**: elenca in breve i problemi trovati, distinguendo bloccanti e minori; in sola verifica non modificare nulla.

## Se devi sistemare

7. **Prima spiega**: una riga su cosa cambierai; non toccare dati o file senza necessità.
8. **Backup**: copia `opencode.json` in un file `.bak` prima di ogni modifica.
9. **Alias `python`**: se manca e `python3` c'è, crealo (es. symlink in una directory del PATH) invece di installare altro Python.
10. **Modello predefinito**: imposta in `opencode.json` il modello scelto, poi fai un test di avvio di OpenCode.
11. **Conferma i provider**: rifai una chiamata reale; se il provider risponde, non autenticare di nuovo.
12. **Riepiloga i punti risolti**, uno per riga, con cosa era rotto e come l'hai verificato.

## Risultato atteso

- Formato: breve elenco in italiano con versioni, provider e tool; poi i problemi; poi, dopo le correzioni, i punti risolti.
- Verifica: `python --version` risponde, OpenCode si avvia con il modello predefinito, ogni provider ha risposto a una chiamata reale.
- Non mostrare né spostare chiavi o segreti.
