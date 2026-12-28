# common/prompt_audit_periodic.it.py

Audit periodico dei prompt e degli AGENTS.md: misura dimensione (caratteri, parole, righe, stima token ≈ char/4) e segnala i file sopra una soglia configurabile. Non modifica i file e non chiama servizi esterni.

## Dipendenze

- Python 3.10+ (solo libreria standard)

## Uso

```bash
python3 common/prompt_audit_periodic.it.py [percorso...] [--glob PATTERN] [--max-chars N] [--max-tokens N] [--format text|json] [--output FILE] [--fail-on-warn]
```

Su Windows sostituisci `python3` con `py`.

### Opzioni

| Opzione | Descrizione | Default |
|---|---|---|
| `percorso` | file o cartelle da analizzare | `.` |
| `--glob` | pattern nome file da includere (ripetibile) | `AGENTS.md`, `*.md`, `*.txt`, `*.prompt` |
| `--max-chars` | soglia caratteri per avviso | 12000 |
| `--max-tokens` | soglia token stimati per avviso | 3000 |
| `--format` | formato di output | `text` |
| `--output` / `-o` | file di output (default stdout) | — |
| `--fail-on-warn` | exit 1 se ci sono file sopra soglia | no |

### Esempi

```bash
python3 common/prompt_audit_periodic.it.py
python3 common/prompt_audit_periodic.it.py /data/OpenBot/Agents --glob 'AGENTS.md' --max-chars 12000
python3 common/prompt_audit_periodic.it.py . --format json --output report.json
```

### Exit code

- `0` ok (anche con avvisi, salvo `--fail-on-warn`)
- `1` errore di I/O o argomenti non validi
