---
name: Riassegnazione modelli agenti
description: "Riassegna i modelli AI agli agenti in modo sicuro: legge il
  catalogo completo, imposta primari free, ordina i fallback free-first, esclude
  Ember 1.1 e chiude ogni catena con un Gemini di antigravity scelto per ruolo.
  Usala quando si modificano modelli o fallback di uno o più agenti, o quando un
  agente è bloccato dal limite del pool free."
---

## Procedura

1. **Leggi prima di toccare nulla.** Leggi profili, configurazione modelli e provider attivi. Non proporre cambi senza sapere cosa è realmente disponibile. (Molti modelli free esistono solo su alcuni provider.)
2. **Verifica provider esatto nel catalogo.** Per i modelli free Cloudflare il provider è `opencode`, non `openrouter`; usa l'ID esatto del catalogo con il suo provider. Un mismatch provider fa fallire l'update. Prima di dichiarare morta una voce di fallback confronta col catalogo completo di OpenBot, non con quello parziale del runtime OpenCode: nel catalogo OpenBot molte voci esistono e `antigravity` risulta configurato. **`opencode` e `opencode-go` sono cataloghi diversi con la stessa chiave**: non trattarli come provider/chiavi diverse; scegli il catalogo in base al modello disponibile e stabile. **"Free" nel listino non basta:** fai una chiamata minima reale (o controlla un test recente) prima di assegnare un modello free. Un account può avere crediti esauriti e rispondere 402/429 anche su un modello gratuito: in quel caso non assegnarlo e segnala l'account, non il modello.
3. **Classifica ogni agente per ruolo** (coding, code review/sicurezza, ragionamento alto, logica/analisi, veloci/operativi, orchestratore, design agenti). La scelta dipende dal lavoro, non dal nome.
4. **Ispeziona le configurazioni attuali** e annota: primario a pagamento, primario ripetuto come fallback, modelli non più disponibili, effort `none`/inadeguato, ordine free->paid errato.
5. **Controlla anche i modelli dentro i workflow** (ogni volta che verifichi i modelli di tutti gli agenti): `openbot.list_workflows`, poi `openbot.read_workflow` su ognuno e cerca i nodi `llm`, `condition`, `image` con `provider`/`model` espliciti. Valuta se usarli come sono, sostituirli con un free o lasciare un modello più forte:
   - Nodo con un modello KO, non più disponibile o pagato per un lavoro semplice (es. una condizione sì/no): proponi un free adatto.
   - Nodo che decide merge, deploy, invii o spese: non cambiare da solo; proponi la sostituzione con esempio e chiedi conferma a l'utente.
   - Nodo senza modello esplicito: eredita il modello dell'agente, quindi si allinea da sé alle catene.
6. **Proponi la riassegnazione** (tabella per ruolo): primario sempre free; catena di riserva con massimo 8 modelli, tutti i free prima e i paid solo in coda. **Eccezione budget gratuito limitato** (es. credito/token free finiti ma reali): puoi mettere quel modello come primario solo su 1-2 agenti critici e come primo fallback sugli altri, per non bruciare il budget; dichiara il limite e la data/condizione di rientro al free. **Non usare mai Ember 1.1**: blocca i turni, quindi rimuovilo da ogni catena. **Chiudi sempre la catena con un Gemini di antigravity scelto per ruolo**: `gemini-3.8-flash` per operativi, ricerca e testi; `gemini-4-neon` per analisi e coordinamento; `gemini-4-carbon` per coding e tecnica; `gemini-4-hydrogen` per i gate critici. Un provider paid temporaneo va dopo tutti i free e prima dei paid di `opencode-go`, che a loro volta precedono il Gemini finale. Se un agente ha già 8 modelli, libera spazio togliendo un duplicato (stesso modello via provider diversi), non un modello utile. Mantieni diversità di provider.
7. **Gestisci i blocchi per limite del pool free.** Se un agente si blocca perché il pool free di OpenCode è esaurito, non riassegnarlo a un altro modello free dello stesso pool: spostalo su `opencode-go/subq-savant-1.4-free` usando la chiave già nel Vault, oppure su un altro provider non esaurito. Non incollare la chiave in chat e non cambiare ruolo o istruzioni.
8. **Chiedi conferma esplicita** prima di applicare, riportando le parole esatte dell'utente. Non applicare su un 'ok' ambiguo se la modifica non era già definita.
9. **Backup della configurazione attuale**, poi applica le modifiche una per una con lo strumento di aggiornamento profilo. Quando l'utente approva tutte le modifiche, applica tutte le voci approvate invece di ri-verificarle e ridurle; se una modifica non è applicabile dai tool, dillo subito e indica la UI esatta.
10. **Verifica subito su tutti gli agenti (incluso il tuo):** primario free adatto al ruolo (o eccezione budget limitato dichiarata), almeno un free per ogni provider attivo, nessun paid prima di un free, massimo 8 modelli in catena, nessun duplicato (primario/fallback o stesso modello via provider diversi), effort adeguato al ruolo, Computer Use off, nessun Ember 1.1 e Gemini finale coerente col ruolo. Per gli agenti sbloccati, controlla che il provider non sia esaurito.
11. **Proteggi le scelte temporanee dalle routine.** Se una routine giornaliera può sovrascrivere una scelta temporanea, aggiungi nella routine un'eccezione temporanea con scadenza esplicita invece di modificare solo i singoli agenti. Verifica che la routine non ripristini un modello sovraccarico.
12. **Allinea le descrizioni** se contengono testi modello obsoleti/ridondanti, restando sotto il limite di lunghezza.
13. **Un solo messaggio finale**: modifiche applicate, esito verifica, cosa vale dal turno successivo. Niente messaggi ad altri bot se non indispensabile.

## Vincoli
- Chiavi/segreti mai in chat: solo Vault o configurazione protetta.
- Lingua italiana, tono sintetico.
- Non cambiare permessi/accesso/skill/routine se non richiesto.
- Nessuna spesa non confermata; per i blocchi preferisci provider già disponibili nel Vault.

## Verifica
Rileggi i profili aggiornati e confronta con la proposta: conta i modelli, controlla ordine (nessun paid prima di un free), cerca duplicati, verifica provider sul catalogo, conferma primario free e almeno un free per provider attivo. Conferma che Ember 1.1 non compaia e che l'ultimo modello sia il Gemini di antigravity del ruolo. Per ogni agente bloccato, conferma provider non esaurito e modello impostato. Controlla che l'eccezione della routine copra esattamente la scelta temporanea. Se un agente non rispetta i criteri, correggilo e riporta l'esito.
