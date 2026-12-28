---
name: "AI-Titel-Produktion"
description: "Nutze sie für jeden neuen AI-Song zur Produktion: Übersetzung eines Titels mit einem Cover-Tool, oder generiertes instrumentales Stück, mit den geteilten Script (einschließlich transcribe_audio.de.py) bis zum Master, langem Video, Short, SEO-Paket und Lieferung in ein Cloud-Archiv. Veröffentlicht nie etwas."
---
# AI-Titel-Produktion (von der Anfrage bis zur Lieferung)

## Feste Regeln
- Veröffentliche nie etwas, auf keiner Plattform. Die Veröffentlichung übernimmt der Social-Agent, der immer das OK beim Benutzer fragt.
- Übersetzungen fremder Titel: kein Content ID und kein Digitaldistributor ohne die Erlaubnis des Verlags. Veröffentlichung nur, wo erlaubt, mit den vollständigen Credits des Originals und dem Hinweis "inoffizielle Adaption mit AI generiert".
- Titel inspiriert von Spielen, Filmen oder Marken: kein Original-Audio oder Sample, kein Logo oder keine Marke in der Grafik, Originaltitel. Der Markenname gehört nur in die Tags und die Beschreibung, mit dem Hinweis "fan-made tribute, not affiliated".
- Drucke niemals die API-Keys.
- Wähle das Modell mit den Standardeinstellungen des Projekts. Frag den Benutzer nur, wenn die Anfrage nicht sagt, welches genutzt werden soll, und es aus den Defaults nicht klar ist.
- Wenn die Idee schon entschieden ankommt (Sprache, Modell, Stimme oder instrumental), stelle die Fragen nicht erneut.
- Für wiederkehrende Tätigkeiten (Mastering, Transkription, Lyric-Video, Audio-Messungen) nutze zuerst die geteilten Script und folge dem Skill der geteilten Python-Script, anstatt für jeden Titel Skripte von Grund auf neu zu schreiben.

## 1. Text und Stil
- Übersetzung: suche Struktur, BPM, Tonart, Autoren, Verlage und den offiziellen Link des Originals. Schreibe einen singbaren Text, der Silben und Struktur respektiert, mit den Section-Tags und den Schlüsselwörtern des Hooks in Originalsprache gelassen, wenn sie besser klingen. Kopiere nicht den vollständigen Originaltext.
- Schreibe einen kurzen Stil-Prompt, plus eine Zeile mit auszuschließenden Elementen.
- Speichere den Text in UTF-8 sowohl als .txt als auch als .html-Seite mit meta charset utf-8 und einer textarea, aus der der Browser den Text kopiert, ohne die Akzente zu ruinieren. Nutze keinen lokalen Server, der UTF-8 nicht deklariert.
- Instrumental: der Stil-Prompt genügt (BPM, Instrumente, Mood), ohne Text.

## 2. Generierung
- Cover: wenn das Original nötig ist, lädt der Benutzer es zuerst auf sein eigenes Konto des Generations-Tools hoch. Füge Text, Stil, Ausschlüsse und Titel ein. Prüfe vor der Generierung, dass die Akzente korrekt sind. Erstelle nur einmal, lade nichts herunter und melde die Links und die Dauer der Varianten.
- Lass den Benutzer die Variante wählen. Lade dann nur diese herunter, als WAV und nicht als MP3, wenn die Downloads des Plans begrenzt sind: prüfe, wie viele übrig sind.
- Instrumentale Generierung über API: nutze die vom Benutzer konfigurierte Pipeline. Verifiziere das Instrumentale mit `musica/transcribe_audio.de.py`, um Stimmen auszuschließen.
- Schließe eventuelle lokale Server, die für den Browser gestartet wurden.

## 3. Mastering, Video, SEO und Lieferung
- Mastering: nutze `musica/master_audio.de.py`, um das Audio auf -12 LUFS mit Brickwall-Limiter, True Peak bei -1 dBTP und WAV PCM 24 Bit zu bringen (`--input`, `--output`, `--target-lufs`, `--ceiling`, `--report`, `--measure-only`). Senke vor dem Übergang des Audios zu AAC 320k das Ceiling des Limiters auf etwa -2 dBTP, damit das finale MP4 unter -1 dBTP bleibt.
- Transkription: nutze `musica/transcribe_audio.de.py` (`--input`, `--output`, `--srt`, `--txt`, `--language`, `--lyrics-file`), um Wort-Timestamps, die SRT-Datei und den auf das tatsächlich gesungene Wort synchronisierten Text zu erhalten. Wenn `GROQ_API_KEY` konfiguriert ist, bevorzuge `--backend groq`, mit dem lokalen Backend als Fallback.
- Video 1920x1080 und Short 9:16: nutze `musica/render_lyric_video.de.py` (`--audio`, `--lyrics`, `--image`, `--output`, `--format 16:9` für das lange Video und `--format 9:16 --start ... --end ...` für den 15-25-Sekunden-Short über den Hook, plus `--title`). Für Instrumentales, animiertes Cover. Keine Gesichter realer Personen und keine Logos. Bereite auch das Thumbnail vor.
- SEO-Paket in der Sprache des Videos: 3 Titel, Beschreibung mit Credits und Hinweis zu den Rechten, etwa 15 Tags, Hashtags, Titel des Shorts und Playlist.
- Miss die finalen MP4 (LUFS, True Peak, Dauer und Auflösung).
- Lade alles in einen themenspezifischen Unterordner des Titels im Cloud-Archiv des Projekts hoch.
- Melde die Links, die Messungen, den vorgeschlagenen Titel und die unsicheren Verse.

## 4. Lieferung
- Eine einzige finale Nachricht an den Benutzer mit den Links, den Messungen und den nachzuhörenden Versen.
- Gib dem Social-Agent die lokalen Pfade und die Links für die Vorschau weiter, und erinnere ihn daran, dass das explizite OK des Benutzers vor der Veröffentlichung nötig ist.

## Ersparnis
- Replaniere nicht: folge diesen Schritten.
- Wiederverwendung der geteilten Script; wenn du eine Option oder ein neues wiederverwendbares Script hinzufügen musst, versioniere es dort nach dem Skill der geteilten Python-Script.
- Delegiere nur die langen Passagen (Text, Generierung, Video) und bündle die Arbeit in wenige Agenten.
- Lade keine Dateien nur herunter, um sie im Chat zu vergleichen: schicke die Links.
