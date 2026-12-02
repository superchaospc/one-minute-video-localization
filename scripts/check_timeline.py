#!/usr/bin/env python3
"""Check the displayed geometry, frame times and video end of two files."""
import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path


def timeline(path):
    fields = (
        "stream=width,height,time_base,start_pts,duration_ts,sample_aspect_ratio:"
        "stream_side_data=rotation:frame=best_effort_timestamp,duration,pkt_duration"
    )
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
        "-show_frames", "-show_entries", fields, "-of", "json", str(path),
    ])
    data = json.loads(raw)
    stream = data["streams"][0]
    unit = Fraction(stream["time_base"])
    frames = data["frames"]
    ticks = [int(frame["best_effort_timestamp"]) for frame in frames]
    if not ticks or any(b <= a for a, b in zip(ticks, ticks[1:])):
        raise ValueError(f"{path}: missing or unordered frame presentation times")
    last = frames[-1]
    duration = int(last.get("duration") or last.get("pkt_duration") or 0)
    if duration > 0:
        end = (ticks[-1] + duration) * unit
    else:
        end = (int(stream["start_pts"]) + int(stream["duration_ts"])) * unit
    if end <= ticks[-1] * unit:
        raise ValueError(f"{path}: unknown last frame duration")
    w, h = stream["width"], stream["height"]
    sar = stream.get("sample_aspect_ratio", "1:1")
    aspect = Fraction(sar.replace(":", "/")) if sar not in ("N/A", "0:1") else Fraction(1)
    rotation = next((int(s["rotation"]) for s in stream.get("side_data_list", [])
                     if "rotation" in s), 0) % 360
    # Encoders may bake portrait rotation into the pixels. Check display shape
    # here and verify that the actual first/last pictures are upright by eye.
    geometry = (h, w, 1 / aspect) if rotation in (90, 270) else (w, h, aspect)
    return geometry, [tick * unit for tick in ticks], end


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("final", type=Path)
    args = parser.parse_args()
    try:
        original, times, end = timeline(args.source)
        delivered, actual, last = timeline(args.final)
        if original != delivered:
            raise ValueError(f"display geometry changed: {original} -> {delivered}")
        if len(times) != len(actual):
            raise ValueError(f"frame count changed: {len(times)} -> {len(actual)}")
        tolerance = Fraction(1, 1000)
        for i, (a, b) in enumerate(zip(times, actual)):
            if abs(a - b) > tolerance:
                raise ValueError(f"frame {i}: {float(a):.6f}s -> {float(b):.6f}s")
        if abs(end - last) > tolerance:
            raise ValueError(f"video end changed: {float(end):.6f}s -> {float(last):.6f}s")
    except (OSError, subprocess.CalledProcessError, KeyError, IndexError, ValueError) as exc:
        parser.exit(1, f"Timeline check failed: {exc}\n")
    print(f"OK: {len(times)} frames, {delivered[0]}x{delivered[1]}, "
          f"{float(last - actual[0]):.6f}s; frame times and video end within 1 ms")


if __name__ == "__main__":
    main()
