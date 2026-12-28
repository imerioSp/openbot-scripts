---
name: Audit metadati YouTube
description: Ottimizza titolo, descrizione, tag, lingua e commento fissato di un video YouTube usando metriche reali e diagnosi automatica. Usala quando un video è sotto performante o prima di ripubblicarne i metadati.
---

# Audit metadati YouTube

## Quando usarla
Quando devi revisionare i metadati di un video o Short YouTube (titolo, descrizione, tag, lingua, categoria, commento fissato) partendo da dati reali.

## Input necessari
- Canale (`spim ai project` / `ItPhonk`) e tipo (video/Short).
- Titolo, descrizione e tag attuali; categoria; lingua del titolo e dell'audio.
- Views, views/giorno, like, engagement.
- Diagnosi automatica (`sleeping_gem`, `lang_mismatch`, `cannibalization`, ...).
- Linee guida apprese del canale.

Se mancano metadati o metriche, chiedi solo ciò che serve in una scheda.

## Linee guida apprese del canale
Se sono disponibili le linee guida apprese del canale (JSON versionato), usale come override specifico citandone versione e data: possono precisare lunghezze, formule di titolo e hashtag, ma non contraddicono i divieti e non cambiano i fatti del video né i link esistenti.

## Procedura
1. **Titolo** (CTR + mobile SEO):
   - keyword principale nei primi 35-45 caratteri; lunghezza ideale 45-70;
   - rispecchia la query reale su YouTube/TikTok/Spotify, senza clickbait fuorviante;
   - per gli Short mantieni `#Shorts` in coda.
2. **Descrizione** (SEO semantica):
   - primi 150 caratteri: 1-2 frasi naturali con keyword primaria e secondaria;
   - subito dopo i link esistenti (Spotify, playlist, altre lingue, crediti): non rimuovere mai un URL già presente;
   - nelle lyrics togli ogni nota o indicazione tra parentesi tonde: solo i versi cantati;
   - chiudi con esattamente 3-5 hashtag mirati, i 3 più importanti per primi.
3. **Tag** (disambiguazione e long-tail): 10-15 tag puliti, totale < 480 caratteri; query esatte, varianti senza accenti o con errori comuni, titolo originale in lingua nativa per cover/traduzioni, sottogenere e contesto d'uso.
4. **Configurazioni**: `category_id = "10"` (Music); codici ISO coerenti per `default_language` e `default_audio_language`.
5. **Commento fissato**: una breve domanda nella lingua del video.
6. **Diagnosi**:
   - `sleeping_gem` → spingi il CTR di titolo e miniatura, senza cambiare il tema;
   - `lang_mismatch` → allinea le due lingue ai metadati reali;
   - `cannibalization` → differenzia angolo, sottogenere e hook dal video gemello.

## Divieti
- Non inventare views, date, prezzi o URL.
- Non rimuovere link o crediti esistenti.
- Non cambiare i fatti del video (canzone, lingua, artista).
- Nessun clickbait che il contenuto non mantiene.

## Output (JSON)
{
  "title": "5-100 char",
  "description": ">= 20 char, URL preservati e 3-5 hashtag finali",
  "tags": ["10-15 tag, totale < 480 char"],
  "category_id": "10",
  "default_language": "ISO 2-5 char",
  "default_audio_language": "ISO 2-5 char",
  "pinned_comment": "5-300 char, domanda breve",
  "rationale": "10-400 char, in italiano"
}

## Verifica
- [ ] Titolo entro 45-70 caratteri con keyword nei primi 35-45 (o motivo se più corto).
- [ ] Tutti gli URL e i crediti originali sono presenti.
- [ ] Nessuna parentesi residua nelle lyrics.
- [ ] 10-15 tag e meno di 480 caratteri totali.
- [ ] 3-5 hashtag, i 3 più importanti per primi.
- [ ] Lingue ISO coerenti con titolo e audio.
