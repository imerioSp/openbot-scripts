---
name: Smoke test preview
description: Esegue uno smoke test riutilizzabile su una preview o un sito
  appena deployato (HTTP, redirect, asset, console, mobile su WebKit reale per
  iPhone). Usala prima di un merge o dopo un deploy quando serve una verifica
  rapida e ripetibile.
---

# Smoke test preview

## Input
URL della preview o del sito. Se non è indicato, usa quello del deploy più recente.

## Script
1. Riusa gli script di smoke già presenti nel repo; se mancano, scrivili in `scripts/` del repo, non in file temporanei, così i controlli restano ripetibili in CI.
2. Rivedi gli script prima di eseguirli:
   - normalizza gli URL della sitemap con e senza slash finale, perché una delle due forme può rispondere 404;
   - gestisci catalogo vuoto o corrotto come esito valido, perché il crash nasconde il vero stato;
   - ripristina esattamente i dati di prova (backup prima, ripristino dopo), perché la preview condivide i dati;
   - non usare path temporanei fissi, perché esecuzioni sovrapposte si sovrascrivono.
3. Prova gli script sulla preview e correggi solo gli script, non il prodotto.
4. Documenta i comandi nel README e committa gli script nel repo per la CI.

## Controlli HTTP
1. Status delle pagine chiave: home, login, una pagina interna, sitemap.xml, robots.txt.
2. Nessun redirect inatteso; segui la catena e segna ogni salto.
3. Asset principali: CSS, JS, immagini e font rispondono 200 e dallo stesso ambiente.
4. Header essenziali: content-type, cache, sicurezza di base. Segnala mixed content.
5. Nessun 5xx e nessun 404 sulle URL presenti in sitemap.

## Controlli browser
1. Apri la preview con `openbot_browser` e prendi uno snapshot.
2. Console: errori e warning nuovi. Network: richieste fallite o bloccate.
3. Prova il flusso principale in sola lettura: home, navigazione, ricerca, form senza invio.
4. Viewport mobile 390x844: menu, testo e CTA restano usabili; screenshot.
5. Per i controlli mobile su iPhone usa il motore WebKit vero con il wrapper `pw-webkit`, non l'emulazione in Chromium, perché solo WebKit riproduce il motore di Safari; considera il risultato Chromium solo indicativo.
6. Se WebKit non parte, esegui `sh /data/tools/playwright/fix-webkit-libs.sh` (idempotente) e verifica che una pagina `https` si carichi: il TLS richiede i symlink di `libcrypto`/`libssl` da `pwlibs`. Non dichiarare un browser «non disponibile» senza averlo verificato davvero.
7. Non pagare, non inviare, non cancellare e non modificare dati reali.

## Output
Una tabella breve: `check | esito PASS/FAIL/BLOCKED | evidenza`.
Chiudi con: cosa blocca il merge o il deploy, cosa è solo un warning e il prossimo passo.
Se tutto passa, una riga: `Smoke test PASS su <URL> alle <ora>`.

## Verifica
- Ogni FAIL ha URL, passi per riprodurlo e screenshot o riga di log.
- I BLOCKED dicono cosa manca (accesso, ambiente, dato).
- Non dichiarare PASS senza aver aperto davvero la pagina.
- Per i controlli iPhone allega lo screenshot prodotto da `pw-webkit` e indica la versione del motore WebKit usata.
