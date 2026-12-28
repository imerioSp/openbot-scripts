#!/usr/bin/env python3
"""Masterização de áudio genérica: leva uma faixa ao loudness alvo (padrão -12 LUFS)
com true peak abaixo do teto (padrão -1 dBTP) e exporta WAV PCM 24 bits.

Cadeia de processamento:
1. (opcional, --enhance) EQ + compressão leve com pedalboard;
2. ganho rumo ao alvo LUFS + limitador brickwall com true peak;
3. correção final se o true peak medido ainda exceder o teto;
4. escrita WAV PCM 24 bits e relatório JSON com as medições antes/depois.

Dependências: numpy, soundfile, pyloudnorm e scipy apenas para a medição (--measure-only);
pedalboard também é necessário para o mastering (ganho e limitador), não só para --enhance.
ffmpeg é opcional, apenas para formatos não lidos pelo libsndfile.
Nenhum caminho fixo: entrada e saída são passadas pela linha de comando.

Exemplos:
  python3 musica/master_audio.py --input faixa.wav --output faixa_master.wav
  python3 musica/master_audio.py -i faixa.mp3 -o master.wav --target-lufs -14 --enhance
  python3 musica/master_audio.py -i faixa.wav --measure-only
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys

DEFAULT_TARGET_LUFS = -12.0
DEFAULT_CEILING_DBTP = -1.0


class MasteringError(Exception):
    """Erro esperado (arquivo ausente, dependência ausente, áudio inválido)."""


def _require(module: str):
    try:
        return __import__(module)
    except ImportError as exc:  # pragma: no cover - depende do ambiente
        raise MasteringError(
            f"módulo '{module}' não instalado: pip install numpy soundfile pyloudnorm"
            + (" pedalboard" if module == "pedalboard" else "")
        ) from exc


def db(x: float) -> float:
    return 20 * math.log10(max(float(x), 1e-12))


def true_peak_db(audio, oversample: int = 4) -> float:
    """True peak aproximado com sobreamostragem polifásica (dBTP)."""
    np = _require("numpy")
    from scipy.signal import resample_poly

    x = audio if audio.ndim > 1 else audio[:, None]
    up = resample_poly(x, oversample, 1, axis=0)
    p = float(np.max(np.abs(up))) if up.size else 0.0
    return db(p) if p > 0 else -120.0


def integrated_lufs(audio, sr: int) -> float:
    _require("pyloudnorm")
    import pyloudnorm as pyln

    try:
        v = float(pyln.Meter(sr).integrated_loudness(audio))
    except (ValueError, FloatingPointError):
        v = float("nan")
    return v


def measure(audio, sr: int) -> dict:
    np = _require("numpy")
    lufs = integrated_lufs(audio, sr)
    return {
        "integrated_lufs": None if math.isnan(lufs) else round(lufs, 2),
        "sample_peak_dbfs": round(db(float(np.max(np.abs(audio)))), 2) if audio.size else None,
        "true_peak_dbtp": round(true_peak_db(audio), 2),
        "sample_rate": int(sr),
        "channels": int(audio.shape[1]) if audio.ndim > 1 else 1,
        "duration_s": round(len(audio) / sr, 3),
    }


DEFAULT_TIMEOUT = 3600.0  # segundos para a decodificação com ffmpeg


def read_audio(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    sf = _require("soundfile")
    if not os.path.isfile(path):
        raise MasteringError(f"arquivo de entrada não encontrado: {path}")
    try:
        audio, sr = sf.read(path, always_2d=True, dtype="float64")
    except (RuntimeError, OSError, ValueError):
        # formatos não lidos pelo libsndfile (ex. mp3 antigos): tente ffmpeg
        audio, sr = _read_with_ffmpeg(path, timeout)
    if len(audio) == 0:
        raise MasteringError(f"áudio vazio: {path}")
    return audio, int(sr)


def _read_with_ffmpeg(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    import shutil
    import subprocess
    import tempfile

    if not shutil.which("ffmpeg"):
        raise MasteringError(f"formato ilegível e ffmpeg indisponível: {path}")
    sf = _require("soundfile")
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "decoded.wav")
        limit = timeout if timeout and timeout > 0 else None
        try:
            r = subprocess.run(
                ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", path, "-c:a", "pcm_f32le", wav],
                capture_output=True,
                text=True,
                timeout=limit,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise MasteringError(
                f"ffmpeg excedeu o timeout de {limit:g}s durante a decodificação de {path} "
                "(use --timeout para aumentá-lo)"
            ) from exc
        if r.returncode != 0:
            raise MasteringError(f"não foi possível decodificar {path}: {r.stderr.strip()[-300:]}")
        return sf.read(wav, always_2d=True, dtype="float64")


def enhance(audio, sr: int):
    """EQ + compressão leve antes do mastering."""
    _require("pedalboard")
    from pedalboard import Compressor, HighpassFilter, HighShelfFilter, LowShelfFilter, PeakFilter, Pedalboard

    board = Pedalboard(
        [
            HighpassFilter(cutoff_frequency_hz=80.0),
            LowShelfFilter(cutoff_frequency_hz=350.0, gain_db=-2.0),
            PeakFilter(cutoff_frequency_hz=2500.0, gain_db=2.5, q=1.0),
            HighShelfFilter(cutoff_frequency_hz=6500.0, gain_db=1.5),
            Compressor(threshold_db=-14.0, ratio=2.5, attack_ms=10.0, release_ms=150.0),
        ]
    )
    return board(audio.T.astype("float32"), sr).T.astype("float64")


def master(audio, sr: int, target_lufs: float, ceiling: float):
    np = _require("numpy")
    _require("pedalboard")
    from pedalboard import BrickwallLimiter, Gain, Pedalboard

    lufs = integrated_lufs(audio, sr)
    if math.isnan(lufs) or math.isinf(lufs):
        raise MasteringError("loudness não mensurável (áudio curto demais ou silencioso)")
    gain = target_lufs - lufs
    board = Pedalboard([Gain(gain_db=float(gain)), BrickwallLimiter(ceiling_db=float(ceiling), true_peak=True)])
    y = board(audio.T.astype("float32"), sr).T.astype("float64")
    tp = true_peak_db(y)
    trim = 0.0
    if tp > ceiling:
        trim = ceiling - tp
        y = y * (10 ** (trim / 20))
    # segurança: nenhuma amostra acima de 0 dBFS
    peak = float(np.max(np.abs(y)))
    if peak > 0.999:
        y = y * (0.999 / peak)
    return y, {"gain_db": round(gain, 2), "tp_trim_db": round(trim, 2)}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Masteriza um arquivo de áudio para o loudness alvo (padrão -12 LUFS, -1 dBTP) em WAV PCM 24 bits.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("-i", "--input", required=True, help="arquivo de áudio de entrada (wav, flac, mp3...)")
    p.add_argument("-o", "--output", help="arquivo WAV de saída (obrigatório se não usar --measure-only)")
    p.add_argument("--target-lufs", type=float, default=DEFAULT_TARGET_LUFS, help="loudness integrado alvo em LUFS")
    p.add_argument(
        "--ceiling",
        type=float,
        default=DEFAULT_CEILING_DBTP,
        help="teto de true peak em dBTP (ex. -2 para premaster de vídeo)",
    )
    p.add_argument(
        "--sample-rate", type=int, default=None, help="reamostra a saída (ex. 48000); padrão: sample rate de entrada"
    )
    p.add_argument("--enhance", action="store_true", help="aplica EQ + compressão leve antes do mastering")
    p.add_argument("--report", help="salva as medições antes/depois neste arquivo JSON")
    p.add_argument("--measure-only", action="store_true", help="apenas mede a entrada, sem escrever áudio")
    p.add_argument("--overwrite", action="store_true", help="sobrescreve a saída se ela já existir")
    p.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="timeout em segundos para a decodificação com ffmpeg (0 = sem limite)",
    )
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if not os.path.isfile(args.input):
            raise MasteringError(f"arquivo de entrada não encontrado: {args.input}")
        if args.timeout < 0:
            raise MasteringError("--timeout deve ser >= 0")
        audio, sr = read_audio(args.input, args.timeout)
        report = {"input": os.path.abspath(args.input), "before": measure(audio, sr)}
        if args.measure_only:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return 0
        if not args.output:
            raise MasteringError("--output é obrigatório (ou use --measure-only)")
        if os.path.exists(args.output) and not args.overwrite:
            raise MasteringError(f"saída já existente: {args.output} (use --overwrite)")
        if args.enhance:
            audio = enhance(audio, sr)
            report["after_enhance"] = measure(audio, sr)
        if args.sample_rate and args.sample_rate != sr:
            try:
                import soxr

                audio = soxr.resample(audio, sr, args.sample_rate)
            except ImportError:
                from scipy.signal import resample_poly

                g = math.gcd(sr, args.sample_rate)
                audio = resample_poly(audio, args.sample_rate // g, sr // g, axis=0)
            sr = args.sample_rate
        y, info = master(audio, sr, args.target_lufs, args.ceiling)
        sf = _require("soundfile")
        out_dir = os.path.dirname(os.path.abspath(args.output))
        os.makedirs(out_dir, exist_ok=True)
        sf.write(args.output, y, sr, subtype="PCM_24")
        report.update(
            {
                "output": os.path.abspath(args.output),
                "target_lufs": args.target_lufs,
                "ceiling_dbtp": args.ceiling,
                "enhance": bool(args.enhance),
                **info,
                "after": measure(y, sr),
                "format": "WAV PCM_24",
            }
        )
        if args.report:
            os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
            with open(args.report, "w", encoding="utf-8") as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
        a = report["after"]
        print(
            f"OK {args.output}: {a['integrated_lufs']} LUFS | true peak {a['true_peak_dbtp']} dBTP | "
            f"{a['sample_rate']} Hz | PCM 24 bits"
        )
        return 0
    except MasteringError as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    except ImportError as exc:
        print(
            f"erro: dependência ausente ({exc.name}); pip install numpy soundfile pyloudnorm pedalboard scipy",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
