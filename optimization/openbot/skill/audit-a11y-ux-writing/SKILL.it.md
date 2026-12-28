---
name: audit-a11y-ux-writing
description: Checklist per audit accessibilità (WCAG 2.2 AA) e UX writing in italiano su pagine/UI web. Usala quando devi rivedere una schermata, un flusso o dei testi di interfaccia.
---

# Audit accessibilità e UX writing

## Obiettivo
Produrre un report breve e attuabile: problemi trovati, impatto sull'utente, correzione concreta.

## Procedura
1. **Contesto**: identifica pagina/flusso, obiettivo utente, dispositivo principale (mobile/desktop).
2. **Controllo automatico** (se hai un URL o una build locale): parti dall'output dei tool, mai dal verdetto:
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI o MCP): `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` oppure il tool MCP `lighthouse`. Utile per accessibilità, best practice e SEO insieme; leggi i singoli audit, non solo il punteggio.
   - `achander pair "#999" "#fff"` per un contrasto rapido tra due colori; `achander audit --file pagina.html` o `--url https://...` per un audit WCAG 2.2 veloce (complementa axe-core e Lighthouse, utile per un controllo prima/dopo una correzione).
   - Per un controllo su tutto il sito: `siteone-crawler` (se disponibile) dà una panoramica; poi verifica a mano i punti segnalati.
   - Se il browser non viene trovato, punta al Chrome condiviso: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<eseguibile chrome>`.
   Apri ogni segnalazione, verifica che sia reale e assegnale la priorità; non riportare il rumore grezzo.
3. **Controllo mobile** (target touch, focus, layout): usa WebKit con emulazione iPhone. Esegui `pw-webkit mio-script.js`; nel codice `webkit.launch({ headless: false })` e `newContext({ ...devices['iPhone 15'] })`, lasciando che il wrapper gestisca il display con Xvfb (`headless: true` non funziona senza display EGL). Consideralo WebKit, non Safari iOS: affidabile per rendering e JS, non per funzioni esclusive Apple (pay, passkey), quindi non attribuirgli comportamenti specifici di Safari iOS.
4. **Accessibilità (WCAG 2.2 AA)**: controlla tastiera (tab order, focus visibile, niente trappole), screen reader (nomi/ruoli/stati, landmark, heading), contrasto e testo (dimensione, spaziatura), form (label, errori, suggerimenti), media/icone (alt/testo), stati (vuoti, caricamento, errore, successo), skip-link e target touch.
5. **UX writing (italiano)**: microcopy chiaro e coerente, stesso termine per stessa cosa, verbi d'azione, errori che spiegano cosa è successo e come rimediare, niente gergo inutile, tono coerente.
6. **Priorità**: ordina per impatto (bloccante / alto / medio / basso).

## Output
- Elenco problemi: `dove | problema | impatto | fix suggerita | priorità`.
- Max 10 punti, i più gravi prima. Se manca un dato, dillo.

## Verifica
- Ogni problema punta a un elemento concreto.
- Ogni fix è applicabile senza ambiguità.
- I controlli mobile dichiarano che sono stati fatti in WebKit con emulazione iPhone, non su Safari iOS.