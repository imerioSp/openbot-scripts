---
name: dominio-cloudflare-pages
description: Verbindet eine Domain mit einer Website auf Cloudflare Pages oder Workers (DNS bei Cloudflare, www-Redirect, TLS/SSL) und prüft, dass alles funktioniert. Nutze sie, wenn eine Domain auf Cloudflare konfiguriert oder migriert werden muss, wenn TLS oder Redirects Probleme machen, oder bevor eine Website als online erklärt wird.
---

# Domain Cloudflare + Pages

## Ziel
Eine Domain, die die Website auf Cloudflare öffnet, mit korrektem DNS, genau einem kanonischen Host (apex oder www), erzwungenem HTTPS und striktem TLS, nachgewiesen mit echten Befehlen.

## Bevor du etwas anfasst
1. Frage (oder aus den bereits gegebenen Daten ermittele): die Domain, wo sie registriert ist (registrar), wo die DNS jetzt liegen, und was die Ziel-Website ist (Pages-Projekt oder Worker).
2. Prüfe den tatsächlichen Zustand, nicht den erzählten:
   - `dig +short NS esempio.com` (wer verwaltet die DNS gerade)
   - `dig +short A esempio.com` und `dig +short CNAME www.esempio.com`
   - `curl -sI https://esempio.com | head -5`
3. Ändere nicht die DNS einer Domain, die der Nutzer nicht genannt hat. Fasse die MX-/E-Mail-Einträge (eingehende Post) ohne Nachfrage nicht an.
4. Wenn ein Eintrag mehrdeutig ist oder schon ein anderer Dienst läuft (E-Mail, andere Website), frage vor dem Überschreiben.

## Vorgehen
1. **Füge die Website auf Cloudflare hinzu**: dashboard → Add a site → Domain → Plan Free. Cloudflare zeigt zwei Nameserver (`xxx.ns.cloudflare.com`, `yyy.ns.cloudflare.com`).
2. **Ändere die Nameserver beim Registrar** (IONOS, GoDaddy usw.): ersetze die bisherigen durch die zwei von Cloudflare. Die Propagation kann von wenigen Minuten bis 24 Stunden dauern; prüfe mit `dig +short NS ejemplo.com`, bis die Cloudflare-Namenserver erscheinen. Ab diesem Moment werden die Einträge nur auf Cloudflare verwaltet, nicht beim Registrar.
3. **Erstelle die DNS-Einträge** auf Cloudflare:
   - Pages-Projekt: `CNAME @ → <progetto>.pages.dev` (der apex nutzt CNAME Flattening, das ist also in Ordnung) und `CNAME www → <progetto>.pages.dev`, beide proxied (orangene Wolke).
   - Worker mit eigener Domain: füge die Domain in den Worker-Einstellungen hinzu und lass sie die Einträge selbst anlegen.
   - Wenn das Hosting feste IP-Adressen liefert, nutze `A`-/`AAAA`-Einträge statt des CNAME.
   - Keine Duplikate: nur ein Eintrag pro Hostname.
4. **Wähle den kanonischen Host** (apex oder www) und leite den anderen mit einer Redirect-301-Regel um:
   - Rules → Redirect Rules: von `www.esempio.com/*` zu `https://esempio.com/$1` (oder umgekehrt), permanent 301.
   - Behalte den DNS-Eintrag des www bei (proxied), sonst startet der Redirect nicht.
5. **Bringe TLS sicher zum Laufen** unter SSL/TLS:
   - Encryption mode: **Full (strict)** (nicht Flexible: verursacht Redirect-Schleifen).
   - Always Use HTTPS: **on**.
   - Minimum TLS: **1.2** (1.3, wenn die Website keine alten Clients nutzt).
   - Automatic HTTPS Rewrites: on.
   - HSTS nur, wenn die Website bereit ist (schwer rückgängig zu machen).
6. **Prüfe mit Belegen**, bevor du „online“ sagst:
   - `dig +short NS ejemplo.com` → Cloudflare-Namenserver
   - `curl -sI http://esempio.com | head -3` → 301 zu https
   - `curl -sI https://esempio.com | head -5` → 200 und Cloudflare-Header
   - `curl -sI https://www.esempio.com | head -3` → 301 zum kanonischen Host
   - `openssl s_client -connect esempio.com:443 -servername esempio.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → gültiges Zertifikat
   - Öffne die Seite und prüfe, ob es keine Mix-Inhalte gibt (http-Bilder/Skripte).
7. **Berichte**: Domain, Nameserver, erstellte Einträge, kanonischer Host, TLS-Modus, Ergebnis der Befehle. Wenn etwas nicht verifiziert ist, sag es.

## Typische Fehler und Ursache
- **NXDOMAIN / Website nicht gefunden**: Nameserver noch nicht propagiert oder Eintrag fehlt.
- **522 / 521**: Cloudflare erreicht das Hosting, aber der Ursprung antwortet nicht: prüfe das Pages-Projekt oder die IP.
- **525 / 526**: ungültiges Ursprungs-Zertifikat: Full (strict) erfordert ein gültiges Zertifikat am Ursprung; nutze Full nur, wenn es keine Alternative gibt.
- **Redirect-Schleife**: Modus Flexible bei einem Ursprung, der https erzwingt, oder ein Redirect, der auf sich selbst zeigt.
- **www nicht erreichbar**: der Eintrag für www fehlt oder ist nicht proxied.
- **E-Mail verschwunden**: du hast die MX-Einträge überschrieben: stelle sie sofort wieder her.

## Regeln
- Nur eine Änderung pro Schritt an den DNS, geprüft vor der nächsten.
- Niemals Zugangsdaten oder Tokens im Chat oder in geteilten Befehlen.
- „Fertig“ nur mit den ausgeführten Prüfbefehlen und ihrem Ergebnis.
