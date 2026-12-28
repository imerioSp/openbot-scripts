---
name: dominio-cloudflare-pages
description: Relie un domaine à un site sur Cloudflare Pages ou Workers (DNS sur Cloudflare, redirection www, TLS/SSL) et vérifie que tout fonctionne. Utilise-le quand un domaine doit être configuré ou migré vers Cloudflare, quand le TLS ou les redirections posent problème, ou avant de déclarer un site en ligne.
---

# Domaine Cloudflare + Pages

## Objectif
Un domaine qui ouvre le site sur Cloudflare, avec un DNS correct, un seul hôte canonique (apex ou www), HTTPS forcé et TLS strict, démontré par des commandes réelles.

## Avant de toucher à quoi que ce soit
1. Demande (ou déduit des données déjà fournies) : le domaine, où il est enregistré (registrar), où se trouvent maintenant les DNS, et quel est le site de destination (projet Pages ou Worker).
2. Vérifie l'état réel, pas celui raconté :
   - `dig +short NS esempio.com` (qui gère les DNS maintenant)
   - `dig +short A esempio.com` et `dig +short CNAME www.esempio.com`
   - `curl -sI https://esempio.com | head -5`
3. Ne change pas les DNS d'un domaine que l'utilisateur n'a pas nommé. Ne touche pas aux enregistrements MX/email (messagerie entrante) sans demander.
4. Si un enregistrement est ambigu ou s'il y a déjà un autre service (email, autre site), demande avant d'écraser.

## Procédure
1. **Ajoute le site sur Cloudflare** : dashboard → Add a site → domaine → plan Free. Cloudflare affiche deux nameservers (`xxx.ns.cloudflare.com`, `yyy.ns.cloudflare.com`).
2. **Change les nameservers chez le registrar** (IONOS, GoDaddy, etc.) : remplace ceux actuels par les deux de Cloudflare. La propagation peut prendre de quelques minutes à 24 heures ; vérifie avec `dig +short NS esempio.com` jusqu'à ce que ceux de Cloudflare apparaissent. Dès ce moment, les enregistrements se gèrent uniquement sur Cloudflare, pas chez le registrar.
3. **Crée les enregistrements DNS** sur Cloudflare :
   - Projet Pages : `CNAME @ → <progetto>.pages.dev` (l'apex utilise le CNAME flattening, donc ça convient) et `CNAME www → <progetto>.pages.dev`, tous deux proxied (nuvola orange).
   - Worker avec nom de domaine personnalisé : ajoute le domaine dans les paramètres du Worker et laisse-le créer les enregistrements.
   - Si l'hébergement donne des adresses IP fixes, utilise des enregistrements `A`/`AAAA` au lieu du CNAME.
   - Pas de doublons : un seul enregistrement par nom d'hôte.
4. **Choisis l'hôte canonique** (apex ou www) et redirige l'autre avec une règle Redirect 301 :
   - Règles → Redirect Rules : de `www.esempio.com/*` vers `https://esempio.com/$1` (ou l'inverse), 301 permanent.
   - Garde l'enregistrement DNS du www (proxied), sinon la redirection ne démarre pas.
5. **Sécurise le TLS** dans SSL/TLS :
   - Encryption mode : **Full (strict)** (pas Flexible : cela cause des boucles de redirection).
   - Always Use HTTPS : **on**.
   - Minimum TLS : **1.2** (1.3 si le site n'utilise pas de clients anciens).
   - Automatic HTTPS Rewrites : on.
   - HSTS seulement si le site est prêt (difficile à annuler).
6. **Vérifie avec des preuves** avant de dire « en ligne » :
   - `dig +short NS esempio.com` → nameservers Cloudflare
   - `curl -sI http://esempio.com | head -3` → 301 vers https
   - `curl -sI https://esempio.com | head -5` → 200 et en-têtes Cloudflare
   - `curl -sI https://www.esempio.com | head -3` → 301 vers l'hôte canonique
   - `openssl s_client -connect esempio.com:443 -servername esempio.com </dev/null 2>/dev/null | openssl x509 -noout -dates -subject` → certificat valide
   - Ouvre la page et vérifie qu'il n'y a pas de contenu mixte (images/scripts http).
7. **Rapporte** : domaine, nameservers, enregistrements créés, hôte canonique, mode TLS, résultat des commandes. Si quelque chose n'est pas vérifié, dis-le.

## Erreurs typiques et cause
- **NXDOMAIN / site introuvable** : nameservers pas encore propagés ou enregistrement manquant.
- **522 / 521** : Cloudflare atteint l'hébergement mais l'origine ne répond pas : vérifie le projet Pages ou l'IP.
- **525 / 526** : certificat d'origine invalide : Full (strict) exige un certificat valide sur l'origine ; utilise Full seulement s'il n'y a pas d'alternative.
- **Boucle de redirection** : mode Flexible avec l'origine qui force https, ou redirection qui pointe vers elle-même.
- **www inaccessible** : l'enregistrement pour www manque ou n'est pas proxied.
- **Email disparu** : tu as écrasé les enregistrements MX : restaure-les immédiatement.

## Règles
- Un seul changement à la fois sur les DNS, vérifié avant le suivant.
- Jamais d'identifiants ou de jetons dans le chat ou dans les commandes partagées.
- « Fait » seulement avec les commandes de vérification exécutées et leur résultat.
