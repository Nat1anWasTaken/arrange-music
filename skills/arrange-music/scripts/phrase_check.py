#!/usr/bin/env python3
"""Compare aligned musical phrases. Requires Python 3.9+, ffmpeg and ffprobe."""
import argparse
import array
import csv
import math
from pathlib import Path
import re
import subprocess
import sys
import wave

RATE = 48000
FMT = ["-f", "f32le", "-ar", str(RATE), "-ac", "2"]
FF = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats"]


def invoke(args, data=None):
    result = subprocess.run(args, input=data, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace")[-1000:])
    return result


def audio(path, start, frames):
    if not path.is_file():
        raise ValueError(f"Missing audio file {path}")
    source = str(path.resolve())
    channels = int(invoke(["ffprobe", "-v", "error", "-select_streams", "a:0",
                           "-show_entries", "stream=channels", "-of", "csv=p=0", source]).stdout)
    if channels not in (1, 2):
        raise ValueError("Supply a mono or stereo mix.")
    pan = ["-af", "pan=stereo|c0=c0|c1=c0"] if channels == 1 else []
    raw = invoke(FF + ["-v", "error", "-i", source, "-ss", f"{start:.9f}",
                       "-t", f"{(frames + 1)/RATE:.9f}", "-map", "0:a:0"] + pan + FMT + ["-"]).stdout
    if len(raw) < frames * 8:
        raise ValueError(f"Incomplete phrase in {path} at {start:.4f} s. Check the time map and duration.")
    x = array.array("f", raw[:frames * 8])
    if sys.byteorder != "little":
        x.byteswap()
    if not all(map(math.isfinite, x)):
        raise ValueError(f"Non-finite samples in {path}")
    return x


def power_db(energy):
    return 10 * math.log10(energy) if energy else -math.inf


def measure(x):
    pairs = zip(x[0::2], x[1::2])
    mono = math.fsum(((l + r) * 0.5) ** 2 for l, r in pairs) / (len(x) // 2)
    stereo = math.fsum(v * v for v in x) / len(x)
    return power_db(mono), power_db(stereo)


def clip_stats(x):
    # Ease only the clip boundaries. The measurement table uses untouched samples.
    for length, reverse in [(96, False), (480, True)]:
        for i in range(length):
            j = len(x) - 2 - 2*i if reverse else 2*i
            for c in (0, 1):
                x[j+c] *= i / (length - 1)
    if sys.byteorder != "little":
        x.byteswap()
    raw = x.tobytes()
    stats = invoke(FF + FMT + ["-i", "-", "-af", "ebur128=peak=true:framelog=verbose",
                               "-f", "null", "-"], raw).stderr.decode(errors="replace")
    loud = re.findall(r"I:\s*(-?[\d.]+) LUFS", stats)
    peak = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", stats)
    if not loud or not peak or float(loud[-1]) <= -70:
        raise ValueError("No reliable integrated loudness. Use a longer audible phrase or omit --ab.")
    return raw, float(loud[-1]), float(peak[-1])


def comparison(dest, clips):
    target = min([-20.0] + [lu - peak - 2.2 for _, _, lu, peak in clips])
    # Measure and convert everything before opening the destination. Never overwrite.
    pieces = []
    for tag, raw, lu, _ in clips:
        gain = target - lu
        data = invoke(FF + ["-v", "error"] + FMT + ["-i", "-", "-af", f"volume={gain:.3f}dB",
                       "-ar", str(RATE), "-f", "s16le", "-"], raw).stdout
        if len(data) * 2 != len(raw):
            raise ValueError(f"Incomplete A/B conversion for {tag}")
        pieces.append((tag, gain, data))
    with dest.open("xb") as stream, wave.open(stream, "wb") as out:
        out.setparams((2, 2, RATE, 0, "NONE", ""))
        for n, (tag, gain, data) in enumerate(pieces):
            if n:
                out.writeframesraw(bytes(4 * round(0.6 * RATE)))
            print(f"{out.tell()/RATE:.3f} s  {tag}  gain {gain:+.1f} dB", file=sys.stderr)
            out.writeframesraw(data)


def grids(args):
    count = len(args.files)
    offsets = args.offset or [0.0] * count
    if len(offsets) != count:
        raise ValueError("Give one --offset for each file, in file order, or omit all offsets.")
    if args.edges:
        if args.starts or args.count is not None or args.quarters is not None:
            raise ValueError("Use --edges alone for explicit timing.")
        lists = [list(map(float, s.split(","))) for s in args.edges]
        if len(lists) == 1:
            lists *= count
        if len(lists) != count or len({len(x) for x in lists}) > 1 or len(lists[0]) < 2:
            raise ValueError("Give a shared edge list or equal-length boundary lists for all files.")
        yield 1, [[t + off for t in x] for off, x in zip(offsets, lists)]
    else:
        quarters = args.quarters if args.quarters is not None else 4.0
        if not args.starts or not args.count or args.count < 1 or args.qpm <= 0 or quarters <= 0:
            raise ValueError("Supply --starts, positive --count, --qpm and quarters per bar.")
        period = 60 * quarters / args.qpm
        for bar in args.starts:
            yield bar, [[off + period * (bar - 1 + j) for j in range(args.count + 1)] for off in offsets]


def run(args):
    if args.ab and (len(args.files) != 2 or args.ab.suffix.lower() != ".wav" or args.ab.exists()):
        raise ValueError("--ab needs two input files and a new .wav output path.")
    rows, clips = [], []
    for first, times in grids(args):
        for path, edges in zip(args.files, times):
            if any(not math.isfinite(t) or t < 0 for t in edges):
                raise ValueError("All resulting times must be finite and nonnegative.")
            markers = [round((t - edges[0]) * RATE) for t in edges]
            if any(i >= j for i, j in zip(markers, markers[1:])):
                raise ValueError("Boundaries must increase by at least one sample.")
            n = args.baseline
            if n is not None and not 1 <= n < len(markers)-1:
                raise ValueError("Baseline must be shorter than the phrase and at least one interval.")
            x = audio(path, edges[0], markers[-1])
            vals = [measure(x[2*i:2*j]) for i, j in zip(markers, markers[1:])]
            base = math.fsum(v[0] for v in vals[:n]) / n if n else None
            for k, (mono, stereo) in enumerate(vals):
                delta = ""
                if n and k >= n and math.isfinite(base) and math.isfinite(mono):
                    delta = f"{mono - base:+.3f}"
                rows.append([str(path), first, first+k, f"{edges[k]:.6f}", f"{edges[k+1]:.6f}",
                             f"{mono:.3f}", f"{stereo:.3f}", delta])
            if args.ab:
                if markers[-1] < RATE // 2:
                    raise ValueError("Use at least 0.5 s of music for --ab.")
                clips.append((f"{path.name} from {edges[0]:.3f} s", *clip_stats(x)))
    if args.ab:
        comparison(args.ab, clips)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["file", "phrase_start", "interval", "start_s", "end_s",
                     "mono_rms_dbfs", "stereo_rms_dbfs", "mono_delta_db"])
    writer.writerows(rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", type=Path, nargs="+", help="Local audio files in comparison order")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--qpm", type=float, help="Quarter notes per minute")
    mode.add_argument("--edges", action="append", help="Comma-separated seconds including end. Repeat per file if needed")
    p.add_argument("--quarters", type=float, help="Quarter notes per bar, default 4")
    p.add_argument("--starts", nargs="+", type=int, help="First bar numbers, counting bar 1 from the offset")
    p.add_argument("--count", type=int, help="Bars per phrase")
    p.add_argument("--offset", type=float, action="append", help="Seconds to add. Repeat once per input")
    p.add_argument("--baseline", type=int, help="Compare later intervals with the first N mono dB levels")
    p.add_argument("--ab", type=Path, help="Write matched phrase pairs to a new stereo WAV")
    try:
        run(p.parse_args())
    except (OSError, ValueError, OverflowError, wave.Error) as exc:
        p.error(str(exc))
