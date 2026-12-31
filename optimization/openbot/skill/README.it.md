# Skill OpenBot

Qui trovi le skill riutilizzabili degli agenti OpenBot, in versione **generica**: nomi propri di persone sostituiti, nessun segreto o dato personale. Le versioni originali restano nei workspace degli agenti e non vengono modificate.

Le skill legate a uno script specifico (routine con Python) restano in `../scripts/<nome>/README.it.md` (con `README.en.md` in inglese dove presente).

| Skill | Percorso | Cosa fa | Uso |
|---|---|---|---|
| acceptance-check | `acceptance-check/SKILL.it.md` | Testa una web app live contro una checklist di accettazione nel browser e restituisce PASS/FAIL/BLOCKED con screenshot e passi per riprodurre. | Chiedi all'agente di usare la skill prima di un rilascio o dopo un deploy. |
| accesso-notion-a-basso-consumo | `accesso-notion-a-basso-consumo/SKILL.it.md` | Trova e legge pagine Notion con gli strumenti MCP riducendo il consumo di token. | Usala quando devi leggere su Notion senza sprecare token. |
| adozione-repo-open-source | `adozione-repo-open-source/SKILL.it.md` | Valuta, testa e adotta repository open source per gli agenti OpenBot. | Usala quando devi valutare un repo da adottare. |
| agent-chat-healthcheck | `agent-chat-healthcheck/SKILL.it.md` | Audit delle chat recenti degli agenti per attriti e migliorabili. | Usala per l'audit periodico dei turni. |
| agent-designer | `agent-designer/SKILL.it.md` | Progetta e crea un nuovo agente OpenBot con profilo e verifica. | Usala quando serve un agente nuovo. |
| aggiornamenti-pacchetti-python-sicuri | `aggiornamenti-pacchetti-python-sicuri/SKILL.it.md` | Aggiorna pacchetti Python condivisi in sicurezza, con rollback e verifica. | Usala per la manutenzione dei pacchetti. |
| aggiornare-stato-issue-linear | `aggiornare-stato-issue-linear/SKILL.it.md` | Aggiorna lo stato issue su Linear via Composio o delega. | Usala per spostare issue di stato. |
| analisi-monetizzazione | `analisi-monetizzazione/SKILL.it.md` | Schema per valutare monetizzazione e crescita di un prodotto digitale. | Usala per analisi business. |
| architettura-e-analisi-funzionale | `architettura-e-analisi-funzionale/SKILL.it.md` | Ruoli architetto e analista funzionale: architettura, ADR, backlog in User Story. | Usala per progettare o analizzare una web app. |
| audit-caption-instagram-e-tiktok | `audit-caption-instagram-e-tiktok/SKILL.it.md` | Verifica e riscrive caption di post social senza cambiare lingua né URL. | Usala prima di pubblicare un post. |
| audit-encoding-utf-8 | `audit-encoding-utf-8/SKILL.it.md` | Audit UTF-8 in sola lettura di file e output generati. | Usala per validare encoding prima del merge. |
| audit-metadati-youtube | `audit-metadati-youtube/SKILL.it.md` | Ottimizza titolo, descrizione, tag e commento fissato di un video YouTube. | Usala per ripubblicare metadati. |
| audit-miniatura-youtube | `audit-miniatura-youtube/SKILL.it.md` | Valuta una miniatura YouTube 16:9 e propone concept migliore. | Usala per la copertina di un video. |
| audit-rls-settimanale | `audit-rls-settimanale/SKILL.it.md` | Audit settimanale delle policy RLS dei progetti Supabase. | Usala nei giri di verifica sicurezza DB. |
| audit-workflow-openbot | `audit-workflow-openbot/SKILL.it.md` | Audit dei workflow OpenBot: catene, guardie, azioni senza approvazione. | Usala per ottimizzare i workflow. |
| audit-a11y-ux-writing | `audit-a11y-ux-writing/SKILL.it.md` | Checklist accessibilità WCAG 2.2 AA e UX writing in italiano. | Usala per rivedere schermate e testi UI. |
| banner-consenso-cookie | `banner-consenso-cookie/SKILL.it.md` | Banner consenso cookie conforme e riutilizzabile. | Usala per gestire cookie e tracciamento. |
| bug-triage | `bug-triage/SKILL.it.md` | Da un bug report a riproduzione, cause, fix minimo e verifica. | Usala quando qualcosa fallisce e la causa è ignota. |
| business-case-orientato-al-ricavo | `business-case-orientato-al-ricavo/SKILL.it.md` | Business case con obiettivo di ricavo: modelli, percorso, adempimenti. | Usala per decisioni commerciali. |
| business-case-webapp | `business-case-webapp/SKILL.it.md` | Template business case web app: problema, mercato, ROI. | Usala per valutare se un'idea vale la pena. |
| canva-app-mockup | `canva-app-mockup/SKILL.it.md` | Mockup di app mobile con Canva da un brief di design. | Usala per generare mockup visuali. |
| caricamento-cartelle-agenti-su-github | `caricamento-cartelle-agenti-su-github/SKILL.it.md` | Carica cartelle di script su GitHub in sicurezza: verifica segreti e tracking. | Usala prima di pubblicare script. |
| catalogo-concorsi-perkolo | `catalogo-concorsi-perkolo/SKILL.it.md` | Catalogo pubblico concorsi gratuiti: verifica, quality gate, export. | Usala per la routine del catalogo. |
| check-performance-affidabilita | `check-performance-affidabilita/SKILL.it.md` | Checklist performance e affidabilità web app (Core Web Vitals, budget). | Usala per requisiti di velocità e robustezza. |
| checklist-code-review | `checklist-code-review/SKILL.it.md` | Checklist code review di PR/diff con report standard. | Usala per rivedere codice o merge. |
| checklist-compliance | `checklist-compliance/SKILL.it.md` | Conformità normativa italiana per web app: privacy, cookie, disclaimer. | Usala per rischi e adempimenti. |
| checklist-rimozione-provider | `checklist-rimozione-provider/SKILL.it.md` | Rimuove un provider AI da tutti i punti e verifica prima di dichiararlo rimosso. | Usala per disattivare o eliminare provider. |
| checklist-seo-crescita | `checklist-seo-crescita/SKILL.it.md` | Checklist SEO tecnico e piano di crescita organica. | Usala per indicizzazione e keyword. |
| commenti-social-nel-tono-canale | `commenti-social-nel-tono-canale/SKILL.it.md` | Primi commenti social nel tono del canale, con approvazione. | Usala per il tono dei canali social. |
| configurazione-provider-opencode-runtime | `configurazione-provider-opencode-runtime/SKILL.it.md` | Configura e verifica un provider nel runtime OpenCode e nel catalogo OpenBot. | Usala per abilitare un provider. |
| connettori-google-via-composio | `connettori-google-via-composio/SKILL.it.md` | Link di autorizzazione Composio per Gmail, Drive e YouTube. | Usala per collegare account Google. |
| connettori-notion-linear-jira | `connettori-notion-linear-jira/SKILL.it.md` | Connettori Composio per leggere e scrivere su Notion, Linear e Jira. | Usala quando i connettori MCP non bastano. |
| consegna-issue-backend-con-pr | `consegna-issue-backend-con-pr/SKILL.it.md` | Consegna end-to-end di una issue backend: fix, test, PR, review. | Usala per issue backend complete. |
| consegna-design-mockup | `consegna-design-mockup/SKILL.it.md` | Schede di design e mockup HTML/CSS statici per web app. | Usala per consegnare mockup. |
| consegna-prodotto-finale | `consegna-prodotto-finale/SKILL.it.md` | Checklist di utilità prima di consegnare un prodotto all'utente finale. | Usala quando il prodotto è valido ma poco usabile. |
| controllo-ambiente-opencode | `controllo-ambiente-opencode/SKILL.it.md` | Controllo di base dell'ambiente OpenCode senza installare nulla. | Usala per verificare l'ambiente. |
| convenzioni-backend-api | `convenzioni-backend-api/SKILL.it.md` | Convenzioni per sviluppo backend: API, DB, errori, migrazioni. | Usala scrivendo endpoint o modelli dati. |
| coordinamento-e-delega-ai-bot | `coordinamento-e-delega-ai-bot/SKILL.it.md` | Coordina bot di sviluppo quando risorse mancano o un bot è bloccato. | Usala per orchestrazione multi-agente. |
| coordinamento-lavoro-seo | `coordinamento-lavoro-seo/SKILL.it.md` | Coordina un lavoro SEO: verifica, specifiche, handoff, decisioni. | Usala per interventi SEO. |
| costo-token-delle-routine | `costo-token-delle-routine/SKILL.it.md` | Decide dove far girare le routine per ridurre il costo in token. | Usala per scegliere il posto delle routine. |
| creazione-canali-openbot | `creazione-canali-openbot/SKILL.it.md` | Crea canali OpenBot solo quando servono davvero. | Usala per gestire la comunicazione. |
| creazione-workflow-da-routine | `creazione-workflow-da-routine/SKILL.it.md` | Converte routine attive in workflow OpenBot. | Usala per migrare routine. |
| cv-editing-in-canva | `cv-editing-in-canva/SKILL.it.md` | Modifica un CV esistente su Canva leggendo il design. | Usala per aggiornare CV. |
| deploy-con-approvatori | `deploy-con-approvatori/SKILL.it.md` | Deploy con approvatori e verifica dei check. | Usala per rilasciare con review. |
| deploy-cloudflare-pages-direct | `deploy-cloudflare-pages-direct/SKILL.it.md` | Pubblica un sito statico su Cloudflare Pages con direct upload (wrangler), manuale o automatico da GitHub Actions dopo push, con verifica e rollback. | Usala quando il progetto Pages non è collegato al Git. |
| fact-checker | `fact-checker/SKILL.it.md` | Verifica fatti e affermazioni prima di pubblicarli. | Usala per controllore di fatti. |
| gestione-captcha-takeover | `gestione-captcha-takeover/SKILL.it.md` | Gestisce i CAPTCHA con passaggio umano. | Usala nei flussi browser bloccati. |
| kdp-metadata-preparation | `kdp-metadata-preparation/SKILL.it.md` | Prepara i metadati KDP per la pubblicazione. | Usala per uscite editoriali. |
| lingua-italiana-predefinita | `lingua-italiana-predefinita/SKILL.it.md` | Imposta e mantiene la lingua italiana di default. | Usala per coerenza linguistica. |
| link-composio-in-scadenza | `link-composio-in-scadenza/SKILL.it.md` | Rigenera link Composio scaduti con verifica dell'attivazione. | Usala per ricollegare account. |
| matrice-decisionale | `matrice-decisionale/SKILL.it.md` | Costruisce una matrice per decisioni con criteri pesati. | Usala per scelte confrontabili. |
| decide-prima-di-chiedere | `decidi-prima-di-chiedere/SKILL.it.md` | Decide in autonomia sui passi reversibili e chiede solo l'indispensabile. | Usala per ridurre le conferme. |
| migrazione-gh-actions-billing | `migrazione-gh-actions-billing/SKILL.it.md` | Migrazione addebiti GitHub Actions per sbloccare i check. | Usala quando i check sono rossi per billing. |
| migliorie-agenti-passo-passo | `migliorie-agenti-passo-passo/SKILL.it.md` | Scansiona più agenti, raccoglie bisogni e applica migliorie. | Usala per revisione multi-agente. |
| mitigare-lock-sqlite-opencode | `mitigare-lock-sqlite-opencode/SKILL.it.md` | Mitiga «database is locked» limitando la concorrenza dei turni. | Usala con lock SQLite ricorrenti. |
| mobile-qa-browser | `mobile-qa-browser/SKILL.it.md` | QA mobile da browser su viewport iPhone/Pixel/foldable. | Usala per test mobile su preview. |
| notion-reordinamento | `notion-reordinamento/SKILL.it.md` | Riordina e organizza pagine e database su Notion. | Usala per pulire workspace Notion. |
| pacchetto-songwriting | `pacchetto-songwriting/SKILL.it.md` | Pacchetto di output di un brano: metadati, testi, SEO, cover. | Usala per preparare un brano. |
| pdf-ua-accessibili-da-markdown | `pdf-ua-accessibili-da-markdown/SKILL.it.md` | PDF/UA-1 taggati da Markdown con validazione. | Usala per PDF accessibili. |
| piano-playlist-youtube | `piano-playlist-youtube/SKILL.it.md` | Piano playlist YouTube dai video forniti. | Usala per riordinare catalogue. |
| piano-viaggio-di-nozze | `piano-viaggio-di-nozze/SKILL.it.md` | Piano viaggio di nozze senza prenotazioni: mete, voli, budget. | Usala per pianificare il viaggio. |
| processi-orfani-ad-alta-cpu | `processi-orfani-ad-alta-cpu/SKILL.it.md` | Ferma e previene processi orfani che saturano la CPU. | Usala con CPU al 100%. |
| produzione-brano-ai | `produzione-brano-ai/SKILL.it.md` | Produzione brano AI: Suno Cover o Gemini, fino a master e SEO. | Usala per nuovi brani. |
| profilo-dati-personali-moduli | `profilo-dati-personali-moduli/SKILL.it.md` | Compila moduli con i dati del Vault invece di chiederli. | Usala per iscrizioni e form. |
| pstack | `pstack/SKILL.it.md` | Workflow pstack: playbook rigorosi e lavoro verificato. | Usala come referenza di metodo. |
| pubblicazione-prodotti-gumroad | `pubblicazione-prodotti-gumroad/SKILL.it.md` | Pubblica e aggiorna prodotti digitali su Gumroad via API. | Usala per mettere online prodotti. |
| pulizia-branch-e-deploy | `pulizia-branch-e-deploy/SKILL.it.md` | Pulizia periodica branch Git e deploy Vercel più vecchi. | Usala per le pulizie settimanali. |
| pulizia-sicura-file-vecchi | `pulizia-sicura-file-vecchi/SKILL.it.md` | Libera spazio su Linux eliminando cartelle e cache vecchie in sicurezza. | Usala per pulizie periodiche. |
| pulizia-tracker-linear-jira-notion | `pulizia-tracker-linear-jira-notion/SKILL.it.md` | Pulizia periodica tracker: solo attività chiuse o abbandonate. | Usala per ripulire i tracker. |
| ragionamento-da-primi-principi | `ragionamento-da-primi-principi/SKILL.it.md` | Scompone un problema fino ai fatti verificabili e ricostruisce da zero. | Usala per decisioni bloccate da abitudini. |
| regole-comuni-openbot | `regole-comuni-openbot/SKILL.it.md` | Regole di base condivise da tutti gli agenti OpenBot. | Usala all'inizio di ogni turno. |
| report-canzoni-google-trends | `report-canzoni-google-trends/SKILL.it.md` | Report giornaliero canzoni più cercate in Europa. | Usala per il trend giornaliero. |
| report-consumi-agenti | `report-consumi-agenti/SKILL.it.md` | Riepilogo token e crediti consumati dagli agenti. | Usala perconsumi e affidabilità. |
| report-trend-musicali-meme | `report-trend-musicali-meme/SKILL.it.md` | Ricerca trend musicali e meme per ispirazione brani. | Usala per idee fresche. |
| repository-threat-model | `repository-threat-model/SKILL.it.md` | Threat model applicativo grounded sul repository. | Usala solo su richiesta esplicita. |
| review-multi-agente-sequenziale | `review-multi-agente-sequenziale/SKILL.it.md` | Review multi-agente sequenziale con report unico. | Usala per review collegate. |
| review-design-sito-live | `review-design-sito-live/SKILL.it.md` | Review periodica design e UX visiva su sito live. | Usala per review senza modifiche. |
| revisione-periodica-di-memorie-e-skill | `revisione-periodica-di-memorie-e-skill/SKILL.it.md` | Rivede e pulisce memorie e skill, correggendo o rimuovendo voci superate. | Usala per la manutenzione periodica di memorie/skill. |
| revisione-testi-legali | `revisione-testi-legali/SKILL.it.md` | Rilegge bozze e pagine legali e propone testo corretto. | Usala per privacy, cookie, termini. |
| riallineare-pr-con-conflitti | `riallineare-pr-con-conflitti/SKILL.it.md` | Riallinea una PR in conflitto con main e riverifica. | Usala con mergeable_state dirty. |
| riassegnazione-modelli-agenti | `riassegnazione-modelli-agenti/SKILL.it.md` | Riassegna modelli e fallback degli agenti in sicurezza. | Usala per cambiare modelli. |
| ricerca-e-iscrizione-concorsi | `ricerca-e-iscrizione-concorsi/SKILL.it.md` | Cerca concorsi aperti e iscrive con i dati del Vault. | Usala per la ricerca giornaliera. |
| ricerca-offerte-ai-free | `ricerca-offerte-ai-free/SKILL.it.md` | Cerca promozioni e free tier per modelli AI. | Usala per la routine offerte. |
| ricerca-idee-webapp | `ricerca-idee-webapp/SKILL.it.md` | Trova e valuta idee di prodotto piccole e realizzabili. | Usala per nuove idee. |
| ricerca-quotidiana-annunci-lavoro | `ricerca-quotidiana-annunci-lavoro/SKILL.it.md` | Shortlist di annunci di lavoro nuovi e credibili. | Usala per la ricerca quotidiana. |
| riepilogo-consumi-token | `riepilogo-consumi-token/SKILL.it.md` | Riepilogo giornaliero consumi e costi stimati. | Usala per il report consumi. |
| ripristino-agente-eliminato | `ripristino-agente-eliminato/SKILL.it.md` | Ricrea un agente eliminato per errore. | Usala per ripristinare agenti. |
| routine-healthcheck | `routine-healthcheck/SKILL.it.md` | Audit routine per spreco di token e cadence. | Usala per la manutenzione routine. |
| runbook-devops-deploy | `runbook-devops-deploy/SKILL.it.md` | Runbook deploy, CI/CD, segreti e rollback. | Usala per rilasciare o configurare pipeline. |
| sblocco-agenti-openbot | `sblocco-agenti-openbot/SKILL.it.md` | Sblocca agenti fermi per errori di servizio. | Usala con Internal service failure. |
| secure-code-guidance | `secure-code-guidance/SKILL.it.md` | Codice con default sicuri e review di sicurezza. | Usala per guidance di sicurezza esplicita. |
| slot-adsense-con-spazio-riservato | `slot-adsense-con-spazio-riservato/SKILL.it.md` | Slot AdSense manuali in siti statici/Astro con anti-CLS. | Usala per gestire slot pubblicitari. |
| smoke-test-preview | `smoke-test-preview/SKILL.it.md` | Smoke test su preview o sito appena deployato. | Usala prima di un merge o dopo deploy. |
| spostare-storage-openbot | `spostare-storage-openbot/SKILL.it.md` | Sposta lo storage OpenBot su altro disco in sicurezza. | Usala per spostare storage. |
| stato-lavori-allo-stop | `stato-lavori-allo-stop/SKILL.it.md` | Al stop riporta cosa era in corso, cosa è fatto e da dove ripartire. | Usala a ogni stop o annullamento. |
| steelman | `steelman/SKILL.it.md` | Costruisce la versione più forte di un'idea prima di confutarla. | Usala prima di decisioni importanti. |
| template-user-story | `template-user-story/SKILL.it.md` | Template User Story per Linear, Jira o Notion. | Usala per ticket di backlog. |
| test-live-provider-e-modello | `test-live-provider-e-modello/SKILL.it.md` | Verifica che un provider o modello risponda davvero. | Usala quando cambi modello o provider. |
| codex-cli | `codex-cli/SKILL.it.md` | Uso di Codex CLI: login ChatGPT, task headless, sessioni. | Usala per task con Codex o per il login. |
| freebuff-cli | `freebuff-cli/SKILL.it.md` | Uso di Freebuff CLI: login, task con pseudo-TTY, sessioni. | Usala per task con Freebuff o per il login. |
| kiro-cli | `kiro-cli/SKILL.it.md` | Uso di Kiro CLI: login Builder ID, task headless, crediti. | Usala per task con Kiro o per il login. |
| audit-a11y-ux-writing | `audit-a11y-ux-writing/SKILL.it.md` | Checklist audit accessibilità WCAG 2.2 AA e UX writing. | Usala per revisione di UI e testi. |
| decoder-paper | `decoder-paper/SKILL.it.md` | Sintesi di paper scientifici: domanda, metodo, risultati, limiti. | Usala per capire un paper in fretta. |
| flusso-canale-da-richiesta-singola | `flusso-canale-da-richiesta-singola/SKILL.it.md` | Modifica di un canale quando il turno parte da un solo messaggio utente. | Usala per richieste su canali. |
| gestione-captcha-takeover | `gestione-captcha-takeover/SKILL.it.md` | CAPTCHA gestito con takeover umano, senza aggirarlo. | Usala quando compare un CAPTCHA. |
| giro-sicurezza-multiprogetto | `giro-sicurezza-multiprogetto/SKILL.it.md` | Analisi di sicurezza su più progetti, uno alla volta. | Usala per giri di sicurezza multipli. |
| import-md-notion-subpages | `import-md-notion-subpages/SKILL.it.md` | Importa file .md come sottopagine Notion. | Usala per importare markdown su Notion. |
| login-antigravity-cli | `login-antigravity-cli/SKILL.it.md` | Login/ri-login headless di Antigravity CLI (agy). | Usala quando agy non è autenticato. |
| omi-login | `omi-login/SKILL.it.md` | Login a Omi CLI con device code flow. | Usala per autenticare Omi. |
| pause-repo-cron | `pause-repo-cron/SKILL.it.md` | Pausa o ripristino dei cron di workflow GitHub Actions. | Usala per sospendere cron di repo. |
| riformattazione-doc-md-notion | `riformattazione-doc-md-notion/SKILL.it.md` | Riformattazione in blocco di doc md/Notion con script+modello. | Usala per uniformare molti documenti. |
| adsense-slot | `adsense-slot/SKILL.it.md` | Slot AdSense con spazio riservato, consenso e anti-CLS. | Usala per aggiungere o verificare slot. |
| triage-agente-bloccato-dal-modello | `triage-agente-bloccato-dal-modello/SKILL.it.md` | Diagnostica un agente che non avanza o ripete. | Usala per turni bloccati. |
| triage-compito-generico | `triage-compito-generico/SKILL.it.md` | Gestisce richieste generiche una alla volta. | Usala per compiti misti. |
| triage-email | `triage-email/SKILL.it.md` | Legge e classifica email: priorità, azione, risposta. | Usala per il controllo caselle. |
| ux-writing-prodotto | `ux-writing-prodotto/SKILL.it.md` | Scrive o rivede microcopy e messaggi UI di prodotto con verifiche sul codice. | Usala per testi di interfaccia/prodotto, non marketing. |
| triage-jira-myp-veloce | `../scripts/triage_jira/README.it.md` | Triage rapido issue Jira MYP. | `openbot.run_routine triage-jira-myp-veloce`. |
| valida-pronuncia-con-suno | `valida-pronuncia-con-suno/SKILL.it.md` | A/B su Suno per la pronuncia cantata guidata. | Usala per validare accenti. |
| verifica-e-configurazione-modal | `verifica-e-configurazione-modal/SKILL.it.md` | Verifica e configura Modal quando il CLI non è compatibile. | Usala per endpoint Modal. |
| verifica-link-promozioni | `verifica-link-promozioni/SKILL.it.md` | Verifica aprendo davvero le pagine di offerte e omaggi. | Usala prima di salvare candidati. |
| verifica-mercatini | `verifica-mercatini/SKILL.it.md` | Integra elenchi mercatini nel database MercatinoVintage. | Usala per verificare elenchi. |
| verifica-regressione-pr | `verifica-regressione-pr/SKILL.it.md` | Verifica in locale una PR prima del merge. | Usala per verificare regressioni. |
| verifica-visiva-headless | `verifica-visiva-headless/SKILL.it.md` | Verifica visiva in esecuzioni automatiche senza browser headless. | Usala in routine senza utente. |
| verifica-pr-di-dipendenze | `verifica-pr-di-dipendenze/SKILL.it.md` | Controlla PR di dipendenze prima di dichiararle mergiabili. | Usala per aggiornamenti pacchetti. |
| generazione-changelog-da-git-log | `generazione-changelog-da-git-log/SKILL.it.md` | Genera una bozza di changelog da git log tra due riferimenti, raggruppando i commit per tipo. | Usala per preparare changelog o note di release. |
| working-with-teammate-agents | `working-with-teammate-agents/SKILL.it.md` | Come comunicare e delegare tra agenti OpenBot. | Usala per handoff tra agenti. |
| scouting-skill-da-importare | `scouting-skill-da-importare/SKILL.it.md` | Cerca su GitHub, HN, dev.to e Reddit skill, MCP e tool riusabili e propone solo candidati non duplicati. | Usala nella routine periodica di scouting skill. |
| openrouter-free-come-fallback | `openrouter-free-come-fallback/SKILL.it.md` | Configura i modelli `:free` di OpenRouter come fallback tramite proxy locale e provider personalizzato da UI, testati prima. | Usala per aggiungere fallback free di OpenRouter. |
| fix-lint-e-permessi-su-repo | `fix-lint-e-permessi-su-repo/SKILL.it.md` | Corregge lint (ruff, EXE001, mypy) su repo clonati con `core.fileMode false` con commit minimi e separati. | Usala quando la CI segnala script non eseguibili o warning mypy. |
| proposte-canali-copia-incolla | `proposte-canali-copia-incolla/SKILL.it.md` | Presenta istruzioni o modifiche di canali come blocchi di testo copia-incolla, uno per canale. | Usala ogni volta che proponi titoli, istruzioni o membri di canali. |

Skill già presenti nel repo sotto `optimization/grok/skills/` (non duplicate): `checklist-uscita-distrokid`, `produzione-brano-ai`, `governance-autonoma-e-proattiva`, `script-python-condivisi`, `ultra-human-mode`, `agent-instructions`.

## Come rendere generica una nuova skill

1. Copia la skill in una cartella dedicata, non modificare l'originale dell'agente.
2. Sostituisci i nomi propri di persone (es. «l'utente»), rimuovi segreti, dati personali e riferimenti ad account specifici.
3. Scrivi la doc in `docs/skill-<slug>.md`: scopo, quando usarla, esempio.
4. Aggiorna la tabella qui sopra e committa con il trailer `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`.
