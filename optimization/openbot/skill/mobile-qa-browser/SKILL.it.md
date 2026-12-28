---
name: Mobile QA browser
description: Testa una web app da browser su viewport mobili (iPhone 14 e Pixel 7) e sui foldable (Android e iPhone), con matrice esiti e evidenze. Usalo per la QA mobile su preview/staging, per controllare layout, menu, form, link, console e accessibilità di base.
---

# Mobile QA browser

## Quando usarlo
- Prima di un go-live o dopo un deploy, per verificare una web app su mobile.
- In un giro di QA settimanale su più progetti (matrice di esiti per progetto).
- Quando serve sapere se una pagina si rompe su un viewport piccolo, un menu o un form funzionano su touch, e se il contrasto o i target touch sono a norma.

Solo ambienti di test o staging. Mai produzione. Se un test può creare dati reali, fermati e segnalalo.

## Profili (CSS px, presunto approssimato quando non verificato)
Classici:
- iPhone 14: 390x844, deviceScaleFactor 3
- Pixel 7: 412x915, deviceScaleFactor 2.625

Foldable (sempre, oltre ai classici):
- Galaxy Z Fold6 chiuso 323x792; aperto 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold aperto 692x717
- iPhone Duo chiuso ~466x678; aperto ~626x890 (ricavati da risoluzione nativa/3, non verificati)

Nel report indica sempre quali foldable hai provato e se sono esatti o approssimati. Se un profilo non è noto, dichiaralo.

## Strumenti
- `openbot_browser.open` per aprire la pagina; un tab per dispositivo.
- `set_environment` con width, height e deviceScaleFactor: cambia solo viewport, schema colori e reduced motion, non user agent né motore.
- `snapshot` + `click`/`type`/`press`/`scroll` per le azioni; `run_script` per sequenze note; `evaluate` per controlli mirati (overflow, elementi coperti o troncati, target <44 px, errori JS). Preferisci evaluate/run_script a più snapshot: uno snapshot per passo.
- `achander` (/data/.local/bin/achander) per contrasto e audit WCAG 2.2 rapido: `achander pair "#999" "#fff"` per un contrasto, `achander audit --file pagina.html` o `--url https://...` per una pagina. Complementa axe-core e Lighthouse.
- `screenshot` con `save: true` per le evidenze.

## Controlli
1. Layout: overflow orizzontale, elementi coperti o troncati, testo e CTA usabili.
2. Menu: apertura/chiusura, ancore, funzionamento su touch.
3. Form: label, campi, errori, invio senza dati reali.
4. Link: raggiungibilità e destinazioni (niente link morti o redirect inattesi).
5. Console: errori e warning nuovi.
6. Accessibilità di base: `lang`, H1, immagini con alt, contrasto (`achander`), target touch >=44 px, ordine di tabulazione.

## Output
Matrice: `profilo | esito (pass/fail/da verificare) | problema | evidenza`. Distingui verificato e sospetto. Salva subito in `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-mobile-qa.md`.

## Limiti da dichiarare
- È Chromium: non Safari/WebKit né un device reale. `set_environment` non cambia user agent o motore. Per Safari vero serve WebKit (vedi la skill `emulazione-safari-iphone`), e anche lì non è Safari iOS reale.
- Touch, gesture, permessi e comportamenti iOS nativi non sono coperti.
- Device farm a pagamento o emulatore Android: proponili solo a l'utente, non usarli senza ok.

## Tempi e regole del giro
- Massimo 10 minuti per progetto; poi chiudi i tab e passa al successivo.
- Pagina che non risponde entro 30 s: chiudi il tab, segna "non raggiungibile" e vai avanti.
- Un progetto bloccato non ferma il giro.
- Salta i progetti con la matrice di oggi già completa (ripresa dopo interruzione).
- Non chiedere conferme e non aspettare input.
- Se un test crea dati reali: fermati e segnalalo.