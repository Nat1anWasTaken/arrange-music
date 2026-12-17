# Arrange Music

An agent skill for turning recordings, stems and scores into playable arrangements for live ensembles. It covers transcription, harmony, melodic continuity, acoustic balance, notation and rehearsal checks.

## Install

```sh
npx skills add Nat1anWasTaken/arrange-music
```

For a global Codex installation, run the following command.

```sh
npx skills add Nat1anWasTaken/arrange-music --skill arrange-music -a codex -g
```

The [main skill](skills/arrange-music/SKILL.md) includes the [percussion sub-skill](skills/arrange-music/sections/arrange-percussion/SKILL.md). Install the parent to keep all section guides and references together.

## Try it

> Use $arrange-music to arrange these stems for an acoustic percussion ensemble. Preserve the vocal phrasing and compare each chorus with the original backing.

> Use $arrange-music to write only the drum part for this big-band chart. Keep the walking bass and existing horn figures intact.

The [worked example](skills/arrange-music/references/flash-study.md) shows how to diagnose a chorus that loses momentum. The optional [phrase comparison tool](skills/arrange-music/references/phrase-check.md) requires Python 3.9+, FFmpeg and ffprobe. Bring your own recordings and notation tools.
