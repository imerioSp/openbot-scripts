---
name: Scouting skill da importare
description: Cerca su Reddit, Hacker News, dev.to, GitHub e web skill/risorse importabili in OpenBot utili ai nostri agenti, le valuta con criteri di sicurezza e costi, evita i duplicati con un log condiviso e propone solo i candidati migliori. Usala nella routine giornaliera di scouting skill o a richiesta quando serve una skill nuova per un agente.
example-prompt: >-
  Esegui la routine di scouting skill: cerca nuove skill importabili in OpenBot su Reddit/HN/dev.to/GitHub, valuta i candidati e proponi solo le novità rispetto al log.
---

# Scouting skill da importare in OpenBot

Scopo: trovare skill, MCP/tool e risorse riusabili da importare in OpenBot, valutarli con criteri uniformi e proporre solo ciò che vale. Non installare nulla durante la ricerca: l'adozione segue il registro condiviso dei repo valutati (TESTARE/ADOTTARE) e le regole del configuratore.

## 1. Scope del giro

- Guarda i profili degli agenti (`openbot.list_agents`) solo per capire di cosa hanno bisogno: cerca skill utili a ruoli esistenti, non skill generiche in cerca di agenti.
- Controlla prima il log condiviso di scouting (`scouting-skill-log.md` nella cartella condivisa del progetto): esamina solo elementi nuovi o aggiornati dopo l'ultimo giro; non riproporre i già scartati.

## 2. Fonti, in quest'ordine

1. **GitHub** (prima e più affidabile): cerca con l'MCP GitHub (`search_repositories` e `search_code`) query come `openbot skill`, `claude skills`, `agent skills collection`, `awesome claude skills`, `SKILL.md`, `mcp servers awesome`. Ordina per aggiornamento recente, non per stelle sole; l'aggiornamento da meno di 30 giorni conta più del popolarismo.
2. **Hacker News** e **dev.to**: ricerca web o connettore (`site:news.ycombinator.com`, `site:dev.to`) su "agent skills", "OpenBot", "claude skill", "MCP server". Solo post recenti (< 30 giorni).
3. **Reddit**: `r/LocalLLaMA`, `r/ClaudeAI`, `r/OpenAI`, `r/aiagents`, `r/SideProject`. Reddit è indizio, non prova: ogni candidato va verificato sulla fonte primaria (repo o pagina ufficiale).
4. **Marketplace ufficiali e aggregatori**: eventuale marketplace skill di OpenBot, registri MCP (mcp registries, Pulse/glama), awesome-list note.
5. Altre fonti se emergono nel giro (blog tecnici, release note di tool agentici).

## 3. Valutazione di ogni candidato (una riga di log ciascuno)

Raccogli: nome, fonte (URL), cosa fa, a quale agente/ruolo serve, come si importa (skill locale, MCP server, script), licenza, ultima modifica, costo (gratis/chiede chiave/richiede piano).

Scarta subito se:
- richiede segreti o account esterni a pagamento senza valore chiaro;
- duplica una skill o un connettore già installato (controlla `list_local_skills` e i MCP assegnati degli agenti);
- non è aggiornata (ultima modifica > 6 mesi) e non è un punto di riferimento stabile;
- non è chiara la fonte primaria (solo post social).

Classifica quanto resta: **proporre**, **tenere d'occhio** (buona ma non urgente), **scartato** (con motivo).

## 4. Log anti-duplicati

Aggiungi al log condiviso `scouting-skill-log.md` una riga per candidato: data | fonte | nome | URL | esito (proporre/occhio/scartato) | nota. Crea il file se manca, con intestazione.

## 5. Proposta

- Massimo 5 proposte per giro, una riga ciascuna: cosa è, perché serve a quale agente, come si installa, impatto atteso.
- Nessuna installazione o modifica di agenti durante la ricerca: solo proposta. L'installazione segue il registro repo-github-valutati e le regole (il configuratore installa, senza OK utente per tool leggeri).
- Se non c'è nulla di nuovo, una sola riga "nessuna novità" e termina.

## 6. Verifica del giro

- Ogni proposta ha: URL fonte verificato, agente destinatario, modo di installazione, esito nel log.
- Nessun duplicato riproposto (log consultato prima).
- Nessun segreto o chiave nel report; i costi sono espliciti quando esistono.
