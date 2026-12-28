---
name: Banner consenso cookie
description: Aggiunge o rivede un banner consenso cookie riutilizzabile e conforme, con rifiuto facile, categorie granulari e blocco degli script prima del consenso. Usala quando un progetto web deve gestire cookie e tracciamento.
---

# Banner consenso cookie

## Obiettivo
Un consenso cookie semplice da usare, uguale su tutti i progetti, che non carichi tracciamenti prima della scelta.

## Requisiti minimi
- Accetta e rifiuta allo stesso livello visivo. Niente banner che nasconde il rifiuto.
- Categorie separate: necessari, analitici, marketing, preferenze. I necessari restano sempre attivi e spiegati.
- Nessun cookie non necessario prima del consenso. Blocca gli script, non solo il banner.
- Link a privacy policy e cookie policy, e un modo per riaprire le preferenze.
- Consenso salvato con data e versione, rinnovato dopo circa 6 mesi o quando cambia il testo.
- Google Consent Mode v2, se ci sono prodotti Google: `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` a `denied` di default, poi aggiornati.
- Testo breve, in italiano chiaro, con il nome del titolare e perché si usano i cookie.

## Procedura
1. Inventario: elenca script, cookie e domini di terze parti già presenti nel progetto.
2. Componente interno riutilizzabile (non un CMP esterno, salvo richiesta): stato del consenso, categorie, pulsanti, pannello preferenze, funzione per riaprirle.
3. Carica ogni script solo se la sua categoria è consentita. Un unico helper `loadIfConsented(category, loader)` evita controlli sparsi.
4. Salva il consenso in `localStorage` con chiave stabile, per esempio `cookie-consent-v1`.
5. Applica e verifica su mobile, tastiera, screen reader e con JavaScript lento.

## Verifica
- Prima del consenso: nessun cookie analitico o marketing e nessuna richiesta ai relativi domini.
- Rifiuto: analytics e marketing restano spenti anche dopo un reload.
- Accetta solo analitici: i marketing restano spenti.
- Preferenze riaperte e modificate: il caricamento cambia senza reset.
- Il banner è raggiungibile e usabile con tastiera e su 390 px di larghezza.
