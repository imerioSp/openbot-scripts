# OpenBot Skills

Here you'll find the OpenBot agents' reusable skills in a **generic** version: people's proper names replaced, no secrets or personal data. The original versions stay in the agents' workspaces and are left untouched.

Skills tied to a specific script (Python routines) live in `../scripts/<nome>/README.it.md` (with `README.en.md` in English where available).

| Skill | Path | What it does | Usage |
|---|---|---|---|
| acceptance-check | `acceptance-check/SKILL.it.md` | Tests a live web app against an acceptance checklist in the browser and returns PASS/FAIL/BLOCKED with screenshots and steps to reproduce. | Ask the agent to use the skill before a release or after a deploy. |
| accesso-notion-a-basso-consumo | `accesso-notion-a-basso-consumo/SKILL.it.md` | Finds and reads Notion pages with the MCP tools while keeping token consumption low. | Use it when you need to read on Notion without wasting tokens. |
| adozione-repo-open-source | `adozione-repo-open-source/SKILL.it.md` | Evaluates, tests and adopts open source repositories for the OpenBot agents. | Use it when you need to evaluate a repo to adopt. |
| agent-chat-healthcheck | `agent-chat-healthcheck/SKILL.it.md` | Audit of the agents' recent chats for friction points and things to improve. | Use it for the periodic audit of turns. |
| agent-designer | `agent-designer/SKILL.it.md` | Designs and creates a new OpenBot agent with profile and verification. | Use it when a new agent is needed. |
| aggiornamenti-pacchetti-python-sicuri | `aggiornamenti-pacchetti-python-sicuri/SKILL.it.md` | Safely updates shared Python packages, with rollback and verification. | Use it for package maintenance. |
| aggiornare-stato-issue-linear | `aggiornare-stato-issue-linear/SKILL.it.md` | Updates issue status on Linear via Composio or delegation. | Use it to move status issues. |
| analisi-monetizzazione | `analisi-monetizzazione/SKILL.it.md` | Framework for evaluating the monetization and growth of a digital product. | Use it for business analysis. |
| architettura-e-analisi-funzionale | `architettura-e-analisi-funzionale/SKILL.it.md` | Architect and functional analyst roles: architecture, ADRs, backlog in User Stories. | Use it to design or analyze a web app. |
| audit-caption-instagram-e-tiktok | `audit-caption-instagram-e-tiktok/SKILL.it.md` | Reviews and rewrites social post captions without changing the language or the URLs. | Use it before publishing a post. |
| audit-encoding-utf-8 | `audit-encoding-utf-8/SKILL.it.md` | Read-only UTF-8 audit of files and generated output. | Use it to validate encoding before merge. |
| audit-metadati-youtube | `audit-metadati-youtube/SKILL.it.md` | Optimizes the title, description, tags and pinned comment of a YouTube video. | Use it to republish metadata. |
| audit-miniatura-youtube | `audit-miniatura-youtube/SKILL.it.md` | Evaluates a 16:9 YouTube thumbnail and proposes better concepts. | Use it for a video's cover image. |
| audit-rls-settimanale | `audit-rls-settimanale/SKILL.it.md` | Weekly audit of the RLS policies of Supabase projects. | Use it in DB security check rounds. |
| audit-workflow-openbot | `audit-workflow-openbot/SKILL.it.md` | Audit of OpenBot workflows: chains, guards, actions without approval. | Use it to optimize the workflows. |
| audit-a11y-ux-writing | `audit-a11y-ux-writing/SKILL.it.md` | WCAG 2.2 AA accessibility and UX writing checklist in Italian. | Use it to review screens and UI copy. |
| banner-consenso-cookie | `banner-consenso-cookie/SKILL.it.md` | Compliant, reusable cookie consent banner. | Use it to handle cookies and tracking. |
| bug-triage | `bug-triage/SKILL.it.md` | From a bug report to reproduction, causes, minimal fix and verification. | Use it when something fails and the cause is unknown. |
| business-case-orientato-al-ricavo | `business-case-orientato-al-ricavo/SKILL.it.md` | Business case with a revenue goal: models, path, obligations. | Use it for commercial decisions. |
| business-case-webapp | `business-case-webapp/SKILL.it.md` | Web app business case template: problem, market, ROI. | Use it to assess whether an idea is worth pursuing. |
| canva-app-mockup | `canva-app-mockup/SKILL.it.md` | Mobile app mockups in Canva from a design brief. | Use it to generate visual mockups. |
| caricamento-cartelle-agenti-su-github | `caricamento-cartelle-agenti-su-github/SKILL.it.md` | Uploads script folders to GitHub safely: checks secrets and tracking. | Use it before publishing scripts. |
| catalogo-concorsi-perkolo | `catalogo-concorsi-perkolo/SKILL.it.md` | Public catalog of free contests: verification, quality gate, export. | Use it for the catalog routine. |
| check-performance-affidabilita | `check-performance-affidabilita/SKILL.it.md` | Web app performance and reliability checklist (Core Web Vitals, budgets). | Use it for speed and robustness requirements. |
| checklist-code-review | `checklist-code-review/SKILL.it.md` | Code review checklist for PRs/diffs with a standard report. | Use it to review code or merges. |
| checklist-compliance | `checklist-compliance/SKILL.it.md` | Italian regulatory compliance for web apps: privacy, cookies, disclaimers. | Use it for risks and compliance duties. |
| checklist-rimozione-provider | `checklist-rimozione-provider/SKILL.it.md` | Removes an AI provider from every location and verifies before declaring it removed. | Use it to deactivate or delete providers. |
| checklist-seo-crescita | `checklist-seo-crescita/SKILL.it.md` | Technical SEO checklist and organic growth plan. | Use it for indexing and keywords. |
| commenti-social-nel-tono-canale | `commenti-social-nel-tono-canale/SKILL.it.md` | First social comments in the channel's tone, with approval. | Use it for the tone of the social channels. |
| configurazione-provider-opencode-runtime | `configurazione-provider-opencode-runtime/SKILL.it.md` | Configures and verifies a provider in the OpenCode runtime and in the OpenBot catalog. | Use it to enable a provider. |
| connettori-google-via-composio | `connettori-google-via-composio/SKILL.it.md` | Composio authorization links for Gmail, Drive and YouTube. | Use it to connect Google accounts. |
| connettori-notion-linear-jira | `connettori-notion-linear-jira/SKILL.it.md` | Composio connectors to read and write on Notion, Linear and Jira. | Use it when the MCP connectors aren't enough. |
| consegna-issue-backend-con-pr | `consegna-issue-backend-con-pr/SKILL.it.md` | End-to-end delivery of a backend issue: fix, tests, PR, review. | Use it for complete backend issues. |
| consegna-design-mockup | `consegna-design-mockup/SKILL.it.md` | Design sheets and static HTML/CSS mockups for web apps. | Use it to deliver mockups. |
| consegna-prodotto-finale | `consegna-prodotto-finale/SKILL.it.md` | Usability checklist before delivering a product to the end user. | Use it when the product works but is hard to use. |
| controllo-ambiente-opencode | `controllo-ambiente-opencode/SKILL.it.md` | Basic check of the OpenCode environment without installing anything. | Use it to verify the environment. |
| convenzioni-backend-api | `convenzioni-backend-api/SKILL.it.md` | Conventions for backend development: APIs, DB, errors, migrations. | Use it when writing endpoints or data models. |
| coordinamento-e-delega-ai-bot | `coordinamento-e-delega-ai-bot/SKILL.it.md` | Coordinates dev bots when resources are missing or a bot is stuck. | Use it for multi-agent orchestration. |
| coordinamento-lavoro-seo | `coordinamento-lavoro-seo/SKILL.it.md` | Coordinates an SEO job: verification, specs, handoffs, decisions. | Use it for SEO work. |
| costo-token-delle-routine | `costo-token-delle-routine/SKILL.it.md` | Decides where to run routines in order to cut token cost. | Use it to choose where routines belong. |
| creazione-canali-openbot | `creazione-canali-openbot/SKILL.it.md` | Creates OpenBot channels only when they are truly needed. | Use it to manage communication. |
| creazione-workflow-da-routine | `creazione-workflow-da-routine/SKILL.it.md` | Converts active routines into OpenBot workflows. | Use it to migrate routines. |
| cv-editing-in-canva | `cv-editing-in-canva/SKILL.it.md` | Edits an existing CV in Canva by reading the design. | Use it to update CVs. |
| deploy-con-approvatori | `deploy-con-approvatori/SKILL.it.md` | Deployment with approvers and check verification. | Use it to release with review. |
| deploy-cloudflare-pages-direct | `deploy-cloudflare-pages-direct/SKILL.it.md` | Publishes a static site to Cloudflare Pages by direct upload (wrangler), manually or via GitHub Actions after push, with verification and rollback. | Use it when the Pages project is not connected to Git. |
| fact-checker | `fact-checker/SKILL.it.md` | Verifies facts and claims before publishing them. | Use it as a fact checker. |
| gestione-captcha-takeover | `gestione-captcha-takeover/SKILL.it.md` | Handles CAPTCHAs with human takeover. | Use it in blocked browser flows. |
| kdp-metadata-preparation | `kdp-metadata-preparation/SKILL.it.md` | Prepares KDP metadata for publication. | Use it for editorial releases. |
| lingua-italiana-predefinita | `lingua-italiana-predefinita/SKILL.it.md` | Sets and maintains Italian as the default language. | Use it for language consistency. |
| link-composio-in-scadenza | `link-composio-in-scadenza/SKILL.it.md` | Regenerates expired Composio links with verification of the activation. | Use it to relink accounts. |
| matrice-decisionale | `matrice-decisionale/SKILL.it.md` | Builds a matrix for decisions with weighted criteria. | Use it for comparable choices. |
| decide-prima-di-chiedere | `decidi-prima-di-chiedere/SKILL.it.md` | Decides autonomously on reversible steps and asks only for what's indispensable. | Use it to reduce confirmations. |
| migrazione-gh-actions-billing | `migrazione-gh-actions-billing/SKILL.it.md` | Migration of GitHub Actions billing to unblock the checks. | Use it when checks are red because of billing. |
| migliorie-agenti-passo-passo | `migliorie-agenti-passo-passo/SKILL.it.md` | Scans multiple agents, collects needs and applies improvements. | Use it for multi-agent review. |
| mitigare-lock-sqlite-opencode | `mitigare-lock-sqlite-opencode/SKILL.it.md` | Mitigates «database is locked» by limiting turn concurrency. | Use it with recurring SQLite locks. |
| mobile-qa-browser | `mobile-qa-browser/SKILL.it.md` | Mobile QA from the browser on iPhone/Pixel/foldable viewports. | Use it for mobile testing on previews. |
| notion-reordinamento | `notion-reordinamento/SKILL.it.md` | Reorders and organizes pages and databases on Notion. | Use it to clean up Notion workspaces. |
| pacchetto-songwriting | `pacchetto-songwriting/SKILL.it.md` | Package of a song's outputs: metadata, lyrics, SEO, cover. | Use it to prepare a track. |
| pdf-ua-accessibili-da-markdown | `pdf-ua-accessibili-da-markdown/SKILL.it.md` | Tagged PDF/UA-1 generated from Markdown with validation. | Use it for accessible PDFs. |
| piano-playlist-youtube | `piano-playlist-youtube/SKILL.it.md` | YouTube playlist plan from the videos provided. | Use it to reorganize catalogs. |
| piano-viaggio-di-nozze | `piano-viaggio-di-nozze/SKILL.it.md` | Honeymoon trip plan without bookings: destinations, flights, budget. | Use it to plan the trip. |
| processi-orfani-ad-alta-cpu | `processi-orfani-ad-alta-cpu/SKILL.it.md` | Stops and prevents orphan processes that saturate the CPU. | Use it when the CPU is at 100%. |
| produzione-brano-ai | `produzione-brano-ai/SKILL.it.md` | AI track production: Suno Cover or Gemini, through to master and SEO. | Use it for new tracks. |
| profilo-dati-personali-moduli | `profilo-dati-personali-moduli/SKILL.it.md` | Fills in forms with the Vault data instead of asking for it. | Use it for sign-ups and forms. |
| pstack | `pstack/SKILL.it.md` | pstack workflow: rigorous playbooks and verified work. | Use it as a method reference. |
| pubblicazione-prodotti-gumroad | `pubblicazione-prodotti-gumroad/SKILL.it.md` | Publishes and updates digital products on Gumroad via the API. | Use it to put products online. |
| pulizia-branch-e-deploy | `pulizia-branch-e-deploy/SKILL.it.md` | Periodic cleanup of the oldest Git branches and Vercel deploys. | Use it for the weekly cleanups. |
| pulizia-sicura-file-vecchi | `pulizia-sicura-file-vecchi/SKILL.it.md` | Frees space on Linux by safely deleting old folders and caches. | Use it for periodic cleanups. |
| pulizia-tracker-linear-jira-notion | `pulizia-tracker-linear-jira-notion/SKILL.it.md` | Periodic tracker cleanup: only closed or abandoned tasks. | Use it to tidy up the trackers. |
| ragionamento-da-primi-principi | `ragionamento-da-primi-principi/SKILL.it.md` | Breaks a problem down to verifiable facts and rebuilds it from scratch. | Use it for decisions blocked by habits. |
| regole-comuni-openbot | `regole-comuni-openbot/SKILL.it.md` | Baseline rules shared by all OpenBot agents. | Use it at the start of every turn. |
| report-canzoni-google-trends | `report-canzoni-google-trends/SKILL.it.md` | Daily report of the most-searched songs in Europe. | Use it for the daily trend. |
| report-consumi-agenti | `report-consumi-agenti/SKILL.it.md` | Summary of the tokens and credits consumed by the agents. | Use it for consumption and reliability. |
| report-trend-musicali-meme | `report-trend-musicali-meme/SKILL.it.md` | Research on music trends and memes for track inspiration. | Use it for fresh ideas. |
| repository-threat-model | `repository-threat-model/SKILL.it.md` | Application threat model grounded on the repository. | Use it only on explicit request. |
| review-multi-agente-sequenziale | `review-multi-agente-sequenziale/SKILL.it.md` | Sequential multi-agent review with a single report. | Use it for linked reviews. |
| review-design-sito-live | `review-design-sito-live/SKILL.it.md` | Periodic design and visual UX review on a live site. | Use it for reviews without changes. |
| revisione-periodica-di-memorie-e-skill | `revisione-periodica-di-memorie-e-skill/SKILL.it.md` | Reviews and cleans memories and skills, fixing or removing stale items. | Use it for periodic memory/skill maintenance. |
| revisione-testi-legali | `revisione-testi-legali/SKILL.it.md` | Rereads legal drafts and pages and proposes corrected text. | Use it for privacy, cookies, terms. |
| riallineare-pr-con-conflitti | `riallineare-pr-con-conflitti/SKILL.it.md` | Realigns a PR in conflict with main and re-verifies it. | Use it with mergeable_state dirty. |
| riassegnazione-modelli-agenti | `riassegnazione-modelli-agenti/SKILL.it.md` | Safely reassigns the agents' models and fallbacks. | Use it to change models. |
| ricerca-e-iscrizione-concorsi | `ricerca-e-iscrizione-concorsi/SKILL.it.md` | Searches open contests and registers with the Vault data. | Use it for the daily search. |
| ricerca-offerte-ai-free | `ricerca-offerte-ai-free/SKILL.it.md` | Searches for promotions and free tiers for AI models. | Use it for the offers routine. |
| ricerca-idee-webapp | `ricerca-idee-webapp/SKILL.it.md` | Finds and evaluates small, buildable product ideas. | Use it for new ideas. |
| ricerca-quotidiana-annunci-lavoro | `ricerca-quotidiana-annunci-lavoro/SKILL.it.md` | Shortlist of new, credible job listings. | Use it for the daily search. |
| riepilogo-consumi-token | `riepilogo-consumi-token/SKILL.it.md` | Daily summary of consumption and estimated costs. | Use it for the consumption report. |
| ripristino-agente-eliminato | `ripristino-agente-eliminato/SKILL.it.md` | Recreates an agent deleted by mistake. | Use it to restore agents. |
| routine-healthcheck | `routine-healthcheck/SKILL.it.md` | Audit of routines for token waste and cadence. | Use it for routine maintenance. |
| runbook-devops-deploy | `runbook-devops-deploy/SKILL.it.md` | Runbook for deploys, CI/CD, secrets and rollback. | Use it to release or configure pipelines. |
| sblocco-agenti-openbot | `sblocco-agenti-openbot/SKILL.it.md` | Unblocks agents stopped by service errors. | Use it with Internal service failure. |
| secure-code-guidance | `secure-code-guidance/SKILL.it.md` | Code with secure defaults and security review. | Use it for explicit security guidance. |
| slot-adsense-con-spazio-riservato | `slot-adsense-con-spazio-riservato/SKILL.it.md` | Manual AdSense slots on static/Astro sites with anti-CLS. | Use it to manage ad slots. |
| smoke-test-preview | `smoke-test-preview/SKILL.it.md` | Smoke test on a preview or freshly deployed site. | Use it before a merge or after a deploy. |
| spostare-storage-openbot | `spostare-storage-openbot/SKILL.it.md` | Moves the OpenBot storage to another disk safely. | Use it to move storage. |
| stato-lavori-allo-stop | `stato-lavori-allo-stop/SKILL.it.md` | On a stop, reports what was in progress, what is done and where to resume. | Use it on every stop or cancellation. |
| steelman | `steelman/SKILL.it.md` | Builds the strongest version of an idea before refuting it. | Use it before important decisions. |
| template-user-story | `template-user-story/SKILL.it.md` | User Story template for Linear, Jira or Notion. | Use it for backlog tickets. |
| test-live-provider-e-modello | `test-live-provider-e-modello/SKILL.it.md` | Verifies that a provider or model actually responds. | Use it when changing model or provider. |
| codex-cli | `codex-cli/SKILL.it.md` | Codex CLI usage: ChatGPT login, headless tasks, sessions. | Use for Codex tasks or login. |
| freebuff-cli | `freebuff-cli/SKILL.it.md` | Freebuff CLI usage: login, pseudo-TTY tasks, sessions. | Use for Freebuff tasks or login. |
| kiro-cli | `kiro-cli/SKILL.it.md` | Kiro CLI usage: Builder ID login, headless tasks, credits. | Use for Kiro tasks or login. |
| audit-a11y-ux-writing | `audit-a11y-ux-writing/SKILL.it.md` | WCAG 2.2 AA accessibility audit and UX writing checklist. | Use for UI and copy review. |
| decoder-paper | `decoder-paper/SKILL.it.md` | Scientific paper synthesis: question, method, results, limits. | Use to grasp a paper fast. |
| flusso-canale-da-richiesta-singola | `flusso-canale-da-richiesta-singola/SKILL.it.md` | Channel change when the turn must start from one user message. | Use for channel requests. |
| gestione-captcha-takeover | `gestione-captcha-takeover/SKILL.it.md` | CAPTCHA handled with human takeover, never bypassed. | Use when a CAPTCHA appears. |
| giro-sicurezza-multiprogetto | `giro-sicurezza-multiprogetto/SKILL.it.md` | Security review across several projects, one at a time. | Use for multi-project security rounds. |
| import-md-notion-subpages | `import-md-notion-subpages/SKILL.it.md` | Imports .md files as Notion subpages. | Use to import markdown into Notion. |
| login-antigravity-cli | `login-antigravity-cli/SKILL.it.md` | Headless login/re-login for Antigravity CLI (agy). | Use when agy is unauthenticated. |
| omi-login | `omi-login/SKILL.it.md` | Login to Omi CLI via device code flow. | Use to authenticate Omi. |
| pause-repo-cron | `pause-repo-cron/SKILL.it.md` | Pause or resume GitHub Actions cron triggers on repos. | Use to pause repo crons. |
| riformattazione-doc-md-notion | `riformattazione-doc-md-notion/SKILL.it.md` | Bulk reformatting of md/Notion docs with script+model. | Use to uniform many documents. |
| adsense-slot | `adsense-slot/SKILL.it.md` | AdSense slots with reserved space, consent, anti-CLS. | Use to add or verify ad slots. |
| triage-agente-bloccato-dal-modello | `triage-agente-bloccato-dal-modello/SKILL.it.md` | Diagnoses an agent that stalls or repeats. | Use it for blocked turns. |
| triage-compito-generico | `triage-compito-generico/SKILL.it.md` | Handles generic requests one at a time. | Use it for mixed tasks. |
| triage-email | `triage-email/SKILL.it.md` | Reads and classifies email: priority, action, reply. | Use it for the inbox check. |
| ux-writing-prodotto | `ux-writing-prodotto/SKILL.it.md` | Writes or reviews product microcopy and UI messages with code-based checks. | Use it for UI/product copy, not marketing. |
| triage-jira-myp-veloce | `../scripts/triage_jira/README.it.md` | Fast triage of MYP Jira issues. | `openbot.run_routine triage-jira-myp-veloce`. |
| valida-pronuncia-con-suno | `valida-pronuncia-con-suno/SKILL.it.md` | A/B on Suno for guided sung pronunciation. | Use it to validate accents. |
| verifica-e-configurazione-modal | `verifica-e-configurazione-modal/SKILL.it.md` | Verifies and configures Modal when the CLI is not compatible. | Use it for Modal endpoints. |
| verifica-link-promozioni | `verifica-link-promozioni/SKILL.it.md` | Verification by actually opening the offers and freebies pages. | Use it before saving candidates. |
| verifica-mercatini | `verifica-mercatini/SKILL.it.md` | Merges flea market listings into the MercatinoVintage database. | Use it to verify listings. |
| verifica-regressione-pr | `verifica-regressione-pr/SKILL.it.md` | Verifies a PR locally before the merge. | Use it to check for regressions. |
| verifica-visiva-headless | `verifica-visiva-headless/SKILL.it.md` | Visual verification in automated runs without a headless browser. | Use it in routines without a user. |
| verifica-pr-di-dipendenze | `verifica-pr-di-dipendenze/SKILL.it.md` | Checks dependency PRs before declaring them mergeable. | Use it for package updates. |
| generazione-changelog-da-git-log | `generazione-changelog-da-git-log/SKILL.it.md` | Generates a changelog draft from git log between two refs, grouping commits by type. | Use it to prepare changelog or release notes. |
| working-with-teammate-agents | `working-with-teammate-agents/SKILL.it.md` | How to communicate and delegate between OpenBot agents. | Use it for handoffs between agents. |
| scouting-skill-da-importare | `scouting-skill-da-importare/SKILL.it.md` | Scouts reusable skills, MCP and tools on GitHub, HN, dev.to and Reddit and proposes only non-duplicate candidates. | Use it in the periodic skill scouting routine. |
| openrouter-free-come-fallback | `openrouter-free-come-fallback/SKILL.it.md` | Configures OpenRouter `:free` models as fallback through a local proxy and a custom UI provider, tested before use. | Use it to add free OpenRouter fallbacks. |
| fix-lint-e-permessi-su-repo | `fix-lint-e-permessi-su-repo/SKILL.it.md` | Fixes lint (ruff, EXE001, mypy) on repos cloned with `core.fileMode false` using minimal, separated commits. | Use it when CI reports non-executable scripts or mypy warnings. |
| proposte-canali-copia-incolla | `proposte-canali-copia-incolla/SKILL.it.md` | Presents channel instructions or changes as ready-to-copy text blocks, one per channel. | Use it whenever proposing channel titles, instructions or members. |

Skills already present in the repo under `optimization/grok/skills/` (not duplicated): `checklist-uscita-distrokid`, `produzione-brano-ai`, `governance-autonoma-e-proattiva`, `script-python-condivisi`, `ultra-human-mode`, `agent-instructions`.

## How to make a new skill generic

1. Copy the skill into a dedicated folder; do not modify the agent's original.
2. Replace people's proper names (e.g. «the user»), remove secrets, personal data and references to specific accounts.
3. Write the doc in `docs/skill-<slug>.md`: purpose, when to use it, example.
4. Update the table above and commit with the trailer `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`.
