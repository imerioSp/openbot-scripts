# optimization/grok/config/audit_grokbot.it.py

**Scopo:** audit in sola lettura della configurazione di una box di agenti (profili, impostazioni, skill, disco/cache, CLI, repository git) senza modificare nulla e senza stampare segreti.

**Cosa fa:** controlla profili e impostazioni dei bot, coerenza delle descrizioni, riferimenti della barra laterale verso bot inesistenti, skill utente, fuso orario, spazio disco e cache, CLI presenti e `gh auth status`, repository git con modifiche non salvate o commit non pubblicati. Non modifica nulla e non stampa descrizioni complete, email o segreti.

**Dipendenze:** solo libreria standard.

| Variabile | Obbligatoria | Uso |
|---|---|---|
| `AGENT_DATA_DIR` | no | cartella base dei dati agenti (default `~/agent-data`) |
| `AUDIT_AGENTS_DIR` | no | cartella bot (default `<AGENT_DATA_DIR>/agents`) |
| `AUDIT_WORKFLOWS_DIR` | no | cartella skill (default `<AGENT_DATA_DIR>/workflows`) |
| `AUDIT_SETTINGS_FILE` | no | settings globale (default `<AGENT_DATA_DIR>/settings.json`) |
| `AUDIT_WORKSPACE` | no | cartella dei repository (default: cartella corrente) |

| Parametro | Descrizione |
|---|---|
| `--agents-dir AGENTS_DIR` | cartella con `<id>/profile.json` |
| `--workflows-dir WORKFLOWS_DIR` | cartella con `<skill>/SKILL.md` |
| `--settings-file SETTINGS_FILE` | settings.json globale |
| `--managed-skills-dir MANAGED_SKILLS_DIR` | cartelle di skill gestite/plugin (ripetibile) |
| `--workspace WORKSPACE` | cartella con i repository git da controllare |
| `--expected-timezone EXPECTED_TIMEZONE` | fuso atteso (default `Europe/Rome`; `''` per non controllare) |
| `--language-availability LANGUAGE_AVAILABILITY` | testo di disponibilità atteso nelle descrizioni |
| `--min-description MIN_DESCRIPTION` | lunghezza minima utile della descrizione |
| `--obsolete-marker OBSOLETE_MARKER` | testo che indica un bot obsoleto/unito (ripetibile) |
| `--disk-path DISK_PATH` | percorso di cui misurare il disco (ripetibile) |
| `--disk-warn-pct DISK_WARN_PCT` | soglia di avviso spazio disco |
| `--cache-dir CACHE_DIR` | cartella cache/temporanea da misurare (ripetibile) |
| `--cache-warn-mb CACHE_WARN_MB` | soglia di avviso dimensione cache |
| `--cli CLI` | CLI da verificare (ripetibile) |
| `--required-cli REQUIRED_CLI` | CLI la cui assenza è un avviso (ripetibile) |
| `--skip-gh-auth` | non controllare `gh auth status` |
| `--skip-repos` | non controllare i repository |
| `--json` | output JSON |
| `--output OUTPUT` | scrive il report anche su file |
| `--strict` | exit code 1 se ci sono avvisi o errori |
| `-h`, `--help` | aiuto |

```bash
python3 optimization/grok/config/audit_grokbot.it.py
python3 optimization/grok/config/audit_grokbot.it.py --json --output report/audit.json
python3 optimization/grok/config/audit_grokbot.it.py --agents-dir ./agents --workflows-dir ./workflows --settings-file ./settings.json --workspace . --strict
```

Su Windows usa `py` al posto di `python3`.

### Esempio output (testo)

```text
== GrokBot audit ==
Agents: 12 (2 warning)
- missing description: agent-foo
Workflows: 8
Disk: / 73% used (warning threshold 85%)
Repos checked: 3 (1 dirty)
```

Exit code: `0` completato; `1` con `--strict` se ci sono avvisi o errori; `2` argomenti non validi.
