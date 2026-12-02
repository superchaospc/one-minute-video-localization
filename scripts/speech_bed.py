#!/usr/bin/env python3
"""Replace only reviewed speech windows with an aligned background stem."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import soundfile as sf


def reviewed_windows(path, rate, frames):
    intervals = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(intervals, list):
        raise ValueError("expected a JSON list of [start_seconds, end_seconds] pairs")
    spans = []
    for pair in intervals:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError(f"invalid window: {pair}")
        start, end = pair
        if not all(type(v) in (int, float) and math.isfinite(v) for v in pair):
            raise ValueError(f"invalid time: {pair}")
        if not 0 <= start < end or end > frames / rate + 0.5 / rate:
            raise ValueError(f"window outside the audio: {pair}")
        left, right = round(start * rate), round(end * rate)
        if left >= right:
            raise ValueError(f"window shorter than a sample: {pair}")
        spans.append((left, right))
    merged = []
    for left, right in sorted(spans):
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
        else:
            merged.append((left, right))
    return merged


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("source", "background", "windows", "output"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--fade-ms", type=float, default=20)
    args = parser.parse_args()
    if args.output.exists() or args.output.is_symlink():
        parser.error("choose a new WAV output path")
    if not math.isfinite(args.fade_ms) or args.fade_ms < 0:
        parser.error("--fade-ms must be finite and non-negative")
    source, rate = sf.read(args.source, dtype="float64", always_2d=True)
    bed, bed_rate = sf.read(args.background, dtype="float64", always_2d=True)
    if source.shape != bed.shape or rate != bed_rate:
        parser.error("match the rate, channel layout and length of the aligned inputs")
    for start, end in reviewed_windows(args.windows, rate, len(source)):
        size = end - start
        weight = np.ones(size)
        fade = min(round(rate * args.fade_ms / 1000), size // 2)
        if fade:
            ramp = (1 - np.cos(np.pi * (np.arange(fade) + 1) / (fade + 1))) / 2
            if start > 0:
                weight[:fade] = ramp
            if end < len(source):
                weight[-fade:] = ramp[::-1]
        clip = source[start:end]
        clip += weight[:, None] * (bed[start:end] - clip)
    with args.output.open("xb") as output:
        try:
            sf.write(output, source, rate, format="WAV", subtype="DOUBLE")
        except BaseException:
            args.output.unlink(missing_ok=True)
            raise


if __name__ == "__main__":
    main()
