# openrouter-free-come-fallback

Configura i modelli gratuiti di OpenRouter come fallback in OpenCode tramite un proxy locale che riscrive `/v1` in `/api/v1` e un provider personalizzato aggiunto dall'interfaccia, senza modificare il runtime né spendere nulla.

## Scopo

Skill generica per agenti OpenBot: procedura riusabile per testare i modelli `:free` di OpenRouter, esporli tramite proxy locale e aggiungerli come fallback solo dopo la verifica reale.

## Quando usarla

- Quando si vogliono usare i modelli gratuiti di OpenRouter come fallback centrali in OpenCode.
- Quando il provider `openrouter-proxy` non compare nel catalogo o il proxy non risponde.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/openrouter-free-come-fallback/` dal repo al workspace dell'agente.
2. Leggi `SKILL.it.md` e segui i passi in ordine: chiave dal Vault senza mostrarla, test dei modelli, proxy, provider da UI, verifica catalogo e runtime, aggiornamento catene, monitoraggio del proxy.
3. Adatta il nome del provider e la porta al proprio ambiente.

## Esempio

Chiedi all'agente: «Configura i modelli :free di OpenRouter come fallback tramite proxy locale, testa ogni modello e aggiorna le catene solo dopo la verifica».

Sorgente: skill locale di OpenBot, resa generica il 2026-12-30.
