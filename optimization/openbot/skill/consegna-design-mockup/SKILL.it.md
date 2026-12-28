---
name: consegna-design-mockup
description: Procedura per produrre schede di design e mockup HTML/CSS statici per web app (token, layout, componenti e stati, checklist visiva e verifica a vista). Usala quando deve essere consegnato un mockup o una scheda di design per una web app.
---

# Consegna design e mockup

Obiettivo: consegnare schede di design e mockup statici (HTML/CSS) con token, layout, componenti e stati, più una checklist visiva. Nessun codice di produzione, nessun deploy, nessun testo finale.

## Vincoli
- Solo materiale statico e rivedibile: niente logica applicativa.
- Microcopy finale, testi legali e audit accessibilità completa spettano ad altri ruoli: usa placeholder segnalati e cita chi ci pensa.
- Non pubblicare, non deployare, non spendere, non raccogliere dati.

## Passi
1. Chiarisci solo ciò che serve: scopo, pubblico, contenuti disponibili e brand. Se manca, proponi un default sensato e segnalalo.
2. Riempi la scheda token: colori primari/semantici e contrasto, tipografia e scale, spaziatura base (4px), raggi, ombre, focus ring, stati (vuoto, errore, focus, hover, disabled, caricamento). Eredita i token esistenti del progetto invece di inventarli.
3. Definisci layout e gerarchia: punti di interruzione (es. 320, 768, 1280 px), componenti riutilizzabili, stati per ogni componente.
4. Produci il mockup come HTML statico in una cartella per progetto sotto /data/OpenBot/Shared. Includi gli stati principali, non solo il caso felice.
5. Scrivi una checklist visiva: cosa guardare, dove, criterio, come verificare a vista (desktop, mobile, zoom 200%, dark mode se previsto).
6. Chiudi con: scopo della proposta, token/valori usati, come verificare a vista, cosa non è stato verificato (es. dispositivi reali, stili computati) e chi deve fare il passo successivo.

## Verifica
- Il mockup si apre senza errori e gli stati previsti ci sono tutti.
- La checklist è in italiano e indica come controllare a vista.
- Nessun file di produzione, nessun deploy, nessuna spesa.