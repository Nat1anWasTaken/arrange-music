# Prepare and verify the performance materials

## One musical source

Identify the project's authoritative file, linked parts, generator and editor version. Check for open autosaves and newer user edits before rebuilding. Keep sources intact. Work in a separate edition or copy when experimenting. Preserve existing score styles, instrument definitions, metadata and links where practical. If score and parts are generated independently, derive both from the same events and say that future edits will need synchronization.

Use native notation where requested. Select a workflow the installed software can actually read. With MuseScore, open a small representative passage early, especially transposing instruments, drum maps, ties, tremolos, tempo text and instrument changes. Inspect the round trip before scaling up. If using MusicXML, check tuplets, percussion mappings, part names, octave transpositions, hairpins, voices, repeats and layout after import. An interchange file renamed with a native extension is unusable.

## Read from the stand

- **Conductor** — establish instrument order and grouping, sounding or transposed display, clear names and abbreviations, tempo with beat unit and feel, key and meter, rehearsal marks, measure numbers, navigable repeats and structural page breaks. Give a cue for any non-obvious entrance or release.
- **Players** — show written pitches, practical clefs, readable enharmonics, explicit changes, articulation, breath or sticking where needed, phrase slurs vs ties, dynamics, pedal or damping and who to hear. Group rhythms to reveal the pulse without losing syncopation. Mark long rests, counts, repeat endings and cues at actual reentries. Give setup instructions before the affected passage.
- **Paper** — inspect rendered pages in score and part sizes. Check collisions, clipped text, accidentals, misplaced hairpins, cue size, ledger lines, orphaned bars, vertical density and space for markings. Look at every page overview and zoom the most crowded systems. Plan each turn with a free hand and enough real time. Specify spreads, foldouts, a second stand or a hands-free turn if needed. Verify combined packet pagination if printed duplex.

## Test the saved edition

Confirm the installed editor and available CLI or GUI before promising a format. For MuseScore, inspect the local executable's help and run the supported equivalent of the following on a fresh output path. Substitute the actual executable, input, paths and formats.

```sh
"$MSCORE" -o "$work/score.pdf" "$edition/full.mscz"
"$MSCORE" -o "$work/score.mid" "$edition/full.mscz"
"$MSCORE" -o "$work/score.flac" "$edition/full.mscz"
```

Reopen the **distributed** native file and every separately saved part. Check actual output, warnings, page count and duration. If a batch export stalls or changes playback, isolate jobs, check profiles and use fresh output paths. Preserve source material. Missing sample libraries or a headless export limitation should be named when they affect what was checked.

| Pass | What to check |
|---|---|
| Musical | Time map, complete form, protected melodies, harmonic spelling, bass motion, independent voices, genuine breaks, transitions and ending against source |
| Rhythmic | Each active voice against local meter, including pickups, tuplets, partial measures, grace notes, implicit rests, ties across bars and repeats. Follow the performed order through jumps and endings. |
| Physical | Written and sounding range, simultaneous demands per person, travel and recovery, fastest passages into and out of the beat, changes and releases |
| Score and parts | Compare by player, performed location, concert pitch or drum identity, onset, duration, tie chains, rests, articulations, dynamics, technique and cues. Allow legitimate part-only cues, multirests and layout differences. |
| Render | Listen to actual files at entrances, dense returns, breaks and final decay. Check for clicks, unintended count-in, missing sounds, double transposition, unintentional clipping and changed playback profiles. Confirm expected tempo map and track ordering. |

Tied continuations are not additional strokes. A free roll may produce many MIDI note-ons. A cue may be silent. A swing interpretation may deliberately shift playback timing. Match scored and performed events using those rules. MIDI can confirm sounding onsets while missing an impossible grip, wrong release, omitted text or illegible part.

## Deliver to the brief

Include the requested editable source, conductor PDF, one book per performer, preview and any combined packet, MIDI, setup diagram, performance guide or arrangement report that the task calls for. Keep earlier releases, original references and scratch renders out of the final edition. Label any requested comparisons separately from the performance preview. For a package, reopen its contents, verify file integrity and check that the advertised links lead to the intended edition. Distinguish the artist credit from verified authorship, reconstructed decisions from source facts, and measured checks from what still needs rehearsal.
