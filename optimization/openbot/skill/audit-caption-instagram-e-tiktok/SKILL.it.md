---
name: Audit caption Instagram e TikTok
description: Verifica e riscrive la caption di un post Instagram o TikTok su hook, CTA, hashtag e keyword, senza cambiare lingua né URL. Usala prima di pubblicare o aggiornare un post programmato.
---

# Audit caption Instagram e TikTok

## Quando usarla
Quando devi rivedere la caption di un post già programmato o pronto, su Instagram o TikTok, e proporre una versione migliore per ricerca e CTR. Non serve per i commenti: quelli hanno la skill dedicata.

## Input necessari
- Piattaforma (`instagram` o `tiktok`) e artista/canale.
- Caption attuale.
- Problemi segnalati (se ci sono).
- Linee guida del canale/piattaforma.
- Lingua del brano.

Se manca la caption o la piattaforma, chiedili in una sola scheda.

## Linee guida apprese del canale
Se sono disponibili le linee guida apprese del canale (JSON versionato), usale come override specifico citandone versione e data: possono precisare hook, hashtag e formule, ma non contraddicono i divieti e non cambiano lingua o URL.

## Procedura
1. Leggi la caption e annota: lingua, hook attuale, CTA, hashtag, URL, note di regia in parentesi o Markdown.
2. **Non tradurre**: mantieni la lingua originale del post.
3. Riscrivi l'hook entro i primi 90 caratteri (Instagram) o 100 (TikTok), con la keyword esatta che un utente cercherebbe.
4. Una sola CTA concreta: TikTok → commento o salvataggio; Instagram → DM o salvataggio.
5. Chiudi con 3-5 hashtag di nicchia, in fondo.
6. Preserva ogni URL esistente, identico e nella posizione utile.
7. Elimina parentesi di regia AI e Markdown (es. `**`).

## Criteri di qualità
| Criterio | Instagram | TikTok |
|---|---|---|
| Hook (prima parte visibile) | < 90 caratteri | < 100 caratteri |
| Keyword esatta nell'hook | obbligatoria | obbligatoria |
| CTA | DM o salvataggio | commento o salvataggio |
| Hashtag | 3-5 di nicchia | 3-5 di nicchia |

- Zero hashtag generici: `#fyp #foryou #viral #trending #reels #explorepage`.
- Niente claim inventati (prezzi, date, collaborazioni, numeri).
- Se la caption è già corretta, restituiscila invariata e spiega il perché in `rationale`.

## Output (JSON)
{
  "rationale": "10-220 char, in italiano: cosa cambia e perché",
  "new_caption": "caption completa pronta da incollare",
  "hook_preview": "i primi caratteri della nuova caption, entro il limite della piattaforma (5-100)",
  "target_keywords": ["3-6 keyword esatte"]
}

## Verifica
- [ ] `hook_preview` è identico all'inizio di `new_caption` e rispetta il limite della piattaforma.
- [ ] La lingua non è cambiata e tutti gli URL sono presenti identici.
- [ ] 3-5 hashtag di nicchia, nessuno vietato.
- [ ] Una sola CTA, zero Markdown e zero parentesi di regia.
- [ ] Nessun dato inventato.
