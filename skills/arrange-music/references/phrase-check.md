# Compare a phrase by ear and by level

Use [phrase_check.py](../scripts/phrase_check.py) for a suspected imbalance, a recurring change in intensity, or a short before/after listening file. It needs Python 3.9+, FFmpeg with the ebur128 filter for A/B audio, and ffprobe. Run from the skill directory with paths to your local mono or stereo files. Use a fresh scratch folder for outputs. No audio is sent anywhere.

The script takes already aligned musical locations. It does no transcription, source separation or automatic beat detection. Use direct renders of the full score, then repeat with the same melodic role muted in temporary copies. Match processing across editions. Compare the original backing separately when available. Listen to the actual audio, including complete transitions.

## Constant tempo

```sh
python3 scripts/phrase_check.py earlier.wav revised.wav \
  --qpm 130 --quarters 4 --starts 33 74 98 --count 4 --baseline 2 \
  --ab comparison.wav
```

This requests four bars starting at each of three bar numbers. The example uses quarter = 130 and four quarter notes per bar. Supply the actual meter and tempo. In 6/8 at dotted quarter = 80, use `--qpm 120 --quarters 3`. Supply file paths before `--starts`. Assume bar 1 at zero only after checking it. If bar 1 begins at 0.543 s in one file and at zero in the other, add `--offset 0.543 --offset 0` in file order. A negative offset can locate a later excerpt if all requested times remain nonnegative.

## Rubato, different clocks, pickups or mixed meter

```sh
python3 scripts/phrase_check.py source.wav take.wav \
  --edges 7.10,9.03,10.89,12.74,14.77 \
  --edges 0.00,1.91,3.80,5.73,7.81 --baseline 2
```

Provide boundaries in seconds through the final release or next downbeat. A single list applies to all files. Separate lists allow different durations for the same musical intervals. The columns then use interval numbers starting at 1. Supply a separate invocation for each irregular phrase. A comparison keeps the performed timing intact.

## Read the output

The CSV on standard output gives the actual windows, RMS of the mono fold (L + R)/2 and RMS across both channels in dBFS. A mono file is duplicated equally. A large mono loss warrants a stereo and phase check. Exact silence is `-inf`. Optional `--baseline N` compares each later interval with the arithmetic mean of the first N mono dB readings in that phrase. Undefined changes are blank. Choose a musically analogous baseline. Compare changes within each version. Mastering and playback gain can make raw levels across versions misleading.

With two inputs, `--ab new.wav` writes a new stereo WAV and prints clip start times and gains on standard error. Each phrase plays A then B with 0.6 seconds between clips. A single fixed gain per excerpt matches integrated loudness to a common target with true-peak headroom. Only the listening file receives short edge fades. Measurements use unfaded samples. The tool rejects an existing output, incomplete windows and clips too quiet or short for matching.

Listen to the comparison and confirm its length and clip order. This tool is intended for short excerpts. Its values describe the files. No numerical rule decides phrasing, stage projection or whether the change is musical.
