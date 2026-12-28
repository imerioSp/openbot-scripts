---
name: Verifica visiva headless
description: Esegue una verifica visiva (screenshot, layout, click) in esecuzioni automatiche quando il browser headless risulta assente. Usala in routine o job senza utente, quando serve controllare una pagina ma viene segnalato "nessun browser headless disponibile".
---

# Verifica visiva headless

Obiettivo: controllare davvero una pagina in un'esecuzione automatica, o dire chiaramente che non è stato possibile.

## Prima di arrenderti

1. Cerca i browser già presenti sulla macchina: `ls /data/OpenBot/Shared/ms-playwright` e `which google-chrome chromium chromium-browser`.
2. Imposta il percorso condiviso invece di riscaricare:
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   Se Playwright è installato, riprova con `npx playwright screenshot <url> out.png` o uno script breve.
3. In una sessione interattiva preferisci i tool `openbot_browser` (open, snapshot, screenshot): hanno il profilo già accessibile.
4. In una routine senza browser: prova la riga di comando; se manca ancora, fermati su una verifica statica (HTML/CSS, link, testo) e dichiara che la verifica visiva non è stata fatta.

## Regole

- Non installare browser o pacchetti in una routine senza approvazione: è un download grosso.
- Non dire "pagina verificata" se non hai uno screenshot o un DOM reale.
- Salva lo screenshot in un file con percorso chiaro e allega il file al report quando puoi.
- Un errore di sandbox o certificato si riporta, non si aggira.

## Verifica

- Il file dello screenshot esiste, si apre e mostra la pagina attesa.
- Il report dice: URL, cosa si vedeva, file dello screenshot, oppure il motivo esatto per cui non è stato possibile.
