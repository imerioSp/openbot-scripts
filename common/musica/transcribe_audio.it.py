#!/usr/bin/env python3
"""Trascrizione generica di un brano con timestamp per parola (faster-whisper locale o Groq).

Produce un JSON con segmenti e parole temporizzate, e su richiesta SRT e testo.

Il JSON e' compatibile con musica/render_lyric_video.py.

Backend:
  local (default)  faster-whisper in locale (pip install faster-whisper); ffmpeg per i formati compressi.
                   Il modello viene scaricato al primo uso (cache di Hugging Face).
  groq             API Groq (https://api.groq.com/openai/v1/audio/transcriptions), modello
                   predefinito whisper-large-v3-turbo, chiave letta solo da GROQ_API_KEY.
                   L'audio viene inviato a Groq: usalo solo per contenuti non riservati.
                   Solo libreria standard (multipart/form-data costruito a mano).

Esempi:
  python3 musica/transcribe_audio.py --input brano.wav --output trascrizione.json --srt brano.srt
  python3 musica/transcribe_audio.py -i brano.mp3 -o t.json --model medium --language it
  python3 musica/transcribe_audio.py -i brano.wav -o t.json --lyrics-file testo.txt
  python3 musica/transcribe_audio.py -i brano.mp3 -o t.json --backend groq --language it
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
import uuid

GROQ_ENDPOINT = "https://api.groq.com/openai/v1/audio/transcriptions"
GROQ_ENV_KEY = "GROQ_API_KEY"


class TranscriptionError(Exception):
    pass


def fmt_srt_ts(t: float) -> str:
    t = max(0.0, float(t))
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def segments_to_srt(segments) -> str:
    out = []
    n = 0
    for seg in segments:
        text = seg["text"].strip()
        if not text:
            continue
        n += 1
        out.append(f"{n}\n{fmt_srt_ts(seg['start'])} --> {fmt_srt_ts(seg['end'])}\n{text}\n")
    return "\n".join(out)


def transcribe(
    path: str,
    model_name: str,
    language: str | None,
    prompt: str | None,
    device: str,
    compute_type: str,
    vad: bool,
    word_timestamps: bool,
):
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise TranscriptionError("faster-whisper non installato: pip install faster-whisper") from exc
    model = WhisperModel(model_name, device=device, compute_type=compute_type)
    segs, info = model.transcribe(
        path,
        language=language,
        word_timestamps=word_timestamps,
        vad_filter=vad,
        condition_on_previous_text=False,
        initial_prompt=prompt,
    )
    out = []
    for s in segs:
        item = {"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip()}
        if word_timestamps and s.words:
            item["words"] = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for w in s.words]
        out.append(item)
    meta = {
        "language": info.language,
        "language_probability": round(float(info.language_probability), 3),
        "duration_s": round(float(info.duration), 3),
        "model": model_name,
    }
    return out, meta


def _redact(text: str, secret: str | None) -> str:
    return text.replace(secret, "[REDACTED]") if secret else text


def encode_multipart(fields: list[tuple[str, str]], file_field: str, filename: str, content: bytes, ctype: str):
    """Costruisce un corpo multipart/form-data con la sola libreria standard."""
    boundary = "----openbot" + uuid.uuid4().hex
    parts: list[bytes] = []
    for name, value in fields:
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode())
    safe_name = os.path.basename(filename).replace('"', "_")
    parts.append(
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{safe_name}"\r\n'
            f"Content-Type: {ctype}\r\n\r\n"
        ).encode()
    )
    parts.append(content)
    parts.append(f"\r\n--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def groq_response_to_segments(data: dict, word_timestamps: bool):
    """Converte la risposta verbose_json di Groq nel formato del backend locale."""
    raw_segments = data.get("segments") or []
    words: list[dict] = [
        {
            "w": str(w.get("word", "")).strip(),
            "s": round(float(w.get("start", 0.0)), 3),
            "e": round(float(w.get("end", 0.0)), 3),
        }
        for w in (data.get("words") or [])
    ]
    out = []
    if not raw_segments and (data.get("text") or "").strip():
        raw_segments = [{"start": 0.0, "end": float(data.get("duration") or 0.0), "text": data["text"]}]
    for i, s in enumerate(raw_segments):
        start = round(float(s.get("start", 0.0)), 3)
        end = round(float(s.get("end", start)), 3)
        item = {"start": start, "end": end, "text": str(s.get("text", "")).strip()}
        if word_timestamps:
            seg_words = []
            if s.get("words"):
                seg_words = [
                    {
                        "w": str(w.get("word", "")).strip(),
                        "s": round(float(w.get("start", 0.0)), 3),
                        "e": round(float(w.get("end", 0.0)), 3),
                    }
                    for w in s["words"]
                ]
            else:
                last = i == len(raw_segments) - 1
                for w in words:
                    mid = (float(w["s"]) + float(w["e"])) / 2
                    if start <= mid < end or (last and mid >= end) or (i == 0 and mid < start):
                        seg_words.append(w)
            if seg_words:
                item["words"] = seg_words
        out.append(item)
    duration = data.get("duration")
    if duration is None and raw_segments:
        duration = raw_segments[-1].get("end", 0.0)
    meta = {
        "language": data.get("language"),
        "language_probability": None,
        "duration_s": round(float(duration or 0.0), 3),
        "model": data.get("model"),
        "backend": "groq",
    }
    return out, meta


def transcribe_groq(
    path: str,
    model_name: str,
    language: str | None,
    prompt: str | None,
    word_timestamps: bool,
    timeout: float = 300,
    endpoint: str = GROQ_ENDPOINT,
):
    api_key = os.environ.get(GROQ_ENV_KEY, "").strip()
    if not api_key:
        raise TranscriptionError(f"variabile d'ambiente {GROQ_ENV_KEY} non impostata")
    fields = [("model", model_name), ("response_format", "verbose_json")]
    if word_timestamps:
        fields.append(("timestamp_granularities[]", "word"))
        fields.append(("timestamp_granularities[]", "segment"))
    else:
        fields.append(("timestamp_granularities[]", "segment"))
    if language:
        fields.append(("language", language))
    if prompt:
        fields.append(("prompt", prompt))
    ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        content = f.read()
    body, content_type = encode_multipart(fields, "file", path, content, ctype)
    req = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": content_type,
            "User-Agent": "openbot-scripts/transcribe_audio",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            parsed = json.loads(exc.read().decode("utf-8", "replace")[:2000])
            err = parsed.get("error", parsed) if isinstance(parsed, dict) else parsed
            detail = err.get("message", "") if isinstance(err, dict) else str(err)
        except Exception:  # noqa: BLE001 - corpo errore non JSON
            detail = ""
        hint = " (limite di richieste/quota raggiunto)" if exc.code == 429 else ""
        raise TranscriptionError(_redact(f"Groq HTTP {exc.code}{hint}: {detail}".strip(), api_key)) from None
    except urllib.error.URLError as exc:
        raise TranscriptionError(_redact(f"errore di rete verso Groq: {exc.reason}", api_key)) from None
    except TimeoutError:
        raise TranscriptionError(f"timeout Groq dopo {timeout} s") from None
    try:
        data = json.loads(raw)
    except ValueError:
        raise TranscriptionError("risposta non JSON da Groq") from None
    segments, meta = groq_response_to_segments(data, word_timestamps)
    meta["model"] = model_name
    return segments, meta


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Trascrive un audio con timestamp per parola e produce JSON (e opzionalmente SRT/TXT).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("-i", "--input", required=True, help="file audio o video da trascrivere")
    p.add_argument("-o", "--output", required=True, help="file JSON di output")
    p.add_argument("--srt", help="scrive anche i sottotitoli SRT in questo file")
    p.add_argument("--txt", help="scrive anche il testo semplice in questo file")
    p.add_argument("--model", default="small", help="modello whisper (tiny, base, small, medium, large-v3, ...)")
    p.add_argument("--language", default=None, help="codice lingua (es. it, en, es); default: rilevamento automatico")
    p.add_argument("--lyrics-file", help="testo noto del brano, usato come suggerimento (initial prompt)")
    p.add_argument("--initial-prompt", help="suggerimento testuale diretto (alternativo a --lyrics-file)")
    p.add_argument("--device", default="cpu", choices=["cpu", "cuda", "auto"], help="dispositivo di calcolo")
    p.add_argument("--compute-type", default="int8", help="tipo di calcolo faster-whisper (int8, float16, float32)")
    p.add_argument("--vad", action="store_true", help="attiva il filtro VAD (rimozione silenzi)")
    p.add_argument("--no-word-timestamps", action="store_true", help="non calcolare i timestamp per parola")
    p.add_argument(
        "--overwrite",
        action="store_true",
        help="sovrascrive i file di output (--output, --srt, --txt) se esistono gia'",
    )
    p.add_argument(
        "--backend",
        default="local",
        choices=["local", "groq"],
        help="motore di trascrizione: local (faster-whisper) oppure groq (API Groq, chiave GROQ_API_KEY)",
    )
    p.add_argument("--groq-model", default="whisper-large-v3-turbo", help="modello Whisper su Groq")
    p.add_argument("--timeout", type=float, default=300, help="timeout HTTP in secondi per il backend groq")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if not os.path.isfile(args.input):
            raise TranscriptionError(f"file di input non trovato: {args.input}")
        if not args.overwrite:
            existing = [p for p in (args.output, args.srt, args.txt) if p and os.path.exists(p)]
            if existing:
                raise TranscriptionError("output gia' esistente: " + ", ".join(existing) + " (usa --overwrite)")
        prompt = args.initial_prompt
        if args.lyrics_file:
            if not os.path.isfile(args.lyrics_file):
                raise TranscriptionError(f"file del testo non trovato: {args.lyrics_file}")
            with open(args.lyrics_file, encoding="utf-8") as f:
                prompt = f.read().strip()[:800] or None
        if args.backend == "groq":
            segments, meta = transcribe_groq(
                args.input,
                args.groq_model,
                args.language,
                prompt,
                not args.no_word_timestamps,
                args.timeout,
            )
        else:
            segments, meta = transcribe(
                args.input,
                args.model,
                args.language,
                prompt,
                args.device,
                args.compute_type,
                args.vad,
                not args.no_word_timestamps,
            )
        data = {"source": os.path.basename(args.input), **meta, "segments": segments}
        for path in (args.output, args.srt, args.txt):
            if path:
                os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=1, ensure_ascii=False)
        if args.srt:
            with open(args.srt, "w", encoding="utf-8") as f:
                f.write(segments_to_srt(segments))
        if args.txt:
            with open(args.txt, "w", encoding="utf-8") as f:
                f.write("\n".join(s["text"] for s in segments) + "\n")
        print(f"OK {args.output}: {len(segments)} segmenti, lingua {meta['language']}")
        return 0
    except TranscriptionError as exc:
        print(f"errore: {exc}", file=sys.stderr)
        return 2
    except UnicodeDecodeError as exc:
        print(f"errore: file di testo non codificato in UTF-8 ({exc.reason})", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"errore: impossibile leggere o scrivere un file ({exc.strerror or exc})", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
