# Credenziali: guida rapida

Non incollare mai token o file di credenziali in chat, issue o commit. Tienili in variabili d'ambiente o in un file `.env` locale escluso da git.

## YouTube (OAuth e API key)

1. Apri [Google Cloud Console](https://console.cloud.google.com/) e crea o scegli un progetto.
2. In **API e servizi → Libreria** abilita **YouTube Data API v3**.
3. In **API e servizi → Schermata consenso OAuth** configura la schermata e aggiungi il tuo account come utente di test se l'app è in modalità *Testing*.
4. In **Credenziali → Crea credenziali → ID client OAuth** scegli **App desktop** e scarica il JSON: è il file indicato da `YT_CLIENT_SECRETS_FILE`.
5. Imposta `YT_TOKEN_FILE` su un percorso scrivibile (es. `~/.config/openbot-scripts/yt_token.json`). Al primo comando che richiede OAuth si apre il browser per il consenso e il token viene salvato lì.
6. Per le sole letture pubbliche puoi creare una **chiave API** e metterla in `YT_API_KEY` (o `YOUTUBE_API_KEY` per `common/trend/youtube_trends.it.py`).

Nota: con l'app OAuth in modalità *Testing* i refresh token scadono dopo 7 giorni; se compare `invalid_grant`, cancella il file del token e rifai il consenso.

## Instagram (Graph API)

1. L'account Instagram deve essere **Business** o **Creator** e collegato a una **Pagina Facebook**.
2. Su [Meta for Developers](https://developers.facebook.com/) crea un'app di tipo Business e aggiungi il prodotto Instagram Graph API / Facebook Login.
3. Genera un token utente con i permessi `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement` (dal Graph API Explorer o con il flusso di login), poi convertilo in token di lunga durata.
4. Recupera l'ID dell'account Instagram Business (`GET /{page-id}?fields=instagram_business_account`).
5. Imposta `IG_ACCESS_TOKEN` e `IG_BUSINESS_ACCOUNT_ID`.

## TikTok

1. Su [TikTok for Developers](https://developers.tiktok.com/) crea un'app e aggiungi **Login Kit**, **Display API** e **Content Posting API**.
2. Richiedi gli scope `user.info.basic`, `video.list`, `video.publish` (o `video.upload`).
3. Completa il flusso OAuth dell'app per ottenere un access token dell'account e impostalo in `TIKTOK_ACCESS_TOKEN`. Il token dura circa 24 ore: il rinnovo con il refresh token è a carico di chi lo genera.
4. La pubblicazione diretta pubblica richiede un'app approvata (*audited*); altrimenti i post restano privati (`SELF_ONLY`). Per `PULL_FROM_URL` il dominio del video deve essere verificato.
