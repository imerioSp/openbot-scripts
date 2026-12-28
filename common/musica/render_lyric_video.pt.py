#!/usr/bin/env python3
"""Lyric video genérico: áudio + letra temporizada + imagem de fundo -> MP4.

Script paramétrico baseado em ffmpeg + libass:
- formato 16:9 (YouTube) ou 9:16 (Short/Reels/TikTok), ou --width/--height livres;
- fundo: imagem (capa) com zoom lento, ou cor sólida;
- texto de SRT, ou do JSON de musica/transcribe_audio.py, ou de um arquivo
  de texto simples distribuído uniformemente sobre a duração;
- título/legenda opcionais, corte opcional (--start/--end) para Shorts.

Dependências: ffmpeg/ffprobe com libass. Nenhum caminho ou texto de faixas fixos.

Exemplos:
  python3 musica/render_lyric_video.py --audio master.wav --lyrics transcricao.json --image capa.png --output video.mp4
  python3 musica/render_lyric_video.py --audio master.wav --lyrics faixa.srt --format 9:16 --start 30 --end 50 --output short.mp4
  python3 musica/render_lyric_video.py --audio master.wav --lyrics texto.txt --background-color 101018 --title "Título" --output v.mp4
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

FORMATS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080)}


class RenderError(Exception):
    pass


DEFAULT_TIMEOUT = 3600.0  # segundos para cada chamada ao ffmpeg/ffprobe


def run(cmd: list[str], timeout: float | None = DEFAULT_TIMEOUT) -> subprocess.CompletedProcess:
    """Executa um comando externo com timeout (None ou <= 0 = sem limite)."""
    limit = timeout if timeout and timeout > 0 else None
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=limit, check=False)
    except subprocess.TimeoutExpired as exc:
        raise RenderError(f"{cmd[0]} excedeu o timeout de {limit:g}s (use --timeout para aumentá-lo)") from exc
    except OSError as exc:
        raise RenderError(f"não foi possível executar {cmd[0]}: {exc}") from exc


def audio_duration(path: str, timeout: float | None = DEFAULT_TIMEOUT) -> float:
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], timeout)
    if r.returncode != 0:
        raise RenderError(f"ffprobe não consegue ler {path}: {r.stderr.strip()[-300:]}")
    return float(r.stdout.strip())


def parse_ts(ts: str) -> float:
    pieces = ts.strip().replace(",", ".").split(":")
    nums = [float(x) for x in pieces]
    while len(nums) < 3:
        nums.insert(0, 0.0)
    h, m, s = nums[-3:]
    return h * 3600 + m * 60 + s


def load_srt(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig") as f:
        content = f.read().replace("\r\n", "\n")
    cues = []
    for block in re.split(r"\n\s*\n", content.strip()):
        lines = [ln for ln in block.split("\n")]
        idx = next((i for i, ln in enumerate(lines) if "-->" in ln), None)
        if idx is None:
            continue
        a, b = lines[idx].split("-->")
        text = "\n".join(ln.strip() for ln in lines[idx + 1 :] if ln.strip())
        if text:
            cues.append({"start": parse_ts(a), "end": parse_ts(b.split()[0]), "text": text})
    return cues


def load_json(path: str, granularity: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    segments = data["segments"] if isinstance(data, dict) else data
    cues = []
    if granularity == "line":
        for s in segments:
            text = (s.get("text") or "").strip()
            if text:
                cues.append({"start": float(s["start"]), "end": float(s["end"]), "text": text})
        return cues
    # word / words-per-line: agrupa as palavras
    words = [w for s in segments for w in s.get("words", [])]
    if not words:
        return load_json(path, "line")
    per = 1 if granularity == "word" else int(granularity)
    for i in range(0, len(words), per):
        chunk = words[i : i + per]
        text = " ".join(w["w"].strip() for w in chunk).strip()
        if text:
            cues.append({"start": float(chunk[0]["s"]), "end": float(chunk[-1]["e"]), "text": text})
    return cues


def load_plain(path: str, start: float, end: float) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    if not lines:
        return []
    step = (end - start) / len(lines)
    return [{"start": start + i * step, "end": start + (i + 1) * step, "text": ln} for i, ln in enumerate(lines)]


def granularity_type(value: str) -> str:
    """Valida --granularity: 'line', 'word' ou um inteiro >= 1 (palavras por linha)."""
    v = value.strip().lower()
    if v in ("line", "word"):
        return v
    if v.isdigit() and int(v) >= 1:
        return str(int(v))
    raise argparse.ArgumentTypeError(f"valor inválido '{value}': use 'line', 'word' ou um inteiro >= 1")


def load_lyrics(path: str, granularity: str, start: float, end: float) -> list[dict]:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".srt":
        return load_srt(path)
    if ext == ".json":
        return load_json(path, granularity)
    return load_plain(path, start, end)


def ass_ts(t: float) -> str:
    t = max(0.0, t)
    cs = round(t * 100)
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def ass_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")


def hex_to_ass(color: str) -> str:
    """RRGGBB -> &H00BBGGRR."""
    c = color.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", c):
        raise RenderError(f"cor inválida (esperado RRGGBB): {color}")
    r, g, b = c[0:2], c[2:4], c[4:6]
    return f"&H00{b}{g}{r}".upper()


def write_ass(cues, path, w, h, t0, t1, args) -> None:
    fs = args.font_size or int(h * (0.06 if h > w else 0.045))
    margin_v = int(h * args.margin_bottom)
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,{args.font},{fs},{hex_to_ass(args.color)},&H00FFFFFF,{hex_to_ass(args.outline_color)},&H80000000,-1,0,0,0,100,100,0,0,1,{max(2, fs // 14)},2,2,{int(w * 0.06)},{int(w * 0.06)},{margin_v},1
Style: Title,{args.font},{int(fs * 1.25)},{hex_to_ass(args.color)},&H00FFFFFF,{hex_to_ass(args.outline_color)},&H64000000,-1,0,0,0,100,100,1,0,1,{max(2, fs // 14)},0,8,40,40,{int(h * 0.06)},1
Style: Sub,{args.font},{int(fs * 0.6)},{hex_to_ass(args.color)},&H00FFFFFF,{hex_to_ass(args.outline_color)},&H64000000,0,0,0,0,100,100,0,0,1,3,0,8,40,40,{int(h * 0.06) + int(fs * 1.6)},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    dur = t1 - t0
    ev = []
    title_end = dur if args.title_duration <= 0 else min(dur, args.title_duration)
    if args.title:
        ev.append(f"Dialogue: 0,{ass_ts(0)},{ass_ts(title_end)},Title,,0,0,0,,{ass_escape(args.title)}")
    if args.subtitle:
        ev.append(f"Dialogue: 0,{ass_ts(0)},{ass_ts(title_end)},Sub,,0,0,0,,{ass_escape(args.subtitle)}")
    for c in cues:
        if c["end"] <= t0 or c["start"] >= t1:
            continue
        a = max(0.0, c["start"] - t0)
        b = min(dur, c["end"] - t0)
        if b - a < 0.1:
            continue
        ev.append(f"Dialogue: 1,{ass_ts(a)},{ass_ts(b)},Lyric,,0,0,0,,{ass_escape(c['text'])}")
    with open(path, "w", encoding="utf-8") as f:
        f.write(header + "\n".join(ev) + "\n")


def ff_filter_path(path: str) -> str:
    """Protege um caminho usado como valor de uma opção em um filtro do ffmpeg.

    O valor passa por dois níveis de escaping: o da opção do filtro e o do
    grafo de filtros (onde a vírgula separa os filtros), portanto os caracteres
    especiais precisam ser protegidos duas vezes.
    """
    out = path.replace("\\", "/")
    for ch in ("\\", "'", ":"):
        out = out.replace(ch, "\\" + ch)
    for ch in ("\\", "'", ",", ";", "[", "]"):
        out = out.replace(ch, "\\" + ch)
    return out


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Cria um lyric video MP4 a partir de áudio, letra temporizada (SRT/JSON/TXT) e imagem de fundo.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--audio", required=True, help="arquivo de áudio (wav, mp3, ...)")
    p.add_argument(
        "--lyrics", required=True, help="letra temporizada: .srt, .json (saída do transcribe_audio.py) ou .txt"
    )
    p.add_argument("--output", required=True, help="arquivo MP4 de saída")
    p.add_argument("--image", help="imagem de fundo (ex. capa); se ausente usa uma cor sólida")
    p.add_argument("--background-color", default="101018", help="cor de fundo RRGGBB se não houver --image")
    p.add_argument("--format", choices=sorted(FORMATS), default="16:9", help="formato de vídeo")
    p.add_argument("--width", type=int, help="largura personalizada (com --height)")
    p.add_argument("--height", type=int, help="altura personalizada (com --width)")
    p.add_argument("--start", type=float, default=0.0, help="início do corte em segundos (para Shorts)")
    p.add_argument("--end", type=float, help="fim do corte em segundos; padrão: fim do áudio")
    p.add_argument(
        "--granularity",
        default="line",
        type=granularity_type,
        help="para JSON: 'line' (segmentos), 'word' (uma palavra por vez) ou número de palavras por linha",
    )
    p.add_argument("--title", help="título exibido no topo")
    p.add_argument("--subtitle", help="legenda abaixo do título")
    p.add_argument(
        "--title-duration", type=float, default=0.0, help="segundos de visibilidade do título (0 = vídeo inteiro)"
    )
    p.add_argument("--font", default="DejaVu Sans", help="nome da fonte (deve estar instalada ou em --fonts-dir)")
    p.add_argument("--fonts-dir", help="pasta com fontes adicionais")
    p.add_argument("--font-size", type=int, help="tamanho do texto dos versos em pixels; padrão proporcional")
    p.add_argument("--color", default="FFFFFF", help="cor do texto RRGGBB")
    p.add_argument("--outline-color", default="000000", help="cor do contorno do texto RRGGBB")
    p.add_argument(
        "--margin-bottom", type=float, default=0.12, help="distância dos versos da borda inferior (fração da altura)"
    )
    p.add_argument("--no-zoom", action="store_true", help="fundo estático, sem zoom lento")
    p.add_argument("--fps", type=int, default=30, help="quadros por segundo")
    p.add_argument("--crf", type=int, default=19, help="qualidade H.264 (menor = melhor)")
    p.add_argument("--keep-ass", help="também salva o arquivo ASS gerado neste caminho")
    p.add_argument("--overwrite", action="store_true", help="sobrescreve a saída se ela já existir")
    p.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="timeout em segundos para cada chamada ao ffmpeg/ffprobe (0 = sem limite)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="mostra o comando ffmpeg sem executá-lo; o arquivo ASS temporário é apagado "
        "(use --keep-ass para conservá-lo em um caminho estável)",
    )
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    tmpdir = None
    try:
        for tool in ("ffmpeg", "ffprobe"):
            if not shutil.which(tool):
                raise RenderError(f"{tool} não encontrado no PATH")
        for label, path in (("áudio", args.audio), ("letra", args.lyrics), ("imagem", args.image)):
            if path and not os.path.isfile(path):
                raise RenderError(f"arquivo de {label} não encontrado: {path}")
        if os.path.exists(args.output) and not args.overwrite and not args.dry_run:
            raise RenderError(f"saída já existente: {args.output} (use --overwrite)")
        if bool(args.width) != bool(args.height):
            raise RenderError("--width e --height devem ser informados juntos")
        w, h = (args.width, args.height) if args.width else FORMATS[args.format]

        if args.timeout < 0:
            raise RenderError("--timeout deve ser >= 0")
        total = audio_duration(args.audio, args.timeout)
        t0 = max(0.0, args.start)
        t1 = min(total, args.end) if args.end is not None else total
        if t1 <= t0:
            raise RenderError(f"intervalo inválido: start={t0} end={t1} (duração do áudio {total:.2f}s)")
        dur = t1 - t0

        cues = load_lyrics(args.lyrics, args.granularity, t0, t1)
        if not cues:
            raise RenderError(f"nenhum verso encontrado em {args.lyrics}")

        tmpdir = tempfile.mkdtemp(prefix="lyric_")
        ass = os.path.join(tmpdir, "lyrics.ass")
        write_ass(cues, ass, w, h, t0, t1, args)
        if args.keep_ass:
            os.makedirs(os.path.dirname(os.path.abspath(args.keep_ass)), exist_ok=True)
            shutil.copyfile(ass, args.keep_ass)

        frames = max(1, math.ceil(dur * args.fps))
        if args.image:
            side = max(w, h)
            vf = f"scale={side}:{side}:force_original_aspect_ratio=increase,crop={side}:{side}"
            if args.no_zoom:
                vf += f",scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={args.fps}"
            else:
                vf += (
                    f",zoompan=z='min(1.10,1+0.0004*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                    f"d={frames}:s={w}x{h}:fps={args.fps}"
                )
            vf += ",eq=brightness=-0.04"
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-i", args.image]
        else:
            hex_to_ass(args.background_color)
            vf = "null"
            cmd = [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-f",
                "lavfi",
                "-i",
                f"color=c=0x{args.background_color.lstrip('#')}:s={w}x{h}:r={args.fps}",
            ]
        sub = f"subtitles={ff_filter_path(ass)}"
        if args.fonts_dir:
            sub += f":fontsdir={ff_filter_path(os.path.abspath(args.fonts_dir))}"
        vf = f"{vf},{sub},format=yuv420p"
        cmd += [
            "-ss",
            f"{t0:.3f}",
            "-t",
            f"{dur:.3f}",
            "-i",
            args.audio,
            "-vf",
            vf,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            str(args.crf),
            "-c:a",
            "aac",
            "-b:a",
            "320k",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-movflags",
            "+faststart",
            "-shortest",
            "-t",
            f"{dur:.3f}",
            args.output,
        ]
        if args.dry_run:
            shown = list(cmd)
            if args.keep_ass:
                shown = [c.replace(ff_filter_path(ass), ff_filter_path(os.path.abspath(args.keep_ass))) for c in shown]
                print(f"[dry-run] arquivo ASS salvo em {args.keep_ass}", file=sys.stderr)
            else:
                # o arquivo ASS temporário é apagado na saída: o comando mostrado usa um marcador
                shown = [c.replace(ff_filter_path(ass), "<arquivo-ass-temporario>") for c in shown]
                print(
                    "[dry-run] o arquivo ASS é gerado em uma pasta temporária e apagado na saída; "
                    "use --keep-ass CAMINHO para salvá-lo",
                    file=sys.stderr,
                )
            print(" ".join(shown))
            return 0
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        r = run(cmd, args.timeout)
        if r.returncode != 0:
            raise RenderError(f"ffmpeg falhou: {r.stderr.strip()[-800:]}")
        print(f"OK {args.output}: {w}x{h}, {dur:.2f}s, {len(cues)} versos")
        return 0
    except RenderError as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        # arquivos de texto malformados ou não UTF-8 (JSON/SRT/TXT): erro limpo, sem traceback
        detail = f"{type(exc).__name__}: {exc}"
        print(f"erro: não foi possível ler ou processar os arquivos de entrada ({detail})", file=sys.stderr)
        return 2
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
