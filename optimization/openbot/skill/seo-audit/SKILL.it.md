---
name: seo-audit
description: "Audit SEO automatico di un sito: HTTP, robots, sitemap, meta, canonical, hreflang, JSON-LD, performance e stato su Google Search Console e Bing. Usala quando devi verificare o migliorare l'indicizzazione di un sito web."
---

# Audit SEO automatico

## Obiettivo
Un report prioritizzato: cosa blocca l'indicizzazione o la crescita organica, con fix concreta e impatto stimato. Niente elenco di controlli grezzo: ogni voce è eseguita e verificata.

## Procedura
1. **Perimetro**: URL base, lingue, target (motore, paese, keyword principali). Se manca, chiedi una sola volta.
2. **HTTP**: status code (200 sulle pagine principali, 404 veri per le inesistenti, niente soft 404), un solo redirect verso https e dominio canonico, compressione gzip/brotli.
3. **Indicizzazione**: `robots.txt` (bot consentiti, riga `Sitemap:`), `sitemap.xml` valido e completo (ultima modifica, hreflang coerenti), canonical autoreferenziale per ogni URL, hreflang reciproco e bilanciato con `x-default`, meta robots, sitemap inviata a Google Search Console e Bing.
4. **Meta e contenuti**: title e description distinti e nelle lunghezze giuste (≈55/155 caratteri), un solo H1, immagini con alt, testo presente anche senza JS.
5. **Dati strutturati**: JSON-LD parsabile (`json.loads`) e pertinente (WebSite, Organization/Person, contenuti del sito); aggiungi `inLanguage` e i contatti se mancano.
6. **Social**: Open Graph e Twitter Card con URL canonica e immagine.
7. **Performance**: `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (oppure `geo audit --url <url>`); leggi i singoli audit, non solo il punteggio.
8. **Search Console e Bing**: con i connettori `GOOGLE_SEARCH_CONSOLE_*` e `BING_WEBMASTER_TOOLS_*` verifica proprietà, sitemap registrata e stato delle URL principali (es. "Crawled – currently not indexed"). Sottometti sitemap e URL mancanti; non dichiarare indicizzazione senza esito dal connettore.
9. **Keyword e contenuti**: per la strategia usa `gtfa` (`--geo IT --json`, batch per più termini); costruisci il piano editoriale sulla domanda reale.
10. **Multilingua**: per ogni lingua title/description/H1 nella lingua giusta, `html lang` corretto, canonical e hreflang coerenti con l'URL effettivamente servito.

## Output
- Tabella: `area | controllo | esito | impatto | fix | priorità` (priorità: bloccante/alto/medio/basso).
- Max 10 righe, le più gravi prima. Se un controllo non è eseguibile, dillo invece di inventare.

## Verifica
- Ogni riga ha un esito misurato con un comando o uno strumento, non dedotto.
- Nessuna affermazione su indicizzazione, ranking o traffico non confermata da Search Console, Bing o gtfa.
- Le fix proposte sono applicabili da FrontendBot/BackendBot senza ambiguità.
