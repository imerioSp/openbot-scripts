#!/usr/bin/env python3
"""Generische Audio-Mastering: bringt einen Track an das Loudness-Ziel (Standard -12 LUFS)
mit True Peak unter der Grenze (Standard -1 dBTP) und exportiert WAV PCM 24 Bit.

Verarbeitungskette:
1. (optional, --enhance) EQ + leichte Kompression mit pedalboard;
2. Gain Richtung LUFS-Ziel + Brickwall-Limiter mit True Peak;
3. finale Korrektur, wenn der gemessene True Peak die Grenze noch überschreitet;
4. Schreiben von WAV PCM 24 Bit und JSON-Bericht mit Vorher-/Nachher-Messungen.

Abhängigkeiten: numpy, soundfile, pyloudnorm und scipy nur für die Messung (--measure-only);
pedalboard wird auch für das Mastering benötigt (Gain und Limiter), nicht nur für --enhance.
ffmpeg ist optional, nur für Formate, die libsndfile nicht liest.
Keine fest kodierten Pfade: Ein- und Ausgabe werden über die Kommandozeile übergeben.

Beispiele:
  python3 musica/master_audio.py --input track.wav --output track_master.wav
  python3 musica/master_audio.py -i track.mp3 -o master.wav --target-lufs -14 --enhance
  python3 musica/master_audio.py -i track.wav --measure-only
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
    """Erwarteter Fehler (fehlende Datei, fehlende Abhängigkeit, ungültiges Audio)."""


def _require(module: str):
    try:
        return __import__(module)
    except ImportError as exc:  # pragma: no cover - hängt von der Umgebung ab
        raise MasteringError(
            f"Modul '{module}' nicht installiert: pip install numpy soundfile pyloudnorm"
            + (" pedalboard" if module == "pedalboard" else "")
        ) from exc


def db(x: float) -> float:
    return 20 * math.log10(max(float(x), 1e-12))


def true_peak_db(audio, oversample: int = 4) -> float:
    """Genäherter True Peak mit polyphasem Übersampling (dBTP)."""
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


DEFAULT_TIMEOUT = 3600.0  # Sekunden für die Decodierung mit ffmpeg


def read_audio(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    sf = _require("soundfile")
    if not os.path.isfile(path):
        raise MasteringError(f"Eingabedatei nicht gefunden: {path}")
    try:
        audio, sr = sf.read(path, always_2d=True, dtype="float64")
    except (RuntimeError, OSError, ValueError):
        # Formate, die libsndfile nicht liest (z. B. alte mp3): versuche ffmpeg
        audio, sr = _read_with_ffmpeg(path, timeout)
    if len(audio) == 0:
        raise MasteringError(f"leeres Audio: {path}")
    return audio, int(sr)


def _read_with_ffmpeg(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    import shutil
    import subprocess
    import tempfile

    if not shutil.which("ffmpeg"):
        raise MasteringError(f"Format nicht lesbar und ffmpeg nicht verfügbar: {path}")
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
                f"ffmpeg hat das Timeout von {limit:g}s während der Decodierung von {path} überschritten "
                "(erhöhen Sie es mit --timeout)"
            ) from exc
        if r.returncode != 0:
            raise MasteringError(f"{path} kann nicht decodiert werden: {r.stderr.strip()[-300:]}")
        return sf.read(wav, always_2d=True, dtype="float64")


def enhance(audio, sr: int):
    """EQ + leichte Kompression vor dem Mastering."""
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
        raise MasteringError("Loudness nicht messbar (Audio zu kurz oder still)")
    gain = target_lufs - lufs
    board = Pedalboard([Gain(gain_db=float(gain)), BrickwallLimiter(ceiling_db=float(ceiling), true_peak=True)])
    y = board(audio.T.astype("float32"), sr).T.astype("float64")
    tp = true_peak_db(y)
    trim = 0.0
    if tp > ceiling:
        trim = ceiling - tp
        y = y * (10 ** (trim / 20))
    # Sicherheit: keine Samples über 0 dBFS
    peak = float(np.max(np.abs(y)))
    if peak > 0.999:
        y = y * (0.999 / peak)
    return y, {"gain_db": round(gain, 2), "tp_trim_db": round(trim, 2)}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Mastered eine Audiodatei an das Loudness-Ziel (Standard -12 LUFS, -1 dBTP) als WAV PCM 24 Bit.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("-i", "--input", required=True, help="Eingabe-Audiodatei (wav, flac, mp3...)")
    p.add_argument("-o", "--output", help="Ausgabe-WAV-Datei (erforderlich, außer bei --measure-only)")
    p.add_argument("--target-lufs", type=float, default=DEFAULT_TARGET_LUFS, help="Ziel-Loudness in LUFS (integriert)")
    p.add_argument(
        "--ceiling",
        type=float,
        default=DEFAULT_CEILING_DBTP,
        help="True-Peak-Grenze in dBTP (z. B. -2 für Video-Preaster)",
    )
    p.add_argument(
        "--sample-rate", type=int, default=None, help="Resampling der Ausgabe (z. B. 48000); Standard: Eingabe-Rate"
    )
    p.add_argument("--enhance", action="store_true", help="wendet EQ + leichte Kompression vor dem Mastering an")
    p.add_argument("--report", help="speichert die Vorher-/Nachher-Messungen in dieser JSON-Datei")
    p.add_argument("--measure-only", action="store_true", help="misst nur die Eingabe, ohne Audio zu schreiben")
    p.add_argument("--overwrite", action="store_true", help="überschreibt die Ausgabe, falls sie bereits existiert")
    p.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="Timeout in Sekunden für die Decodierung mit ffmpeg (0 = kein Limit)",
    )
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if not os.path.isfile(args.input):
            raise MasteringError(f"Eingabedatei nicht gefunden: {args.input}")
        if args.timeout < 0:
            raise MasteringError("--timeout muss >= 0 sein")
        audio, sr = read_audio(args.input, args.timeout)
        report = {"input": os.path.abspath(args.input), "before": measure(audio, sr)}
        if args.measure_only:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return 0
        if not args.output:
            raise MasteringError("--output ist erforderlich (oder verwenden Sie --measure-only)")
        if os.path.exists(args.output) and not args.overwrite:
            raise MasteringError(f"Ausgabe existiert bereits: {args.output} (verwenden Sie --overwrite)")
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
            f"OK {args.output}: {a['integrated_lufs']} LUFS | True Peak {a['true_peak_dbtp']} dBTP | "
            f"{a['sample_rate']} Hz | PCM 24 Bit"
        )
        return 0
    except MasteringError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2
    except ImportError as exc:
        print(
            f"Fehler: fehlende Abhängigkeit ({exc.name}); pip install numpy soundfile pyloudnorm pedalboard scipy",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
