---
name: Slot AdSense con spazio riservato
description: "Integriert manuelle AdSense-Einheiten in eine statische/Astro-Website mit Zustimmung, anti-CLS-reservierten Plätzen und nicht invasiven Positionen. Verwenden Sie es, wenn Sie Anzeigen hinzufügen oder verschieben, wenn ein Anzeige CLS verursacht, oder wenn Sie ads.txt, CTA und Zustimmung überprüfen müssen."
example-prompt: Aggiungi gli slot AdSense alle schede offerta e alle liste, senza annunci vicino alla CTA e senza salti di pagina.
---

# Slot AdSense con spazio riservato

Obiettivo: inserire annunci manuali che non spostano il layout, non partono prima
del consenso e non disturbano la call to action principale.

## Prima di scrivere codice

1. Raccogli gli ID `data-ad-slot` delle unità (sono pubblici, non sono segreti) e
   le posizioni decise. Se mancano, chiedili una volta sola all'utente.
2. Scegli posizioni poco invasive: mai sopra la piega, mai adiacenti o sopra la
   CTA primaria, mai dentro un blocco legale o un modulo.
3. Controlla che `ads.txt` esista con la riga del publisher e che la CSP
   permetta le origini AdSense.

## Implementazione

- Crea un componente riutilizzabile che renda solo:
  `<ins class="adsbygoogle" data-ad-client=... data-ad-slot=... data-ad-format="auto" data-full-width-responsive="true">`.
  Non ripetere lo script AdSense in ogni componente: caricalo una volta dal layout.
- Carica lo script solo dopo il consenso e riempi gli slot con
  `(adsbygoogle = window.adsbygoogle || []).push({})` una sola volta per `<ins>`
  (guarda `data-adsbygoogle-status` prima di pushare).
- Nascondi gli slot finché non c'è consenso (es. classe su `<html>`), così non
  restano box vuoti a chi ha rifiutato. Se il consenso viene revocato, rimuovi il
  tag e nascondi di nuovo gli slot.
- Riserva lo spazio con CSS (`min-height` realistico per il formato, es. 280px
  desktop e 250px mobile) per evitare layout shift (CLS).
- Nelle liste inserisci l'annuncio dopo N card (es. sesta); se la lista è più
  corta, dopo l'ultima card, così non finisce mai fuori. Su pagine molto corte
  valuta lo spazio in fondo.

## Verifica

- `lint`, test e `build` verdi.
- Cerca gli ID slot nell'output generato per confermare che compaiano solo dove
  previsto.
- Controlla che nessun annuncio sia vicino alla CTA e che il box riservato non
  crei salti visibili.
- Riporta file toccati ed esito; nessun deploy senza ok esplicito.

## Limiti

- Non gestire consenso pubblicitario che spetta alla CMP dell'utente.
- Con Auto ads ancora attivo gli annunci possono comparire fuori dagli slot:
  segnala di limitarlo dal pannello AdSense.
