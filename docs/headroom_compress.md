# common/llm/headroom_compress.it.py

**Scopo:** comprimere log, JSON o testo per ridurre i token, usando la libreria Headroom.

## Dipendenze

- Python 3.10+ (solo libreria standard per il wrapper)
- Tool/libreria `headroom` installata nell'ambiente dell'eseguibile `headroom`
- Il wrapper trova `headroom` (`--bin`, PATH, `~/.local/bin`) e usa l'interprete Python del suo shebang; in alternativa `--python`

## Uso

```bash
python3 common/llm/headroom_compress.it.py esecuzione.log
cat dati.json | python3 common/llm/headroom_compress.it.py --format json
python3 common/llm/headroom_compress.it.py log.txt --lossless --output log.compresso.txt
```

### Parametri principali

| Parametro | Descrizione |
|---|---|
| `input` | file da comprimere (o stdin) |
| `--format` | output (es. `json` per includere statistiche token) |
| `--lossless` | modalità agente (densifica senza rimuovere contenuto) |
| `--output` / `-o` | file di output |
| `--bin` | percorso eseguibile `headroom` |
| `--python` | interprete Python con headroom installato |
| `--timeout` | timeout in secondi |
| `--dry-run` | mostra il comando risolto |

## Note

- Default: compressione deterministica, senza modelli ML, offline. Sui log può essere **con perdita** (tiene errori/avvisi e righe finali).
- Lo stato di Headroom (CCR store) viene scritto in una cartella temporanea poi rimossa.

## Exit code

- `0` ok
- `1` errore di Headroom
- `2` argomenti, input o installazione non validi
- `124` timeout
