#!/usr/bin/env python3
"""Mastering audio générique : porte un morceau au loudness cible (par défaut -12 LUFS)
avec true peak sous le plafond (par défaut -1 dBTP) et exporte WAV PCM 24 bits.

Chaîne de traitement :
1. (optionnel, --enhance) EQ + compression légère avec pedalboard ;
2. gain vers la cible LUFS + limiteur brickwall avec true peak ;
3. correction finale si le true peak mesuré dépasse encore le plafond ;
4. écriture WAV PCM 24 bits et rapport JSON avec les mesures avant/après.

Dépendances : numpy, soundfile, pyloudnorm et scipy pour la seule mesure (--measure-only) ;
pedalboard est aussi nécessaire pour le mastering (gain et limiteur), pas seulement pour --enhance.
ffmpeg est optionnel, uniquement pour les formats non lus par libsndfile.
Aucun chemin fixe : l'entrée et la sortie sont passées en ligne de commande.

Exemples :
  python3 musica/master_audio.py --input morceau.wav --output morceau_master.wav
  python3 musica/master_audio.py -i morceau.mp3 -o master.wav --target-lufs -14 --enhance
  python3 musica/master_audio.py -i morceau.wav --measure-only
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
    """Erreur attendue (fichier manquant, dépendance absente, audio invalide)."""


def _require(module: str):
    try:
        return __import__(module)
    except ImportError as exc:  # pragma: no cover - dépend de l'environnement
        raise MasteringError(
            f"module '{module}' non installé : pip install numpy soundfile pyloudnorm"
            + (" pedalboard" if module == "pedalboard" else "")
        ) from exc


def db(x: float) -> float:
    return 20 * math.log10(max(float(x), 1e-12))


def true_peak_db(audio, oversample: int = 4) -> float:
    """True peak approché par suréchantillonnage polyphasé (dBTP)."""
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


DEFAULT_TIMEOUT = 3600.0  # secondes pour le décodage avec ffmpeg


def read_audio(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    sf = _require("soundfile")
    if not os.path.isfile(path):
        raise MasteringError(f"fichier d'entrée introuvable : {path}")
    try:
        audio, sr = sf.read(path, always_2d=True, dtype="float64")
    except (RuntimeError, OSError, ValueError):
        # formats non lus par libsndfile (ex. anciens mp3) : essaye ffmpeg
        audio, sr = _read_with_ffmpeg(path, timeout)
    if len(audio) == 0:
        raise MasteringError(f"audio vide : {path}")
    return audio, int(sr)


def _read_with_ffmpeg(path: str, timeout: float | None = DEFAULT_TIMEOUT):
    import shutil
    import subprocess
    import tempfile

    if not shutil.which("ffmpeg"):
        raise MasteringError(f"format illisible et ffmpeg indisponible : {path}")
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
                f"ffmpeg a dépassé le timeout de {limit:g}s pendant le décodage de {path} "
                "(utilisez --timeout pour l'augmenter)"
            ) from exc
        if r.returncode != 0:
            raise MasteringError(f"impossible de décoder {path} : {r.stderr.strip()[-300:]}")
        return sf.read(wav, always_2d=True, dtype="float64")


def enhance(audio, sr: int):
    """EQ + compression légère avant le mastering."""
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
        raise MasteringError("loudness non mesurable (audio trop court ou silencieux)")
    gain = target_lufs - lufs
    board = Pedalboard([Gain(gain_db=float(gain)), BrickwallLimiter(ceiling_db=float(ceiling), true_peak=True)])
    y = board(audio.T.astype("float32"), sr).T.astype("float64")
    tp = true_peak_db(y)
    trim = 0.0
    if tp > ceiling:
        trim = ceiling - tp
        y = y * (10 ** (trim / 20))
    # sécurité : aucun échantillon au-dessus de 0 dBFS
    peak = float(np.max(np.abs(y)))
    if peak > 0.999:
        y = y * (0.999 / peak)
    return y, {"gain_db": round(gain, 2), "tp_trim_db": round(trim, 2)}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Master un fichier audio à la cible de loudness (par défaut -12 LUFS, -1 dBTP) en WAV PCM 24 bits.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("-i", "--input", required=True, help="fichier audio d'entrée (wav, flac, mp3...)")
    p.add_argument("-o", "--output", help="fichier WAV de sortie (obligatoire sauf avec --measure-only)")
    p.add_argument("--target-lufs", type=float, default=DEFAULT_TARGET_LUFS, help="loudness intégré cible en LUFS")
    p.add_argument(
        "--ceiling",
        type=float,
        default=DEFAULT_CEILING_DBTP,
        help="plafond true peak en dBTP (ex. -2 pour premaster vidéo)",
    )
    p.add_argument(
        "--sample-rate",
        type=int,
        default=None,
        help="rééchantillonne la sortie (ex. 48000) ; défaut : taux de l'entrée",
    )
    p.add_argument("--enhance", action="store_true", help="applique EQ + compression légère avant le mastering")
    p.add_argument("--report", help="enregistre les mesures avant/après dans ce fichier JSON")
    p.add_argument("--measure-only", action="store_true", help="mesure seulement l'entrée, sans écrire d'audio")
    p.add_argument("--overwrite", action="store_true", help="écrase la sortie si elle existe déjà")
    p.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="timeout en secondes pour le décodage avec ffmpeg (0 = aucune limite)",
    )
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if not os.path.isfile(args.input):
            raise MasteringError(f"fichier d'entrée introuvable : {args.input}")
        if args.timeout < 0:
            raise MasteringError("--timeout doit être >= 0")
        audio, sr = read_audio(args.input, args.timeout)
        report = {"input": os.path.abspath(args.input), "before": measure(audio, sr)}
        if args.measure_only:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return 0
        if not args.output:
            raise MasteringError("--output est obligatoire (ou utilisez --measure-only)")
        if os.path.exists(args.output) and not args.overwrite:
            raise MasteringError(f"sortie déjà existante : {args.output} (utilisez --overwrite)")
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
            f"OK {args.output} : {a['integrated_lufs']} LUFS | true peak {a['true_peak_dbtp']} dBTP | "
            f"{a['sample_rate']} Hz | PCM 24 bits"
        )
        return 0
    except MasteringError as exc:
        print(f"erreur : {exc}", file=sys.stderr)
        return 2
    except ImportError as exc:
        print(
            f"erreur : dépendance manquante ({exc.name}) ; pip install numpy soundfile pyloudnorm pedalboard scipy",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
