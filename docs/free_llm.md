# common/llm/free_llm.it.py

**Scopo:** chiamare un modello LLM gratuito (o con quota gratuita) da riga di comando per delegare coding, calcoli o ricerca, risparmiando crediti.

## Dipendenze

- Python 3.10+ (solo libreria standard)
- Chiavi lette solo da variabili d'ambiente (mai stampate)

## Provider

| Provider | Modello predefinito | Variabile d'ambiente |
|---|---|---|
| `openrouter` (default) | `prime-intellect/intellect-4:free` | `OPENROUTER_API_KEY` |
| `gemini` | `gemini-helium` | `GEMINI_API_KEY` |
| `ovh` | `Olala-v1.0-mini-7A1B` | nessuna (tier anonimo UE); facoltativa `OVH_AI_ENDPOINTS_ACCESS_TOKEN` |
| `groq` | `openai/gpt-oss-120b` | `GROQ_API_KEY` |
| `cloudflare` | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` |
| `vercel` | `google/gemini-2.5-flash-lite` | `AI_GATEWAY_API_KEY` (o `VERCEL_OIDC_TOKEN`) |

## Uso

```bash
python3 common/llm/free_llm.it.py --provider openrouter --prompt "Rispondi solo OK"
python3 common/llm/free_llm.it.py --provider gemini --prompt-file richiesta.txt --system "Rispondi in italiano"
echo "Riassumi: ..." | python3 common/llm/free_llm.it.py --provider openrouter --prompt - --json
python3 common/llm/free_llm.it.py --provider ovh --prompt "Riassumi il testo pubblico ..."
python3 common/llm/free_llm.it.py --provider groq --prompt "test" --dry-run
```

Opzioni principali: `--provider`, `--model`, `--prompt` / `--prompt-file` / stdin (`-`), `--system`, `--temperature`, `--max-tokens`, `--timeout`, `--json`, `--output`, `--no-fallback`, `--fallback-models`, `--dry-run`.

## Note

- Fallback automatico su OpenRouter/Groq in caso di 429/5xx o risposta vuota (vedi README per la catena completa).
- **Privacy:** i modelli free vanno usati solo su dati non privati e non sensibili.

## Exit code

- `0` ok
- `1` errore (chiave mancante, errore API, risposta vuota senza fallback)
- `2` argomenti non validi
