# optimization/openbot/scripts/langgraph/

> Richiede runtime OpenBot (routine, Mem0/openbot.db dove applicabile).

Ridisegno catene agenti a grafo: riorganizza le catene di agenti in grafi direzionali aciclici (DAG) con retry limitati, prioritizzando modelli free-tier e rimuovendo nodi duplicati o catene lunghe non necessarie.

## Uso

Eseguito come routine `langgraph-ridisegno-chain` alle 19:15 Europe/Rome, oppure manualmente:

```bash
openbot.run_routine langgraph-ridisegno-chain
# oppure
python3 optimization/openbot/scripts/langgraph/chain-redesign.it.py
```

### Output atteso

```
Catene ridisegnate: 36
Grafico: nodi unici con edge di fallback e retry limitate
```

## Vincoli

- Orario fisso: 19:15 Europe/Rome (dopo routine modelli delle 19:00).
- Output: massimo 2 righe (numero catene + sintesi grafico).
- Priorità free-tier: i modelli gratuiti devono apparire prima di quelli a pagamento.
- Nessuna rimozione di modelli critical per la task.
- Solo riorganizzazione logica, nessuna chiamata API esterna.

## Note

- Ispirazione da `langchain-ai/langgraph`.
- Stima: 20-25% in meno chiamate API ridondanti.
