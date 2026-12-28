---
name: dominio-cloudflare-pages
description: Collega un dominio a un sito su Cloudflare Pages o Workers (DNS su Cloudflare, redirect www, TLS/SSL) e verifica che tutto funzioni. Usala quando un dominio va configurato o migrato su Cloudflare, quando TLS o redirect danno problemi, o prima di dichiarare online un sito.
---

# Dominio Cloudflare + Pages

## Obiettivo
Un dominio che apre il sito su Cloudflare, con DNS corretto, un solo host canonico (apex o www), HTTPS forzato e TLS stretto, dimostrato con comandi reali.

## Prima di toccare niente
1. Chiedi (o ricava dai dati già dati): dominio, dove è registrato (registrar), dove sono ora i DNS, e qual è il sito di destinazione (progetto Pages o Worker).
2. Verifica lo stato reale, non quello raccontato:
   - `dig +short NS esempio.com` (chi gestisce i DNS adesso)
   - `dig +short A esempio.com` e `dig +short CNAME www.esempio.com`
   - `curl -sI https://esempio.com | head -5`
3. Non cambiare i DNS di un dominio che l'utente non ha nominato. Non toccare i record MX/email (posta in arrivo) senza chiedere.
4. Se un record è ambiguo o c'è già altro servizio (email, altro sito), chiedi prima di sovrascrivere.

## Procedura
1. **Aggiungi il sito su Cloudflare**: dashboard → Add a site → dominio → piano Free. Cloudflare mostra due nameserver (`xxx.ns.cloudflare.com`, `yyy.ns.cloudflare.com`).
2. **Cambia i nameserver dal registrar** (IONOS, GoDaddy, ecc.): sostituisci quelli attuali con i due di Cloudflare. La propagazione può richiedere da pochi minuti a 24 ore; verifica con `dig +short NS esempio.com` finché non compaiono quelli di Cloudflare. Da quel momento i record si gestiscono solo su Cloudflare, non dal registrar.
3. **Crea i record DNS** in Cloudflare:
   - Progetto Pages: `CNAME @ → <progetto>.pages.dev` (l'apex usa il CNAME flattening, quindi va bene) e `CNAME www → <progetto>.pages.dev`, entrambi proxied (nuvola arancione).
   - Worker con custom domain: aggiungi il dominio nelle impostazioni del Worker e lascia che crei lui i record.
   - Se l'hosting dà indirizzi IP fissi, usa record `A`/`AAAA` invece del CNAME.
   - Non duplicare: un solo record per nome host.
4. **Scegli l'host canonico** (apex o www) e redirecta l'altro con una regola Redirect 301:
   - Regole → Redirect Rules: da `www.esempio.com/*` a `https://esempio.com/$1` (o il contrario), 301 permanente.
   - Tieni il record DNS del www (proxied), altrimenti il redirect non parte.
5. **Metti in sicurezza TLS** in SSL/TLS:
   - Encryption mode: **Full (strict)** (non Flexible: causa loop di redirect).
   - Always Use HTTPS: **on**.
   - Minimum TLS: **1.2** (1.3 se il sito non usa client vecchi).
   - Automatic HTTPS Rewrites: on.
   - HSTS solo se il sito è pronto (difficile da annullare).
6. **Verifica con evidenze** prima di dire "online":
   - `dig +short NS esempio.com` → nameserver Cloudflare
   - `curl -sI http://esempio.com | head -3` → 301 verso https
   - `curl -sI https://esempio.com | head -5` → 200 e header Cloudflare
   - `curl -sI https://www.esempio.com | head -3` → 301 verso l'host canonico
   - `openssl s_client -connect esempio.com:443 -servername esempio.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → certificato valido
   - Apri la pagina e controlla che non ci siano contenuti misti (immagini/script http).
7. **Riporta**: dominio, nameserver, record creati, host canonico, modalità TLS, esito dei comandi. Se qualcosa non è verificato, dillo.

## Errori tipici e causa
- **NXDOMAIN / sito non trovato**: nameserver non ancora propagati o record mancante.
- **522 / 521**: Cloudflare raggiunge l'hosting ma l'origine non risponde: controlla il progetto Pages o l'IP.
- **525 / 526**: certificato d'origine non valido: Full (strict) richiede un certificato valido sull'origine; usa Full solo se non c'è alternativa.
- **Loop di redirect**: modalità Flexible con l'origine che forza https, o redirect che punta a sé stesso.
- **www non raggiungibile**: manca il record per www o non è proxied.
- **Email sparita**: hai sovrascritto i record MX: ripristinali subito.

## Regole
- Un solo cambiamento per volta sui DNS, verificato prima del successivo.
- Mai credenziali o token in chat o nei comandi condivisi.
- "Fatto" solo con i comandi di verifica eseguiti e il loro esito.
