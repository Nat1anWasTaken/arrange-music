# Arrange Music

Turn recordings, stems and scores into playable music for a drummer, a section or a full ensemble.

| Skill | Use it for |
|---|---|
| [Arrange Drums](skills/arrange-music/sections/arrange-drums/SKILL.md) | Standalone drum sheets, by-ear transcription, kit parts, grooves, fills and difficulty changes |
| [Arrange Percussion](skills/arrange-music/sections/arrange-percussion/SKILL.md) | Percussion ensemble orchestration, keyboard percussion, timpani, auxiliaries and shared stations |
| [Arrange Music](skills/arrange-music/SKILL.md) | Full arrangements, individual sections, harmony, melodic continuity, balance and performance materials |

## Install

```sh
npx skills add Nat1anWasTaken/arrange-music
```

For a global Codex installation, run the following command.

```sh
npx skills add Nat1anWasTaken/arrange-music --skill arrange-music -a codex -g
```

Install the parent to keep both section skills and their shared recording and notation guides together. You can start directly with either section skill. If your client exposes only the parent, ask it for a drum sheet or percussion arrangement.

## Try it

> Use $arrange-drums to listen to these four stems by ear and write just the drum sheet in MuseScore. Include ghost notes, accents and changed fills.

> Make a beginner version for one drummer with a single pedal. Keep the syncopated kick that identifies the chorus.

> Use the original drum sheet as the basis for an expert cover. Add quiet doubles and develop the final hook without covering the vocal.

> Use $arrange-music to arrange these stems for an acoustic percussion ensemble. Preserve the vocal phrasing and compare each chorus with the original backing.

> Use $arrange-percussion to plan a quartet for marimba, vibes, kit and auxiliaries. Check the shaker and cymbal changes against the kit part.

> Use $arrange-music to write only the drum part for this big-band chart. Keep the walking bass and existing horn figures intact.

The [worked example](skills/arrange-music/references/flash-study.md) shows how to diagnose a chorus that loses momentum. The optional [phrase comparison tool](skills/arrange-music/references/phrase-check.md) requires Python 3.9+, FFmpeg and ffprobe. Bring your own recordings and notation tools.
